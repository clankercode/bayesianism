use std::fs;
use std::io::{BufRead, BufReader, Write};
use std::path::{Path, PathBuf};
use std::time::{Duration, Instant};

use anyhow::{bail, Context, Result};
use chrono::Local;
use clap::Args;
use serde_json::json;

use egt_core::config::read_run_config;
use egt_core::launcher::LauncherKind;
use egt_core::stream_adapter::adapter_for_launcher;
use egt_core::tmux;
use egt_core::transcript::{
    agent_name_for_role, finalize_turn_file, scan_turns, FinalizeTurnRequest,
};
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

fn append_step_stream_event(
    run_dir: &std::path::Path,
    role: &str,
    event: &serde_json::Value,
) {
    let stream_path = run_dir.join("logs").join(format!("{}.stream", role));
    if let Ok(mut file) = fs::OpenOptions::new()
        .create(true)
        .append(true)
        .open(&stream_path)
    {
        use std::io::Write as _;
        let _ = writeln!(file, "{}", event);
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
    if launcher_str.starts_with("builtin") {
        return run_builtin_step(
            &run_dir,
            &role,
            &school,
            &cfg,
            &model,
            launcher_str,
            args,
            current_max_seq,
        );
    }

    #[cfg(not(feature = "harness"))]
    if launcher_str.starts_with("builtin") {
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
    let stream_raw_path = logs_dir.join(format!("{}-step.stream.raw", role));
    let stream_path = logs_dir.join(format!("{}.stream", role));
    let session = tmux::session_name(&shortcode, &format!("{}-step", role));

    // Use the stream-aware command builder: adds JSON output flags for
    // supported launchers and tees raw JSON lines to stream_raw_path.
    let cmd_str = launcher.build_command_with_stream(
        &model, &run_dir, &prompt_path, &stream_raw_path,
    );

    eprintln!(
        "egt step: launching {} ({} / {}) in session '{}'",
        role,
        launcher.tag(),
        model,
        session
    );

    let pid = tmux::create_session(&session, &cmd_str, &log_path)
        .with_context(|| format!("Failed to launch {} in tmux session '{}'", role, session))?;

    // Spawn a background thread that reads raw JSON lines from the stream_raw_path
    // file, translates them through the stream adapter, and writes normalized
    // JSONL to the .stream file for the web monitor.
    if launcher.json_output_flag().is_some() {
        let adapter_session = session.clone();
        let adapter_launcher = launcher.adapter_name().to_string();
        let adapter_role = role.clone();
        let adapter_raw = stream_raw_path.clone();
        let adapter_out = stream_path.clone();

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
        if let Some(candidate_path) = detect_single_new_turn(&run_dir, &school, current_max_seq)? {
            let finalized = finalize_role_turn(
                &run_dir,
                &cfg,
                &school,
                current_max_seq + 1,
                &role,
                launcher_str,
                &model,
                &candidate_path,
            )?;
            eprintln!(
                "egt step: accepted new turn {} ({})",
                current_max_seq + 1,
                finalized.display()
            );
            println!("{}", finalized.display());
            return Ok(());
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
            bail!(
                "egt step: timeout after {}s waiting for turn {}",
                args.timeout,
                current_max_seq + 1
            );
        }

        // Wait for a filesystem event or poll interval, whichever is shorter
        let wait_time = remaining.min(poll_interval);
        let _ = watcher.wait(wait_time);
    }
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
                "egt step: stream adapter could not open {}: {}",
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
                "egt step: stream adapter could not open {}: {}",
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
                eprintln!("egt step: stream adapter read error: {}", e);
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

#[cfg(feature = "harness")]
fn run_builtin_step(
    run_dir: &std::path::Path,
    role: &str,
    school: &str,
    cfg: &egt_core::types::RunConfig,
    model: &str,
    launcher_str: &str,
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

    let shortcode = cfg
        .get("SHORTCODE")
        .context("SHORTCODE not set in RUN-CONFIG.env")?
        .to_string();

    let (provider, actual_model) = resolve_builtin_runtime(launcher_str, model)?;

    let rt = tokio::runtime::Runtime::new().context("Failed to create tokio runtime")?;

    let max_inner_retries = 4u32;
    let mut error_context: Option<String> = None;
    let candidate_path = run_dir.join("tmp").join("next_turn.md");

    for attempt in 0..=max_inner_retries {
        let turn_config = egt_harness::agent_loop::TurnConfig {
            run_dir: run_dir.to_path_buf(),
            role: role.to_string(),
            school: school.to_string(),
            shortcode: shortcode.to_string(),
            provider: provider.clone(),
            model: actual_model.clone(),
            api_key: None,
            max_rounds: 8,
            error_context: error_context.clone(),
        };

        let result_path = match rt.block_on(async {
            tokio::time::timeout(
                Duration::from_secs(args.timeout),
                egt_harness::agent_loop::execute_turn(&turn_config, vec![]),
            )
            .await
        }) {
            Ok(result) => match result {
                Ok(path) => path,
                Err(err) => {
                    append_step_stream_event(
                        run_dir,
                        role,
                        &json!({
                            "type": "turn.execution.failed",
                            "role": role,
                            "seq": current_max_seq + 1,
                            "attempt": attempt + 1,
                            "error": err.to_string(),
                            "timestamp": Local::now().to_rfc3339(),
                        }),
                    );
                    return Err(err);
                }
            },
            Err(_) => {
                let candidate_ready = candidate_path.exists()
                    && std::fs::metadata(&candidate_path)
                        .map(|m| m.len() > 0)
                        .unwrap_or(false);
                if candidate_ready {
                    append_step_stream_event(
                        run_dir,
                        role,
                        &json!({
                            "type": "turn.timeout.salvaged",
                            "role": role,
                            "seq": current_max_seq + 1,
                            "path": candidate_path.display().to_string(),
                            "timestamp": Local::now().to_rfc3339(),
                        }),
                    );
                    eprintln!(
                        "egt step: builtin harness timed out after {}s for role '{}', salvaging written candidate {}",
                        args.timeout,
                        role,
                        candidate_path.display()
                    );
                    candidate_path.clone()
                } else {
                    append_step_stream_event(
                        run_dir,
                        role,
                        &json!({
                            "type": "turn.timeout.failed",
                            "role": role,
                            "seq": current_max_seq + 1,
                            "timeout_secs": args.timeout,
                            "timestamp": Local::now().to_rfc3339(),
                        }),
                    );
                    anyhow::bail!(
                        "egt step: builtin harness timed out after {}s for role '{}'",
                        args.timeout,
                        role
                    );
                }
            }
        };

        match finalize_role_turn(
            run_dir,
            cfg,
            school,
            current_max_seq + 1,
            role,
            "builtin",
            &actual_model,
            &result_path,
        ) {
            Ok(finalized) => {
                append_step_stream_event(
                    run_dir,
                    role,
                    &json!({
                        "type": "turn.validation.ok",
                        "role": role,
                        "seq": current_max_seq + 1,
                        "path": finalized.display().to_string(),
                        "timestamp": Local::now().to_rfc3339(),
                    }),
                );
                println!("{}", finalized.display());
                return Ok(());
            }
            Err(err) => {
                append_step_stream_event(
                    run_dir,
                    role,
                    &json!({
                        "type": "turn.validation.failed",
                        "role": role,
                        "seq": current_max_seq + 1,
                        "attempt": attempt + 1,
                        "error": err.to_string(),
                        "timestamp": Local::now().to_rfc3339(),
                    }),
                );
                if attempt < max_inner_retries {
                    eprintln!(
                        "egt step: frontmatter validation failed (attempt {}), retrying with error context: {}",
                        attempt + 1, err
                    );
                    error_context = Some(err.to_string());
                } else {
                    return Err(err);
                }
            }
        }
    }

    unreachable!()
}

fn detect_single_new_turn(
    run_dir: &std::path::Path,
    school: &str,
    current_max_seq: u32,
) -> Result<Option<PathBuf>> {
    let new_turns: Vec<_> = scan_turns(run_dir, school)
        .into_iter()
        .filter(|(seq, _)| *seq > current_max_seq)
        .collect();

    match new_turns.len() {
        0 => Ok(None),
        1 => Ok(Some(new_turns[0].1.clone())),
        _ => {
            let paths = new_turns
                .iter()
                .map(|(_, path)| path.display().to_string())
                .collect::<Vec<_>>()
                .join(", ");
            bail!(
                "Multiple new turns appeared while waiting for turn {}: {}",
                current_max_seq + 1,
                paths
            );
        }
    }
}

fn finalize_role_turn(
    run_dir: &std::path::Path,
    cfg: &egt_core::types::RunConfig,
    school: &str,
    expected_seq: u32,
    role: &str,
    speaker_launcher: &str,
    speaker_model: &str,
    candidate_path: &std::path::Path,
) -> Result<PathBuf> {
    let agent = agent_name_for_role(cfg, role)
        .with_context(|| format!("No configured agent name for role '{}'", role))?;
    let request = FinalizeTurnRequest {
        run_dir,
        school,
        expected_seq,
        role,
        agent: &agent,
        speaker_launcher,
        speaker_model,
        candidate_path,
    };
    finalize_turn_file(&request, cfg)
}

#[cfg(feature = "harness")]
fn resolve_builtin_runtime(launcher_str: &str, model: &str) -> Result<(String, String)> {
    if let Some((provider, actual_model)) = egt_harness::models::resolve_model(model) {
        return Ok((provider.to_string(), actual_model.to_string()));
    }

    if let Some((provider, actual_model)) = model.split_once('/') {
        return Ok((provider.to_string(), actual_model.to_string()));
    }

    let launcher = LauncherKind::from_str_loose(launcher_str)
        .with_context(|| format!("Unknown launcher '{}'", launcher_str))?;
    let provider = match launcher {
        LauncherKind::Builtin { provider } => provider,
        _ => bail!("Launcher '{}' is not a builtin harness launcher", launcher_str),
    };

    Ok((provider, model.to_string()))
}
