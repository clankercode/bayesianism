//! Shared path resolution for the `egt` tool.
//!
//! Functions for finding the repo root, runs directory, and resolving
//! run shortcodes to directories.

use std::fs;
use std::path::{Path, PathBuf};

use anyhow::{bail, Result};

/// Walk up from `start` looking for the repo root containing
/// `papers/epistemology-game/runs/`.
pub fn find_repo_root(start: &Path) -> Result<PathBuf> {
    let mut dir = start.to_path_buf();
    loop {
        if dir.join("papers/epistemology-game/runs").is_dir()
            || dir.join("papers/epistemology-game/docs").is_dir()
        {
            return Ok(dir);
        }
        if !dir.pop() {
            bail!(
                "Cannot find repo root (looking for papers/epistemology-game/) \
                 starting from {}",
                start.display()
            );
        }
    }
}

/// Find the runs directory by walking up from CWD.
pub fn find_runs_dir() -> Option<PathBuf> {
    let cwd = std::env::current_dir().ok()?;
    let mut dir = cwd.as_path();
    loop {
        let candidate = dir.join("papers/epistemology-game/runs");
        if candidate.is_dir() {
            return Some(candidate);
        }
        dir = dir.parent()?;
    }
}

/// Collect all run directories (containing RUN-CONFIG.env) under runs_dir.
pub fn collect_run_dirs(runs_dir: &Path) -> Vec<PathBuf> {
    let mut dirs = Vec::new();
    if let Ok(entries) = fs::read_dir(runs_dir) {
        for entry in entries.flatten() {
            let path = entry.path();
            if path.is_dir() && path.join("RUN-CONFIG.env").exists() {
                dirs.push(path);
            }
        }
    }
    dirs.sort();
    dirs
}

/// Resolve a shortcode or path to a run directory.
pub fn resolve_run_dir(input: &str) -> Result<PathBuf> {
    if input.contains('/') || input.contains('\\') {
        let p = PathBuf::from(input);
        return p
            .canonicalize()
            .map_err(|e| anyhow::anyhow!("bad run path {}: {}", input, e));
    }
    let runs_dir =
        find_runs_dir().ok_or_else(|| anyhow::anyhow!("cannot find runs directory"))?;
    let candidate = runs_dir.join(input);
    if candidate.is_dir() && candidate.join("RUN-CONFIG.env").exists() {
        return Ok(candidate);
    }
    bail!("run not found: {}", input);
}
