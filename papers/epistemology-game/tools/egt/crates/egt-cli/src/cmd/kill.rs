use std::fs;
use std::io::Write as _;
use std::path::PathBuf;

use anyhow::{bail, Context, Result};
use clap::Args;
use serde_json::{Map, Value};

use egt_core::config::read_run_config;
use egt_core::tmux;
use egt_core::types::RunConfig;
use egt_core::transcript::{finalize_turn_file, scan_turns, FinalizeTurnRequest};

/// Kill all agents in a run and write a force-end transcript.
#[derive(Debug, Args)]
pub struct KillArgs {
    /// Path to the run directory.
    run_dir: PathBuf,

    /// Reason for force-ending the run.
    #[arg(default_value = "operator requested")]
    reason: String,
}

pub fn run(args: &KillArgs) -> Result<()> {
    let run_dir = args.run_dir.canonicalize().with_context(|| {
        format!("Run directory does not exist: {}", args.run_dir.display())
    })?;

    // 1. Read config
    let config = read_run_config(&run_dir)
        .with_context(|| format!("Cannot read RUN-CONFIG.env in {}", run_dir.display()))?;

    let shortcode = config
        .get("SHORTCODE")
        .with_context(|| "SHORTCODE not set in RUN-CONFIG.env")?
        .to_string();

    let school = config
        .school()
        .with_context(|| "SCHOOL not set in RUN-CONFIG.env")?
        .to_string();

    // 2. Kill tmux sessions
    let roles = ["defender", "challenger", "referee", "watchdog"];
    for role in &roles {
        let session = tmux::session_name(&shortcode, role);
        if tmux::kill_session(&session) {
            eprintln!("Killed tmux session: {}", session);
        } else {
            eprintln!("No tmux session: {}", session);
        }
    }

    // 3. Kill PID-file processes
    let logs_dir = run_dir.join("logs");
    if logs_dir.is_dir() {
        if let Ok(entries) = fs::read_dir(&logs_dir) {
            for entry in entries.flatten() {
                let path = entry.path();
                if path.extension().and_then(|e| e.to_str()) == Some("pid") {
                    if let Ok(contents) = fs::read_to_string(&path) {
                        let pid_str = contents.trim();
                        if let Ok(pid) = pid_str.parse::<u32>() {
                            if tmux::pid_is_alive(pid) {
                                // Send SIGTERM
                                let killed = std::process::Command::new("kill")
                                    .arg(pid.to_string())
                                    .status()
                                    .map(|s| s.success())
                                    .unwrap_or(false);
                                if killed {
                                    eprintln!("Killed PID {} (from {})", pid, path.display());
                                } else {
                                    eprintln!(
                                        "Failed to kill PID {} (from {})",
                                        pid,
                                        path.display()
                                    );
                                }
                            } else {
                                eprintln!("PID {} already dead (from {})", pid, path.display());
                            }
                        }
                    }
                }
            }
        }
    }

    // 4. Determine next turn number from existing transcripts
    let turns = scan_turns(&run_dir, &school);
    let last_seq = turns.last().map(|(seq, _)| *seq).unwrap_or(0);

    // 5. Check if game already ended
    if let Some((_, last_path)) = turns.last() {
        if let Ok(content) = fs::read_to_string(last_path) {
            if let Ok(meta) = egt_core::transcript::parse_frontmatter(&content) {
                if let Some(status) = &meta.result_status {
                    if status == "ended" || status == "recorded" {
                        eprintln!(
                            "Game already {} (last turn: {}). No force-end transcript written.",
                            status, last_seq
                        );
                        return Ok(());
                    }
                }
            }
        }
    }

    let next_seq = last_seq + 1;

    // 6. Build the force-end transcript
    let timestamp = chrono::Local::now().format("%Y-%m-%dT%H:%M:%S%:z").to_string();
    let filename = format!("{:03}-epistgame-{}.md", next_seq, school);

    let content = format!(
        r#"---
shortcode: {shortcode}
turn: {next_seq}
timestamp: "{timestamp}"
role: operator
agent: operator
speaker_launcher: manual
speaker_model: manual
school: {school}
type: force-end
replying_to: null
active_line: "Run force-ended by operator"
control: none
next_role: none
next_speaker: null
referee_requested: false
dispute_status: none
result_status: ended
---

This run was force-ended by the operator.

Reason: {reason}

All agent processes have been terminated. The transcript is preserved up to turn {last_seq}.
"#,
        shortcode = shortcode,
        next_seq = next_seq,
        timestamp = timestamp,
        school = school,
        reason = args.reason,
        last_seq = last_seq,
    );

    // 7. Atomic write: write to tmp/ then mv
    let tmp_dir = run_dir.join("tmp");
    fs::create_dir_all(&tmp_dir).context("Failed to create tmp/ directory")?;

    let tmp_path = tmp_dir.join(&filename);
    fs::write(&tmp_path, &content)
        .with_context(|| format!("Failed to write {}", tmp_path.display()))?;
    let request = FinalizeTurnRequest {
        run_dir: &run_dir,
        school: &school,
        expected_seq: next_seq,
        role: "operator",
        agent: "operator",
        speaker_launcher: "manual",
        speaker_model: "manual",
        candidate_path: &tmp_path,
    };
    let final_path = finalize_turn_file(&request, &config)?;
    write_result_status(&run_dir, &config, next_seq, &school, &args.reason)?;
    update_registry_status(&run_dir, &config, "ended")?;

    // 8. Report
    eprintln!("Wrote force-end transcript: {}", final_path.display());
    eprintln!(
        "Run {} is now ended at turn {}.",
        shortcode, next_seq
    );

    Ok(())
}

fn write_result_status(
    run_dir: &std::path::Path,
    cfg: &RunConfig,
    final_turn: u32,
    school: &str,
    reason: &str,
) -> Result<()> {
    let shortcode = cfg
        .get("SHORTCODE")
        .context("SHORTCODE not set in RUN-CONFIG.env")?;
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
    map.insert("status".into(), Value::String("ended".to_string()));
    map.entry("winner_role").or_insert(Value::Null);
    map.entry("winner_name").or_insert(Value::Null);
    map.entry("loser_role").or_insert(Value::Null);
    map.entry("loser_name").or_insert(Value::Null);
    map.insert(
        "termination_reason".into(),
        Value::String(format!("force-ended by operator: {}", reason)),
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

fn update_registry_status(run_dir: &std::path::Path, cfg: &RunConfig, status: &str) -> Result<()> {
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

fn find_repo_root(start: &std::path::Path) -> Result<PathBuf> {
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
