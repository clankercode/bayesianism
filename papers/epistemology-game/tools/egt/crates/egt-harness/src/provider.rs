//! Multi-provider LLM client setup.
//!
//! Configures rig-core providers from CLI flags and environment variables.
//! Supports named presets for custom endpoints:
//! - `openai` — standard OpenAI API (Chat Completions)
//! - `anthropic` — standard Anthropic API
//! - `groq` — Groq API (fast inference, OpenAI-compatible)
//! - `zai-coding` — ZAI Coding Plan, OpenAI-compatible (api.z.ai/api/coding/paas/v4)
//! - `zai-anthropic` — ZAI Coding Plan, Anthropic-compatible (api.z.ai/api/anthropic)
//! - `kimi-coding` — Kimi Code Anthropic-compatible API (api.kimi.com/coding/)
//! - `moonshot` — Moonshot Open Platform OpenAI-compatible API (api.moonshot.ai/v1)
//! - `custom` — arbitrary OpenAI-compatible endpoint via base URL

use anyhow::{bail, Result};
use rig::providers::{anthropic, openai};

/// Known provider presets with their base URLs and env var names.
#[derive(Debug, Clone)]
pub enum ProviderPreset {
    OpenAI,
    Anthropic,
    Groq,
    ZaiCoding,
    ZaiAnthropic,
    KimiCoding,
    Moonshot,
    Custom { base_url: String },
}

/// Whether the preset speaks the OpenAI or Anthropic wire protocol.
#[derive(Debug, Clone, Copy, PartialEq, Eq)]
pub enum WireProtocol {
    OpenAI,
    Anthropic,
}

impl ProviderPreset {
    /// Parse a provider name string into a preset.
    pub fn from_str(s: &str) -> Result<Self> {
        match s.to_ascii_lowercase().as_str() {
            "openai" => Ok(Self::OpenAI),
            "anthropic" => Ok(Self::Anthropic),
            "groq" => Ok(Self::Groq),
            "zai" | "zai-coding" | "zai-openai" | "zhipu" => Ok(Self::ZaiCoding),
            "zai-anthropic" | "zai-claude" => Ok(Self::ZaiAnthropic),
            "kimi" | "kimi-coding" => Ok(Self::KimiCoding),
            "moonshot" => Ok(Self::Moonshot),
            _ if s.starts_with("http://") || s.starts_with("https://") => {
                Ok(Self::Custom {
                    base_url: s.to_string(),
                })
            }
            _ => bail!(
                "Unknown provider '{}'. Expected: openai, anthropic, groq, \
                 zai-coding, zai-anthropic, kimi-coding, moonshot, or a URL",
                s
            ),
        }
    }

    /// Get the base URL for this provider preset.
    pub fn base_url(&self) -> Option<&str> {
        match self {
            Self::OpenAI => None, // uses default
            Self::Anthropic => None, // uses default (api.anthropic.com)
            Self::Groq => Some("https://api.groq.com/openai/v1"),
            Self::ZaiCoding => Some("https://api.z.ai/api/coding/paas/v4"),
            Self::ZaiAnthropic => Some("https://api.z.ai/api/anthropic"),
            Self::KimiCoding => Some("https://api.kimi.com/coding/"),
            Self::Moonshot => Some("https://api.moonshot.ai/v1"),
            Self::Custom { base_url } => Some(base_url),
        }
    }

    /// Get the environment variable name for the API key.
    pub fn api_key_env(&self) -> &str {
        match self {
            Self::OpenAI => "OPENAI_API_KEY",
            Self::Anthropic => "ANTHROPIC_API_KEY",
            Self::Groq => "GROQ_API_KEY",
            Self::ZaiCoding | Self::ZaiAnthropic => "ZAI_API_KEY",
            Self::KimiCoding => "KIMI_CODING_API_KEY",
            Self::Moonshot => "MOONSHOT_API_KEY",
            Self::Custom { .. } => "OPENAI_API_KEY",
        }
    }

    /// Which wire protocol this provider uses.
    pub fn wire_protocol(&self) -> WireProtocol {
        match self {
            Self::Anthropic | Self::ZaiAnthropic | Self::KimiCoding => WireProtocol::Anthropic,
            _ => WireProtocol::OpenAI,
        }
    }
}

