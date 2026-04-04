//! Model shorthand registry.
//!
//! Maps short aliases to full provider/model identifiers.
//! Use `resolve_model()` to expand a shorthand to (provider, model).

/// A resolved model specification.
pub struct ModelSpec {
    /// Provider preset name.
    pub provider: &'static str,
    /// Full model identifier.
    pub model: &'static str,
    /// Human-readable description.
    pub description: &'static str,
}

/// Known model shorthands.
///
/// | Shorthand | Provider | Model | Description |
/// |-----------|----------|-------|-------------|
/// | `glm5t` | zai-anthropic | glm-5-turbo | ZAI GLM-5 Turbo (fast, cheap) |
/// | `glm51` | zai-anthropic | glm-5.1 | ZAI GLM-5.1 (capable) |
/// | `glm5` | zai-anthropic | glm-5 | ZAI GLM-5 (base) |
/// | `glm47` | zai-anthropic | glm-4.7 | ZAI GLM-4.7 (Sonnet-tier, coding plan) |
/// | `glm45` | zai-anthropic | glm-4.5 | ZAI GLM-4.5 (Haiku-tier, coding plan) |
/// | `glm45a` | zai-anthropic | glm-4.5-air | ZAI GLM-4.5 Air (lightest) |
/// | `kimi` | kimi-coding | kimi-for-coding | Kimi For Coding |
/// | `moonshot` | moonshot | kimi-k2.5 | Moonshot Kimi K2.5 |
/// | `k2t` | moonshot | kimi-k2-turbo-preview | Moonshot Kimi K2 Turbo |
/// | `gpt54` | openai | gpt-5.4 | OpenAI GPT-5.4 |
/// | `gpt5m` | openai | gpt-5-mini | OpenAI GPT-5 Mini |
/// | `opus` | anthropic | claude-opus-4-6 | Anthropic Claude Opus 4.6 |
/// | `sonnet` | anthropic | claude-sonnet-4-6 | Anthropic Claude Sonnet 4.6 |
/// | `haiku` | anthropic | claude-haiku-4-5-20251001 | Anthropic Claude Haiku 4.5 |
static KNOWN_MODELS: &[(&str, ModelSpec)] = &[
    // ZAI models (via Anthropic-compatible endpoint)
    (
        "glm5t",
        ModelSpec {
            provider: "zai-anthropic",
            model: "glm-5-turbo",
            description: "ZAI GLM-5 Turbo (fast, cheap)",
        },
    ),
    (
        "glm51",
        ModelSpec {
            provider: "zai-anthropic",
            model: "glm-5.1",
            description: "ZAI GLM-5.1 (capable)",
        },
    ),
    (
        "glm5",
        ModelSpec {
            provider: "zai-anthropic",
            model: "glm-5",
            description: "ZAI GLM-5",
        },
    ),
    (
        "glm47",
        ModelSpec {
            provider: "zai-anthropic",
            model: "glm-4.7",
            description: "ZAI GLM-4.7 (Sonnet-tier, coding plan)",
        },
    ),
    (
        "glm46",
        ModelSpec {
            provider: "zai-anthropic",
            model: "glm-4.6",
            description: "ZAI GLM-4.6 (coding plan)",
        },
    ),
    (
        "glm45",
        ModelSpec {
            provider: "zai-anthropic",
            model: "glm-4.5",
            description: "ZAI GLM-4.5 (Haiku-tier, coding plan)",
        },
    ),
    (
        "glm45a",
        ModelSpec {
            provider: "zai-anthropic",
            model: "glm-4.5-air",
            description: "ZAI GLM-4.5 Air (lightest, coding plan)",
        },
    ),
    // Kimi Coding
    (
        "kimi",
        ModelSpec {
            provider: "kimi-coding",
            model: "kimi-for-coding",
            description: "Kimi For Coding",
        },
    ),
    // Moonshot Open Platform
    (
        "moonshot",
        ModelSpec {
            provider: "moonshot",
            model: "kimi-k2.5",
            description: "Moonshot Kimi K2.5",
        },
    ),
    (
        "k2",
        ModelSpec {
            provider: "moonshot",
            model: "kimi-k2.5",
            description: "Moonshot Kimi K2.5",
        },
    ),
    (
        "k2t",
        ModelSpec {
            provider: "moonshot",
            model: "kimi-k2-turbo-preview",
            description: "Moonshot Kimi K2 Turbo",
        },
    ),
    (
        "kimit",
        ModelSpec {
            provider: "moonshot",
            model: "kimi-k2-turbo-preview",
            description: "Moonshot Kimi K2 Turbo",
        },
    ),
    // OpenAI
    (
        "gpt54",
        ModelSpec {
            provider: "openai",
            model: "gpt-5.4",
            description: "OpenAI GPT-5.4",
        },
    ),
    (
        "gpt5m",
        ModelSpec {
            provider: "openai",
            model: "gpt-5-mini",
            description: "OpenAI GPT-5 Mini",
        },
    ),
    // Anthropic
    (
        "opus",
        ModelSpec {
            provider: "anthropic",
            model: "claude-opus-4-6",
            description: "Anthropic Claude Opus 4.6",
        },
    ),
    (
        "opus46",
        ModelSpec {
            provider: "anthropic",
            model: "claude-opus-4-6",
            description: "Anthropic Claude Opus 4.6",
        },
    ),
    (
        "sonnet",
        ModelSpec {
            provider: "anthropic",
            model: "claude-sonnet-4-6",
            description: "Anthropic Claude Sonnet 4.6",
        },
    ),
    (
        "sonnet46",
        ModelSpec {
            provider: "anthropic",
            model: "claude-sonnet-4-6",
            description: "Anthropic Claude Sonnet 4.6",
        },
    ),
    (
        "haiku",
        ModelSpec {
            provider: "anthropic",
            model: "claude-haiku-4-5-20251001",
            description: "Anthropic Claude Haiku 4.5",
        },
    ),
    // Groq
    (
        "groq120",
        ModelSpec {
            provider: "groq",
            model: "openai/gpt-oss-120b",
            description: "GPT-OSS 120B via Groq (fast inference)",
        },
    ),
];

