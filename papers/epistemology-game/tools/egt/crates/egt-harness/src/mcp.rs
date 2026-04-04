//! MCP (Model Context Protocol) client integration.
//!
//! Connects to remote MCP servers (e.g., ZAI's web-search-prime and
//! web-reader) and wraps their tools as rig `Tool` impls so the
//! harness agent can use them.

use anyhow::Result;
use rig::completion::ToolDefinition;
use rig::tool::Tool;
use rmcp::model::{CallToolRequestParams, Tool as McpToolDef};
use rmcp::service::RunningService;
use rmcp::transport::StreamableHttpClientTransport;
use rmcp::{RoleClient, ServiceExt};
use serde::{Deserialize, Serialize};
use std::sync::Arc;
use tokio::sync::Mutex;

/// A connected MCP client that holds the running service.
pub struct McpClient {
    service: Arc<Mutex<RunningService<RoleClient, ()>>>,
    tools: Vec<McpToolDef>,
    server_name: String,
}

/// Configuration for connecting to an MCP server.
#[derive(Debug, Clone)]
pub struct McpServerConfig {
    /// Display name for this server.
    pub name: String,
    /// URL of the MCP server endpoint.
    pub url: String,
    /// Bearer token for authorization.
    pub bearer_token: Option<String>,
}

impl McpClient {
    /// Connect to a remote MCP server via HTTP/SSE transport.
    pub async fn connect(config: &McpServerConfig) -> Result<Self> {
        use rmcp::transport::streamable_http_client::StreamableHttpClientTransportConfig;

        let mut transport_config = StreamableHttpClientTransportConfig::with_uri(&*config.url);
        if let Some(token) = &config.bearer_token {
            transport_config = transport_config.auth_header(token.clone());
        }

        let transport = StreamableHttpClientTransport::from_config(transport_config);

        let service = ()
            .serve(transport)
            .await
            .map_err(|e| anyhow::anyhow!("Failed to connect to MCP server '{}': {}", config.name, e))?;

        let tools = service
            .list_all_tools()
            .await
            .map_err(|e| anyhow::anyhow!("Failed to list tools from '{}': {}", config.name, e))?;

        eprintln!(
            "egt mcp: connected to '{}' ({} tools: {})",
            config.name,
            tools.len(),
            tools
                .iter()
                .map(|t| t.name.as_ref())
                .collect::<Vec<_>>()
                .join(", ")
        );

        Ok(Self {
            service: Arc::new(Mutex::new(service)),
            tools,
            server_name: config.name.clone(),
        })
    }

    /// Create rig Tool wrappers for all tools exposed by this MCP server.
    pub fn into_rig_tools(self) -> Vec<McpToolWrapper> {
        let service = self.service;
        self.tools
            .into_iter()
            .map(|tool_def| McpToolWrapper {
                service: Arc::clone(&service),
                name: tool_def.name.to_string(),
                description: tool_def
                    .description
                    .as_deref()
                    .unwrap_or("")
                    .to_string(),
                input_schema: serde_json::Value::Object(
                    tool_def.input_schema.as_ref().clone(),
                ),
                server_name: self.server_name.clone(),
            })
            .collect()
    }
}

/// Connect to the default ZAI MCP servers (web-search-prime + web-reader).
///
/// Reads the bearer token from the `ZAI_MCP_API_KEY` env var.
pub async fn connect_zai_mcp() -> Result<Vec<McpToolWrapper>> {
    let token = std::env::var("ZAI_MCP_API_KEY").map_err(|_| {
        anyhow::anyhow!("ZAI_MCP_API_KEY not set in environment (needed for MCP web search)")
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
            Ok(client) => {
                all_tools.extend(client.into_rig_tools());
            }
            Err(e) => {
                eprintln!("egt mcp: warning: failed to connect to '{}': {}", config.name, e);
            }
        }
    }

    Ok(all_tools)
}

// ── McpToolWrapper: bridges MCP tools into rig's Tool trait ────────

/// Wraps a single MCP tool as a rig `Tool` implementation.
#[derive(Clone)]
pub struct McpToolWrapper {
    service: Arc<Mutex<RunningService<RoleClient, ()>>>,
    name: String,
    description: String,
    input_schema: serde_json::Value,
    server_name: String,
}

/// Error type for MCP tool calls.
#[derive(Debug, thiserror::Error)]
pub enum McpToolError {
    #[error("MCP call failed: {0}")]
    CallFailed(String),
}

/// Args are just a raw JSON object — we pass them through to MCP.
#[derive(Debug, Deserialize)]
pub struct McpToolArgs(serde_json::Value);

/// Output is the stringified content from the MCP response.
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
        eprintln!("  [tool] mcp/{}: {}", self.server_name, self.name);
        let arguments = args.0.as_object().cloned();

        let params = CallToolRequestParams::new(self.name.clone())
            .with_arguments(arguments.unwrap_or_default());

        let service = self.service.lock().await;
        let result = service
            .call_tool(params)
            .await
            .map_err(|e| McpToolError::CallFailed(format!("{}: {}", self.server_name, e)))?;

        // Concatenate all content items into a string
        let mut output = String::new();
        for content in &result.content {
            output.push_str(&format!("{:?}\n", content));
        }

        if result.is_error.unwrap_or(false) {
            return Err(McpToolError::CallFailed(output));
        }

        Ok(McpToolOutput(output))
    }
}
