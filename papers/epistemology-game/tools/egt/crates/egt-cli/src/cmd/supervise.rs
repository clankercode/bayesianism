use std::collections::HashMap;
use std::fs;
use std::io::Write as _;
use std::path::{Path, PathBuf};
use std::time::{Duration, Instant};

use anyhow::{bail, Context, Result};
use clap::Args;
use serde_json::{Map, Value};

use egt_core::config;
use egt_core::supervisor::expected_next_role;
use egt_core::transcript::{parse_frontmatter, scan_turns};

use super::step::{self, StepArgs};

/// Supervise a running dialogue by stepping exactly one expected turn at a time.
///
/// This command no longer relies on log growth or long-lived agent liveness.
/// A run only progresses when the expected next turn is actually written.
#[derive(Debug, Args)]
pub struct SuperviseArgs {
    /// Path to the run directory.
    pub run_dir: PathBuf,

    /// Maximum failed attempts for the same expected turn before giving up.
    #[arg(short = 'n', long, default_value_t = 5)]
    pub max_restarts: u32,

    /// Deprecated legacy stall timeout. Retained for CLI compatibility.
    #[arg(short = 'S', long = "stall-secs", default_value_t = 240)]
    pub stall_secs: u64,

    /// Maximum seconds allowed for each stepped turn.
    #[arg(short = 'T', long = "turn-secs", default_value_t = 1800)]
    pub turn_secs: u64,

    /// Initial retry delay in seconds after a failed step (doubles each consecutive failure, max 120s). Set to 0 for no delay.
    #[arg(long = "retry-delay", default_value_t = 10)]
    pub retry_delay: u64,

    /// Disable automatic referee stepping.
    #[arg(long)]
    pub no_referee: bool,

    /// Don't wrap the supervisor in a tmux session.
    #[arg(long)]
    pub no_tmux: bool,

    /// Port for live status HTTP server (0 = random port).
    #[arg(long = "http-port", default_value_t = 0, env = "EGT_HTTP_PORT")]
    pub http_port: u16,

    /// Disable the web monitor entirely.
    #[arg(long)]
    pub no_http: bool,
}

struct ObservedRun {
    current_seq: u32,
    expected_role: Option<String>,
}

pub fn run(args: &SuperviseArgs) -> Result<()> {
    let run_dir = args.run_dir.canonicalize().with_context(|| {
        format!("Cannot resolve run directory: {}", args.run_dir.display())
    })?;

    if !run_dir.is_dir() {
        bail!("Not a directory: {}", run_dir.display());
    }

    if !args.no_tmux && std::env::var("TMUX").is_err() {
        return self_exec_in_tmux(args, &run_dir);
    }

    if args.stall_secs != 240 {
        eprintln!(
            "egt supervise: --stall-secs is ignored in step-driven mode"
        );
    }

    // If web feature is enabled and --no-http is not set, use async runtime
    #[cfg(feature = "web")]
    if !args.no_http {
        return run_async(args, &run_dir);
    }

    run_sync(args, &run_dir)
}