/// Resolve the API key from the argument or environment.
pub fn resolve_api_key(preset: &ProviderPreset, api_key: Option<&str>) -> Result<String> {
    match api_key {
        Some(k) => Ok(k.to_string()),
        None => std::env::var(preset.api_key_env()).map_err(|_| {
            anyhow::anyhow!(
                "API key not provided and {} not set in environment",
                preset.api_key_env()
            )
        }),
    }
}

/// Create an OpenAI-compatible completions client.
///
/// Uses the Chat Completions API (not the newer Responses API) since
/// non-OpenAI endpoints only support the chat completions format.
pub fn create_openai_client(
    preset: &ProviderPreset,
    api_key: &str,
) -> Result<openai::CompletionsClient> {
    let mut builder = openai::CompletionsClient::builder().api_key(api_key);
    if let Some(url) = preset.base_url() {
        builder = builder.base_url(url);
    }
    Ok(builder.build()?)
}

/// Create an Anthropic-compatible client.
///
/// Works for both standard Anthropic API and ZAI's Anthropic-compatible
/// endpoint (api.z.ai/api/anthropic).
pub fn create_anthropic_client(
    preset: &ProviderPreset,
    api_key: &str,
) -> Result<anthropic::Client> {
    let mut builder = anthropic::Client::builder().api_key(api_key);
    if let Some(url) = preset.base_url() {
        builder = builder.base_url(url);
    }
    Ok(builder.build()?)
}

/// Response from a chat completion, including usage metrics.
pub struct ChatResponse {
    /// The agent's text response.
    pub text: String,
    /// Token usage for this completion (aggregated across all turns).
    pub usage: rig::completion::request::Usage,
}

/// Wrapper that erases the concrete client type.
///
/// This allows agent_loop to work with any provider without being
/// generic over the client type.
pub enum AnyClient {
    OpenAI(openai::CompletionsClient),
    Anthropic(anthropic::Client),
}

impl AnyClient {
    /// Create from a preset and optional API key.
    pub fn from_preset(preset: &ProviderPreset, api_key: Option<&str>) -> Result<Self> {
        let key = resolve_api_key(preset, api_key)?;
        match preset.wire_protocol() {
            WireProtocol::OpenAI => Ok(Self::OpenAI(create_openai_client(preset, &key)?)),
            WireProtocol::Anthropic => {
                Ok(Self::Anthropic(create_anthropic_client(preset, &key)?))
            }
        }
    }

    /// Build an agent and run a chat completion with extended details.
    ///
    /// Returns both the response text and token usage for metrics.
    /// Since rig's `Chat` trait is not object-safe, we dispatch to the
    /// concrete agent type here rather than returning a trait object.
    pub async fn chat(
        &self,
        model: &str,
        preamble: &str,
        tools: Vec<Box<dyn rig::tool::ToolDyn>>,
        prompt: &str,
        history: Vec<rig::completion::message::Message>,
        max_rounds: usize,
    ) -> Result<ChatResponse> {
        use rig::agent::PromptResponse;
        use rig::client::CompletionClient;
        use rig::completion::Prompt;

        match self {
            Self::OpenAI(client) => {
                let agent = client
                    .agent(model)
                    .preamble(preamble)
                    .max_tokens(4096)
                    .default_max_turns(max_rounds.max(1))
                    .tools(tools)
                    .build();
                let resp: PromptResponse = agent
                    .prompt(prompt)
                    .with_history(history)
                    .extended_details()
                    .await
                    .map_err(|e| anyhow::anyhow!("Agent execution failed: {}", e))?;
                Ok(ChatResponse {
                    text: resp.output,
                    usage: resp.usage,
                })
            }
            Self::Anthropic(client) => {
                let agent = client
                    .agent(model)
                    .preamble(preamble)
                    .max_tokens(4096)
                    .default_max_turns(max_rounds.max(1))
                    .tools(tools)
                    .build();
                let resp: PromptResponse = agent
                    .prompt(prompt)
                    .with_history(history)
                    .extended_details()
                    .await
                    .map_err(|e| anyhow::anyhow!("Agent execution failed: {}", e))?;
                Ok(ChatResponse {
                    text: resp.output,
                    usage: resp.usage,
                })
            }
        }
    }
}

