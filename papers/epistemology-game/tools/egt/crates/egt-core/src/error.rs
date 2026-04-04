//! Error handling conventions for egt.
//!
//! This crate uses [`anyhow::Result`] everywhere. This module
//! provides the timeout exit code constant used by wait commands.

/// Exit code returned when a wait command times out (matches coreutils `timeout`).
pub const EXIT_TIMEOUT: i32 = 124;
