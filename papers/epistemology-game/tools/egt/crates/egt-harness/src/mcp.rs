//! MCP (Model Context Protocol) client integration.
//!
//! Connects to remote MCP servers (e.g., ZAI's web-search-prime and
//! web-reader) and wraps their tools as rig `Tool` impls so the
//! harness agent can use them.
//!
//! Uses a minimal direct HTTP client instead of rmcp's worker-based
//! transport, which has compatibility issues with ZAI's SSE responses.

use anyhow::Result;
use rig::completion::ToolDefinition;
use rig::tool::Tool;
use serde::{Deserialize, Serialize};
use std::sync::Arc;
use tokio::sync::Mutex;

/// A minimal MCP client that speaks the protocol directly over HTTP.
#[derive(Debug)]
pub struct McpClient {
    http: reqwest::Client,
    url: String,
    session_id: Option<String>,
    server_name: String,
    bearer_token: Option<String>,
}

/// Configuration for connecting to an MCP server.
#[derive(Debug, Clone)]
pub struct McpServerConfig {
    pub name: String,
    pub url: String,
    pub bearer_token: Option<String>,
}

#[derive(Debug, Deserialize)]
struct JsonRpcResponse {
    #[allow(dead_code)]
    jsonrpc: String,
    #[allow(dead_code)]
    id: Option<serde_json::Value>,
    result: Option<serde_json::Value>,
    error: Option<serde_json::Value>,
}

#[derive(Debug, Deserialize)]
struct ToolsList {
    tools: Vec<McpToolInfo>,
}

#[derive(Debug, Clone, Deserialize)]
struct McpToolInfo {
    name: String,
    description: Option<String>,
    #[serde(rename = "inputSchema")]
    input_schema: serde_json::Value,
}

#[derive(Debug, Deserialize)]
struct ToolCallResult {
    content: Vec<ToolContent>,
    #[serde(rename = "isError")]
    is_error: Option<bool>,
}

#[derive(Debug, Deserialize)]
struct ToolContent {
    #[serde(rename = "type")]
    content_type: String,
    text: Option<String>,
}

impl McpClient {
    /// Connect to a remote MCP server, perform initialize handshake.
    pub async fn connect(config: &McpServerConfig) -> Result<Self> {
        let http = reqwest::Client::new();

        let mut client = Self {
            http,
            url: config.url.clone(),
            session_id: None,
            server_name: config.name.clone(),
            bearer_token: config.bearer_token.clone(),
        };

        // 1. Initialize
        let init_resp = client
            .post_raw(
                serde_json::json!({
                    "jsonrpc": "2.0",
                    "id": 1,
                    "method": "initialize",
                    "params": {
                        "protocolVersion": "2024-11-05",
                        "capabilities": {},
                        "clientInfo": {"name": "egt-harness", "version": "0.1.0"}
                    }
                }),
                true,
            )
            .await?;

        // Extract session ID from response headers
        if let Some(sid) = init_resp.session_id {
            client.session_id = Some(sid);
        }

        // 2. Send initialized notification
        client
            .post_raw(
                serde_json::json!({
                    "jsonrpc": "2.0",
                    "method": "notifications/initialized"
                }),
                false,
            )
            .await?;

        eprintln!("egt mcp: connected to '{}'", config.name);
        Ok(client)
    }

    /// List all tools from the MCP server.
    pub async fn list_tools(&self) -> Result<Vec<McpToolInfo>> {
        let resp = self
            .post_raw(
                serde_json::json!({
                    "jsonrpc": "2.0",
                    "id": 2,
                    "method": "tools/list",
                    "params": {}
                }),
                true,
            )
            .await?;

        let parsed: JsonRpcResponse = serde_json::from_value(resp.body)?;
        if let Some(err) = parsed.error {
            anyhow::bail!("MCP error listing tools: {:?}", err);
        }
        let tools_list: ToolsList =
            serde_json::from_value(parsed.result.unwrap_or_default())?;

        eprintln!(
            "egt mcp: '{}' has {} tools: {}",
            self.server_name,
            tools_list.tools.len(),
            tools_list.tools
                .iter()
                .map(|t| t.name.as_str())
                .collect::<Vec<_>>()
                .join(", ")
        );
        Ok(tools_list.tools)
    }

    /// Call a tool on the MCP server.
    pub async fn call_tool(
        &self,
        name: &str,
        arguments: serde_json::Value,
    ) -> Result<String> {
        let resp = self
            .post_raw(
                serde_json::json!({
                    "jsonrpc": "2.0",
                    "id": 3,
                    "method": "tools/call",
                    "params": {
                        "name": name,
                        "arguments": arguments
                    }
                }),
                true,
            )
            .await?;

        let parsed: JsonRpcResponse = serde_json::from_value(resp.body)?;
        if let Some(err) = parsed.error {
            anyhow::bail!("MCP tool call error: {:?}", err);
        }
        let result: ToolCallResult =
            serde_json::from_value(parsed.result.unwrap_or_default())?;

        if result.is_error.unwrap_or(false) {
            let err_text = result
                .content
                .iter()
                .filter_map(|c| c.text.as_deref())
                .collect::<Vec<_>>()
                .join("\n");
            anyhow::bail!("MCP tool error: {}", err_text);
        }

        Ok(result
            .content
            .iter()
            .filter_map(|c| c.text.as_deref())
            .collect::<Vec<_>>()
            .join("\n"))
    }

