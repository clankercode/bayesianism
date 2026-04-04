//! LLM request metadata collection and cache monitoring.
//!
//! Records token usage, latency, and model info for each completion request.
//! Writes to a JSONL log file.
//!
//! ## Token semantics
//!
//! Different providers report tokens differently:
//! - **Anthropic**: `input_tokens` = uncached input only.
//!   `cache_read_input_tokens` is disjoint. Total = input + cached + cache_creation.
//! - **ZAI (Anthropic-compat)**: `input_tokens` = total input (OpenAI semantics).
//!   `cached_input_tokens` is a subset or aggregated across tool-call rounds.
//! - **rig-core**: Aggregates usage across all tool-call rounds in one `chat()` call,
//!   so cached counts may be cumulative while input_tokens is partial.
//!
//! Because of these mismatches, we report raw token counts without computing
//! a cache "rate" percentage. The raw numbers are always accurate for cost analysis.

use rig::completion::request::Usage;
use serde::{Deserialize, Serialize};
use std::path::{Path, PathBuf};
use std::sync::{Arc, Mutex};

/// A single recorded LLM request.
#[derive(Debug, Clone, Serialize, Deserialize)]
pub struct RequestRecord {
    /// ISO-8601 timestamp.
    pub timestamp: String,
    /// Provider preset used.
    pub provider: String,
    /// Model identifier.
    pub model: String,
    /// Turn number this request contributes to.
    pub turn: u32,
    /// Which completion call within the turn (0-indexed).
    pub call_index: u32,
    /// Input tokens (semantics vary by provider — see module docs).
    pub input_tokens: u64,
    /// Output tokens.
    pub output_tokens: u64,
    /// Total tokens (most reliable cross-provider metric).
    pub total_tokens: u64,
    /// Tokens read from cache (may exceed input_tokens for ZAI).
    pub cached_input_tokens: u64,
    /// Tokens written to cache.
    pub cache_creation_input_tokens: u64,
    /// Duration of this completion call in milliseconds.
    pub duration_ms: u64,
    /// Tool calls made in this round (tool names).
    pub tool_calls: Vec<String>,
}

/// Collects metrics from completion requests during a turn.
#[derive(Debug, Clone)]
pub struct MetricsCollector {
    records: Arc<Mutex<Vec<RequestRecord>>>,
    provider: String,
    model: String,
    turn: u32,
    log_path: Option<PathBuf>,
}

impl MetricsCollector {
    /// Create a new metrics collector.
    pub fn new(provider: &str, model: &str, turn: u32, log_path: Option<&Path>) -> Self {
        Self {
            records: Arc::new(Mutex::new(Vec::new())),
            provider: provider.to_string(),
            model: model.to_string(),
            turn,
            log_path: log_path.map(|p| p.to_path_buf()),
        }
    }

    /// Record a completion request's usage.
    pub fn record_usage(
        &self,
        usage: &Usage,
        duration: std::time::Duration,
        tool_calls: Vec<String>,
    ) {
        let call_index = {
            let records = self.records.lock().unwrap();
            records.len() as u32
        };

        let record = RequestRecord {
            timestamp: chrono::Local::now().to_rfc3339(),
            provider: self.provider.clone(),
            model: self.model.clone(),
            turn: self.turn,
            call_index,
            input_tokens: usage.input_tokens,
            output_tokens: usage.output_tokens,
            total_tokens: usage.total_tokens,
            cached_input_tokens: usage.cached_input_tokens,
            cache_creation_input_tokens: usage.cache_creation_input_tokens,
            duration_ms: duration.as_millis() as u64,
            tool_calls,
        };

        // Log to stderr — show raw counts, no misleading percentages
        eprintln!(
            "egt metrics: call {} | {}in {}out {}total {}cached | {:.1}s",
            record.call_index,
            record.input_tokens,
            record.output_tokens,
            record.total_tokens,
            record.cached_input_tokens,
            record.duration_ms as f64 / 1000.0,
        );

        // Append to log file
        if let Some(log_path) = &self.log_path {
            if let Ok(json) = serde_json::to_string(&record) {
                use std::io::Write;
                if let Ok(mut f) = std::fs::OpenOptions::new()
                    .create(true)
                    .append(true)
                    .open(log_path)
                {
                    let _ = writeln!(f, "{}", json);
                }
            }
        }

        self.records.lock().unwrap().push(record);
    }

    /// Get all recorded requests.
    pub fn records(&self) -> Vec<RequestRecord> {
        self.records.lock().unwrap().clone()
    }

    /// Print a summary of the turn's metrics.
    pub fn print_summary(&self) {
        let records = self.records.lock().unwrap();
        if records.is_empty() {
            return;
        }

        let total_input: u64 = records.iter().map(|r| r.input_tokens).sum();
        let total_output: u64 = records.iter().map(|r| r.output_tokens).sum();
        let total_tokens: u64 = records.iter().map(|r| r.total_tokens).sum();
        let total_cached: u64 = records.iter().map(|r| r.cached_input_tokens).sum();
        let total_duration: u64 = records.iter().map(|r| r.duration_ms).sum();

        eprintln!(
            "egt metrics: turn {} summary | {} calls | {}in {}out {}total {}cached | {:.1}s",
            self.turn,
            records.len(),
            total_input,
            total_output,
            total_tokens,
            total_cached,
            total_duration as f64 / 1000.0,
        );
    }
}
