use std::fs;
use std::path::PathBuf;
use std::time::{Duration, Instant};

use anyhow::{bail, Context, Result};
use clap::Args;

use egt_core::config::read_run_config;
use egt_core::launcher::LauncherKind;
use egt_core::tmux;
use egt_core::transcript::scan_turns;
use egt_core::watcher::FileWatcher;

/// Execute exactly one game turn for a given role, then exit.
///
/// Launches the agent, waits for it to produce a new transcript file,
/// then kills the agent process. Useful for testing, debugging, manual
/// step-through, and CI.
#[derive(Debug, Args)]
pub struct StepArgs {
    /// Path to the run directory.
    pub run_dir: PathBuf,

    /// Role to execute (defender, challenger, referee).
    pub role: String,

    /// Launcher/provider override (claude, opencode, kimi, codex).
    #[arg(short = 'p', long = "provider")]
    pub provider: Option<String>,

    /// Model override.
    #[arg(short = 'm', long = "model")]
    pub model: Option<String>,

    /// Maximum time in seconds for this turn (default: 3 hours).
    #[arg(short = 't', long = "timeout", default_value = "10800")]
    pub timeout: u64,

    /// Show what would be done without executing.
    #[arg(long)]
    pub dry_run: bool,
}

/// Guard that kills a tmux session on drop, ensuring cleanup even on panic.
struct SessionGuard {
    session: String,
}

impl Drop for SessionGuard {
    fn drop(&mut self) {
        if tmux::has_session(&self.session) {
            eprintln!("egt step: killing tmux session '{}'", self.session);
            tmux::kill_session(&self.session);
        }
    }
}

pub fn run(args: &StepArgs) -> Result<()> {
    // 1. Resolve run directory
    let run_dir = args.run_dir.canonicalize().with_context(|| {
        format!("Run directory does not exist: {}", args.run_dir.display())
    })?;

    if !run_dir.is_dir() {
        bail!("Not a directory: {}", run_dir.display());
    }

    // 2. Read RUN-CONFIG.env
    let cfg = read_run_config(&run_dir)
        .with_context(|| format!("Cannot read RUN-CONFIG.env in {}", run_dir.display()))?;

    let shortcode = cfg
        .get("SHORTCODE")
        .context("SHORTCODE not set in RUN-CONFIG.env")?
        .to_string();

    let school = cfg
        .school()
        .context("SCHOOL not set in RUN-CONFIG.env")?
        .to_string();

    // 3. Get current max sequence number
    let turns = scan_turns(&run_dir, &school);
    let current_max_seq = turns.last().map(|(seq, _)| *seq).unwrap_or(0);

    eprintln!(
        "egt step: current max seq = {} ({} existing turns)",
        current_max_seq,
        turns.len()
    );

    // 4. Resolve launcher and model for the role
    let role = args.role.to_ascii_lowercase();
    let role_upper = role.to_ascii_uppercase();

    let launcher_key = format!("{}_LAUNCHER", role_upper);
    let model_key = format!("{}_MODEL", role_upper);

    let launcher_str = args
        .provider
        .as_deref()
        .or_else(|| cfg.get(&launcher_key))
        .with_context(|| {
            format!(
                "No launcher configured for role '{}' (expected {} in config or --provider)",
                role, launcher_key
            )
        })?;

    let model = args
        .model
        .as_deref()
        .or_else(|| cfg.get(&model_key))
        .with_context(|| {
            format!(
                "No model configured for role '{}' (expected {} in config or --model)",
                role, model_key
            )
        })?
        .to_string();

    // Check for built-in harness mode
    #[cfg(feature = "harness")]
    if launcher_str == "builtin" {
        return run_builtin_step(
            &run_dir,
            &role,
            &school,
            &shortcode,
            &model,
            args,
            current_max_seq,
        );
    }

    #[cfg(not(feature = "harness"))]
    if launcher_str == "builtin" {
        bail!(
            "Built-in harness not available. Rebuild with: cargo build --features harness"
        );
    }

    let launcher = LauncherKind::from_str_loose(launcher_str)
        .with_context(|| format!("Unknown launcher '{}' for role '{}'", launcher_str, role))?;

    // 5. If --dry-run, print what would be done and exit
    if args.dry_run {
        let prompt_path = run_dir.join(&role).join("LAUNCH-PROMPT.md");
        let cmd_str = launcher.build_command(&model, &run_dir, &prompt_path);
        let session = tmux::session_name(&shortcode, &role);

        eprintln!("egt step [DRY RUN]:");
        eprintln!("  run_dir:    {}", run_dir.display());
        eprintln!("  role:       {}", role);
        eprintln!("  launcher:   {} ({})", launcher_str, launcher.tag());
        eprintln!("  model:      {}", model);
        eprintln!("  session:    {}", session);
        eprintln!("  current_seq: {}", current_max_seq);
        eprintln!("  waiting_for: seq > {}", current_max_seq);
        eprintln!("  timeout:    {}s", args.timeout);
        eprintln!("  prompt:     {}", prompt_path.display());
        eprintln!("  command:    {}", cmd_str);
        return Ok(());
    }

    // 6. Launch the agent
    let prompt_path = run_dir.join(&role).join("LAUNCH-PROMPT.md");
    if !prompt_path.exists() {
        bail!("Launch prompt not found: {}", prompt_path.display());
    }

    let logs_dir = run_dir.join("logs");
    fs::create_dir_all(&logs_dir).context("Failed to create logs directory")?;

    let log_path = logs_dir.join(format!("{}-step.log", role));
    let session = tmux::session_name(&shortcode, &format!("{}-step", role));
    let cmd_str = launcher.build_command(&model, &run_dir, &prompt_path);

    eprintln!(
        "egt step: launching {} ({} / {}) in session '{}'",
        role,
        launcher.tag(),
        model,
        session
    );

    let pid = tmux::create_session(&session, &cmd_str, &log_path)
        .with_context(|| format!("Failed to launch {} in tmux session '{}'", role, session))?;

    // Install the session guard so the session is killed on exit (including panic)
    let _guard = SessionGuard {
        session: session.clone(),
    };

    // Write PID and session files
    fs::write(logs_dir.join(format!("{}-step.pid", role)), pid.to_string())
        .context("Failed to write PID file")?;
    fs::write(logs_dir.join(format!("{}-step.session", role)), &session)
        .context("Failed to write session file")?;

    eprintln!(
        "egt step: {} running (pid {}), waiting for seq > {} (timeout {}s)",
        role, pid, current_max_seq, args.timeout
    );

    // 7. Wait for a new transcript file with seq > current_max_seq
    let deadline = Instant::now() + Duration::from_secs(args.timeout);
    let poll_interval = Duration::from_millis(500);

    let mut watcher = FileWatcher::new(&run_dir, 500)
        .context("Failed to create file watcher")?;

    loop {
        // Check for new turns
        let new_turns = scan_turns(&run_dir, &school);
        if let Some((new_seq, new_path)) = new_turns.last() {
            if *new_seq > current_max_seq {
                eprintln!(
                    "egt step: new turn detected: seq {} ({})",
                    new_seq,
                    new_path.display()
                );
                // Print the filename to stdout for scripting
                println!("{}", new_path.display());
                return Ok(());
                // _guard drops here, killing the session
            }
        }

        // Check if the tmux session is still alive
        if !tmux::has_session(&session) {
            // Agent exited without producing a turn
            bail!(
                "Agent exited without producing a new turn (session '{}' no longer exists). \
                 Check logs at: {}",
                session,
                log_path.display()
            );
        }

        // Check timeout
        let remaining = deadline.saturating_duration_since(Instant::now());
        if remaining.is_zero() {
            eprintln!(
                "egt step: timeout after {}s waiting for seq > {}",
                args.timeout, current_max_seq
            );
            // _guard drops here, killing the session
            std::process::exit(1);
        }

        // Wait for a filesystem event or poll interval, whichever is shorter
        let wait_time = remaining.min(poll_interval);
        let _ = watcher.wait(wait_time);
    }
}

