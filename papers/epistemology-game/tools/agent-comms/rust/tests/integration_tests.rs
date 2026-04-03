use std::fs;
use std::path::PathBuf;
use std::process::Command;
use std::thread;
use std::time::Duration;

fn cargo_bin(name: &str) -> PathBuf {
    let var_name = format!("CARGO_BIN_EXE_{}", name.to_uppercase().replace("-", "_"));
    if let Ok(path) = std::env::var(&var_name) {
        return PathBuf::from(path);
    }
    let mut path = PathBuf::from("target/release");
    path.push(name);
    path
}

#[test]
fn test_wait_turn_with_config() {
    let temp = tempfile::tempdir().unwrap();
    let dir = temp.path();

    fs::write(dir.join("RUN-CONFIG.env"), "SCHOOL=biss\n").unwrap();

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
    fs::write(dir.join("001-epistgame-biss.md"), "Turn content").unwrap();

    let output = child.wait_with_output().expect("Failed to wait on child");

    assert!(output.status.success(), "Expected success exit code");
    let stdout = String::from_utf8_lossy(&output.stdout);
    // Output is full path, so check for the filename at the end
    assert!(stdout.contains("epistgame-biss.md"), "Expected filename in output: {}", stdout);
}

#[test]
fn test_wait_turn_timeout() {
    let temp = tempfile::tempdir().unwrap();
    let dir = temp.path();

    fs::write(dir.join("RUN-CONFIG.env"), "SCHOOL=biss\n").unwrap();

    let output = Command::new(cargo_bin("agent-comms"))
        .args([
            "wait-turn",
            dir.to_str().unwrap(),
            "--after",
            "0",
            "--timeout",
            "1",
        ])
        .output()
        .expect("Failed to run wait-turn");

    assert_eq!(output.status.code(), Some(124), "Expected timeout exit code 124");
}

#[test]
fn test_wait_turn_explicit_school() {
    let temp = tempfile::tempdir().unwrap();
    let dir = temp.path();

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

    assert!(output.status.success(), "Expected success exit code");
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

    assert!(output.status.success(), "Expected success exit code");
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

    assert!(output.status.success(), "Expected success exit code");
    let stdout = String::from_utf8_lossy(&output.stdout);
    assert!(stdout.contains("Turn count: 2"));
    assert!(stdout.contains("Latest turn: 2"));
}

#[test]
fn test_seq_output_format() {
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
            "seq",
            "--timeout",
            "5",
        ])
        .spawn()
        .expect("Failed to spawn wait-turn");

    thread::sleep(Duration::from_millis(200));
    fs::write(dir.join("007-epistgame-biss.md"), "Turn content").unwrap();

    let output = child.wait_with_output().expect("Failed to wait on child");

    assert!(output.status.success(), "Expected success exit code");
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

    assert!(output.status.success(), "Expected success exit code");
    let stdout = String::from_utf8_lossy(&output.stdout);
    assert!(stdout.contains("\"seq\":42"), "Expected seq:42 in JSON: {}", stdout);
    assert!(stdout.contains("epistgame-biss.md"), "Expected filename in JSON: {}", stdout);
}

#[test]
fn test_wait_file_glob_pattern() {
    let temp = tempfile::tempdir().unwrap();
    let dir = temp.path();

    let mut child = Command::new(cargo_bin("agent-comms"))
        .args([
            "wait-file",
            dir.to_str().unwrap(),
            "--pattern",
            "*.md",
            "--timeout",
            "5",
        ])
        .spawn()
        .expect("Failed to spawn wait-file");

    thread::sleep(Duration::from_millis(200));
    fs::write(dir.join("test-file.md"), "content").unwrap();

    let output = child.wait_with_output().expect("Failed to wait on child");

    assert!(output.status.success(), "Expected success exit code");
    let stdout = String::from_utf8_lossy(&output.stdout);
    assert!(stdout.contains("test-file.md"));
}

#[test]
fn test_wait_file_timeout() {
    let temp = tempfile::tempdir().unwrap();
    let dir = temp.path();

    let output = Command::new(cargo_bin("agent-comms"))
        .args([
            "wait-file",
            dir.to_str().unwrap(),
            "--pattern",
            "*.md",
            "--timeout",
            "1",
        ])
        .output()
        .expect("Failed to run wait-file");

    assert_eq!(output.status.code(), Some(124), "Expected timeout exit code 124");
}
