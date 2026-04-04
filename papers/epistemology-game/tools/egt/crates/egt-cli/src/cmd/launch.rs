use std::fs;
use std::path::PathBuf;

use anyhow::{bail, Context, Result};
use clap::Args;

use egt_core::config;
use egt_core::launcher::LauncherKind;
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
    if launcher.is_builtin() {
        bail!(
            "Launcher '{}' for role '{}' must be run with `egt create` plus `egt supervise`, not `egt launch`.",
            launcher_str,
            role
        );
    }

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
    let session = tmux::session_name(shortcode, &info.role);
    let cmd_str = info.launcher.build_command(&info.model, run_dir, &prompt_path);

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
