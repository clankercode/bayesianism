use std::fs;
use std::path::PathBuf;
use std::process::Command;
use std::thread;
use std::time::Duration;

fn cargo_bin(name: &str) -> PathBuf {
    // Use CARGO_BIN_EXE_<name> if available, otherwise assume target/release
    let var_name = format!("CARGO_BIN_EXE_{}", name.to_uppercase().replace("-", "_"));
    if let Ok(path) = std::env::var(&var_name) {
        return PathBuf::from(path);
    }
    // Fallback to target/release
    let mut path = PathBuf::from("target/release");
    path.push(name);
    path
}

#[test]
fn test_wait_file_basic() {
    let temp = tempfile::tempdir().unwrap();
    let dir = temp.path();

    // Start wait-file in background
    let mut child = Command::new(cargo_bin("agent-comms"))
        .args([
            "wait-file",
            dir.to_str().unwrap(),
            "--pattern",
            r"^\d{3}-test\.md$",
            "--seq-pattern",
            r"^(\d{3})-",
            "--after",
            "0",
            "--timeout",
            "5",
        ])
        .spawn()
        .expect("Failed to spawn wait-file");

    // Give it time to start watching
    thread::sleep(Duration::from_millis(200));

    // Create a matching file
    fs::write(dir.join("001-test.md"), "content").unwrap();

    // Wait for child to complete
    let output = child.wait_with_output().expect("Failed to wait on child");

    assert!(output.status.success(), "Expected success exit code");
    let stdout = String::from_utf8_lossy(&output.stdout);
    assert!(stdout.contains("001-test.md"), "Expected filename in output: {}", stdout);
}

#[test]
fn test_wait_file_timeout() {
    let temp = tempfile::tempdir().unwrap();
    let dir = temp.path();

    // Run wait-file with short timeout and no matching file
    let output = Command::new(cargo_bin("agent-comms"))
        .args([
            "wait-file",
            dir.to_str().unwrap(),
            "--pattern",
            r"^\d{3}-test\.md$",
            "--timeout",
            "1",
        ])
        .output()
        .expect("Failed to run wait-file");

    // Should exit with code 124 (timeout)
    assert_eq!(
        output.status.code(),
        Some(124),
        "Expected timeout exit code 124, got: {:?}",
        output.status.code()
    );
}

#[test]
fn test_wait_turn_with_config() {
    let temp = tempfile::tempdir().unwrap();
    let dir = temp.path();

    // Create RUN-CONFIG.env
    fs::write(
        dir.join("RUN-CONFIG.env"),
        "SCHOOL=biss\nSHORTCODE=biss-zzz-001\n",
    )
    .unwrap();

    // Start wait-turn in background
    let mut child = Command::new(cargo_bin("agent-comms"))
        .args([
            "wait-turn",
            dir.to_str().unwrap(),
            "--after",
            "0",
            "--timeout",
            "5",
        ])
        .spawn()
        .expect("Failed to spawn wait-turn");

    thread::sleep(Duration::from_millis(200));

    // Create a turn file
    fs::write(dir.join("001-epistgame-biss.md"), "Turn content").unwrap();

    let output = child.wait_with_output().expect("Failed to wait on child");

    assert!(output.status.success());
    let stdout = String::from_utf8_lossy(&output.stdout);
    assert!(stdout.contains("001-epistgame-biss.md"));
}

#[test]
fn test_wait_turn_explicit_school() {
    let temp = tempfile::tempdir().unwrap();
    let dir = temp.path();

    // No RUN-CONFIG.env - provide school explicitly
    let mut child = Command::new(cargo_bin("agent-comms"))
        .args([
            "wait-turn",
            dir.to_str().unwrap(),
            "--school",
            "foundationalism",
            "--after",
            "0",
            "--timeout",
            "5",
        ])
        .spawn()
        .expect("Failed to spawn wait-turn");

    thread::sleep(Duration::from_millis(200));

    fs::write(dir.join("001-epistgame-foundationalism.md"), "Turn content").unwrap();

    let output = child.wait_with_output().expect("Failed to wait on child");

    assert!(output.status.success());
}

#[test]
fn test_check_turn_empty() {
    let temp = tempfile::tempdir().unwrap();
    let dir = temp.path();

    fs::write(dir.join("RUN-CONFIG.env"), "SCHOOL=biss\n").unwrap();

    let output = Command::new(cargo_bin("agent-comms"))
        .args(["check-turn", dir.to_str().unwrap(), "--output", "json"])
        .output()
        .expect("Failed to run check-turn");

    assert!(output.status.success());
    let stdout = String::from_utf8_lossy(&output.stdout);
    assert!(stdout.contains("\"status\":\"empty\""));
}

#[test]
fn test_check_turn_with_turns() {
    let temp = tempfile::tempdir().unwrap();
    let dir = temp.path();

    fs::write(dir.join("RUN-CONFIG.env"), "SCHOOL=dogmatism\n").unwrap();
    fs::write(dir.join("001-epistgame-dogmatism.md"), "First turn").unwrap();
    fs::write(dir.join("002-epistgame-dogmatism.md"), "Second turn").unwrap();

    let output = Command::new(cargo_bin("agent-comms"))
        .args(["check-turn", dir.to_str().unwrap()])
        .output()
        .expect("Failed to run check-turn");

    assert!(output.status.success());
    let stdout = String::from_utf8_lossy(&output.stdout);
    assert!(stdout.contains("Turn count: 2"));
    assert!(stdout.contains("Latest turn: 2"));
}

#[test]
fn test_seq_output_format() {
    let temp = tempfile::tempdir().unwrap();
    let dir = temp.path();

    // Create RUN-CONFIG.env
    fs::write(dir.join("RUN-CONFIG.env"), "SCHOOL=biss\n").unwrap();

    // Start wait-turn requesting seq output
    let mut child = Command::new(cargo_bin("agent-comms"))
        .args([
            "wait-turn",
            dir.to_str().unwrap(),
            "--after",
            "0",
            "--output",
            "seq",
            "--timeout",
            "5",
        ])
        .spawn()
        .expect("Failed to spawn wait-turn");

    thread::sleep(Duration::from_millis(200));

    fs::write(dir.join("007-epistgame-biss.md"), "Turn content").unwrap();

    let output = child.wait_with_output().expect("Failed to wait on child");

    assert!(output.status.success());
    let stdout = String::from_utf8_lossy(&output.stdout).trim().to_string();
    assert_eq!(stdout, "7", "Expected '7', got '{}'", stdout);
}

#[test]
fn test_json_output_format() {
    let temp = tempfile::tempdir().unwrap();
    let dir = temp.path();

    fs::write(dir.join("RUN-CONFIG.env"), "SCHOOL=biss\n").unwrap();

    let mut child = Command::new(cargo_bin("agent-comms"))
        .args([
            "wait-turn",
            dir.to_str().unwrap(),
            "--after",
            "0",
            "--output",
            "json",
            "--timeout",
            "5",
        ])
        .spawn()
        .expect("Failed to spawn wait-turn");

    thread::sleep(Duration::from_millis(200));

    fs::write(dir.join("042-epistgame-biss.md"), "Turn content").unwrap();

    let output = child.wait_with_output().expect("Failed to wait on child");

    assert!(output.status.success());
    let stdout = String::from_utf8_lossy(&output.stdout);
    assert!(stdout.contains("\"seq\":42"));
    assert!(stdout.contains("\"basename\":\"042-epistgame-biss.md\""));
}
