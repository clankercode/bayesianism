//! Web monitor for the epistemology game supervisor.
//!
//! Provides an embedded HTTP server with WebSocket support for
//! live monitoring of a single run. The supervisor calls
//! `start_server()` and pushes events via `AppState` methods.

pub mod assets;
pub mod protocol;
pub mod watcher;
pub mod ws;

use std::collections::HashMap;
use std::net::SocketAddr;
use std::path::{Path, PathBuf};
use std::sync::Arc;

use axum::routing::get;
use axum::Router;
use tokio::sync::{broadcast, RwLock};
use tracing::info;

use protocol::WsMessage;

/// Data for a single transcript turn (cached in state).
#[derive(Debug, Clone)]
pub struct TurnData {
    pub seq: u32,
    pub role: String,
    pub frontmatter: serde_json::Value,
    pub body: String,
    pub filename: String,
}

/// Shared application state for the web server.
pub struct AppState {
    /// Path to the run directory.
    pub run_dir: PathBuf,
    /// Run configuration (RUN-CONFIG.env key-value pairs).
    pub config: RwLock<HashMap<String, String>>,
    /// Current RESULT.json content.
    pub result: RwLock<serde_json::Value>,
    /// Cached transcript turns.
    pub turns: RwLock<Vec<TurnData>>,
    /// Broadcast channel for pushing events to all connected WS clients.
    pub broadcast: broadcast::Sender<WsMessage>,
    /// Supervisor snapshot — updated each supervisor loop iteration.
    pub supervisor_snapshot: RwLock<SupervisorSnapshot>,
    /// Run shortcode.
    pub shortcode: String,
    /// School slug.
    pub school: String,
}

/// Snapshot of supervisor state, pushed each iteration.
#[derive(Debug, Clone, Default)]
pub struct SupervisorSnapshot {
    pub expected_role: Option<String>,
    pub current_seq: u32,
    pub failures: serde_json::Value,
    pub running: bool,
    pub uptime_secs: u64,
}

impl AppState {
    /// Build the initial snapshot messages to send to a new WS client.
    ///
    /// Re-scans the filesystem for turns and result to guarantee completeness,
    /// then updates the cache so the watcher doesn't re-broadcast them.
    pub async fn build_snapshot(&self) -> Vec<WsMessage> {
        let mut msgs = Vec::new();

        // Hello
        msgs.push(WsMessage::Hello {
            protocol_version: "1".to_string(),
            server_version: env!("CARGO_PKG_VERSION").to_string(),
            shortcode: self.shortcode.clone(),
            school: self.school.clone(),
        });

        // Run config — re-read from disk
        let fresh_config = read_run_config(&self.run_dir);
        {
            let mut config = self.config.write().await;
            *config = fresh_config;
        }
        let config = self.config.read().await;
        let config_value = serde_json::to_value(&*config).unwrap_or(serde_json::Value::Null);
        msgs.push(WsMessage::RunConfig {
            config: config_value,
        });

        // Result — re-read from disk
        let fresh_result = read_result(&self.run_dir);
        {
            let mut result = self.result.write().await;
            *result = fresh_result;
        }
        let result = self.result.read().await;
        msgs.push(WsMessage::RunResult {
            result: result.clone(),
        });

        // Supervisor status
        let snap = self.supervisor_snapshot.read().await;
        msgs.push(WsMessage::RunStatus {
            expected_role: snap.expected_role.clone(),
            current_seq: snap.current_seq,
            failures: snap.failures.clone(),
            running: snap.running,
        });

        // Turns — re-scan filesystem for authoritative list
        let fresh_turns = load_initial_turns(&self.run_dir, &self.school);
        {
            let mut turns = self.turns.write().await;
            *turns = fresh_turns;
        }
        let turns = self.turns.read().await;
        for turn in turns.iter() {
            msgs.push(WsMessage::TurnFull {
                seq: turn.seq,
                role: turn.role.clone(),
                frontmatter: turn.frontmatter.clone(),
                body: turn.body.clone(),
                filename: turn.filename.clone(),
            });
        }

        // Historical logs — tail last 200 lines from each .log file
        let logs_dir = self.run_dir.join("logs");
        if logs_dir.is_dir() {
            for role in &["defender", "challenger", "referee", "watchdog"] {
                let log_path = logs_dir.join(format!("{}.log", role));
                if let Ok(content) = std::fs::read_to_string(&log_path) {
                    let lines: Vec<&str> = content.lines().collect();
                    let start = lines.len().saturating_sub(200);
                    for line in &lines[start..] {
                        if line.trim().is_empty() {
                            continue;
                        }
                        msgs.push(WsMessage::LogLine {
                            role: role.to_string(),
                            line: line.to_string(),
                            timestamp: String::new(),
                        });
                    }
                }
            }

            // Historical stream events — tail from each .stream file
            for role in &["defender", "challenger", "referee"] {
                let stream_path = logs_dir.join(format!("{}.stream", role));
                if let Ok(content) = std::fs::read_to_string(&stream_path) {
                    let lines: Vec<&str> = content.lines().collect();
                    let start = lines.len().saturating_sub(100);
                    for line in &lines[start..] {
                        if let Ok(event) = serde_json::from_str::<serde_json::Value>(line) {
                            let event_type = event.get("type")
                                .and_then(|t| t.as_str())
                                .unwrap_or_default();

                            let ts = event.get("ts")
                                .or_else(|| event.get("timestamp"))
                                .and_then(|v| v.as_str())
                                .unwrap_or_default();
                            let short_ts = if ts.len() >= 19 { &ts[11..19] } else { ts };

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
                                _ => continue,
                            };

                            msgs.push(WsMessage::LogLine {
                                role: role.to_string(),
                                line: log_line,
                                timestamp: short_ts.to_string(),
                            });
                        }
                    }
                }
            }
        }

