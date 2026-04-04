//! Core agent execution loop for the built-in harness.
//!
//! Reads existing transcripts and the launch prompt, builds a system prompt,
//! runs a rig agent with tools, and writes the resulting transcript atomically.
//! Records LLM request metadata (tokens, cache rates, latency) for analysis.

use anyhow::{bail, Context, Result};
use chrono::Local;
use rig::completion::message::Message;
use rig::tool::ToolDyn;
use serde_json::json;
use std::io::Write;
use std::path::{Path, PathBuf};
use std::time::Instant;

use egt_core::transcript::scan_turns;

use crate::metrics::MetricsCollector;
use crate::provider::{AnyClient, ProviderPreset};
use crate::tools::{Bash, FileAppend, FileRead, FileWrite, ListFiles, Sandbox};

/// Configuration for a single agent turn.
#[derive(Debug, Clone)]
pub struct TurnConfig {
    /// Path to the run directory.
    pub run_dir: PathBuf,
    /// Role to play (defender, challenger, referee).
    pub role: String,
    /// School slug.
    pub school: String,
    /// Shortcode for the run.
    pub shortcode: String,
    /// Provider preset name.
    pub provider: String,
    /// Model identifier.
    pub model: String,
    /// Optional API key (otherwise read from env).
    pub api_key: Option<String>,
    /// Maximum tool-call rounds before giving up.
    pub max_rounds: usize,
}

/// Append a JSONL streaming event to `{run_dir}/logs/{role}.stream`.
///
/// Each event is a single JSON line. Errors are logged to stderr but do not
/// fail the turn — streaming events are best-effort telemetry.
fn append_stream_event(run_dir: &Path, role: &str, event: &serde_json::Value) {
    let stream_path = run_dir.join("logs").join(format!("{}.stream", role));
    match std::fs::OpenOptions::new()
        .create(true)
        .append(true)
        .open(&stream_path)
    {
        Ok(mut f) => {
            if let Err(e) = writeln!(f, "{}", event) {
                eprintln!(
                    "egt harness: failed to write stream event to {}: {}",
                    stream_path.display(),
                    e
                );
            }
        }
        Err(e) => {
            eprintln!(
                "egt harness: failed to open stream file {}: {}",
                stream_path.display(),
                e
            );
        }
    }
}

