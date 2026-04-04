use std::collections::HashMap;
use std::fs;
use std::path::PathBuf;
use std::time::{Duration, SystemTime, UNIX_EPOCH};

use anyhow::{Context, Result, bail};
use clap::Args;

use egt_core::config;
use egt_core::launcher::LauncherKind;
use egt_core::supervisor::{self, Action, RoleObservation, RoleState, RunObservation, SupervisorConfig};
use egt_core::tmux;
use egt_core::transcript;

use super::launch;

/// Supervise a running epistemology game dialogue.
///
/// Implements an observe-decide-execute loop that monitors agent
/// health, detects stalls and crashes, and relaunches agents as needed.
///
/// By default, if not already in tmux, the supervisor re-execs itself
/// inside a tmux session so its output is easily accessible. Use
/// `--no-tmux` to disable this behavior.
#[derive(Debug, Args)]
pub struct SuperviseArgs {
    /// Path to the run directory.
    pub run_dir: PathBuf,

    /// Maximum number of restarts per role before giving up.
    #[arg(short = 'n', long, default_value_t = 5)]
    pub max_restarts: u32,

    /// Seconds of no log output before considering a role stalled.
    #[arg(short = 'S', long = "stall-secs", default_value_t = 240)]
    pub stall_secs: u64,

    /// Maximum seconds per turn before considering it timed out.
    #[arg(short = 'T', long = "turn-secs", default_value_t = 1800)]
    pub turn_secs: u64,

    /// Seconds between poll cycles.
    #[arg(long = "poll-secs", default_value_t = 30)]
    pub poll_secs: u64,

    /// Disable automatic referee triggering.
    #[arg(long)]
    pub no_referee: bool,

    /// Don't wrap the supervisor in a tmux session.
    #[arg(long)]
    pub no_tmux: bool,

    /// Port for live status HTTP server (0 = disabled, future feature).
    #[arg(long = "http-port", default_value_t = 0)]
    pub http_port: u16,
}

/// Per-role configuration for launching.
struct RoleLaunchConfig {
    launcher: LauncherKind,
    model: String,
}

pub fn run(args: &SuperviseArgs) -> Result<()> {
    let run_dir = args.run_dir.canonicalize().with_context(|| {
        format!("Cannot resolve run directory: {}", args.run_dir.display())
    })?;

    if !run_dir.is_dir() {
        bail!("Not a directory: {}", run_dir.display());
    }

    // If not already in tmux and --no-tmux wasn't set, re-exec inside a tmux session.
    // This ensures the supervisor's output is easily accessible via tmux attach.
    if !args.no_tmux && std::env::var("TMUX").is_err() {
        return self_exec_in_tmux(args, &run_dir);
    }

    if args.http_port > 0 {
        eprintln!(
            "egt supervise: HTTP status server on port {} (not yet implemented)",
            args.http_port
        );
        // Future: spawn an async HTTP server here that streams:
        // - Live run status (turns, roles, stall timers)
        // - Agent log tails
        // - For harness agents: thinking data, tool calls, streaming tokens
        // - WebSocket for real-time updates
    }

    let cfg = config::read_run_config(&run_dir)
        .with_context(|| format!("Cannot read RUN-CONFIG.env in {}", run_dir.display()))?;

    let shortcode = cfg
        .get("SHORTCODE")
        .context("SHORTCODE not set in RUN-CONFIG.env")?
        .to_string();

    let school = cfg
        .school()
        .context("SCHOOL not set in RUN-CONFIG.env")?
        .to_string();

    let referee_enabled = cfg
        .get("REFEREE_ENABLED")
        .map(|v| v == "true")
        .unwrap_or(false)
        && !args.no_referee;

    // Build launch configs for each role
    let mut role_configs: HashMap<String, RoleLaunchConfig> = HashMap::new();
    for role in &["defender", "challenger", "referee"] {
        let role_upper = role.to_ascii_uppercase();
        let launcher_key = format!("{}_LAUNCHER", role_upper);
        let model_key = format!("{}_MODEL", role_upper);

        if let (Some(launcher_str), Some(model)) = (cfg.get(&launcher_key), cfg.get(&model_key)) {
            if let Some(launcher) = LauncherKind::from_str_loose(launcher_str) {
                role_configs.insert(
                    role.to_string(),
                    RoleLaunchConfig {
                        launcher,
                        model: model.to_string(),
                    },
                );
            }
        }
    }

    let sup_config = SupervisorConfig {
        stall_timeout_secs: args.stall_secs,
        turn_timeout_secs: args.turn_secs,
        max_restarts: args.max_restarts,
    };

    let mut states: HashMap<String, RoleState> = HashMap::new();

    eprintln!(
        "egt supervise: starting for {} (poll={}s, stall={}s, max_restarts={})",
        shortcode, args.poll_secs, args.stall_secs, args.max_restarts
    );

    loop {
        let now_secs = SystemTime::now()
            .duration_since(UNIX_EPOCH)
            .unwrap_or_default()
            .as_secs();

        // --- Observe ---
        let obs = observe(&run_dir, &shortcode, &school, referee_enabled)?;

        // --- Decide ---
        let actions = supervisor::decide(&sup_config, &mut states, &obs, now_secs);

        // --- Execute ---
        let mut should_exit = false;
        for action in &actions {
            match action {
                Action::ExitClean => {
                    eprintln!("egt supervise: game over, exiting cleanly");
                    should_exit = true;
                }
                Action::KillAndRelaunch { role } => {
                    eprintln!("egt supervise: killing and relaunching {}", role);
                    let session = tmux::session_name(&shortcode, role);
                    tmux::kill_session(&session);
                    relaunch_role(&run_dir, &shortcode, role, &role_configs)?;
                }
                Action::Relaunch { role } => {
                    eprintln!("egt supervise: relaunching {}", role);
                    relaunch_role(&run_dir, &shortcode, role, &role_configs)?;
                }
                Action::LaunchReferee => {
                    if referee_enabled {
                        eprintln!("egt supervise: launching referee");
                        relaunch_role(&run_dir, &shortcode, "referee", &role_configs)?;
                    }
                }
                Action::Log { message } => {
                    eprintln!("egt supervise: {}", message);
                }
                Action::GiveUp { role } => {
                    eprintln!(
                        "egt supervise: WARNING: giving up on {} after {} restarts",
                        role, args.max_restarts
                    );
                }
            }
        }

        if should_exit {
            return Ok(());
        }

        // --- Sleep ---
        std::thread::sleep(Duration::from_secs(args.poll_secs));
    }
}