/// Resolve a model shorthand to (provider, model).
///
/// If the input is a known shorthand, returns the mapped provider and model.
/// If it contains a `/`, treats it as `provider/model`.
/// Otherwise returns None (caller should use it as a raw model name).
pub fn resolve_model(input: &str) -> Option<(&'static str, &'static str)> {
    let lower = input.to_ascii_lowercase();

    // Check known shorthands
    for (alias, spec) in KNOWN_MODELS {
        if lower == *alias {
            return Some((spec.provider, spec.model));
        }
    }

    None
}

/// List all known model shorthands (for help text).
pub fn list_models() -> Vec<(&'static str, &'static str, &'static str, &'static str)> {
    KNOWN_MODELS
        .iter()
        .map(|(alias, spec)| (*alias, spec.provider, spec.model, spec.description))
        .collect()
}

#[cfg(test)]
mod tests {
    use super::*;

    #[test]
    fn test_resolve_known() {
        let (p, m) = resolve_model("glm5t").unwrap();
        assert_eq!(p, "zai-anthropic");
        assert_eq!(m, "glm-5-turbo");

        let (p, m) = resolve_model("opus").unwrap();
        assert_eq!(p, "anthropic");
        assert_eq!(m, "claude-opus-4-6");

        let (p, m) = resolve_model("kimi").unwrap();
        assert_eq!(p, "kimi-coding");
        assert_eq!(m, "kimi-for-coding");

        let (p, m) = resolve_model("moonshot").unwrap();
        assert_eq!(p, "moonshot");
        assert_eq!(m, "kimi-k2.5");
    }

    #[test]
    fn test_resolve_case_insensitive() {
        let (p, m) = resolve_model("GLM5T").unwrap();
        assert_eq!(p, "zai-anthropic");
        assert_eq!(m, "glm-5-turbo");
    }

    #[test]
    fn test_resolve_unknown() {
        assert!(resolve_model("unknown-model").is_none());
    }
}