/// Synchronous supervisor loop (no web server).
fn run_sync(args: &SuperviseArgs, run_dir: &Path) -> Result<()> {
    let cfg = config::read_run_config(run_dir)
        .context("Cannot read RUN-CONFIG.env")?;
    let shortcode = cfg
        .get("SHORTCODE")
        .context("SHORTCODE not set in RUN-CONFIG.env")?
        .to_string();
    let school = cfg
        .school()
        .context("SCHOOL not set in RUN-CONFIG.env")?
        .to_string();
    let first_role = cfg
        .get("FIRST_ROLE")
        .unwrap_or("defender")
        .to_ascii_lowercase();

    clear_stalled_result_status(run_dir, &cfg)?;

    let mut failures: HashMap<(u32, String), u32> = HashMap::new();

    eprintln!(
        "egt supervise: starting step-driven supervisor for {} (turn timeout={}s, max_restarts={})",
        shortcode, args.turn_secs, args.max_restarts
    );

    loop {
        let observed = observe(run_dir, &school, &first_role)?;
        let Some(role) = observed.expected_role else {
            ensure_completed_result_status(run_dir, &cfg, &school)?;
            eprintln!("egt supervise: run already ended or recorded, exiting cleanly");
            return Ok(());
        };

        if role == "referee" && args.no_referee {
            bail!("egt supervise: referee turn required but --no-referee is set");
        }

        let expected_seq = observed.current_seq + 1;
        let failure_key = (expected_seq, role.clone());
        let attempt = failures.get(&failure_key).copied().unwrap_or(0) + 1;

        eprintln!(
            "egt supervise: stepping {} for turn {} (attempt {}/{})",
            role,
            expected_seq,
            attempt,
            args.max_restarts + 1
        );

        let step_args = StepArgs {
            run_dir: run_dir.to_path_buf(),
            role: role.clone(),
            provider: None,
            model: None,
            timeout: args.turn_secs,
            dry_run: false,
        };

        match step::run(&step_args) {
            Ok(()) => {
                eprintln!(
                    "egt supervise: completed turn {} as {}",
                    expected_seq,
                    role
                );
                failures.retain(|(seq, _), _| *seq > expected_seq);
            }
            Err(err) => {
                let failure_count = failures.entry(failure_key.clone()).or_insert(0);
                *failure_count += 1;
                eprintln!(
                    "egt supervise: turn {} for {} failed: {}",
                    expected_seq, role, err
                );

                if *failure_count >= args.max_restarts {
                    mark_run_stalled(
                        run_dir,
                        &cfg,
                        expected_seq,
                        &role,
                        &err.to_string(),
                    )?;
                    bail!(
                        "egt supervise: giving up on turn {} for {} after {} failed attempts",
                        expected_seq,
                        role,
                        failure_count
                    );
                }

                if args.retry_delay > 0 {
                    let delay = (args.retry_delay << (*failure_count - 1).min(4)).min(120);
                    eprintln!("egt supervise: retrying in {}s", delay);
                    std::thread::sleep(Duration::from_secs(delay));
                }
            }
        }
    }
}

/// Async supervisor loop with embedded web server.
#[cfg(feature = "web")]
fn run_async(args: &SuperviseArgs, run_dir: &Path) -> Result<()> {
    let rt = tokio::runtime::Runtime::new().context("Failed to create tokio runtime")?;
    rt.block_on(run_async_inner(args, run_dir))
}