/// Build a RunObservation from the current state of the run directory.
fn observe(
    run_dir: &std::path::Path,
    shortcode: &str,
    school: &str,
    referee_enabled: bool,
) -> Result<RunObservation> {
    let logs_dir = run_dir.join("logs");

    // Check game_over and referee_needed from last transcript
    let turns = transcript::scan_turns(run_dir, school);
    let (game_over, ref_needed) = if let Some((_, last_path)) = turns.last() {
        match fs::read_to_string(last_path) {
            Ok(content) => match transcript::parse_frontmatter(&content) {
                Ok(meta) => {
                    let over = meta
                        .result_status
                        .as_deref()
                        .map(|s| s == "ended" || s == "recorded")
                        .unwrap_or(false);
                    let needed = supervisor::referee_needed(&meta);
                    (over, needed)
                }
                Err(_) => (false, false),
            },
            Err(_) => (false, false),
        }
    } else {
        (false, false)
    };

    // Check referee alive
    let referee_session = tmux::session_name(shortcode, "referee");
    let referee_alive = tmux::has_session(&referee_session);

    // Build role observations for defender and challenger
    let mut roles = Vec::new();
    for role in &["defender", "challenger"] {
        let session = tmux::session_name(shortcode, role);
        let alive = if tmux::has_session(&session) {
            true
        } else {
            // Fall back to checking PID for non-tmux launchers
            let pid_path = logs_dir.join(format!("{}.pid", role));
            match fs::read_to_string(&pid_path) {
                Ok(pid_str) => {
                    if let Ok(pid) = pid_str.trim().parse::<u32>() {
                        tmux::pid_is_alive(pid)
                    } else {
                        false
                    }
                }
                Err(_) => false,
            }
        };

        let log_path = logs_dir.join(format!("{}.log", role));
        let log_size = fs::metadata(&log_path).map(|m| m.len()).unwrap_or(0);

        roles.push((
            role.to_string(),
            RoleObservation { alive, log_size },
        ));
    }

    Ok(RunObservation {
        game_over,
        referee_needed: ref_needed && referee_enabled,
        referee_alive,
        roles,
    })
}

/// Re-exec the supervisor inside a new tmux session.
///
/// This creates a tmux session named `<shortcode>-watchdog` and runs the
/// same `egt supervise` command inside it with `--no-tmux` to prevent
/// infinite recursion. The supervisor's output is logged to
/// `<run_dir>/logs/watchdog.log`.
fn self_exec_in_tmux(args: &SuperviseArgs, run_dir: &std::path::Path) -> Result<()> {
    // Read shortcode for session naming
    let cfg = config::read_run_config(run_dir)
        .with_context(|| format!("Cannot read RUN-CONFIG.env in {}", run_dir.display()))?;
    let shortcode = cfg
        .get("SHORTCODE")
        .context("SHORTCODE not set in RUN-CONFIG.env")?;

    let session = tmux::session_name(shortcode, "watchdog");
    let logs_dir = run_dir.join("logs");
    fs::create_dir_all(&logs_dir).context("Failed to create logs directory")?;
    let log_path = logs_dir.join("watchdog.log");

    // Build the command to re-exec with --no-tmux
    let exe = std::env::current_exe().context("Cannot determine egt binary path")?;
    let mut cmd_parts = vec![
        exe.display().to_string(),
        "supervise".to_string(),
        run_dir.display().to_string(),
        "--no-tmux".to_string(),
        "--max-restarts".to_string(),
        args.max_restarts.to_string(),
        "--stall-secs".to_string(),
        args.stall_secs.to_string(),
        "--turn-secs".to_string(),
        args.turn_secs.to_string(),
        "--poll-secs".to_string(),
        args.poll_secs.to_string(),
    ];
    if args.no_referee {
        cmd_parts.push("--no-referee".to_string());
    }
    if args.http_port > 0 {
        cmd_parts.push("--http-port".to_string());
        cmd_parts.push(args.http_port.to_string());
    }

    let cmd_str = cmd_parts.join(" ");

    eprintln!(
        "egt supervise: launching in tmux session '{}' (log: {})",
        session,
        log_path.display()
    );

    tmux::create_session(&session, &cmd_str, &log_path)
        .with_context(|| format!("Failed to create tmux session '{}'", session))?;

    eprintln!(
        "egt supervise: running in background. Attach with: tmux attach -t {}",
        session
    );

    Ok(())
}

/// Relaunch a role using its stored launch configuration.
fn relaunch_role(
    run_dir: &std::path::Path,
    shortcode: &str,
    role: &str,
    role_configs: &HashMap<String, RoleLaunchConfig>,
) -> Result<()> {
    let config = role_configs
        .get(role)
        .with_context(|| format!("No launch configuration for role '{}'", role))?;

    launch::launch_role_fresh(run_dir, shortcode, role, config.launcher.clone(), &config.model)
}
