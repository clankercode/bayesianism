//! WebSocket protocol v1 message types.
//!
//! All messages are JSON with a `type` field discriminator.
//! Unknown types must be silently ignored by both sides.

use serde::{Deserialize, Serialize};

/// Server-to-client WebSocket message.
#[derive(Debug, Clone, Serialize)]
#[serde(tag = "type", rename_all = "snake_case")]
pub enum WsMessage {
    /// Sent immediately on WebSocket connect.
    Hello {
        protocol_version: String,
        server_version: String,
        shortcode: String,
        school: String,
    },

    /// Full run configuration (RUN-CONFIG.env as key-value map).
    #[serde(rename = "run.config")]
    RunConfig {
        config: serde_json::Value,
    },

    /// Current RESULT.json content (null fields if run is still active).
    #[serde(rename = "run.result")]
    RunResult {
        result: serde_json::Value,
    },

    /// Agent liveness, stall timers, restart counts.
    #[serde(rename = "run.status")]
    RunStatus {
        expected_role: Option<String>,
        current_seq: u32,
        failures: serde_json::Value,
        running: bool,
    },

    /// A complete transcript turn (backfill or canonical replacement after streaming).
    #[serde(rename = "turn.full")]
    TurnFull {
        seq: u32,
        role: String,
        frontmatter: serde_json::Value,
        body: String,
        filename: String,
    },

    /// Start of a streaming turn.
    #[serde(rename = "turn.stream.start")]
    TurnStreamStart {
        role: String,
        seq: u32,
        agent_name: String,
    },

    /// Streaming output/thinking chunk.
    #[serde(rename = "turn.stream.chunk")]
    TurnStreamChunk {
        seq: u32,
        content: String,
        chunk_type: String,
    },

    /// Streaming tool call.
    #[serde(rename = "turn.stream.tool_call")]
    TurnStreamToolCall {
        seq: u32,
        tool_name: String,
        tool_input: serde_json::Value,
    },

    /// Streaming tool result.
    #[serde(rename = "turn.stream.tool_result")]
    TurnStreamToolResult {
        seq: u32,
        tool_name: String,
        output: String,
        is_error: bool,
    },

    /// End of a streaming turn.
    #[serde(rename = "turn.stream.end")]
    TurnStreamEnd {
        seq: u32,
    },

    /// A log line from an agent process.
    #[serde(rename = "log.line")]
    LogLine {
        role: String,
        line: String,
        timestamp: String,
    },

    /// Supervisor took an action.
    #[serde(rename = "supervisor.action")]
    SupervisorAction {
        action_type: String,
        role: String,
        message: String,
    },

    /// Periodic supervisor health snapshot.
    #[serde(rename = "supervisor.health")]
    SupervisorHealth {
        expected_role: Option<String>,
        current_seq: u32,
        failures: serde_json::Value,
        uptime_secs: u64,
    },
}

/// Client-to-server message.
#[derive(Debug, Clone, Deserialize)]
#[serde(tag = "type", rename_all = "snake_case")]
pub enum ClientMessage {
    /// Subscribe/unsubscribe to event categories.
    Subscribe {
        #[serde(default = "default_true")]
        turns: bool,
        #[serde(default = "default_true")]
        logs: bool,
        #[serde(default = "default_true")]
        stream: bool,
        #[serde(default = "default_true")]
        supervisor: bool,
    },
}

fn default_true() -> bool {
    true
}

/// Subscription filter state for a connected client.
#[derive(Debug, Clone)]
pub struct Subscription {
    pub turns: bool,
    pub logs: bool,
    pub stream: bool,
    pub supervisor: bool,
}

impl Default for Subscription {
    fn default() -> Self {
        Self {
            turns: true,
            logs: true,
            stream: true,
            supervisor: true,
        }
    }
}

