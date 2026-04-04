use std::fs;
use std::io::{BufRead, BufReader, Write};
use std::path::{Path, PathBuf};
use std::time::Duration;

use anyhow::{bail, Context, Result};
use clap::Args;

use egt_core::config;
use egt_core::launcher::LauncherKind;
use egt_core::stream_adapter::adapter_for_launcher;
use egt_core::tmux;

/// Launch agents for an epistemology game run.
///
/// Reads `RUN-CONFIG.env` from the run directory and starts each role's
/// agent in a tmux session (or via nohup for non-tmux launchers).
/// Writes PID and session files to `logs/`.
#[derive(Debug, Args)]
pub struct LaunchArgs {
    /// Path to the run directory.
    pub run_dir: PathBuf,

    /// Roles to launch (default: all enabled roles).
    pub roles: Vec<String>,

    /// Also start the supervisor watchdog.
    #[arg(short = 'w', long)]
    pub watchdog: bool,

    /// Defender provider override (claude, codex, opencode, kimi).
    #[arg(long = "dp")]
    pub defender_provider: Option<String>,

    /// Defender model override.
    #[arg(long = "dm")]
    pub defender_model: Option<String>,

    /// Challenger provider override.
    #[arg(long = "cp")]
    pub challenger_provider: Option<String>,

    /// Challenger model override.
    #[arg(long = "cm")]
    pub challenger_model: Option<String>,

    /// Referee provider override.
    #[arg(long = "rp")]
    pub referee_provider: Option<String>,

    /// Referee model override.
    #[arg(long = "rm")]
    pub referee_model: Option<String>,
}

/// Information needed to launch a single role.
struct RoleLaunchInfo {
    role: String,
    launcher: LauncherKind,
    model: String,
}

pub fn run(args: &LaunchArgs) -> Result<()> {
    let run_dir = args.run_dir.canonicalize().with_context(|| {
        format!("Cannot resolve run directory: {}", args.run_dir.display())
    })?;

    if !run_dir.is_dir() {
        bail!("Not a directory: {}", run_dir.display());
    }

    let cfg = config::read_run_config(&run_dir)
        .with_context(|| format!("Cannot read RUN-CONFIG.env in {}", run_dir.display()))?;

    let shortcode = cfg
        .get("SHORTCODE")
        .context("SHORTCODE not set in RUN-CONFIG.env")?
        .to_string();

    let referee_enabled = cfg
        .get("REFEREE_ENABLED")
        .map(|v| v == "true")
        .unwrap_or(false);

    // Determine which roles to launch
    let roles_to_launch = if args.roles.is_empty() {
        let mut roles = vec!["defender".to_string(), "challenger".to_string()];
        if referee_enabled {
            roles.push("referee".to_string());
        }
        roles
    } else {
        args.roles.clone()
    };

    // Resolve launcher and model for each role
    let mut launch_infos = Vec::new();
    for role in &roles_to_launch {
        let info = resolve_role_launch_info(role, &cfg, args)?;
        launch_infos.push(info);
    }

    // Ensure logs directory exists
    let logs_dir = run_dir.join("logs");
    fs::create_dir_all(&logs_dir).context("Failed to create logs directory")?;

    // Launch each role
    for info in &launch_infos {
        launch_role(&run_dir, &logs_dir, &shortcode, info)?;
    }

    // Optionally start the supervisor watchdog
    if args.watchdog {
        launch_watchdog(&run_dir, &logs_dir, &shortcode)?;
    }

    eprintln!("egt launch: all roles started for {}", shortcode);
    Ok(())
}

