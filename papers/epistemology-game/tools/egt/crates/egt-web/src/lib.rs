pub mod assets;
pub mod persistence;
pub mod protocol;
pub mod ws;

use std::path::{Path, PathBuf};
use std::sync::Arc;
use tokio::sync::{broadcast, watch, RwLock};

use persistence::EventLogger;

/// Server operating mode.
#[derive(Debug, Clone, Copy, PartialEq, Eq)]
pub enum ServerMode {
    Live,
    Replay,
}

/// Shared application state.
pub struct AppState {
    pub run_dir: PathBuf,
    pub shortcode: String,
    pub school: String,
    pub mode: ServerMode,
    pub broadcast: broadcast::Sender<String>,
    pub event_logger: Option<EventLogger>,
    pub kill_requested: watch::Sender<Option<String>>,
    pub snapshot: RwLock<serde_json::Value>,
    pub supervisor_events: RwLock<Vec<String>>,
}

impl AppState {
    /// Broadcast a message to all WS clients and optionally log it.
    pub async fn log_and_broadcast(&self, msg: &str) {
        if let Some(ref logger) = self.event_logger {
            logger.log(msg);
        }
        let _ = self.broadcast.send(msg.to_string());
    }

    /// Push a supervisor action event to all connected clients.
    pub fn push_action(&self, action: &str, role: &str, detail: &str) {
        let msg = serde_json::json!({
            "type": "supervisor.action",
            "action": action,
            "role": role,
            "detail": detail,
            "timestamp": chrono::Utc::now().to_rfc3339(),
        });
        let msg_str = msg.to_string();
        if let Some(ref logger) = self.event_logger {
            logger.log(&msg_str);
        }
        // Buffer for reconnecting clients
        if let Ok(mut events) = self.supervisor_events.try_write() {
            events.push(msg_str.clone());
            if events.len() > 200 {
                events.remove(0);
            }
        }
        let _ = self.broadcast.send(msg_str);
    }

    /// Push a health/status snapshot to all connected clients.
    pub async fn push_health(&self) {
        let snapshot = build_snapshot(&self.run_dir, &self.shortcode, &self.school, self.mode);
        *self.snapshot.write().await = snapshot.clone();
        let msg = serde_json::json!({
            "type": "run.status",
            "status": "update",
            "snapshot": snapshot,
        });
        let _ = self.broadcast.send(msg.to_string());
    }

    /// Update supervisor state tracking.
    pub async fn update_supervisor(
        &self,
        _expected_role: Option<String>,
        _current_seq: u32,
        _failures: serde_json::Value,
        _running: bool,
        _uptime_secs: u64,
    ) {
        // State is tracked via push_action/push_health; this is a no-op hook
        // for future structured supervisor state if needed.
    }
}

/// Build a snapshot of the current run state from the filesystem.
pub fn build_snapshot(
    run_dir: &Path,
    shortcode: &str,
    school: &str,
    mode: ServerMode,
) -> serde_json::Value {
    // Read RUN-CONFIG.env
    let config = egt_core::config::read_run_config(run_dir);

    // Read turns
    let turns = egt_core::transcript::scan_turns(run_dir, school);
    let mut turn_list = Vec::new();
    for (_seq, path) in &turns {
        if let Ok((meta, body)) = egt_core::transcript::parse_full_turn(path) {
            turn_list.push(serde_json::json!({
                "seq": meta.seq,
                "role": meta.role,
                "type": meta.type_,
                "active_line": meta.active_line,
                "agent": meta.agent,
                "control": meta.control,
                "next_role": meta.next_role,
                "result_status": meta.result_status,
                "referee_requested": meta.referee_requested,
                "word_count": body.split_whitespace().count(),
            }));
        }
    }

    // Read RESULT.json if exists
    let result = std::fs::read_to_string(run_dir.join("RESULT.json"))
        .ok()
        .and_then(|s| serde_json::from_str::<serde_json::Value>(&s).ok());

    // Build config from RunConfig
    let config_json = config.as_ref().map(|c| {
        serde_json::json!({
            "shortcode": c.get("SHORTCODE"),
            "school": c.get("SCHOOL"),
            "defender_name": c.get("DEFENDER_NAME"),
            "defender_launcher": c.get("DEFENDER_LAUNCHER"),
            "defender_model": c.get("DEFENDER_MODEL"),
            "challenger_name": c.get("CHALLENGER_NAME"),
            "challenger_launcher": c.get("CHALLENGER_LAUNCHER"),
            "challenger_model": c.get("CHALLENGER_MODEL"),
            "referee_enabled": c.get("REFEREE_ENABLED"),
            "referee_name": c.get("REFEREE_NAME"),
            "referee_launcher": c.get("REFEREE_LAUNCHER"),
            "referee_model": c.get("REFEREE_MODEL"),
        })
    });

    serde_json::json!({
        "type": "hello",
        "version": "1",
        "mode": format!("{:?}", mode).to_lowercase(),
        "shortcode": shortcode,
        "school": school,
        "config": config_json,
        "turns": turn_list,
        "result": result,
        "turn_count": turns.len(),
    })
}

/// Start the web server for a run directory, returning (AppState, actual_port).
///
/// This is the convenience entry point used by `egt supervise`.
pub async fn start_server(
    run_dir: &std::path::Path,
    port: u16,
    shortcode: &str,
    school: &str,
) -> anyhow::Result<(Arc<AppState>, u16)> {
    let snapshot = build_snapshot(run_dir, shortcode, school, ServerMode::Live);
    let (broadcast_tx, _) = broadcast::channel(256);
    let (kill_tx, _) = watch::channel(None);

    let logs_dir = run_dir.join("logs");
    std::fs::create_dir_all(&logs_dir).ok();
    let event_logger = EventLogger::new(logs_dir.join("ws-events.jsonl")).ok();

    let state = Arc::new(AppState {
        run_dir: run_dir.to_path_buf(),
        shortcode: shortcode.to_string(),
        school: school.to_string(),
        mode: ServerMode::Live,
        broadcast: broadcast_tx,
        event_logger,
        kill_requested: kill_tx,
        snapshot: RwLock::new(snapshot),
        supervisor_events: RwLock::new(Vec::new()),
    });

    let actual_port = start_server_with_state(state.clone(), port).await?;
    Ok((state, actual_port))
}

/// Start the web server with a pre-built AppState, returning the actual bound port.
pub async fn start_server_with_state(state: Arc<AppState>, port: u16) -> anyhow::Result<u16> {
    use axum::{routing::get, Router};

    let app = Router::new()
        .route("/", get(assets::serve_index))
        .route("/style.css", get(assets::serve_css))
        .route("/app.js", get(assets::serve_js))
        .route("/health", get(health))
        .route("/ws/v1", get(ws::ws_handler))
        .with_state(state);

    let listener = tokio::net::TcpListener::bind(format!("0.0.0.0:{}", port)).await?;
    let actual_port = listener.local_addr()?.port();

    tokio::spawn(async move {
        axum::serve(listener, app).await.ok();
    });

    Ok(actual_port)
}

async fn health() -> &'static str {
    "ok"
}
