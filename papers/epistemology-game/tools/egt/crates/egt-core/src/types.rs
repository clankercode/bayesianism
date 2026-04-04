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
