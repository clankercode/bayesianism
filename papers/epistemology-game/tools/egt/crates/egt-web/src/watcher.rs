//! File watcher — monitors the run directory for new turns, result changes,
//! log growth, and stream JSONL files. Pushes events to the broadcast channel.

use std::collections::HashMap;
use std::io::{BufRead, BufReader, Seek, SeekFrom};
use std::path::{Path, PathBuf};
use std::sync::Arc;

use notify::{Config, RecommendedWatcher, RecursiveMode, Watcher};
use tokio::sync::mpsc;
use tracing::{debug, error};

use crate::protocol::WsMessage;
use crate::AppState;

/// Spawn the file watcher task. The returned `WatcherHandle` must be kept alive
/// (dropping it stops the underlying OS watcher).
pub fn spawn_watcher(state: Arc<AppState>) -> WatcherHandle {
    let (notify_tx, notify_rx) = mpsc::channel::<()>(64);

    // Create the OS file watcher — lives on this thread, sends pings to the async task
    let run_dir = state.run_dir.clone();
    let logs_dir = run_dir.join("logs");
    let watcher = create_notify_watcher(&run_dir, &logs_dir, notify_tx);

    // Spawn async polling task
    let task = tokio::task::spawn(async move {
        if let Err(e) = run_poll_loop(state, notify_rx).await {
            error!("File watcher error: {}", e);
        }
    });

    WatcherHandle {
        _watcher: watcher,
        _task: task,
    }
}

/// Handle that keeps the OS watcher alive. Drop to stop watching.
pub struct WatcherHandle {
    _watcher: Option<RecommendedWatcher>,
    _task: tokio::task::JoinHandle<()>,
}

fn create_notify_watcher(
    run_dir: &Path,
    logs_dir: &Path,
    notify_tx: mpsc::Sender<()>,
) -> Option<RecommendedWatcher> {
    let tx = notify_tx;
    let watcher = RecommendedWatcher::new(
        move |_res: notify::Result<notify::Event>| {
            // Just ping the async task to check for changes
            let _ = tx.try_send(());
        },
        Config::default().with_poll_interval(std::time::Duration::from_millis(500)),
    );

    let mut watcher = match watcher {
        Ok(w) => w,
        Err(e) => {
            error!("Failed to create file watcher: {}", e);
            return None;
        }
    };

    if let Err(e) = watcher.watch(run_dir, RecursiveMode::NonRecursive) {
        error!("Failed to watch run dir: {}", e);
    }
    if logs_dir.exists() {
        if let Err(e) = watcher.watch(logs_dir, RecursiveMode::Recursive) {
            error!("Failed to watch logs dir: {}", e);
        }
    }

    Some(watcher)
}

async fn run_poll_loop(
    state: Arc<AppState>,
    mut notify_rx: mpsc::Receiver<()>,
) -> anyhow::Result<()> {
    let logs_dir = state.run_dir.join("logs");

    let mut log_positions: HashMap<PathBuf, u64> = HashMap::new();
    let mut stream_positions: HashMap<PathBuf, u64> = HashMap::new();
    let mut known_turn_seqs: std::collections::HashSet<u32> = std::collections::HashSet::new();

    // Initialize known turns
    {
        let turns = state.turns.read().await;
        for t in turns.iter() {
            known_turn_seqs.insert(t.seq);
        }
    }

    // Also poll periodically in case notify misses events
    let mut poll_interval = tokio::time::interval(std::time::Duration::from_millis(500));

    loop {
        tokio::select! {
            Some(()) = notify_rx.recv() => {
                // FS event detected — check everything
                check_new_turns(&state, &mut known_turn_seqs).await;
                check_result(&state).await;
                tail_logs(&state, &logs_dir, &mut log_positions).await;
                tail_streams(&state, &logs_dir, &mut stream_positions).await;
            }
            _ = poll_interval.tick() => {
                check_new_turns(&state, &mut known_turn_seqs).await;
                check_result(&state).await;
                tail_logs(&state, &logs_dir, &mut log_positions).await;
                tail_streams(&state, &logs_dir, &mut stream_positions).await;
            }
        }
    }
}