/// Resolve the launcher kind and model for a given role, applying CLI overrides.
fn resolve_role_launch_info(
    role: &str,
    cfg: &egt_core::types::RunConfig,
    args: &LaunchArgs,
) -> Result<RoleLaunchInfo> {
    let role_upper = role.to_ascii_uppercase();

    let launcher_key = format!("{}_LAUNCHER", role_upper);
    let model_key = format!("{}_MODEL", role_upper);

    // Get provider/model from config, then apply CLI overrides
    let (provider_override, model_override) = match role {
        "defender" => (args.defender_provider.as_deref(), args.defender_model.as_deref()),
        "challenger" => (args.challenger_provider.as_deref(), args.challenger_model.as_deref()),
        "referee" => (args.referee_provider.as_deref(), args.referee_model.as_deref()),
        _ => (None, None),
    };

    let launcher_str = provider_override
        .or_else(|| cfg.get(&launcher_key))
        .with_context(|| format!("No launcher configured for role '{}' (expected {})", role, launcher_key))?;

    let launcher = LauncherKind::from_str_loose(launcher_str)
        .with_context(|| format!("Unknown launcher '{}' for role '{}'", launcher_str, role))?;

    let model = model_override
        .or_else(|| cfg.get(&model_key))
        .with_context(|| format!("No model configured for role '{}' (expected {})", role, model_key))?
        .to_string();

    Ok(RoleLaunchInfo {
        role: role.to_string(),
        launcher,
        model,
    })
}

/// Launch a single role's agent process.
fn launch_role(
    run_dir: &std::path::Path,
    logs_dir: &std::path::Path,
    shortcode: &str,
    info: &RoleLaunchInfo,
) -> Result<()> {
    let prompt_path = run_dir.join(&info.role).join("LAUNCH-PROMPT.md");
    if !prompt_path.exists() {
        bail!(
            "Launch prompt not found: {}",
            prompt_path.display()
        );
    }

    let log_path = logs_dir.join(format!("{}.log", info.role));
    let stream_raw_path = logs_dir.join(format!("{}.stream.raw", info.role));
    let stream_path = logs_dir.join(format!("{}.stream", info.role));
    let session = tmux::session_name(shortcode, &info.role);

    // Use the stream-aware command builder: adds JSON output flags for
    // supported launchers and tees raw JSON lines to stream_raw_path.
    let cmd_str = info.launcher.build_command_with_stream(
        &info.model, run_dir, &prompt_path, &stream_raw_path,
    );

    eprintln!(
        "egt launch: starting {} ({} / {})",
        info.role,
        info.launcher.tag(),
        info.model
    );

    let pid = if info.launcher.uses_tmux() {
        // Tmux-based launchers: run inside a tmux session
        tmux::create_session(&session, &cmd_str, &log_path)
            .with_context(|| format!("Failed to launch {} in tmux session '{}'", info.role, session))?
    } else {
        // Non-tmux launchers (claude, codex): use tmux anyway for session management,
        // but the build_command already handles the invocation style
        tmux::create_session(&session, &cmd_str, &log_path)
            .with_context(|| format!("Failed to launch {} in tmux session '{}'", info.role, session))?
    };

    // Write PID and session files
    fs::write(logs_dir.join(format!("{}.pid", info.role)), pid.to_string())
        .context("Failed to write PID file")?;
    fs::write(
        logs_dir.join(format!("{}.session", info.role)),
        &session,
    )
    .context("Failed to write session file")?;

    // Spawn a background thread that reads raw JSON lines from stream_raw_path,
    // translates them through the stream adapter, and writes normalized JSONL
    // events to the .stream file for the web monitor.
    if info.launcher.json_output_flag().is_some() {
        let adapter_session = session.clone();
        let adapter_launcher = info.launcher.adapter_name().to_string();
        let adapter_role = info.role.clone();
        let adapter_raw = stream_raw_path;
        let adapter_out = stream_path;

        std::thread::spawn(move || {
            run_stream_adapter(
                &adapter_session,
                &adapter_launcher,
                &adapter_role,
                &adapter_raw,
                &adapter_out,
            );
        });
    }

    eprintln!(
        "egt launch: {} running in tmux session '{}' (pid {})",
        info.role, session, pid
    );

    Ok(())
}

