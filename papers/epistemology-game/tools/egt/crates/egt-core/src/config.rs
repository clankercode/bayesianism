//! Run configuration parsing.
//!
//! Reads `RUN-CONFIG.env` files from run directories and provides
//! structured access to configuration values.

use std::collections::HashMap;
use std::fs;
use std::path::Path;

use anyhow::{Context, Result};

use crate::types::RunConfig;

/// Read and parse a `RUN-CONFIG.env` file from the given run directory.
///
/// The file format is simple key=value pairs, one per line.
/// Lines starting with `#` are comments. Values may be quoted
/// with single or double quotes (which are stripped).
///
/// Returns `None` if the file does not exist or cannot be read.
pub fn read_run_config(run_dir: &Path) -> Option<RunConfig> {
    let config_path = run_dir.join("RUN-CONFIG.env");
    let content = fs::read_to_string(&config_path).ok()?;

    let mut entries = HashMap::new();
    for line in content.lines() {
        let line = line.trim();
        if line.is_empty() || line.starts_with('#') {
            continue;
        }
        if let Some(eq_pos) = line.find('=') {
            let key = line[..eq_pos].trim().to_string();
            let value = line[eq_pos + 1..]
                .trim()
                .trim_matches('"')
                .trim_matches('\'')
                .to_string();
            entries.insert(key, value);
        }
    }

    Some(RunConfig { entries })
}

/// Get the school slug from a run directory's `RUN-CONFIG.env`.
///
/// Convenience wrapper around [`read_run_config`] that extracts
/// just the `SCHOOL` value.
pub fn get_school(run_dir: &Path) -> Option<String> {
    let config = read_run_config(run_dir)?;
    config.school().map(|s| s.to_string())
}

/// Get the school slug, returning an anyhow error if not found.
///
/// Useful when the school is required and the caller wants a
/// descriptive error message.
pub fn require_school(run_dir: &Path, override_school: Option<&str>) -> Result<String> {
    match override_school {
        Some(s) => Ok(s.to_string()),
        None => get_school(run_dir).context(
            "Could not auto-detect school from RUN-CONFIG.env. \
             Provide --school or ensure SCHOOL is set in RUN-CONFIG.env.",
        ),
    }
}