async fn check_new_turns(
    state: &Arc<AppState>,
    known_turns: &mut std::collections::HashSet<u32>,
) {
    let school = {
        let config = state.config.read().await;
        config.get("SCHOOL").cloned().unwrap_or_default()
    };
    if school.is_empty() {
        return;
    }

    let turns = egt_core::transcript::scan_turns(&state.run_dir, &school);

    for (seq, path) in &turns {
        if known_turns.contains(seq) {
            continue;
        }

        let content = match std::fs::read_to_string(path) {
            Ok(c) => c,
            Err(_) => continue,
        };

        let meta = match egt_core::transcript::parse_frontmatter(&content) {
            Ok(m) => m,
            Err(_) => continue,
        };

        let frontmatter_value = match egt_core::transcript::split_frontmatter(&content) {
            Ok((yaml, _)) => serde_yaml::from_str::<serde_json::Value>(yaml)
                .unwrap_or(serde_json::Value::Null),
            Err(_) => serde_json::Value::Null,
        };

        let body = match egt_core::transcript::split_frontmatter(&content) {
            Ok((_, b)) => b.to_string(),
            Err(_) => String::new(),
        };

        let role = meta.role.clone().unwrap_or_else(|| "unknown".to_string());
        let filename = path
            .file_name()
            .and_then(|n| n.to_str())
            .unwrap_or_default()
            .to_string();

        let turn_data = crate::TurnData {
            seq: *seq,
            role: role.clone(),
            frontmatter: frontmatter_value.clone(),
            body: body.clone(),
            filename: filename.clone(),
        };

        // Update state
        {
            let mut state_turns = state.turns.write().await;
            state_turns.push(turn_data);
            state_turns.sort_by_key(|t| t.seq);
        }

        // Broadcast
        let msg = WsMessage::TurnFull {
            seq: *seq,
            role,
            frontmatter: frontmatter_value,
            body,
            filename,
        };
        let _ = state.broadcast.send(msg);
        known_turns.insert(*seq);

        debug!("New turn detected: seq={}", seq);
    }
}

async fn check_result(state: &Arc<AppState>) {
    let result_path = state.run_dir.join("RESULT.json");
    let new_result = if result_path.exists() {
        match std::fs::read_to_string(&result_path) {
            Ok(content) => serde_json::from_str(&content).unwrap_or(serde_json::Value::Null),
            Err(_) => serde_json::Value::Null,
        }
    } else {
        serde_json::Value::Null
    };

    let changed = {
        let current = state.result.read().await;
        *current != new_result
    };

    if changed {
        {
            let mut result = state.result.write().await;
            *result = new_result.clone();
        }
        let _ = state.broadcast.send(WsMessage::RunResult {
            result: new_result,
        });
    }
}

async fn tail_logs(
    state: &Arc<AppState>,
    logs_dir: &Path,
    positions: &mut HashMap<PathBuf, u64>,
) {
    let entries = match std::fs::read_dir(logs_dir) {
        Ok(e) => e,
        Err(_) => return,
    };

    for entry in entries.flatten() {
        let path = entry.path();
        let filename = path
            .file_name()
            .and_then(|n| n.to_str())
            .unwrap_or_default();
        if filename.ends_with(".log") {
            tail_single_log(state, &path, positions).await;
        }
    }
}

async fn tail_single_log(
    state: &Arc<AppState>,
    path: &Path,
    positions: &mut HashMap<PathBuf, u64>,
) {
    let role = path
        .file_name()
        .and_then(|n| n.to_str())
        .unwrap_or_default()
        .trim_end_matches(".log")
        .to_string();

    let pos = positions.get(path).copied().unwrap_or(0);

    let mut file = match std::fs::File::open(path) {
        Ok(f) => f,
        Err(_) => return,
    };

    let file_len = file.metadata().map(|m| m.len()).unwrap_or(0);
    if file_len <= pos {
        return;
    }

    if file.seek(SeekFrom::Start(pos)).is_err() {
        return;
    }

    let reader = BufReader::new(&file);
    let mut new_pos = pos;

    for line in reader.lines() {
        let line = match line {
            Ok(l) => l,
            Err(_) => break,
        };
        new_pos += line.len() as u64 + 1; // +1 for newline

        let timestamp = chrono::Local::now().format("%H:%M:%S").to_string();
        let _ = state.broadcast.send(WsMessage::LogLine {
            role: role.clone(),
            line,
            timestamp,
        });
    }

    positions.insert(path.to_path_buf(), new_pos);
}

