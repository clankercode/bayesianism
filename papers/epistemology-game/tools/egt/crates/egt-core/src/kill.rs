//! Kill/force-end logic for epistemology game runs.
//!
//! Provides reusable functions for terminating run processes (tmux sessions,
//! PID files) and writing force-end transcript turns. These functions are
//! silent (no printing) and return structured results for the caller to
//! format as appropriate.

use std::fs;
use std::path::{Path, PathBuf};

use anyhow::{Context, Result};

use crate::tmux;
use crate::transcript::{parse_frontmatter, scan_turns};

/// Result of killing a single tmux session.
#[derive(Debug, Clone)]
pub struct SessionKillResult {
    /// The tmux session name.
    pub session: String,
    /// Whether the session was running and got killed.
    pub was_killed: bool,
}

/// Result of killing a single PID-file process.
#[derive(Debug, Clone)]
pub struct PidKillResult {
    /// The PID that was targeted.
    pub pid: u32,
    /// The path to the .pid file.
    pub pid_file: PathBuf,
    /// What happened to the process.
    pub outcome: PidKillOutcome,
}

/// Outcome of attempting to kill a PID.
#[derive(Debug, Clone, PartialEq, Eq)]
pub enum PidKillOutcome {
    /// Process was alive and was successfully killed.
    Killed,
    /// Process was alive but kill failed.
    Failed,
    /// Process was already dead.
    AlreadyDead,
}

/// Aggregated results from killing all processes for a run.
#[derive(Debug, Clone)]
pub struct KillRunResult {
    /// Results for each tmux session kill attempt.
    pub sessions: Vec<SessionKillResult>,
    /// Results for each PID file kill attempt.
    pub pids: Vec<PidKillResult>,
}

/// Kill all tmux sessions and PID-file processes for a run.
///
/// This is best-effort: it will not fail if sessions don't exist or PIDs
/// are already dead. Returns structured results describing what happened.
pub fn kill_run_processes(run_dir: &Path, shortcode: &str) -> Result<KillRunResult> {
    let mut sessions = Vec::new();
    let mut pids = Vec::new();

    // Kill tmux sessions: {shortcode}-defender, -challenger, -referee, -watchdog
    let roles = ["defender", "challenger", "referee", "watchdog"];
    for role in &roles {
        let session = tmux::session_name(shortcode, role);
        let was_killed = tmux::kill_session(&session);
        sessions.push(SessionKillResult {
            session,
            was_killed,
        });
    }

    // Kill PIDs from logs/*.pid
    let logs_dir = run_dir.join("logs");
    if logs_dir.is_dir() {
        if let Ok(entries) = fs::read_dir(&logs_dir) {
            for entry in entries.flatten() {
                let path = entry.path();
                if path.extension().and_then(|e| e.to_str()) == Some("pid") {
                    if let Ok(contents) = fs::read_to_string(&path) {
                        let pid_str = contents.trim();
                        if let Ok(pid) = pid_str.parse::<u32>() {
                            let outcome = if tmux::pid_is_alive(pid) {
                                let killed = std::process::Command::new("kill")
                                    .arg(pid.to_string())
                                    .status()
                                    .map(|s| s.success())
                                    .unwrap_or(false);
                                if killed {
                                    PidKillOutcome::Killed
                                } else {
                                    PidKillOutcome::Failed
                                }
                            } else {
                                PidKillOutcome::AlreadyDead
                            };
                            pids.push(PidKillResult {
                                pid,
                                pid_file: path,
                                outcome,
                            });
                        }
                    }
                }
            }
        }
    }

    Ok(KillRunResult { sessions, pids })
}

/// Check whether the game in `run_dir` has already ended.
///
/// Returns `Some(status)` if the last turn has a terminal result_status
/// ("ended" or "recorded"), or `None` if the game is still in progress
/// or there are no turns.
pub fn check_game_ended(run_dir: &Path, school: &str) -> Option<(String, u32)> {
    let turns = scan_turns(run_dir, school);
    let (last_seq, last_path) = turns.last()?;
    let content = fs::read_to_string(last_path).ok()?;
    let meta = parse_frontmatter(&content).ok()?;
    let status = meta.result_status.as_deref()?;
    if status == "ended" || status == "recorded" {
        Some((status.to_string(), *last_seq))
    } else {
        None
    }
}

/// Write a force-end transcript turn and return the path to the created file.
///
/// Returns `Ok(None)` if the game is already ended (caller should check
/// [`check_game_ended`] first if they want to report that case separately).
///
/// The write is atomic: content is written to `tmp/` first, then renamed
/// into the run directory.
pub fn write_force_end_turn(
    run_dir: &Path,
    school: &str,
    shortcode: &str,
    reason: &str,
    current_seq: u32,
) -> Result<Option<PathBuf>> {
    // Check if already ended
    if check_game_ended(run_dir, school).is_some() {
        return Ok(None);
    }

    let next_seq = current_seq + 1;
    let timestamp = chrono::Utc::now().format("%Y-%m-%dT%H:%M:%SZ").to_string();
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
next_speaker: none
referee_requested: false
dispute_status: none
result_status: ended
---

This run was force-ended by the operator.

Reason: {reason}

All agent processes have been terminated. The transcript is preserved up to turn {current_seq}.
"#,
        shortcode = shortcode,
        next_seq = next_seq,
        timestamp = timestamp,
        school = school,
        reason = reason,
        current_seq = current_seq,
    );

    // Atomic write: write to tmp/ then rename
    let tmp_dir = run_dir.join("tmp");
    fs::create_dir_all(&tmp_dir).context("Failed to create tmp/ directory")?;

    let tmp_path = tmp_dir.join(&filename);
    let final_path = run_dir.join(&filename);

    fs::write(&tmp_path, &content)
        .with_context(|| format!("Failed to write {}", tmp_path.display()))?;
    fs::rename(&tmp_path, &final_path).with_context(|| {
        format!(
            "Failed to move {} to {}",
            tmp_path.display(),
            final_path.display()
        )
    })?;

    Ok(Some(final_path))
}