    /// Low-level POST to the MCP endpoint.
    async fn post_raw(
        &self,
        body: serde_json::Value,
        expect_response: bool,
    ) -> Result<McpRawResponse> {
        let mut req = self
            .http
            .post(&self.url)
            .header("Content-Type", "application/json")
            .header("Accept", "text/event-stream, application/json");

        if let Some(token) = &self.bearer_token {
            req = req.header("Authorization", format!("Bearer {}", token));
        }
        if let Some(sid) = &self.session_id {
            req = req.header("Mcp-Session-Id", sid);
        }

        let resp = req.json(&body).send().await?;
        let session_id = resp
            .headers()
            .get("Mcp-Session-Id")
            .and_then(|v| v.to_str().ok())
            .map(|s| s.to_string());

        let status = resp.status();
        let text = resp.text().await?;

        if !status.is_success() {
            anyhow::bail!("MCP HTTP {}: {}", status, &text[..text.len().min(200)]);
        }

        if !expect_response || text.trim().is_empty() {
            return Ok(McpRawResponse {
                session_id,
                body: serde_json::Value::Null,
            });
        }

        // Parse SSE format: look for "data:" lines
        let json_text = text
            .lines()
            .filter(|l| l.starts_with("data:"))
            .map(|l| l.strip_prefix("data:").unwrap().trim())
            .filter(|l| !l.is_empty())
            .last()
            .unwrap_or(&text);

        let body: serde_json::Value = serde_json::from_str(json_text)?;
        Ok(McpRawResponse { session_id, body })
    }

    /// Create rig Tool wrappers for all tools from this server.
    pub async fn into_rig_tools(self) -> Result<Vec<McpToolWrapper>> {
        let tools = self.list_tools().await?;
        let client = Arc::new(Mutex::new(self));

        Ok(tools
            .into_iter()
            .map(|info| McpToolWrapper {
                client: Arc::clone(&client),
                name: info.name,
                description: info.description.unwrap_or_default(),
                input_schema: info.input_schema,
            })
            .collect())
    }
}

struct McpRawResponse {
    session_id: Option<String>,
    body: serde_json::Value,
}

/// Connect to the default ZAI MCP servers (web-search-prime + web-reader).
pub async fn connect_zai_mcp() -> Result<Vec<McpToolWrapper>> {
    let token = std::env::var("ZAI_MCP_API_KEY").map_err(|_| {
        anyhow::anyhow!("ZAI_MCP_API_KEY not set (needed for MCP web search)")
    })?;

    let servers = vec![
        McpServerConfig {
            name: "web-search-prime".to_string(),
            url: "https://api.z.ai/api/mcp/web_search_prime/mcp".to_string(),
            bearer_token: Some(token.clone()),
        },
        McpServerConfig {
            name: "web-reader".to_string(),
            url: "https://api.z.ai/api/mcp/web_reader/mcp".to_string(),
            bearer_token: Some(token),
        },
    ];

    let mut all_tools = Vec::new();
    for config in &servers {
        match McpClient::connect(config).await {
            Ok(client) => match client.into_rig_tools().await {
                Ok(tools) => all_tools.extend(tools),
                Err(e) => eprintln!(
                    "egt mcp: warning: failed to list tools from '{}': {}",
                    config.name, e
                ),
            },
            Err(e) => {
                eprintln!(
                    "egt mcp: warning: failed to connect to '{}': {}",
                    config.name, e
                );
            }
        }
    }

    Ok(all_tools)
}

// ── McpToolWrapper: bridges MCP tools into rig's Tool trait ────────

#[derive(Clone)]
pub struct McpToolWrapper {
    client: Arc<Mutex<McpClient>>,
    name: String,
    description: String,
    input_schema: serde_json::Value,
}

#[derive(Debug, thiserror::Error)]
pub enum McpToolError {
    #[error("MCP call failed: {0}")]
    CallFailed(String),
}

#[derive(Debug, Deserialize)]
pub struct McpToolArgs(serde_json::Value);

#[derive(Debug, Serialize)]
pub struct McpToolOutput(String);

impl std::fmt::Display for McpToolOutput {
    fn fmt(&self, f: &mut std::fmt::Formatter<'_>) -> std::fmt::Result {
        write!(f, "{}", self.0)
    }
}

impl Tool for McpToolWrapper {
    const NAME: &'static str = "mcp_dynamic";
    type Error = McpToolError;
    type Args = McpToolArgs;
    type Output = McpToolOutput;

    fn name(&self) -> String {
        self.name.clone()
    }

    async fn definition(&self, _prompt: String) -> ToolDefinition {
        ToolDefinition {
            name: self.name.clone(),
            description: self.description.clone(),
            parameters: self.input_schema.clone(),
        }
    }

    async fn call(&self, args: Self::Args) -> Result<Self::Output, Self::Error> {
        eprintln!("  [tool] mcp/{}: {}", "zai", self.name);

        let client = self.client.lock().await;
        let result = client
            .call_tool(&self.name, args.0)
            .await
            .map_err(|e| McpToolError::CallFailed(e.to_string()))?;

        Ok(McpToolOutput(result))
    }
}
