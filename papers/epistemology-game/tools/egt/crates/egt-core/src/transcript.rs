//! Transcript parsing utilities.
//!
//! Functions for extracting sequence numbers from filenames,
//! parsing YAML frontmatter from turn files, and scanning
//! directories for turn files.

use std::fs;
use std::path::{Path, PathBuf};

use anyhow::{anyhow, Context, Result};

use crate::types::TurnMeta;

/// Extract a 3-digit sequence number from the start of a filename.
///
/// The filename must begin with exactly 3 digits (e.g., `"001-file.md"` yields `1`).
/// Returns `None` if the filename is too short or the prefix is not numeric.
pub fn extract_seq(filename: &str) -> Option<u32> {
    if filename.len() < 3 {
        return None;
    }
    let prefix = &filename[..3];
    prefix.parse::<u32>().ok()
}

/// Parse YAML frontmatter from a turn file's content.
///
/// Frontmatter is delimited by `---` markers at the start of the file:
///
/// ```text
/// ---
/// seq: 1
/// role: defender
/// type: opening
/// ---
/// # Turn content here...
/// ```
///
/// Returns a [`TurnMeta`] with fields populated from the YAML.
pub fn parse_frontmatter(content: &str) -> Result<TurnMeta> {
    let trimmed = content.trim_start();

    if !trimmed.starts_with("---") {
        return Err(anyhow!("No frontmatter found (file does not start with ---)"));
    }

    // Find the closing ---
    let after_first = &trimmed[3..];
    let closing = after_first
        .find("\n---")
        .ok_or_else(|| anyhow!("No closing --- found for frontmatter"))?;

    let yaml_str = &after_first[..closing].trim();

    let meta: TurnMeta =
        serde_yaml::from_str(yaml_str).context("Failed to parse frontmatter YAML")?;

    Ok(meta)
}

/// Scan a directory for turn files matching the given school, sorted by sequence number.
///
/// Turn files follow the naming convention `DDD-epistgame-<school>.md`
/// where `DDD` is a zero-padded 3-digit sequence number.
///
/// Returns a sorted list of `(sequence_number, file_path)` pairs.
pub fn scan_turns(dir: &Path, school: &str) -> Vec<(u32, PathBuf)> {
    let suffix = format!("-epistgame-{}.md", school);
    let mut turns = Vec::new();

    let entries = match fs::read_dir(dir) {
        Ok(e) => e,
        Err(_) => return turns,
    };

    for entry in entries.flatten() {
        let path = entry.path();
        if !path.is_file() {
            continue;
        }

        let filename = match path.file_name().and_then(|n| n.to_str()) {
            Some(f) => f,
            None => continue,
        };

        if !filename.ends_with(&suffix) {
            continue;
        }

        if let Some(seq) = extract_seq(filename) {
            turns.push((seq, path));
        }
    }

    turns.sort_by_key(|(seq, _)| *seq);
    turns
}

#[cfg(test)]
mod tests {
    use super::*;

    #[test]
    fn test_extract_seq() {
        assert_eq!(extract_seq("001-file.md"), Some(1));
        assert_eq!(extract_seq("042-test.md"), Some(42));
        assert_eq!(extract_seq("ab"), None);
        assert_eq!(extract_seq("abc-file.md"), None);
    }

    #[test]
    fn test_parse_frontmatter() {
        let content = "---\nseq: 3\nrole: defender\ntype: opening\n---\n# Hello\n";
        let meta = parse_frontmatter(content).unwrap();
        assert_eq!(meta.seq, 3);
        assert_eq!(meta.role.as_deref(), Some("defender"));
        assert_eq!(meta.type_.as_deref(), Some("opening"));
    }

    #[test]
    fn test_parse_frontmatter_minimal() {
        let content = "---\nseq: 1\n---\nBody text\n";
        let meta = parse_frontmatter(content).unwrap();
        assert_eq!(meta.seq, 1);
        assert!(meta.role.is_none());
    }

    #[test]
    fn test_no_frontmatter() {
        let content = "# Just a heading\n";
        assert!(parse_frontmatter(content).is_err());
    }
}
