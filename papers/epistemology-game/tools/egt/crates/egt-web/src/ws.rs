use std::sync::Arc;

use axum::extract::ws::{Message, WebSocket, WebSocketUpgrade};
use axum::extract::State;
use axum::response::IntoResponse;

use crate::protocol::ClientMessage;
use crate::{AppState, ServerMode};

pub async fn ws_handler(
    ws: WebSocketUpgrade,
    State(state): State<Arc<AppState>>,
) -> impl IntoResponse {
    ws.on_upgrade(move |socket| handle_socket(socket, state))
}

async fn handle_socket(mut socket: WebSocket, state: Arc<AppState>) {
    // Send initial snapshot
    let snapshot = state.snapshot.read().await;
    let hello = snapshot.to_string();
    drop(snapshot);

    if socket.send(Message::Text(hello.into())).await.is_err() {
        return;
    }

    // Send any buffered supervisor events
    let events = state.supervisor_events.read().await;
    for event in events.iter() {
        if socket.send(Message::Text(event.clone().into())).await.is_err() {
            return;
        }
    }
    drop(events);

    // Subscribe to broadcast channel
    let mut rx = state.broadcast.subscribe();

    loop {
        tokio::select! {
            // Receive broadcast messages from server
            Ok(msg) = rx.recv() => {
                if socket.send(Message::Text(msg.into())).await.is_err() {
                    break;
                }
            }
            // Receive messages from client
            Some(Ok(msg)) = socket.recv() => {
                match msg {
                    Message::Text(text) => {
                        handle_client_message(&state, &text).await;
                    }
                    Message::Close(_) => break,
                    _ => {}
                }
            }
            else => break,
        }
    }
}

async fn handle_client_message(state: &Arc<AppState>, text: &str) {
    let msg: ClientMessage = match serde_json::from_str(text) {
        Ok(m) => m,
        Err(_) => return,
    };

    match msg {
        ClientMessage::RunKill { reason } => {
            if state.mode == ServerMode::Replay {
                let result = serde_json::json!({
                    "type": "command.result",
                    "command": "run.kill",
                    "success": false,
                    "message": "Cannot kill in replay mode"
                });
                let _ = state.broadcast.send(result.to_string());
                return;
            }

            let reason = reason.unwrap_or_else(|| "killed from web UI".to_string());

            // Signal the supervisor to kill
            let _ = state.kill_requested.send(Some(reason.clone()));

            // Also do the kill directly
            let kill_result =
                egt_core::kill::kill_run_processes(&state.run_dir, &state.shortcode);

            let turns = egt_core::transcript::scan_turns(&state.run_dir, &state.school);
            let last_seq = turns.last().map(|(s, _)| *s).unwrap_or(0);
            let _ = egt_core::kill::write_force_end_turn(
                &state.run_dir,
                &state.school,
                &state.shortcode,
                &reason,
                last_seq,
            );

            let success = kill_result.is_ok();
            let result = serde_json::json!({
                "type": "command.result",
                "command": "run.kill",
                "success": success,
                "message": if success { format!("Run killed: {}", reason) } else { "Kill failed".to_string() }
            });
            let _ = state.broadcast.send(result.to_string());
        }
    }
}
