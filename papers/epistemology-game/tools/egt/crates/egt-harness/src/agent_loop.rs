//! Core agent execution loop for the built-in harness.
//!
//! Reads existing transcripts and the launch prompt, builds a system prompt,
//! runs a rig agent with tools, and writes the resulting transcript atomically.

use anyhow::{bail, Context, Result};
use rig::client::CompletionClient;
use rig::completion::Chat;
use rig::completion::message::Message;
use std::path::PathBuf;

use egt_core::transcript::scan_turns;

use crate::provider::{self, ProviderPreset};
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

/// Execute a single agent turn: read context, call LLM, write transcript.
///
/// Returns the path to the newly written transcript file.
pub async fn execute_turn(config: &TurnConfig) -> Result<PathBuf> {
    // 1. Set up provider
    let preset = ProviderPreset::from_str(&config.provider)?;
    let client = provider::create_client(&preset, config.api_key.as_deref())?;

    // 2. Read existing transcripts to build context
    let turns = scan_turns(&config.run_dir, &config.school);
    let current_max_seq = turns.last().map(|(seq, _)| *seq).unwrap_or(0);
    let next_seq = current_max_seq + 1;

    // 3. Read the launch prompt
    let prompt_path = config.run_dir.join(&config.role).join("LAUNCH-PROMPT.md");
    let system_prompt = std::fs::read_to_string(&prompt_path)
        .with_context(|| format!("Failed to read launch prompt: {}", prompt_path.display()))?;

    // 4. Read all existing transcript content for chat history
    // Each transcript becomes a user message so the agent sees the full dialogue
    let mut chat_history: Vec<Message> = Vec::new();
    for (_seq, path) in &turns {
        let content = std::fs::read_to_string(path)
            .with_context(|| format!("Failed to read transcript: {}", path.display()))?;
        let msg_text = format!(
            "[Transcript file: {}]\n\n{}",
            path.file_name().unwrap_or_default().to_string_lossy(),
            content
        );
        // From<&str> creates a User message
        chat_history.push(Message::from(msg_text.as_str()));
    }

    // 5. Build the agent with tools
    let sandbox = Sandbox::for_run(&config.run_dir, &config.role);

    let agent = client
        .agent(&config.model)
        .preamble(&system_prompt)
        .max_tokens(4096)
        .tool(FileRead {
            sandbox: sandbox.clone(),
        })
        .tool(FileWrite {
            sandbox: sandbox.clone(),
        })
        .tool(FileAppend {
            sandbox: sandbox.clone(),
        })
        .tool(ListFiles {
            sandbox: sandbox.clone(),
        })
        .tool(Bash {
            default_cwd: config.run_dir.clone(),
        })
        .build();

    // 6. Build the user prompt for this turn
    let filename = format!("{:03}-epistgame-{}.md", next_seq, config.school);
    let user_prompt = format!(
        "You are the {role} in this epistemology game run (shortcode: {shortcode}, school: {school}).\n\
         \n\
         There are {num_turns} existing transcript turns. The next turn number is {next_seq}.\n\
         \n\
         Please:\n\
         1. Read and understand all existing transcripts in the run directory\n\
         2. Compose your next turn as the {role}\n\
         3. Write it as a properly formatted transcript file with YAML frontmatter\n\
         4. Use file_write to write the transcript to: {run_dir}/tmp/next_turn.md\n\
         5. Then use bash to run: mv {run_dir}/tmp/next_turn.md {run_dir}/{filename}\n\
         \n\
         The transcript filename must be: {filename}",
        role = config.role,
        shortcode = config.shortcode,
        school = config.school,
        num_turns = turns.len(),
        next_seq = next_seq,
        run_dir = config.run_dir.display(),
        filename = filename,
    );

    // 7. Run the agent
    eprintln!(
        "egt harness: running {} turn {} with {} / {}",
        config.role, next_seq, config.provider, config.model
    );

    let response: String = agent
        .chat(&user_prompt, chat_history)
        .await
        .map_err(|e| anyhow::anyhow!("Agent execution failed: {}", e))?;

    eprintln!(
        "egt harness: agent response: {}",
        &response[..response.len().min(200)]
    );

    // 8. Verify the transcript was written
    let expected_path = config.run_dir.join(&filename);

    if expected_path.exists() {
        eprintln!(
            "egt harness: turn {} written successfully to {}",
            next_seq,
            expected_path.display()
        );
        Ok(expected_path)
    } else {
        // Check if the agent wrote to a slightly different name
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
