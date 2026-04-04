use std::fs;
use std::path::Path;
use std::process::Command;

use anyhow::{Context, Result};

/// Check if a tmux session exists.
pub fn has_session(name: &str) -> bool {
    Command::new("tmux")
        .args(["has-session", "-t", name])
        .stdout(std::process::Stdio::null())
        .stderr(std::process::Stdio::null())
        .status()
        .map(|s| s.success())
        .unwrap_or(false)
}

/// Kill a tmux session if it exists. Returns true if it was killed.
pub fn kill_session(name: &str) -> bool {
    if !has_session(name) {
        return false;
    }
    Command::new("tmux")
        .args(["kill-session", "-t", name])
        .stdout(std::process::Stdio::null())
        .stderr(std::process::Stdio::null())
        .status()
        .map(|s| s.success())
        .unwrap_or(false)
}

/// Create a new tmux session running the given command.
/// The command's stdout/stderr is appended to `log_path`.
/// Returns the PID of the tmux pane process.
pub fn create_session(name: &str, command: &str, log_path: &Path) -> Result<u32> {
    // Kill existing session if present
    kill_session(name);

    // Append relaunch separator if log already has content
    if log_path.exists() && fs::metadata(log_path).map(|m| m.len() > 0).unwrap_or(false) {
        let sep = format!(
            "\n\n=== RELAUNCH {} ===\n\n",
            chrono::Utc::now().format("%Y-%m-%dT%H:%M:%SZ")
        );
        fs::write(
            log_path,
            [fs::read(log_path).unwrap_or_default(), sep.into_bytes()].concat(),
        )
        .ok();
    }

    let log_str = log_path.display();
    let tmux_cmd = format!(
        r#"bash -lc '{command} >> "{log_str}" 2>&1; status=$?; printf "\nEXIT %s\n" "$status" >> "{log_str}"'"#,
    );

    let status = Command::new("tmux")
        .args(["new-session", "-d", "-s", name, &tmux_cmd])
        .status()
        .context("failed to start tmux session")?;

    if !status.success() {
        anyhow::bail!("tmux new-session failed with {}", status);
    }

    // Get PID of the pane process
    let output = Command::new("tmux")
        .args(["display-message", "-p", "-t", name, "#{pane_pid}"])
        .output()
        .context("failed to get pane PID")?;

    let pid_str = String::from_utf8_lossy(&output.stdout).trim().to_string();
    let pid: u32 = pid_str
        .parse()
        .with_context(|| format!("invalid PID from tmux: {:?}", pid_str))?;

    Ok(pid)
}

/// Check if a PID is alive (for non-tmux launchers).
pub fn pid_is_alive(pid: u32) -> bool {
    Path::new(&format!("/proc/{}", pid)).exists()
}

/// Get the session name for a role in a run.
pub fn session_name(shortcode: &str, role: &str) -> String {
    format!("{}-{}", shortcode, role)
}

#[cfg(test)]
mod tests {
    use super::*;

    #[test]
    fn test_session_name() {
        assert_eq!(session_name("bay-zzz-001", "defender"), "bay-zzz-001-defender");
        assert_eq!(session_name("cr-kkz-001", "referee"), "cr-kkz-001-referee");
    }

    #[test]
    fn test_pid_is_alive_self() {
        // Our own process should be alive
        assert!(pid_is_alive(std::process::id()));
    }

    #[test]
    fn test_pid_is_alive_nonexistent() {
        // PID 999999999 should not exist
        assert!(!pid_is_alive(999_999_999));
    }
}
