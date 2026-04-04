//! Core library for the epistemology game tool (`egt`).
//!
//! Provides configuration parsing, transcript handling, glob matching,
//! and file watching for epistemology game runs.

pub mod config;
pub mod error;
pub mod glob;
pub mod transcript;
pub mod types;
pub mod watcher;