#[cfg(test)]
mod tests {
    use super::*;

    #[test]
    fn test_preset_parsing() {
        assert!(matches!(
            ProviderPreset::from_str("openai").unwrap(),
            ProviderPreset::OpenAI
        ));
        assert!(matches!(
            ProviderPreset::from_str("anthropic").unwrap(),
            ProviderPreset::Anthropic
        ));
        assert!(matches!(
            ProviderPreset::from_str("groq").unwrap(),
            ProviderPreset::Groq
        ));
        assert!(matches!(
            ProviderPreset::from_str("zai-coding").unwrap(),
            ProviderPreset::ZaiCoding
        ));
        assert!(matches!(
            ProviderPreset::from_str("zai").unwrap(),
            ProviderPreset::ZaiCoding
        ));
        assert!(matches!(
            ProviderPreset::from_str("zai-anthropic").unwrap(),
            ProviderPreset::ZaiAnthropic
        ));
        assert!(matches!(
            ProviderPreset::from_str("kimi").unwrap(),
            ProviderPreset::KimiCoding
        ));
        assert!(matches!(
            ProviderPreset::from_str("moonshot").unwrap(),
            ProviderPreset::Moonshot
        ));
        assert!(matches!(
            ProviderPreset::from_str("https://custom.api/v1").unwrap(),
            ProviderPreset::Custom { .. }
        ));
        assert!(ProviderPreset::from_str("unknown").is_err());
    }

    #[test]
    fn test_base_urls() {
        assert_eq!(ProviderPreset::OpenAI.base_url(), None);
        assert_eq!(ProviderPreset::Anthropic.base_url(), None);
        assert_eq!(
            ProviderPreset::ZaiCoding.base_url(),
            Some("https://api.z.ai/api/coding/paas/v4")
        );
        assert_eq!(
            ProviderPreset::ZaiAnthropic.base_url(),
            Some("https://api.z.ai/api/anthropic")
        );
        assert_eq!(
            ProviderPreset::KimiCoding.base_url(),
            Some("https://api.kimi.com/coding/")
        );
        assert_eq!(
            ProviderPreset::Moonshot.base_url(),
            Some("https://api.moonshot.ai/v1")
        );
        assert_eq!(
            ProviderPreset::Groq.base_url(),
            Some("https://api.groq.com/openai/v1")
        );
    }

    #[test]
    fn test_api_key_env_vars() {
        assert_eq!(ProviderPreset::OpenAI.api_key_env(), "OPENAI_API_KEY");
        assert_eq!(ProviderPreset::Anthropic.api_key_env(), "ANTHROPIC_API_KEY");
        assert_eq!(ProviderPreset::Groq.api_key_env(), "GROQ_API_KEY");
        assert_eq!(ProviderPreset::ZaiCoding.api_key_env(), "ZAI_API_KEY");
        assert_eq!(ProviderPreset::ZaiAnthropic.api_key_env(), "ZAI_API_KEY");
        assert_eq!(
            ProviderPreset::KimiCoding.api_key_env(),
            "KIMI_CODING_API_KEY"
        );
        assert_eq!(ProviderPreset::Moonshot.api_key_env(), "MOONSHOT_API_KEY");
    }

    #[test]
    fn test_wire_protocol() {
        assert_eq!(ProviderPreset::OpenAI.wire_protocol(), WireProtocol::OpenAI);
        assert_eq!(
            ProviderPreset::Anthropic.wire_protocol(),
            WireProtocol::Anthropic
        );
        assert_eq!(
            ProviderPreset::ZaiAnthropic.wire_protocol(),
            WireProtocol::Anthropic
        );
        assert_eq!(
            ProviderPreset::KimiCoding.wire_protocol(),
            WireProtocol::Anthropic
        );
        assert_eq!(ProviderPreset::Groq.wire_protocol(), WireProtocol::OpenAI);
        assert_eq!(
            ProviderPreset::ZaiCoding.wire_protocol(),
            WireProtocol::OpenAI
        );
    }
}