#[cfg(feature = "web")]
async fn run_async_inner(args: &SuperviseArgs, run_dir: &Path) -> Result<()> {
    let cfg = config::read_run_config(run_dir)
        .context("Cannot read RUN-CONFIG.env")?;
    let shortcode = cfg
        .get("SHORTCODE")
        .context("SHORTCODE not set in RUN-CONFIG.env")?
        .to_string();
    let school = cfg
        .school()
        .context("SCHOOL not set in RUN-CONFIG.env")?
        .to_string();
    let first_role = cfg
        .get("FIRST_ROLE")
        .unwrap_or("defender")
        .to_ascii_lowercase();

    clear_stalled_result_status(run_dir, &cfg)?;

    // Start web server
    let (web_state, actual_port) =
        egt_web::start_server(run_dir, args.http_port, &shortcode, &school).await?;

    // Write port file
    let logs_dir = run_dir.join("logs");
    fs::create_dir_all(&logs_dir).ok();
    let port_file = logs_dir.join("http.port");
    fs::write(&port_file, actual_port.to_string())
        .with_context(|| format!("Failed to write {}", port_file.display()))?;

    eprintln!(
        "egt supervise: web monitor at http://127.0.0.1:{}/",
        actual_port
    );
    eprintln!(
        "egt supervise: starting step-driven supervisor for {} (turn timeout={}s, max_restarts={})",
        shortcode, args.turn_secs, args.max_restarts
    );

    // Mark as running
    web_state
        .update_supervisor(
            Some(first_role.clone()),
            0,
            serde_json::Value::Object(serde_json::Map::new()),
            true,
            0,
        )
        .await;

    let start_time = Instant::now();
    let mut failures: HashMap<(u32, String), u32> = HashMap::new();

    loop {
        let observed = observe(run_dir, &school, &first_role)?;
        let uptime = start_time.elapsed().as_secs();

        let failures_json = serde_json::to_value(
            failures
                .iter()
                .map(|((seq, role), count)| {
                    (format!("{}:{}", seq, role), Value::Number((*count).into()))
                })
                .collect::<serde_json::Map<String, Value>>(),
        )
        .unwrap_or(Value::Null);

        let Some(role) = observed.expected_role else {
            ensure_completed_result_status(run_dir, &cfg, &school)?;
            eprintln!("egt supervise: run already ended or recorded, exiting cleanly");
            web_state
                .update_supervisor(None, observed.current_seq, failures_json, false, uptime)
                .await;
            web_state.push_health().await;
            web_state.push_action("run_ended", "", "Run completed");
            return Ok(());
        };

        // Update supervisor state
        web_state
            .update_supervisor(
                Some(role.clone()),
                observed.current_seq,
                failures_json,
                true,
                uptime,
            )
            .await;
        web_state.push_health().await;

        if role == "referee" && args.no_referee {
            web_state.push_action("error", "referee", "Referee turn required but --no-referee is set");
            bail!("egt supervise: referee turn required but --no-referee is set");
        }

        let expected_seq = observed.current_seq + 1;
        let failure_key = (expected_seq, role.clone());
        let attempt = failures.get(&failure_key).copied().unwrap_or(0) + 1;

        eprintln!(
            "egt supervise: stepping {} for turn {} (attempt {}/{})",
            role,
            expected_seq,
            attempt,
            args.max_restarts + 1
        );

        web_state.push_action(
            "step_start",
            &role,
            &format!("Starting turn {} (attempt {}/{})", expected_seq, attempt, args.max_restarts + 1),
        );

        // Run step in a blocking task to not block the tokio runtime
        let step_args = StepArgs {
            run_dir: run_dir.to_path_buf(),
            role: role.clone(),
            provider: None,
            model: None,
            timeout: args.turn_secs,
            dry_run: false,
        };

        let step_result = tokio::task::spawn_blocking(move || step::run(&step_args))
            .await
            .context("Step task panicked")?;

        match step_result {
            Ok(()) => {
                eprintln!(
                    "egt supervise: completed turn {} as {}",
                    expected_seq,
                    role
                );
                web_state.push_action(
                    "step_complete",
                    &role,
                    &format!("Completed turn {}", expected_seq),
                );
                failures.retain(|(seq, _), _| *seq > expected_seq);
            }
            Err(err) => {
                let failure_count = failures.entry(failure_key.clone()).or_insert(0);
                *failure_count += 1;
                eprintln!(
                    "egt supervise: turn {} for {} failed: {}",
                    expected_seq, role, err
                );

                web_state.push_action(
                    "step_failed",
                    &role,
                    &format!("Turn {} failed (attempt {}): {}", expected_seq, failure_count, err),
                );

                if *failure_count >= args.max_restarts {
                    mark_run_stalled(
                        run_dir,
                        &cfg,
                        expected_seq,
                        &role,
                        &err.to_string(),
                    )?;
                    web_state.push_action(
                        "run_stalled",
                        &role,
                        &format!("Giving up on turn {} after {} failed attempts", expected_seq, failure_count),
                    );
                    bail!(
                        "egt supervise: giving up on turn {} for {} after {} failed attempts",
                        expected_seq,
                        role,
                        failure_count
                    );
                }

                if args.retry_delay > 0 {
                    let delay = (args.retry_delay << (*failure_count - 1).min(4)).min(120);
                    eprintln!("egt supervise: retrying in {}s", delay);
                    tokio::time::sleep(Duration::from_secs(delay)).await;
                }
            }
        }
    }
}

