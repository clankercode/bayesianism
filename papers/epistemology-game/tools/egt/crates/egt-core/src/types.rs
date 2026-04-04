//! Core types for the epistemology game tool.

use serde::{Deserialize, Serialize};
use std::collections::HashMap;
use std::fmt;

/// Role in an epistemology game dialogue.
#[derive(Debug, Clone, Copy, PartialEq, Eq, Hash, Serialize, Deserialize)]
#[serde(rename_all = "lowercase")]
pub enum Role {
    Defender,
    Challenger,
    Referee,
}

impl fmt::Display for Role {
    fn fmt(&self, f: &mut fmt::Formatter<'_>) -> fmt::Result {
        match self {
            Role::Defender => write!(f, "defender"),
            Role::Challenger => write!(f, "challenger"),
            Role::Referee => write!(f, "referee"),
        }
    }
}

/// Metadata extracted from a turn file's YAML frontmatter.
///
/// Most fields are optional because not all frontmatter fields
/// are present in every turn file. Uses `#[serde(flatten)]` to
/// silently absorb any extra fields that don't match a named field.
#[derive(Debug, Clone, Default, Serialize, Deserialize)]
pub struct TurnMeta {
    /// Sequence number (always present).
    /// Accepts both "seq" and "turn" from YAML frontmatter.
    #[serde(alias = "turn")]
    pub seq: u32,
    /// The role that authored this turn.
    pub role: Option<String>,
    /// Turn type (e.g., "opening", "rebuttal", "verdict").
    /// Named with underscore to avoid the `type` keyword.
    #[serde(rename = "type")]
    pub type_: Option<String>,
    /// Result status (e.g., "in-progress", "recorded").
    pub result_status: Option<String>,
    /// Who currently has control.
    pub control: Option<String>,
    /// Which role goes next.
    pub next_role: Option<String>,
    /// Whether a referee ruling was requested.
    /// Accepts both string ("true") and bool (true) from YAML.
    #[serde(default, deserialize_with = "deserialize_string_or_bool")]
    pub referee_requested: Option<String>,
}

fn deserialize_string_or_bool<'de, D>(deserializer: D) -> Result<Option<String>, D::Error>
where
    D: serde::Deserializer<'de>,
{
    use serde::de;

    struct StringOrBool;

    impl<'de> de::Visitor<'de> for StringOrBool {
        type Value = Option<String>;

        fn expecting(&self, formatter: &mut fmt::Formatter) -> fmt::Result {
            formatter.write_str("a string, boolean, or null")
        }

        fn visit_str<E: de::Error>(self, v: &str) -> Result<Self::Value, E> {
            Ok(Some(v.to_string()))
        }

        fn visit_string<E: de::Error>(self, v: String) -> Result<Self::Value, E> {
            Ok(Some(v))
        }

        fn visit_bool<E: de::Error>(self, v: bool) -> Result<Self::Value, E> {
            Ok(Some(v.to_string()))
        }

        fn visit_none<E: de::Error>(self) -> Result<Self::Value, E> {
            Ok(None)
        }

        fn visit_unit<E: de::Error>(self) -> Result<Self::Value, E> {
            Ok(None)
        }

        fn visit_some<D2: serde::Deserializer<'de>>(self, deserializer: D2) -> Result<Self::Value, D2::Error> {
            deserializer.deserialize_any(StringOrBool)
        }
    }

    deserializer.deserialize_any(StringOrBool)
}

/// Full metadata from a turn file's YAML frontmatter.
///
/// Contains all 18 canonical fields that appear in turn files.
/// Unlike [`TurnMeta`] (which captures only the subset needed for
/// sequencing and control flow), this struct captures every field
/// for use in analysis, export, and summary commands.
#[derive(Debug, Clone, Default, Serialize, Deserialize)]
pub struct FullTurnMeta {
    /// Run shortcode (e.g., "bay-zzz-001").
    #[serde(default)]
    pub shortcode: Option<String>,
    /// Sequence number.
    /// Accepts both "seq" and "turn" from YAML frontmatter.
    #[serde(alias = "turn", default)]
    pub seq: u32,
    /// ISO-8601 timestamp of when the turn was created.
    #[serde(default)]
    pub timestamp: Option<String>,
    /// The role that authored this turn (e.g., "defender", "challenger", "referee").
    #[serde(default)]
    pub role: Option<String>,
    /// Agent name (e.g., "Ambrose", "Brynn").
    #[serde(default)]
    pub agent: Option<String>,
    /// Launcher used for the speaker (e.g., "opencode", "claude").
    #[serde(default)]
    pub speaker_launcher: Option<String>,
    /// Model identifier for the speaker (e.g., "zai-coding-plan/glm-5-turbo").
    #[serde(default)]
    pub speaker_model: Option<String>,
    /// School of thought being debated (e.g., "bayesianism").
    #[serde(default)]
    pub school: Option<String>,
    /// Turn type (e.g., "opening", "rebuttal", "verdict", "accept-end").
    #[serde(rename = "type", default)]
    pub type_: Option<String>,
    /// Sequence number of the turn this is replying to.
    #[serde(default)]
    pub replying_to: Option<u32>,
    /// Brief summary line for the turn.
    #[serde(default)]
    pub active_line: Option<String>,
    /// Who currently has control (e.g., "agents", "human").
    #[serde(default)]
    pub control: Option<String>,
    /// Which role goes next (e.g., "challenger", "defender", "none").
    #[serde(default)]
    pub next_role: Option<String>,
    /// Name of the next speaker, if known.
    #[serde(default)]
    pub next_speaker: Option<String>,
    /// Whether a referee ruling was requested.
    /// Accepts both string ("true") and bool (true) from YAML.
    #[serde(default, deserialize_with = "deserialize_string_or_bool")]
    pub referee_requested: Option<String>,
    /// Current dispute status (e.g., "none", "pending").
    #[serde(default)]
    pub dispute_status: Option<String>,
    /// Result status (e.g., "running", "ended", "recorded").
    #[serde(default)]
    pub result_status: Option<String>,
    /// Any additional frontmatter fields not captured above.
    #[serde(flatten)]
    pub extra: HashMap<String, serde_yaml::Value>,
}

/// Configuration parsed from a run's `RUN-CONFIG.env` file.
#[derive(Debug, Clone)]
pub struct RunConfig {
    /// Raw key-value pairs from the config file.
    pub entries: HashMap<String, String>,
}

impl RunConfig {
    /// Get the school slug from the config.
    pub fn school(&self) -> Option<&str> {
        self.entries.get("SCHOOL").map(|s| s.as_str())
    }

    /// Get an arbitrary config value by key.
    pub fn get(&self, key: &str) -> Option<&str> {
        self.entries.get(key).map(|s| s.as_str())
    }
}

/// Output mode for wait commands.
#[derive(Debug, Clone, Copy, PartialEq, Eq)]
pub enum OutputMode {
    /// Full path to the file.
    Path,
    /// Just the sequence number.
    Seq,
    /// Just the filename (no directory).
    Basename,
    /// JSON object with path, seq, basename, and timing.
    Json,
}