/// Launch the supervisor watchdog in its own tmux session.
fn launch_watchdog(
    run_dir: &std::path::Path,
    logs_dir: &std::path::Path,
    shortcode: &str,
) -> Result<()> {
    let session = format!("{}-watchdog", shortcode);
    let log_path = logs_dir.join("watchdog.log");

    // Build the egt supervise command using our own binary path
    let self_bin = std::env::current_exe()
        .context("cannot determine own binary path")?;
    let self_bin_str = self_bin.display();
    let run_dir_str = run_dir.display();
    let cmd_str = format!("\"{self_bin_str}\" supervise \"{run_dir_str}\"");

    eprintln!("egt launch: starting supervisor watchdog");

    let pid = tmux::create_session(&session, &cmd_str, &log_path)
        .context("Failed to launch supervisor watchdog")?;

    // Write a lock file so other tools can detect the watchdog
    fs::write(logs_dir.join("watchdog.lock"), pid.to_string())
        .context("Failed to write watchdog lock file")?;

    eprintln!(
        "egt launch: watchdog running in tmux session '{}' (pid {})",
        session, pid
    );

    Ok(())
}

/// Background thread: reads raw JSON lines from `raw_path` (written by `tee` in the
/// tmux session), translates them through the appropriate `StreamAdapter`, and
/// appends normalized JSONL events to `out_path` (`logs/{role}.stream`).
///
/// The thread polls the raw file until the tmux session dies, handling the
/// fact that the file may not exist yet or may grow incrementally.
fn run_stream_adapter(
    session: &str,
    launcher_name: &str,
    role: &str,
    raw_path: &Path,
    out_path: &Path,
) {
    // Wait for the raw file to appear (the tmux session may take a moment to start)
    let mut waited = 0u32;
    while !raw_path.exists() && waited < 30_000 {
        std::thread::sleep(Duration::from_millis(100));
        waited += 100;
    }

    let raw_file = match fs::File::open(raw_path) {
        Ok(f) => f,
        Err(e) => {
            eprintln!(
                "egt launch: stream adapter could not open {}: {}",
                raw_path.display(),
                e
            );
            return;
        }
    };

    let mut out_file = match fs::OpenOptions::new()
        .create(true)
        .append(true)
        .open(out_path)
    {
        Ok(f) => f,
        Err(e) => {
            eprintln!(
                "egt launch: stream adapter could not open {}: {}",
                out_path.display(),
                e
            );
            return;
        }
    };

    let mut adapter = adapter_for_launcher(launcher_name, role);
    let mut reader = BufReader::new(raw_file);
    let mut line_buf = String::new();

    loop {
        line_buf.clear();
        match reader.read_line(&mut line_buf) {
            Ok(0) => {
                // EOF — check if the tmux session is still alive
                if !tmux::has_session(session) {
                    break;
                }
                // Session still alive but no new data yet; wait briefly
                std::thread::sleep(Duration::from_millis(50));
            }
            Ok(_) => {
                let line = line_buf.trim_end();
                if line.is_empty() {
                    continue;
                }
                let events = adapter.process_line(line);
                for event in &events {
                    if let Ok(json) = serde_json::to_string(event) {
                        let _ = writeln!(out_file, "{}", json);
                    }
                }
            }
            Err(e) => {
                eprintln!("egt launch: stream adapter read error: {}", e);
                break;
            }
        }
    }

    // Flush any end-of-stream events
    let end_events = adapter.finish();
    for event in &end_events {
        if let Ok(json) = serde_json::to_string(event) {
            let _ = writeln!(out_file, "{}", json);
        }
    }
}

/// Launch a single role fresh (used by the supervisor for relaunches).
/// This is the public entry point that the supervise command can call.
pub fn launch_role_fresh(
    run_dir: &std::path::Path,
    shortcode: &str,
    role: &str,
    launcher: LauncherKind,
    model: &str,
) -> Result<()> {
    let logs_dir = run_dir.join("logs");
    fs::create_dir_all(&logs_dir).context("Failed to create logs directory")?;

    let info = RoleLaunchInfo {
        role: role.to_string(),
        launcher,
        model: model.to_string(),
    };

    launch_role(run_dir, &logs_dir, shortcode, &info)
}