fn observe(run_dir: &Path, school: &str, first_role: &str) -> Result<ObservedRun> {
    let turns = scan_turns(run_dir, school);
    let mut metas = Vec::with_capacity(turns.len());

    for (seq, path) in &turns {
        let content = fs::read_to_string(path)
            .with_context(|| format!("Cannot read transcript turn {}: {}", seq, path.display()))?;
        let meta = parse_frontmatter(&content).with_context(|| {
            format!("Cannot parse transcript frontmatter in {}", path.display())
        })?;
        metas.push(meta);
    }

    let current_seq = turns.last().map(|(seq, _)| *seq).unwrap_or(0);
    let expected_role = expected_next_role(first_role, &metas);

    Ok(ObservedRun {
        current_seq,
        expected_role,
    })
}

/// Re-exec the supervisor inside a new tmux session.
fn self_exec_in_tmux(args: &SuperviseArgs, run_dir: &Path) -> Result<()> {
    let cfg = config::read_run_config(run_dir)
        .context("Cannot read RUN-CONFIG.env")?;
    let shortcode = cfg
        .get("SHORTCODE")
        .context("SHORTCODE not set in RUN-CONFIG.env")?;

    let session = egt_core::tmux::session_name(shortcode, "watchdog");
    let logs_dir = run_dir.join("logs");
    fs::create_dir_all(&logs_dir).context("Failed to create logs directory")?;
    let log_path = logs_dir.join("watchdog.log");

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
        "--retry-delay".to_string(),
        args.retry_delay.to_string(),
    ];
    if args.no_referee {
        cmd_parts.push("--no-referee".to_string());
    }
    if args.no_http {
        cmd_parts.push("--no-http".to_string());
    } else {
        cmd_parts.push("--http-port".to_string());
        cmd_parts.push(args.http_port.to_string());
    }

    let cmd_str = cmd_parts.join(" ");

    eprintln!(
        "egt supervise: launching in tmux session '{}' (log: {})",
        session,
        log_path.display()
    );

    egt_core::tmux::create_session(&session, &cmd_str, &log_path)
        .with_context(|| format!("Failed to create tmux session '{}'", session))?;

    eprintln!(
        "egt supervise: running in background. Attach with: tmux attach -t {}",
        session
    );

    Ok(())
}

fn mark_run_stalled(
    run_dir: &Path,
    cfg: &egt_core::types::RunConfig,
    final_turn: u32,
    role: &str,
    reason: &str,
) -> Result<()> {
    write_result_status(run_dir, cfg, final_turn, role, reason)?;
    update_registry_status(run_dir, cfg, "stalled")?;
    Ok(())
}

fn clear_stalled_result_status(run_dir: &Path, cfg: &egt_core::types::RunConfig) -> Result<()> {
    let result_path = run_dir.join("RESULT.json");
    if !result_path.exists() {
        return Ok(());
    }

    let content = fs::read_to_string(&result_path)
        .with_context(|| format!("Cannot read {}", result_path.display()))?;
    let mut object = serde_json::from_str::<Value>(&content)
        .unwrap_or_else(|_| Value::Object(Map::new()));
    let Some(map) = object.as_object_mut() else {
        bail!("RESULT.json must contain a JSON object");
    };

    if map.get("status").and_then(Value::as_str) != Some("stalled") {
        return Ok(());
    }

    map.insert("status".into(), Value::String("running".to_string()));
    map.insert(
        "termination_reason".into(),
        Value::String("resumed after previous stall".to_string()),
    );

    let tmp_dir = run_dir.join("tmp");
    fs::create_dir_all(&tmp_dir).ok();
    let tmp_path = tmp_dir.join("RESULT.json.tmp");
    let content = serde_json::to_string_pretty(&object).context("Failed to serialize RESULT.json")?;
    fs::write(&tmp_path, format!("{}\n", content))
        .with_context(|| format!("Failed to write {}", tmp_path.display()))?;
    fs::rename(&tmp_path, &result_path)
        .with_context(|| format!("Failed to move {} into place", result_path.display()))?;

    update_registry_status(run_dir, cfg, "running")?;
    Ok(())
}

