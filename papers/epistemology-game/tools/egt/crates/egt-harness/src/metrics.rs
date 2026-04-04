//! LLM request metadata collection and cache monitoring.
//!
//! Records token usage, latency, cache hit rates, and model info
//! for each completion request. Writes to a JSONL log file and
//! warns if cache rate drops below the expected threshold.

use rig::completion::request::Usage;
use serde::{Deserialize, Serialize};
use std::path::{Path, PathBuf};
use std::sync::{Arc, Mutex};
use std::time::Instant;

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
    /// Input tokens.
    pub input_tokens: u64,
    /// Output tokens.
    pub output_tokens: u64,
    /// Total tokens.
    pub total_tokens: u64,
    /// Tokens read from cache.
    pub cached_input_tokens: u64,
    /// Tokens written to cache.
    pub cache_creation_input_tokens: u64,
    /// Cache hit rate for this request (cached / input).
    pub cache_rate: f64,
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
    cache_warn_threshold: f64,
    log_path: Option<PathBuf>,
}

impl MetricsCollector {
    /// Create a new metrics collector.
    pub fn new(
        provider: &str,
        model: &str,
        turn: u32,
        log_path: Option<&Path>,
    ) -> Self {
        Self {
            records: Arc::new(Mutex::new(Vec::new())),
            provider: provider.to_string(),
            model: model.to_string(),
            turn,
            cache_warn_threshold: 0.90,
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
        // Some providers report cached_input_tokens > input_tokens
        // (e.g., ZAI reports aggregate cache stats). Cap at 1.0.
        let cache_rate = if usage.input_tokens > 0 {
            (usage.cached_input_tokens as f64 / usage.input_tokens as f64).min(1.0)
        } else {
            1.0 // no input = vacuously cached
        };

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
            cache_rate,
            duration_ms: duration.as_millis() as u64,
            tool_calls,
        };

        // Log to stderr
        eprintln!(
            "egt metrics: call {} | {}in/{}out/{}cached | cache={:.0}% | {}ms",
            record.call_index,
            record.input_tokens,
            record.output_tokens,
            record.cached_input_tokens,
            record.cache_rate * 100.0,
            record.duration_ms,
        );

        // Warn if cache rate is low (but only after the first call, which creates the cache)
        if call_index > 0 && cache_rate < self.cache_warn_threshold {
            eprintln!(
                "egt metrics: WARNING: cache rate {:.0}% is below {:.0}% threshold \
                 (call {}, {}in/{}cached)",
                cache_rate * 100.0,
                self.cache_warn_threshold * 100.0,
                call_index,
                usage.input_tokens,
                usage.cached_input_tokens,
            );
        }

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
        let total_cached: u64 = records.iter().map(|r| r.cached_input_tokens).sum();
        let total_duration: u64 = records.iter().map(|r| r.duration_ms).sum();
        let overall_cache_rate = if total_input > 0 {
            (total_cached as f64 / total_input as f64).min(1.0)
        } else {
            1.0
        };

        let low_cache_count = records
            .iter()
            .skip(1) // skip first call (cache creation)
            .filter(|r| r.cache_rate < self.cache_warn_threshold)
            .count();

        eprintln!(
            "egt metrics: turn {} summary | {} calls | {}in/{}out total | \
             cache={:.0}% overall | {}ms total",
            self.turn,
            records.len(),
            total_input,
            total_output,
            overall_cache_rate * 100.0,
            total_duration,
        );

        if low_cache_count > 0 {
            eprintln!(
                "egt metrics: WARNING: {} of {} calls had cache rate below {:.0}%",
                low_cache_count,
                records.len() - 1, // exclude first call
                self.cache_warn_threshold * 100.0,
            );
        }
    }
}

// Note: per-call hooks (PromptHook) for finer-grained per-round
// metrics can be added later. Currently we record aggregated usage
// from the extended_details() response after the full agent loop.