impl Subscription {
    /// Check if a message should be sent based on current subscription.
    pub fn should_send(&self, msg: &WsMessage) -> bool {
        match msg {
            WsMessage::Hello { .. }
            | WsMessage::RunConfig { .. }
            | WsMessage::RunResult { .. }
            | WsMessage::RunStatus { .. } => true, // always send

            WsMessage::TurnFull { .. } => self.turns,

            WsMessage::TurnStreamStart { .. }
            | WsMessage::TurnStreamChunk { .. }
            | WsMessage::TurnStreamToolCall { .. }
            | WsMessage::TurnStreamToolResult { .. }
            | WsMessage::TurnStreamEnd { .. } => self.stream,

            WsMessage::LogLine { .. } => self.logs,

            WsMessage::SupervisorAction { .. }
            | WsMessage::SupervisorHealth { .. } => self.supervisor,
        }
    }
}

#[cfg(test)]
mod tests {
    use super::*;

    #[test]
    fn hello_serializes_with_type_tag() {
        let msg = WsMessage::Hello {
            protocol_version: "1".to_string(),
            server_version: "0.1.0".to_string(),
            shortcode: "bay-zzz-001".to_string(),
            school: "bayesianism".to_string(),
        };
        let json = serde_json::to_value(&msg).unwrap();
        assert_eq!(json["type"], "hello");
        assert_eq!(json["protocol_version"], "1");
        assert_eq!(json["shortcode"], "bay-zzz-001");
    }

    #[test]
    fn turn_full_serializes_with_dotted_type() {
        let msg = WsMessage::TurnFull {
            seq: 3,
            role: "defender".to_string(),
            frontmatter: serde_json::json!({"turn": 3}),
            body: "# Hello".to_string(),
            filename: "003-epistgame-bayesianism.md".to_string(),
        };
        let json = serde_json::to_value(&msg).unwrap();
        assert_eq!(json["type"], "turn.full");
        assert_eq!(json["seq"], 3);
    }

    #[test]
    fn run_config_uses_dotted_type() {
        let msg = WsMessage::RunConfig {
            config: serde_json::json!({"SCHOOL": "bayesianism"}),
        };
        let json = serde_json::to_value(&msg).unwrap();
        assert_eq!(json["type"], "run.config");
    }

    #[test]
    fn subscribe_deserializes() {
        let json = r#"{"type":"subscribe","turns":true,"logs":false,"stream":true,"supervisor":false}"#;
        let msg: ClientMessage = serde_json::from_str(json).unwrap();
        match msg {
            ClientMessage::Subscribe { turns, logs, stream, supervisor } => {
                assert!(turns);
                assert!(!logs);
                assert!(stream);
                assert!(!supervisor);
            }
        }
    }

    #[test]
    fn subscribe_defaults_to_true() {
        let json = r#"{"type":"subscribe"}"#;
        let msg: ClientMessage = serde_json::from_str(json).unwrap();
        match msg {
            ClientMessage::Subscribe { turns, logs, stream, supervisor } => {
                assert!(turns);
                assert!(logs);
                assert!(stream);
                assert!(supervisor);
            }
        }
    }

    #[test]
    fn subscription_filters_correctly() {
        let sub = Subscription {
            turns: true,
            logs: false,
            stream: false,
            supervisor: true,
        };

        // Always sent
        assert!(sub.should_send(&WsMessage::Hello {
            protocol_version: "1".into(),
            server_version: "0.1.0".into(),
            shortcode: "x".into(),
            school: "x".into(),
        }));

        // Turns: allowed
        assert!(sub.should_send(&WsMessage::TurnFull {
            seq: 1, role: "d".into(),
            frontmatter: serde_json::Value::Null,
            body: "".into(), filename: "".into(),
        }));

        // Logs: filtered
        assert!(!sub.should_send(&WsMessage::LogLine {
            role: "d".into(), line: "x".into(), timestamp: "".into(),
        }));

        // Stream: filtered
        assert!(!sub.should_send(&WsMessage::TurnStreamChunk {
            seq: 1, content: "x".into(), chunk_type: "output".into(),
        }));

        // Supervisor: allowed
        assert!(sub.should_send(&WsMessage::SupervisorAction {
            action_type: "x".into(), role: "x".into(), message: "x".into(),
        }));
    }
}