fn ensure_completed_result_status(
    run_dir: &Path,
    cfg: &egt_core::types::RunConfig,
    school: &str,
) -> Result<()> {
    let turns = scan_turns(run_dir, school);
    let Some((final_turn, final_path)) = turns.last() else {
        return Ok(());
    };

    let content = fs::read_to_string(final_path)
        .with_context(|| format!("Cannot read transcript {}", final_path.display()))?;
    let meta = parse_frontmatter(&content)
        .with_context(|| format!("Cannot parse transcript {}", final_path.display()))?;
    let desired_status = meta
        .result_status
        .clone()
        .unwrap_or_else(|| "ended".to_string());

    let result_path = run_dir.join("RESULT.json");
    let mut object = if result_path.exists() {
        let content = fs::read_to_string(&result_path)
            .with_context(|| format!("Cannot read {}", result_path.display()))?;
        serde_json::from_str::<Value>(&content)
            .unwrap_or_else(|_| Value::Object(Map::new()))
    } else {
        Value::Object(Map::new())
    };

    let Some(map) = object.as_object_mut() else {
        bail!("RESULT.json must contain a JSON object");
    };
    if map.get("status").and_then(Value::as_str) == Some("recorded") {
        return Ok(());
    }

    let shortcode = cfg
        .get("SHORTCODE")
        .context("SHORTCODE not set in RUN-CONFIG.env")?;
    let referee_enabled = cfg
        .get("REFEREE_ENABLED")
        .map(|v| v == "true")
        .unwrap_or(false);
    let referee_name = cfg.get("REFEREE_NAME").unwrap_or("");

    map.insert("shortcode".into(), Value::String(shortcode.to_string()));
    map.insert("school".into(), Value::String(school.to_string()));
    map.insert("status".into(), Value::String(desired_status));
    map.entry("winner_role").or_insert(Value::Null);
    map.entry("winner_name").or_insert(Value::Null);
    map.entry("loser_role").or_insert(Value::Null);
    map.entry("loser_name").or_insert(Value::Null);
    map.entry("termination_reason").or_insert(Value::String(format!(
        "completed at turn {} ({})",
        final_turn,
        meta.type_.as_deref().unwrap_or("unknown")
    )));
    map.insert(
        "final_turn".into(),
        Value::Number(serde_json::Number::from(*final_turn)),
    );
    map.insert("referee_involved".into(), Value::Bool(referee_enabled));
    map.insert(
        "referee_name".into(),
        if referee_name.is_empty() {
            Value::Null
        } else {
            Value::String(referee_name.to_string())
        },
    );
    map.entry("recorded_at").or_insert(Value::Null);

    let tmp_dir = run_dir.join("tmp");
    fs::create_dir_all(&tmp_dir).ok();
    let tmp_path = tmp_dir.join("RESULT.json.tmp");
    let content = serde_json::to_string_pretty(&object).context("Failed to serialize RESULT.json")?;
    fs::write(&tmp_path, format!("{}\n", content))
        .with_context(|| format!("Failed to write {}", tmp_path.display()))?;
    fs::rename(&tmp_path, &result_path)
        .with_context(|| format!("Failed to move {} into place", result_path.display()))?;

    Ok(())
}

