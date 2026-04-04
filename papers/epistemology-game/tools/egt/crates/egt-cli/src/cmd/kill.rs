use std::fs;
use std::path::PathBuf;

use anyhow::{Context, Result};
use clap::Args;

use egt_core::config::read_run_config;
use egt_core::tmux;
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

    // 8. Report
    eprintln!("Wrote force-end transcript: {}", final_path.display());
    eprintln!(
        "Run {} is now ended at turn {}.",
        shortcode, next_seq
    );

    Ok(())
}
