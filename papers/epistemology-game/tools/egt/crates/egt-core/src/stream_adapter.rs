//! Stream adapters for translating CLI agent JSON output into a common format.
//!
//! When CLI agents (Claude Code, OpenCode, Kimi) are launched with JSON output
//! flags, they emit JSONL on stdout. These adapters translate those events into
//! the `.stream` JSONL format used by the web monitor.

use serde::{Deserialize, Serialize};

/// A normalized stream event in our internal format.
#[derive(Debug, Clone, Serialize, Deserialize)]
pub struct StreamEvent {
    /// Event type: start, chunk, tool_call, tool_result, end, meta, log
    #[serde(rename = "type")]
    pub type_: String,
    /// Role producing this event (defender, challenger, referee)
    #[serde(skip_serializing_if = "Option::is_none")]
    pub role: Option<String>,
    /// Text content (for chunk events)
    #[serde(skip_serializing_if = "Option::is_none")]
    pub text: Option<String>,
    /// Tool name (for tool_call events)
    #[serde(skip_serializing_if = "Option::is_none")]
    pub tool: Option<String>,
    /// Tool input (for tool_call events)
    #[serde(skip_serializing_if = "Option::is_none")]
    pub input: Option<String>,
    /// Tool output (for tool_result events)
    #[serde(skip_serializing_if = "Option::is_none")]
    pub output: Option<String>,
    /// Whether this is thinking/reasoning content
    #[serde(skip_serializing_if = "Option::is_none")]
    pub thinking: Option<bool>,
    /// Token usage metadata
    #[serde(skip_serializing_if = "Option::is_none")]
    pub usage: Option<UsageInfo>,
    /// Timestamp
    #[serde(skip_serializing_if = "Option::is_none")]
    pub timestamp: Option<String>,
}

#[derive(Debug, Clone, Serialize, Deserialize)]
pub struct UsageInfo {
    pub input_tokens: Option<u64>,
    pub output_tokens: Option<u64>,
    pub cache_read_tokens: Option<u64>,
}

/// Trait for adapting CLI agent JSON output to our stream format.
pub trait StreamAdapter: Send {
    /// Process one line of JSON from the agent's stdout.
    /// Returns zero or more stream events.
    fn process_line(&mut self, line: &str) -> Vec<StreamEvent>;

    /// Called when the agent process exits.
    /// Returns any final events (e.g., end event with usage stats).
    fn finish(&mut self) -> Vec<StreamEvent>;
}

/// Adapter for Claude Code `--output-format stream-json` output.
pub struct ClaudeAdapter {
    role: String,
    started: bool,
}

impl ClaudeAdapter {
    pub fn new(role: &str) -> Self {
        Self {
            role: role.to_string(),
            started: false,
        }
    }
}