fn write_result_status(
    run_dir: &Path,
    cfg: &egt_core::types::RunConfig,
    final_turn: u32,
    role: &str,
    reason: &str,
) -> Result<()> {
    let shortcode = cfg
        .get("SHORTCODE")
        .context("SHORTCODE not set in RUN-CONFIG.env")?;
    let school = cfg.school().context("SCHOOL not set in RUN-CONFIG.env")?;
    let referee_enabled = cfg
        .get("REFEREE_ENABLED")
        .map(|v| v == "true")
        .unwrap_or(false);
    let referee_name = cfg.get("REFEREE_NAME").unwrap_or("");

    let result_path = run_dir.join("RESULT.json");
    let mut object = if result_path.exists() {
        let content = fs::read_to_string(&result_path)
            .with_context(|| format!("Cannot read {}", result_path.display()))?;
        serde_json::from_str::<Value>(&content)
            .unwrap_or_else(|_| Value::Object(Map::new()))
    } else {
        Value::Object(Map::new())
    };

    let Some(map) = object.as_object_mut() else {
        bail!("RESULT.json must contain a JSON object");
    };
    map.insert("shortcode".into(), Value::String(shortcode.to_string()));
    map.insert("school".into(), Value::String(school.to_string()));
    map.insert("status".into(), Value::String("stalled".to_string()));
    map.entry("winner_role").or_insert(Value::Null);
    map.entry("winner_name").or_insert(Value::Null);
    map.entry("loser_role").or_insert(Value::Null);
    map.entry("loser_name").or_insert(Value::Null);
    map.insert(
        "termination_reason".into(),
        Value::String(format!("stalled on turn {} for {}: {}", final_turn, role, reason)),
    );
    map.insert(
        "final_turn".into(),
        Value::Number(serde_json::Number::from(final_turn)),
    );
    map.insert("referee_involved".into(), Value::Bool(referee_enabled));
    map.insert(
        "referee_name".into(),
        if referee_name.is_empty() {
            Value::Null
        } else {
            Value::String(referee_name.to_string())
        },
    );
    map.entry("recorded_at").or_insert(Value::Null);

    let tmp_dir = run_dir.join("tmp");
    fs::create_dir_all(&tmp_dir).ok();
    let tmp_path = tmp_dir.join("RESULT.json.tmp");
    let content = serde_json::to_string_pretty(&object).context("Failed to serialize RESULT.json")?;
    fs::write(&tmp_path, format!("{}\n", content))
        .with_context(|| format!("Failed to write {}", tmp_path.display()))?;
    fs::rename(&tmp_path, &result_path)
        .with_context(|| format!("Failed to move {} into place", result_path.display()))?;

    Ok(())
}

fn update_registry_status(run_dir: &Path, cfg: &egt_core::types::RunConfig, status: &str) -> Result<()> {
    let root = find_repo_root(run_dir)?;
    let registry_csv = root.join("papers/epistemology-game/runs/registry.csv");
    if !registry_csv.exists() {
        return Ok(());
    }

    let shortcode = cfg
        .get("SHORTCODE")
        .context("SHORTCODE not set in RUN-CONFIG.env")?;
    let content = fs::read_to_string(&registry_csv)
        .with_context(|| format!("Cannot read {}", registry_csv.display()))?;
    let mut output_lines = Vec::new();

    for (line_num, line) in content.lines().enumerate() {
        if line_num == 0 {
            output_lines.push(line.to_string());
            continue;
        }
        if line.starts_with(&format!("{},", shortcode)) {
            let cols: Vec<&str> = line.splitn(16, ',').collect();
            if cols.len() >= 16 {
                let mut new_cols: Vec<String> = cols.iter().map(|col| col.to_string()).collect();
                new_cols[14] = status.to_string();
                output_lines.push(new_cols.join(","));
            } else {
                output_lines.push(line.to_string());
            }
        } else {
            output_lines.push(line.to_string());
        }
    }

    let tmp_registry = registry_csv.with_extension("csv.tmp");
    {
        let mut file = fs::File::create(&tmp_registry)
            .with_context(|| format!("Cannot create {}", tmp_registry.display()))?;
        for line in &output_lines {
            writeln!(file, "{}", line)?;
        }
    }
    fs::rename(&tmp_registry, &registry_csv)
        .with_context(|| format!("Failed to update {}", registry_csv.display()))?;

    Ok(())
}

fn find_repo_root(start: &Path) -> Result<PathBuf> {
    let mut dir = start.to_path_buf();
    loop {
        if dir.join("papers/epistemology-game/runs").is_dir()
            || dir.join("papers/epistemology-game/docs").is_dir()
        {
            return Ok(dir);
        }
        if !dir.pop() {
            bail!(
                "Cannot find repo root (looking for papers/epistemology-game/) starting from {}",
                start.display()
            );
        }
    }
}