        msgs
    }

    /// Push a supervisor action event to all connected clients.
    pub fn push_action(&self, action_type: &str, role: &str, message: &str) {
        let _ = self.broadcast.send(WsMessage::SupervisorAction {
            action_type: action_type.to_string(),
            role: role.to_string(),
            message: message.to_string(),
        });
    }

    /// Push a supervisor health snapshot.
    pub async fn push_health(&self) {
        let snap = self.supervisor_snapshot.read().await;
        let _ = self.broadcast.send(WsMessage::SupervisorHealth {
            expected_role: snap.expected_role.clone(),
            current_seq: snap.current_seq,
            failures: snap.failures.clone(),
            uptime_secs: snap.uptime_secs,
        });
    }

    /// Update the supervisor snapshot.
    pub async fn update_supervisor(
        &self,
        expected_role: Option<String>,
        current_seq: u32,
        failures: serde_json::Value,
        running: bool,
        uptime_secs: u64,
    ) {
        let mut snap = self.supervisor_snapshot.write().await;
        snap.expected_role = expected_role;
        snap.current_seq = current_seq;
        snap.failures = failures;
        snap.running = running;
        snap.uptime_secs = uptime_secs;
    }
}

/// Start the web server. Returns the `Arc<AppState>` for the supervisor to push events to,
/// and the actual bound port.
pub async fn start_server(
    run_dir: &Path,
    port: u16,
    shortcode: &str,
    school: &str,
) -> anyhow::Result<(Arc<AppState>, u16)> {
    let (broadcast_tx, _) = broadcast::channel::<WsMessage>(1024);

    // Read initial state
    let config = read_run_config(run_dir);
    let result = read_result(run_dir);
    let turns = load_initial_turns(run_dir, school);

    let state = Arc::new(AppState {
        run_dir: run_dir.to_path_buf(),
        config: RwLock::new(config),
        result: RwLock::new(result),
        turns: RwLock::new(turns),
        broadcast: broadcast_tx,
        supervisor_snapshot: RwLock::new(SupervisorSnapshot::default()),
        shortcode: shortcode.to_string(),
        school: school.to_string(),
    });

    let app = Router::new()
        .route("/", get(assets::serve_index))
        .route("/ws/v1", get(ws::ws_handler))
        .route("/health", get(health_handler))
        .route("/static/{*path}", get(assets::serve_asset))
        .with_state(state.clone());

    let addr = SocketAddr::from(([127, 0, 0, 1], port));
    let listener = tokio::net::TcpListener::bind(addr).await?;
    let actual_port = listener.local_addr()?.port();

    info!(
        "egt-web: serving monitor at http://127.0.0.1:{}/",
        actual_port
    );

    // Spawn file watcher (handle must stay alive)
    let watcher_state = state.clone();
    let _watcher_handle = watcher::spawn_watcher(watcher_state);

    // Spawn HTTP server
    tokio::spawn(async move {
        // Keep watcher handle alive alongside the server
        let _watcher = _watcher_handle;
        if let Err(e) = axum::serve(listener, app).await {
            tracing::error!("Web server error: {}", e);
        }
    });

    Ok((state, actual_port))
}

async fn health_handler() -> &'static str {
    "ok"
}

fn read_run_config(run_dir: &Path) -> HashMap<String, String> {
    egt_core::config::read_run_config(run_dir)
        .map(|cfg| cfg.entries)
        .unwrap_or_default()
}

fn read_result(run_dir: &Path) -> serde_json::Value {
    let path = run_dir.join("RESULT.json");
    if path.exists() {
        std::fs::read_to_string(&path)
            .ok()
            .and_then(|s| serde_json::from_str(&s).ok())
            .unwrap_or(serde_json::Value::Null)
    } else {
        serde_json::Value::Null
    }
}

fn load_initial_turns(run_dir: &Path, school: &str) -> Vec<TurnData> {
    let turns = egt_core::transcript::scan_turns(run_dir, school);
    let mut result = Vec::new();

    for (seq, path) in &turns {
        let content = match std::fs::read_to_string(path) {
            Ok(c) => c,
            Err(_) => continue,
        };

        let meta = match egt_core::transcript::parse_frontmatter(&content) {
            Ok(m) => m,
            Err(_) => continue,
        };

        let frontmatter = match egt_core::transcript::split_frontmatter(&content) {
            Ok((yaml, _)) => serde_yaml::from_str::<serde_json::Value>(yaml)
                .unwrap_or(serde_json::Value::Null),
            Err(_) => serde_json::Value::Null,
        };

        let body = match egt_core::transcript::split_frontmatter(&content) {
            Ok((_, b)) => b.to_string(),
            Err(_) => String::new(),
        };

        let role = meta.role.unwrap_or_else(|| "unknown".to_string());
        let filename = path
            .file_name()
            .and_then(|n| n.to_str())
            .unwrap_or_default()
            .to_string();

        result.push(TurnData {
            seq: *seq,
            role,
            frontmatter,
            body,
            filename,
        });
    }

    result
}
