//! Core library for the epistemology game tool (`egt`).
//!
//! Provides configuration parsing, transcript handling, glob matching,
//! and file watching for epistemology game runs.

pub mod config;
pub mod error;
pub mod glob;
pub mod kill;
pub mod launcher;
pub mod paths;
pub mod results;
pub mod stream_adapter;
pub mod supervisor;
pub mod tmux;
pub mod transcript;
pub mod types;
pub mod watcher;