async fn tail_streams(
    state: &Arc<AppState>,
    logs_dir: &Path,
    positions: &mut HashMap<PathBuf, u64>,
) {
    let entries = match std::fs::read_dir(logs_dir) {
        Ok(e) => e,
        Err(_) => return,
    };

    for entry in entries.flatten() {
        let path = entry.path();
        let filename = path
            .file_name()
            .and_then(|n| n.to_str())
            .unwrap_or_default();
        if filename.ends_with(".stream") {
            tail_single_stream(state, &path, positions).await;
        }
    }
}

async fn tail_single_stream(
    state: &Arc<AppState>,
    path: &Path,
    positions: &mut HashMap<PathBuf, u64>,
) {
    let role = path
        .file_name()
        .and_then(|n| n.to_str())
        .unwrap_or_default()
        .trim_end_matches(".stream")
        .to_string();

    let pos = positions.get(path).copied().unwrap_or(0);

    let mut file = match std::fs::File::open(path) {
        Ok(f) => f,
        Err(_) => return,
    };

    let file_len = file.metadata().map(|m| m.len()).unwrap_or(0);
    if file_len <= pos {
        return;
    }

    if file.seek(SeekFrom::Start(pos)).is_err() {
        return;
    }

    let reader = BufReader::new(&file);
    let mut new_pos = pos;

    for line in reader.lines() {
        let line = match line {
            Ok(l) => l,
            Err(_) => break,
        };
        new_pos += line.len() as u64 + 1;

        if let Ok(event) = serde_json::from_str::<serde_json::Value>(&line) {
            let event_type = event
                .get("type")
                .and_then(|t| t.as_str())
                .unwrap_or_default();

            // Emit turn.stream.* event for timeline
            let msg = match event_type {
                "turn.stream.start" => Some(WsMessage::TurnStreamStart {
                    role: event.get("role").and_then(|v| v.as_str()).unwrap_or_default().to_string(),
                    seq: event.get("seq").and_then(|v| v.as_u64()).unwrap_or(0) as u32,
                    agent_name: event.get("agent_name").and_then(|v| v.as_str()).unwrap_or_default().to_string(),
                }),
                "turn.stream.chunk" => Some(WsMessage::TurnStreamChunk {
                    seq: event.get("seq").and_then(|v| v.as_u64()).unwrap_or(0) as u32,
                    content: event.get("content").and_then(|v| v.as_str()).unwrap_or_default().to_string(),
                    chunk_type: event.get("chunk_type").and_then(|v| v.as_str()).unwrap_or("output").to_string(),
                }),
                "turn.stream.tool_call" => Some(WsMessage::TurnStreamToolCall {
                    seq: event.get("seq").and_then(|v| v.as_u64()).unwrap_or(0) as u32,
                    tool_name: event.get("tool_name").and_then(|v| v.as_str()).unwrap_or_default().to_string(),
                    tool_input: event.get("tool_input").cloned().unwrap_or(serde_json::Value::Null),
                }),
                "turn.stream.tool_result" => Some(WsMessage::TurnStreamToolResult {
                    seq: event.get("seq").and_then(|v| v.as_u64()).unwrap_or(0) as u32,
                    tool_name: event.get("tool_name").and_then(|v| v.as_str()).unwrap_or_default().to_string(),
                    output: event.get("output").and_then(|v| v.as_str()).unwrap_or_default().to_string(),
                    is_error: event.get("is_error").and_then(|v| v.as_bool()).unwrap_or(false),
                }),
                "turn.stream.end" => Some(WsMessage::TurnStreamEnd {
                    seq: event.get("seq").and_then(|v| v.as_u64()).unwrap_or(0) as u32,
                }),
                _ => None,
            };

            if let Some(msg) = msg {
                let _ = state.broadcast.send(msg);
            }

            // Also emit a log.line so the event shows in the role's log tab
            let timestamp = event
                .get("ts")
                .or_else(|| event.get("timestamp"))
                .and_then(|v| v.as_str())
                .unwrap_or_default();
            // Format a readable timestamp (just time portion)
            let short_ts = if timestamp.len() >= 19 {
                &timestamp[11..19]
            } else {
                timestamp
            };

            let log_line = match event_type {
                "turn.stream.start" => {
                    let seq = event.get("seq").and_then(|v| v.as_u64()).unwrap_or(0);
                    format!("[turn {}] generation started", seq)
                }
                "turn.stream.end" => {
                    let seq = event.get("seq").and_then(|v| v.as_u64()).unwrap_or(0);
                    format!("[turn {}] generation complete", seq)
                }
                "turn.validation.ok" => {
                    let seq = event.get("seq").and_then(|v| v.as_u64()).unwrap_or(0);
                    let path = event.get("path").and_then(|v| v.as_str()).unwrap_or("?");
                    format!("[turn {}] validated {}", seq, path.rsplit('/').next().unwrap_or(path))
                }
                "turn.validation.failed" => {
                    let seq = event.get("seq").and_then(|v| v.as_u64()).unwrap_or(0);
                    let attempt = event.get("attempt").and_then(|v| v.as_u64()).unwrap_or(0);
                    let err = event.get("error").and_then(|v| v.as_str()).unwrap_or("validation failed");
                    format!("[turn {}] validation failed on attempt {}: {}", seq, attempt, err)
                }
                "turn.timeout.salvaged" => {
                    let seq = event.get("seq").and_then(|v| v.as_u64()).unwrap_or(0);
                    let path = event.get("path").and_then(|v| v.as_str()).unwrap_or("?");
                    format!("[turn {}] timeout salvaged {}", seq, path.rsplit('/').next().unwrap_or(path))
                }
                "turn.timeout.failed" => {
                    let seq = event.get("seq").and_then(|v| v.as_u64()).unwrap_or(0);
                    let secs = event.get("timeout_secs").and_then(|v| v.as_u64()).unwrap_or(0);
                    format!("[turn {}] timed out after {}s", seq, secs)
                }
                "turn.execution.failed" => {
                    let seq = event.get("seq").and_then(|v| v.as_u64()).unwrap_or(0);
                    let err = event.get("error").and_then(|v| v.as_str()).unwrap_or("execution failed");
                    format!("[turn {}] execution failed: {}", seq, err)
                }
                "tool.file_read" => {
                    let p = event.get("path").and_then(|v| v.as_str()).unwrap_or("?");
                    let bytes = event.get("bytes").and_then(|v| v.as_u64()).unwrap_or(0);
                    let short_path = p.rsplit('/').next().unwrap_or(p);
                    format!("read {} ({} bytes)", short_path, bytes)
                }
                "tool.file_write" => {
                    let p = event.get("path").and_then(|v| v.as_str()).unwrap_or("?");
                    let bytes = event.get("bytes").and_then(|v| v.as_u64()).unwrap_or(0);
                    let short_path = p.rsplit('/').next().unwrap_or(p);
                    format!("write {} ({} bytes)", short_path, bytes)
                }
                "tool.file_write_rejected" => {
                    let p = event.get("path").and_then(|v| v.as_str()).unwrap_or("?");
                    let reason = event.get("reason").and_then(|v| v.as_str()).unwrap_or("rejected");
                    let short_path = p.rsplit('/').next().unwrap_or(p);
                    format!("write rejected for {}: {}", short_path, reason)
                }
                "tool.file_append" => {
                    let p = event.get("path").and_then(|v| v.as_str()).unwrap_or("?");
                    let bytes = event.get("bytes").and_then(|v| v.as_u64()).unwrap_or(0);
                    let short_path = p.rsplit('/').next().unwrap_or(p);
                    format!("append {} ({} bytes)", short_path, bytes)
                }
                "tool.bash" => {
                    let cmd = event.get("command").and_then(|v| v.as_str()).unwrap_or("?");
                    let short_cmd = if cmd.len() > 60 { &cmd[..60] } else { cmd };
                    format!("$ {}", short_cmd)
                }
                _ => format!("{}", event_type),
            };

            let _ = state.broadcast.send(WsMessage::LogLine {
                role: role.clone(),
                line: log_line,
                timestamp: short_ts.to_string(),
            });
        }
    }

    positions.insert(path.to_path_buf(), new_pos);
}