#[cfg(feature = "harness")]
fn run_builtin_step(
    run_dir: &std::path::Path,
    role: &str,
    school: &str,
    shortcode: &str,
    model: &str,
    args: &StepArgs,
    current_max_seq: u32,
) -> Result<()> {
    if args.dry_run {
        eprintln!("egt step [DRY RUN — builtin harness]:");
        eprintln!("  run_dir:    {}", run_dir.display());
        eprintln!("  role:       {}", role);
        eprintln!("  launcher:   builtin (rig-core)");
        eprintln!("  model:      {}", model);
        eprintln!("  current_seq: {}", current_max_seq);
        eprintln!("  waiting_for: seq > {}", current_max_seq);
        eprintln!("  timeout:    {}s", args.timeout);
        return Ok(());
    }

    // The harness provider is parsed from the model string.
    // Format: "provider/model" (e.g., "groq/gpt-oss-120b") or just "model"
    // (defaults to "openai").
    let (provider, actual_model) = if let Some((p, m)) = model.split_once('/') {
        (p.to_string(), m.to_string())
    } else {
        ("openai".to_string(), model.to_string())
    };

    let turn_config = egt_harness::agent_loop::TurnConfig {
        run_dir: run_dir.to_path_buf(),
        role: role.to_string(),
        school: school.to_string(),
        shortcode: shortcode.to_string(),
        provider,
        model: actual_model,
        api_key: None,
        max_rounds: 60,
    };

    let rt = tokio::runtime::Runtime::new().context("Failed to create tokio runtime")?;
    let result_path = rt.block_on(egt_harness::agent_loop::execute_turn(&turn_config, vec![]))?;

    println!("{}", result_path.display());
    Ok(())
}
