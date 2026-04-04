//! WebSocket upgrade handler and broadcast relay.

use std::sync::Arc;

use axum::extract::ws::{Message, WebSocket};
use axum::extract::{State, WebSocketUpgrade};
use axum::response::IntoResponse;
use futures_util::{SinkExt, StreamExt};
use tokio::sync::broadcast;
use tracing::{debug, warn};

use crate::protocol::{ClientMessage, Subscription};
use crate::AppState;

/// HTTP upgrade handler for `/ws/v1`.
pub async fn ws_handler(
    ws: WebSocketUpgrade,
    State(state): State<Arc<AppState>>,
) -> impl IntoResponse {
    ws.on_upgrade(move |socket| handle_socket(socket, state))
}

async fn handle_socket(socket: WebSocket, state: Arc<AppState>) {
    let (mut ws_tx, mut ws_rx) = socket.split();
    let mut subscription = Subscription::default();

    // Send snapshot on connect
    let snapshot = state.build_snapshot().await;
    for msg in snapshot {
        let text = match serde_json::to_string(&msg) {
            Ok(t) => t,
            Err(e) => {
                warn!("Failed to serialize snapshot message: {}", e);
                continue;
            }
        };
        if send_text(&mut ws_tx, text).await.is_err() {
            return;
        }
    }

    // Subscribe to broadcast
    let mut rx = state.broadcast.subscribe();

    loop {
        tokio::select! {
            // Broadcast message from server
            result = rx.recv() => {
                match result {
                    Ok(msg) => {
                        if subscription.should_send(&msg) {
                            let text = match serde_json::to_string(&msg) {
                                Ok(t) => t,
                                Err(_) => continue,
                            };
                            if send_text(&mut ws_tx, text).await.is_err() {
                                break;
                            }
                        }
                    }
                    Err(broadcast::error::RecvError::Lagged(n)) => {
                        debug!("WS client lagged by {} messages", n);
                    }
                    Err(broadcast::error::RecvError::Closed) => break,
                }
            }
            // Message from client
            msg = ws_rx.next() => {
                match msg {
                    Some(Ok(Message::Text(text))) => {
                        if let Ok(client_msg) = serde_json::from_str::<ClientMessage>(&text) {
                            match client_msg {
                                ClientMessage::Subscribe { turns, logs, stream, supervisor } => {
                                    subscription.turns = turns;
                                    subscription.logs = logs;
                                    subscription.stream = stream;
                                    subscription.supervisor = supervisor;
                                }
                            }
                        }
                    }
                    Some(Ok(Message::Close(_))) | None => break,
                    _ => {}
                }
            }
        }
    }
}

async fn send_text(
    tx: &mut futures_util::stream::SplitSink<WebSocket, Message>,
    text: String,
) -> Result<(), ()> {
    tx.send(Message::Text(text.into())).await.map_err(|_| ())
}
