use serde::{Deserialize, Serialize};

/// Messages sent from server to client.
#[derive(Debug, Clone, Serialize, Deserialize)]
#[serde(tag = "type")]
pub enum ServerMessage {
    #[serde(rename = "hello")]
    Hello(serde_json::Value),

    #[serde(rename = "turn.new")]
    TurnNew {
        seq: u32,
        role: Option<String>,
        turn_type: Option<String>,
        active_line: Option<String>,
    },

    #[serde(rename = "run.status")]
    RunStatus {
        status: String,
        detail: Option<String>,
    },

    #[serde(rename = "supervisor.action")]
    SupervisorAction {
        action: String,
        detail: Option<String>,
        timestamp: String,
    },

    #[serde(rename = "command.result")]
    CommandResult {
        command: String,
        success: bool,
        message: String,
    },
}

/// Messages sent from client to server.
#[derive(Debug, Clone, Serialize, Deserialize)]
#[serde(tag = "type")]
pub enum ClientMessage {
    #[serde(rename = "run.kill")]
    RunKill { reason: Option<String> },
}
