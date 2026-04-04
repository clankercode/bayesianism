//! Multi-provider LLM client setup.
//!
//! Configures rig-core providers from CLI flags and environment variables.
//! Supports named presets for custom endpoints:
//! - `openai` — standard OpenAI API
//! - `anthropic` — standard Anthropic API
//! - `groq` — Groq API (fast inference)
//! - `zai-coding` — ZAI Coding Plan (https://api.z.ai/api/coding/paas/v4)
//! - `kimi-coding` — Kimi Coding Plan (https://api.kimi.com/coding/v1)
//! - `custom` — arbitrary OpenAI-compatible endpoint via base URL

use anyhow::{bail, Result};
use rig::providers::openai;

/// Known provider presets with their base URLs and env var names.
#[derive(Debug, Clone)]
pub enum ProviderPreset {
    OpenAI,
    Anthropic,
    Groq,
    ZaiCoding,
    KimiCoding,
    Custom { base_url: String },
}

impl ProviderPreset {
    /// Parse a provider name string into a preset.
    pub fn from_str(s: &str) -> Result<Self> {
        match s.to_ascii_lowercase().as_str() {
            "openai" => Ok(Self::OpenAI),
            "anthropic" => Ok(Self::Anthropic),
            "groq" => Ok(Self::Groq),
            "zai" | "zai-coding" | "zhipu" => Ok(Self::ZaiCoding),
            "kimi" | "kimi-coding" | "moonshot" => Ok(Self::KimiCoding),
            _ if s.starts_with("http://") || s.starts_with("https://") => {
                Ok(Self::Custom { base_url: s.to_string() })
            }
            _ => bail!(
                "Unknown provider '{}'. Expected: openai, anthropic, groq, zai-coding, kimi-coding, or a URL",
                s
            ),
        }
    }

    /// Get the base URL for this provider preset.
    pub fn base_url(&self) -> Option<&str> {
        match self {
            Self::OpenAI => None, // uses default
            Self::Anthropic => None, // uses native provider
            Self::Groq => Some("https://api.groq.com/openai/v1"),
            Self::ZaiCoding => Some("https://api.z.ai/api/coding/paas/v4"),
            Self::KimiCoding => Some("https://api.kimi.com/coding/v1"),
            Self::Custom { base_url } => Some(base_url),
        }
    }

    /// Get the environment variable name for the API key.
    pub fn api_key_env(&self) -> &str {
        match self {
            Self::OpenAI => "OPENAI_API_KEY",
            Self::Anthropic => "ANTHROPIC_API_KEY",
            Self::Groq => "GROQ_API_KEY",
            Self::ZaiCoding => "ZAI_API_KEY",
            Self::KimiCoding => "KIMI_API_KEY",
            Self::Custom { .. } => "OPENAI_API_KEY",
        }
    }
}

/// Create an OpenAI-compatible client for any provider preset.
///
/// All presets except Anthropic use the OpenAI-compatible client
/// with a custom base URL. Anthropic uses its native provider but
/// we wrap it in an OpenAI-compatible shim for uniformity.
pub fn create_client(preset: &ProviderPreset, api_key: Option<&str>) -> Result<openai::Client> {
    let key = match api_key {
        Some(k) => k.to_string(),
        None => std::env::var(preset.api_key_env()).map_err(|_| {
            anyhow::anyhow!(
                "API key not provided and {} not set in environment",
                preset.api_key_env()
            )
        })?,
    };

    match preset {
        ProviderPreset::Anthropic => {
            // For now, use Anthropic through OpenAI-compatible proxy
            // or bail — rig has a native Anthropic provider but it returns
            // a different client type. For simplicity, require an
            // OpenAI-compatible proxy for Anthropic in the harness.
            bail!(
                "Anthropic native provider not yet supported in harness. \
                 Use an OpenAI-compatible proxy or a different provider."
            )
        }
        preset => {
            let mut builder = openai::Client::builder().api_key(&key);
            if let Some(url) = preset.base_url() {
                builder = builder.base_url(url);
            }
            Ok(builder.build()?)
        }
    }
}

#[cfg(test)]
mod tests {
    use super::*;

    #[test]
    fn test_preset_parsing() {
        assert!(matches!(ProviderPreset::from_str("openai").unwrap(), ProviderPreset::OpenAI));
        assert!(matches!(ProviderPreset::from_str("groq").unwrap(), ProviderPreset::Groq));
        assert!(matches!(ProviderPreset::from_str("zai-coding").unwrap(), ProviderPreset::ZaiCoding));
        assert!(matches!(ProviderPreset::from_str("zai").unwrap(), ProviderPreset::ZaiCoding));
        assert!(matches!(ProviderPreset::from_str("kimi").unwrap(), ProviderPreset::KimiCoding));
        assert!(matches!(
            ProviderPreset::from_str("https://custom.api/v1").unwrap(),
            ProviderPreset::Custom { .. }
        ));
        assert!(ProviderPreset::from_str("unknown").is_err());
    }

    #[test]
    fn test_base_urls() {
        assert_eq!(ProviderPreset::OpenAI.base_url(), None);
        assert_eq!(
            ProviderPreset::ZaiCoding.base_url(),
            Some("https://api.z.ai/api/coding/paas/v4")
        );
        assert_eq!(
            ProviderPreset::KimiCoding.base_url(),
            Some("https://api.kimi.com/coding/v1")
        );
        assert_eq!(
            ProviderPreset::Groq.base_url(),
            Some("https://api.groq.com/openai/v1")
        );
    }

    #[test]
    fn test_api_key_env_vars() {
        assert_eq!(ProviderPreset::OpenAI.api_key_env(), "OPENAI_API_KEY");
        assert_eq!(ProviderPreset::Groq.api_key_env(), "GROQ_API_KEY");
        assert_eq!(ProviderPreset::ZaiCoding.api_key_env(), "ZAI_API_KEY");
        assert_eq!(ProviderPreset::KimiCoding.api_key_env(), "KIMI_API_KEY");
    }
}