impl StreamAdapter for ClaudeAdapter {
    fn process_line(&mut self, line: &str) -> Vec<StreamEvent> {
        let mut events = Vec::new();

        let val: serde_json::Value = match serde_json::from_str(line) {
            Ok(v) => v,
            Err(_) => {
                // Not valid JSON — emit as log line
                events.push(StreamEvent {
                    type_: "log".to_string(),
                    role: Some(self.role.clone()),
                    text: Some(line.to_string()),
                    tool: None,
                    input: None,
                    output: None,
                    thinking: None,
                    usage: None,
                    timestamp: None,
                });
                return events;
            }
        };

        if !self.started {
            self.started = true;
            events.push(StreamEvent {
                type_: "start".to_string(),
                role: Some(self.role.clone()),
                text: None,
                tool: None,
                input: None,
                output: None,
                thinking: None,
                usage: None,
                timestamp: Some(chrono::Utc::now().to_rfc3339()),
            });
        }

        // Claude Code stream-json format:
        // {"type": "assistant", "message": {"content": [{"type": "text", "text": "..."}]}}
        // {"type": "result", "result": {"usage": {...}}}
        let msg_type = val.get("type").and_then(|t| t.as_str()).unwrap_or("");

        match msg_type {
            "assistant" => {
                if let Some(content) = val
                    .get("message")
                    .and_then(|m| m.get("content"))
                    .and_then(|c| c.as_array())
                {
                    for block in content {
                        let block_type =
                            block.get("type").and_then(|t| t.as_str()).unwrap_or("");
                        match block_type {
                            "text" => {
                                if let Some(text) =
                                    block.get("text").and_then(|t| t.as_str())
                                {
                                    events.push(StreamEvent {
                                        type_: "chunk".to_string(),
                                        role: Some(self.role.clone()),
                                        text: Some(text.to_string()),
                                        thinking: Some(false),
                                        tool: None,
                                        input: None,
                                        output: None,
                                        usage: None,
                                        timestamp: None,
                                    });
                                }
                            }
                            "thinking" => {
                                if let Some(text) =
                                    block.get("thinking").and_then(|t| t.as_str())
                                {
                                    events.push(StreamEvent {
                                        type_: "chunk".to_string(),
                                        role: Some(self.role.clone()),
                                        text: Some(text.to_string()),
                                        thinking: Some(true),
                                        tool: None,
                                        input: None,
                                        output: None,
                                        usage: None,
                                        timestamp: None,
                                    });
                                }
                            }
                            "tool_use" => {
                                let tool_name = block
                                    .get("name")
                                    .and_then(|n| n.as_str())
                                    .unwrap_or("unknown");
                                let input =
                                    block.get("input").map(|i| i.to_string());
                                events.push(StreamEvent {
                                    type_: "tool_call".to_string(),
                                    role: Some(self.role.clone()),
                                    tool: Some(tool_name.to_string()),
                                    input,
                                    text: None,
                                    output: None,
                                    thinking: None,
                                    usage: None,
                                    timestamp: None,
                                });
                            }
                            "tool_result" => {
                                let output =
                                    block.get("content").map(|c| c.to_string());
                                events.push(StreamEvent {
                                    type_: "tool_result".to_string(),
                                    role: Some(self.role.clone()),
                                    output,
                                    text: None,
                                    tool: None,
                                    input: None,
                                    thinking: None,
                                    usage: None,
                                    timestamp: None,
                                });
                            }
                            _ => {}
                        }
                    }
                }
            }
            "result" => {
                if let Some(usage) =
                    val.get("result").and_then(|r| r.get("usage"))
                {
                    events.push(StreamEvent {
                        type_: "meta".to_string(),
                        role: Some(self.role.clone()),
                        usage: Some(UsageInfo {
                            input_tokens: usage
                                .get("input_tokens")
                                .and_then(|v| v.as_u64()),
                            output_tokens: usage
                                .get("output_tokens")
                                .and_then(|v| v.as_u64()),
                            cache_read_tokens: usage
                                .get("cache_read_input_tokens")
                                .and_then(|v| v.as_u64()),
                        }),
                        text: None,
                        tool: None,
                        input: None,
                        output: None,
                        thinking: None,
                        timestamp: None,
                    });
                }
            }
            _ => {
                // Unknown event type — pass through as log
                events.push(StreamEvent {
                    type_: "log".to_string(),
                    role: Some(self.role.clone()),
                    text: Some(line.to_string()),
                    tool: None,
                    input: None,
                    output: None,
                    thinking: None,
                    usage: None,
                    timestamp: None,
                });
            }
        }

        events
    }

    fn finish(&mut self) -> Vec<StreamEvent> {
        vec![StreamEvent {
            type_: "end".to_string(),
            role: Some(self.role.clone()),
            text: None,
            tool: None,
            input: None,
            output: None,
            thinking: None,
            usage: None,
            timestamp: Some(chrono::Utc::now().to_rfc3339()),
        }]
    }
}

/// Adapter for OpenCode `--format json` output.
pub struct OpenCodeAdapter {
    role: String,
    started: bool,
}

impl OpenCodeAdapter {
    pub fn new(role: &str) -> Self {
        Self {
            role: role.to_string(),
            started: false,
        }
    }
}