/// Execute a single agent turn: read context, call LLM, write transcript.
///
/// Returns the path to the newly written transcript file.
/// `extra_tools` can include MCP-bridged tools (web search, etc.).
pub async fn execute_turn(
    config: &TurnConfig,
    extra_tools: Vec<Box<dyn ToolDyn>>,
) -> Result<PathBuf> {
    // 1. Set up provider
    let preset = ProviderPreset::from_str(&config.provider)?;
    let client = AnyClient::from_preset(&preset, config.api_key.as_deref())?;

    // 2. Read existing transcripts to build context
    let turns = scan_turns(&config.run_dir, &config.school);
    let current_max_seq = turns.last().map(|(seq, _)| *seq).unwrap_or(0);
    let next_seq = current_max_seq + 1;

    // 3. Set up metrics collector
    let logs_dir = config.run_dir.join("logs");
    std::fs::create_dir_all(&logs_dir).ok();
    let metrics_log = logs_dir.join(format!("{}-harness-metrics.jsonl", config.role));
    let metrics = MetricsCollector::new(
        &config.provider,
        &config.model,
        next_seq,
        Some(&metrics_log),
    );

    // 4. Read the launch prompt
    let prompt_path = config.run_dir.join(&config.role).join("LAUNCH-PROMPT.md");
    let system_prompt = std::fs::read_to_string(&prompt_path)
        .with_context(|| format!("Failed to read launch prompt: {}", prompt_path.display()))?;

    // 5. Read all existing transcript content for chat history
    let mut chat_history: Vec<Message> = Vec::new();
    for (_seq, path) in &turns {
        let content = std::fs::read_to_string(path)
            .with_context(|| format!("Failed to read transcript: {}", path.display()))?;
        let msg_text = format!(
            "[Transcript file: {}]\n\n{}",
            path.file_name().unwrap_or_default().to_string_lossy(),
            content
        );
        chat_history.push(Message::from(msg_text.as_str()));
    }

    // 6. Build tools
    let sandbox = Sandbox::for_run(&config.run_dir, &config.role);
    let mut tools: Vec<Box<dyn ToolDyn>> = vec![
        Box::new(FileRead {
            sandbox: sandbox.clone(),
        }),
        Box::new(FileWrite {
            sandbox: sandbox.clone(),
        }),
        Box::new(FileAppend {
            sandbox: sandbox.clone(),
        }),
        Box::new(ListFiles {
            sandbox: sandbox.clone(),
        }),
        Box::new(Bash {
            default_cwd: config.run_dir.clone(),
            stream: sandbox.stream.clone(),
        }),
    ];
    tools.extend(extra_tools);

    // 7. Build the user prompt for this turn
    let filename = format!("{:03}-epistgame-{}.md", next_seq, config.school);
    let user_prompt = format!(
        "You are the {role} in this epistemology game run (shortcode: {shortcode}, school: {school}).\n\
         \n\
         There are {num_turns} existing transcript turns. The next turn number is {next_seq}.\n\
         \n\
         TASK: Write exactly ONE turn, then STOP. Do not wait for responses or call egt wait-turn.\n\
         \n\
         Steps:\n\
         1. Read existing transcripts in the run directory to understand the dialogue so far\n\
         2. Compose your next turn as the {role}\n\
         3. Write it as a properly formatted transcript file with YAML frontmatter\n\
         4. Use file_write to write the transcript to: {run_dir}/tmp/next_turn.md\n\
         5. Use bash to run: mv {run_dir}/tmp/next_turn.md {run_dir}/{filename}\n\
         6. STOP immediately after the mv succeeds. Do not make any more tool calls.\n\
         \n\
         The transcript filename must be: {filename}\n\
         \n\
         IMPORTANT: After writing and moving the file, respond with a brief confirmation and STOP. \
         Do NOT call egt wait-turn or any other waiting command. The supervisor handles turn coordination.",
        role = config.role,
        shortcode = config.shortcode,
        school = config.school,
        num_turns = turns.len(),
        next_seq = next_seq,
        run_dir = config.run_dir.display(),
        filename = filename,
    );

    // 8. Run the agent with timing
    eprintln!(
        "egt harness: running {} turn {} with {} / {}",
        config.role, next_seq, config.provider, config.model
    );

    append_stream_event(
        &config.run_dir,
        &config.role,
        &json!({
            "type": "turn.stream.start",
            "role": config.role,
            "seq": next_seq,
            "timestamp": Local::now().to_rfc3339(),
        }),
    );

    let start = Instant::now();
    let chat_response = client
        .chat(
            &config.model,
            &system_prompt,
            tools,
            &user_prompt,
            chat_history,
        )
        .await?;
    let duration = start.elapsed();

    // 9. Record metrics
    metrics.record_usage(&chat_response.usage, duration, vec![]);
    metrics.print_summary();

    append_stream_event(
        &config.run_dir,
        &config.role,
        &json!({
            "type": "turn.stream.end",
            "seq": next_seq,
            "timestamp": Local::now().to_rfc3339(),
        }),
    );

    let response = &chat_response.text;
    eprintln!(
        "egt harness: agent response: {}",
        &response[..response.len().min(200)]
    );

    // 10. Verify the transcript was written
    let expected_path = config.run_dir.join(&filename);

    if expected_path.exists() {
        eprintln!(
            "egt harness: turn {} written successfully to {}",
            next_seq,
            expected_path.display()
        );
        Ok(expected_path)
    } else {
        let new_turns = scan_turns(&config.run_dir, &config.school);
        if let Some((new_seq, new_path)) = new_turns.last() {
            if *new_seq > current_max_seq {
                eprintln!(
                    "egt harness: turn {} written to {} (different name than expected)",
                    new_seq,
                    new_path.display()
                );
                return Ok(new_path.clone());
            }
        }
        bail!(
            "Agent completed but no new transcript file was written. \
             Expected: {}. Agent response: {}",
            expected_path.display(),
            &response[..response.len().min(500)]
        )
    }
}