impl StreamAdapter for OpenCodeAdapter {
    fn process_line(&mut self, line: &str) -> Vec<StreamEvent> {
        let mut events = Vec::new();
        let val: serde_json::Value = match serde_json::from_str(line) {
            Ok(v) => v,
            Err(_) => {
                events.push(StreamEvent {
                    type_: "log".to_string(),
                    role: Some(self.role.clone()),
                    text: Some(line.to_string()),
                    tool: None,
                    input: None,
                    output: None,
                    thinking: None,
                    usage: None,
                    timestamp: None,
                });
                return events;
            }
        };

        if !self.started {
            self.started = true;
            events.push(StreamEvent {
                type_: "start".to_string(),
                role: Some(self.role.clone()),
                text: None,
                tool: None,
                input: None,
                output: None,
                thinking: None,
                usage: None,
                timestamp: Some(chrono::Utc::now().to_rfc3339()),
            });
        }

        // OpenCode format — extract what we can from the JSON
        let msg_type = val.get("type").and_then(|t| t.as_str()).unwrap_or("");
        match msg_type {
            "message" | "text" => {
                if let Some(text) = val
                    .get("text")
                    .or(val.get("content"))
                    .and_then(|t| t.as_str())
                {
                    events.push(StreamEvent {
                        type_: "chunk".to_string(),
                        role: Some(self.role.clone()),
                        text: Some(text.to_string()),
                        thinking: Some(false),
                        tool: None,
                        input: None,
                        output: None,
                        usage: None,
                        timestamp: None,
                    });
                }
            }
            "tool_call" | "tool_use" => {
                let tool = val
                    .get("name")
                    .or(val.get("tool"))
                    .and_then(|n| n.as_str())
                    .map(String::from);
                let input = val
                    .get("input")
                    .or(val.get("arguments"))
                    .map(|i| i.to_string());
                events.push(StreamEvent {
                    type_: "tool_call".to_string(),
                    role: Some(self.role.clone()),
                    tool,
                    input,
                    text: None,
                    output: None,
                    thinking: None,
                    usage: None,
                    timestamp: None,
                });
            }
            _ => {
                events.push(StreamEvent {
                    type_: "log".to_string(),
                    role: Some(self.role.clone()),
                    text: Some(line.to_string()),
                    tool: None,
                    input: None,
                    output: None,
                    thinking: None,
                    usage: None,
                    timestamp: None,
                });
            }
        }
        events
    }

    fn finish(&mut self) -> Vec<StreamEvent> {
        vec![StreamEvent {
            type_: "end".to_string(),
            role: Some(self.role.clone()),
            text: None,
            tool: None,
            input: None,
            output: None,
            thinking: None,
            usage: None,
            timestamp: Some(chrono::Utc::now().to_rfc3339()),
        }]
    }
}

/// Adapter for Kimi JSON output (similar to Claude Code format).
pub struct KimiAdapter {
    inner: ClaudeAdapter,
}

impl KimiAdapter {
    pub fn new(role: &str) -> Self {
        Self {
            inner: ClaudeAdapter::new(role),
        }
    }
}

impl StreamAdapter for KimiAdapter {
    fn process_line(&mut self, line: &str) -> Vec<StreamEvent> {
        self.inner.process_line(line)
    }
    fn finish(&mut self) -> Vec<StreamEvent> {
        self.inner.finish()
    }
}

/// Passthrough adapter for agents without structured JSON output (e.g., Codex).
/// Emits each line as a log event.
pub struct PassthroughAdapter {
    role: String,
}

impl PassthroughAdapter {
    pub fn new(role: &str) -> Self {
        Self {
            role: role.to_string(),
        }
    }
}

impl StreamAdapter for PassthroughAdapter {
    fn process_line(&mut self, line: &str) -> Vec<StreamEvent> {
        vec![StreamEvent {
            type_: "log".to_string(),
            role: Some(self.role.clone()),
            text: Some(line.to_string()),
            tool: None,
            input: None,
            output: None,
            thinking: None,
            usage: None,
            timestamp: None,
        }]
    }
    fn finish(&mut self) -> Vec<StreamEvent> {
        Vec::new()
    }
}

/// Select the right adapter based on launcher kind.
pub fn adapter_for_launcher(launcher: &str, role: &str) -> Box<dyn StreamAdapter> {
    match launcher {
        "claude" => Box::new(ClaudeAdapter::new(role)),
        "opencode" => Box::new(OpenCodeAdapter::new(role)),
        "kimi" => Box::new(KimiAdapter::new(role)),
        _ => Box::new(PassthroughAdapter::new(role)),
    }
}
