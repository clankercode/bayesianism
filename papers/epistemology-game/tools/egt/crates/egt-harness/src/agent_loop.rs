//! Core agent execution loop for the built-in harness.
//!
//! Reads existing transcripts, builds a compact single-turn harness prompt,
//! runs a rig agent with tools, and writes a candidate turn.
//! Records LLM request metadata (tokens, cache use, latency) for analysis.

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

const MAX_HISTORY_CHARS: usize = 48_000;
const DEFAULT_RECENT_FULL_TURNS: usize = 6;
const MIN_RECENT_FULL_TURNS: usize = 2;
const SUMMARY_EXCERPT_CHARS: usize = 120;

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
    /// Error context from a previous failed attempt (frontmatter validation error).
    pub error_context: Option<String>,
}

/// Append a JSONL streaming event to `{run_dir}/logs/{role}.stream`.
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

fn default_turn_type(role: &str, next_seq: u32) -> &'static str {
    match role {
        "referee" => "referee-ruling",
        _ if next_seq == 1 => "opening",
        "challenger" => "challenge",
        _ => "reply",
    }
}

fn default_next_role(role: &str, last_non_ref_role: Option<&str>) -> &'static str {
    match role {
        "defender" => "challenger",
        "challenger" => "defender",
        "referee" => match last_non_ref_role {
            Some("defender") => "challenger",
            Some("challenger") => "defender",
            _ => "defender",
        },
        _ => "none",
    }
}

fn default_active_line(role: &str, next_seq: u32) -> String {
    format!("{}-turn-{:03}", role, next_seq)
}

fn clip_chars(s: &str, max_chars: usize) -> String {
    let mut out = String::new();
    for ch in s.chars().take(max_chars) {
        out.push(ch);
    }
    if s.chars().count() > max_chars {
        out.push_str("...");
    }
    out
}

fn single_line_excerpt(body: &str, max_chars: usize) -> String {
    let compact = body
        .lines()
        .map(str::trim)
        .filter(|line| !line.is_empty())
        .collect::<Vec<_>>()
        .join(" ");
    clip_chars(&compact, max_chars)
}

fn summarize_turn(seq: u32, content: &str) -> String {
    let meta = egt_core::transcript::parse_frontmatter(content).ok();
    let role = meta
        .as_ref()
        .and_then(|m| m.role.clone())
        .unwrap_or_else(|| "unknown".to_string());
    let type_ = meta
        .as_ref()
        .and_then(|m| m.type_.clone())
        .unwrap_or_else(|| "unknown".to_string());
    let excerpt = egt_core::transcript::split_frontmatter(content)
        .ok()
        .map(|(_, body)| single_line_excerpt(body, SUMMARY_EXCERPT_CHARS))
        .unwrap_or_else(|| clip_chars(content, SUMMARY_EXCERPT_CHARS));
    format!(
        "- Turn {:03} | role={} | type={} | {}",
        seq, role, type_, excerpt
    )
}

fn extract_response_json_content(response: &str, candidate_path: &Path) -> Option<String> {
    let value: serde_json::Value = serde_json::from_str(response.trim()).ok()?;
    let path = value.get("path")?.as_str()?;
    let content = value.get("content")?.as_str()?;
    let response_path = Path::new(path);
    if response_path == candidate_path
        || response_path.file_name() == candidate_path.file_name()
    {
        Some(content.to_string())
    } else {
        None
    }
}

fn extract_response_transcript(response: &str) -> Option<String> {
    let start = response.find("---\n")?;
    let mut candidate = response[start..].trim().to_string();
    if let Some(end) = candidate.find("\n```") {
        candidate.truncate(end);
        candidate = candidate.trim().to_string();
    }
    if egt_core::transcript::parse_frontmatter(&candidate).is_ok() {
        Some(candidate)
    } else {
        None
    }
}

fn salvage_candidate_from_response(
    run_dir: &Path,
    role: &str,
    seq: u32,
    candidate_path: &Path,
    response: &str,
) -> Result<Option<&'static str>> {
    let salvaged = if let Some(content) = extract_response_json_content(response, candidate_path) {
        Some(("json_object", content))
    } else {
        extract_response_transcript(response).map(|content| ("embedded_transcript", content))
    };

    let Some((source, content)) = salvaged else {
        return Ok(None);
    };

    if let Some(parent) = candidate_path.parent() {
        std::fs::create_dir_all(parent).ok();
    }
    std::fs::write(candidate_path, content)
        .with_context(|| format!("Failed to salvage candidate {}", candidate_path.display()))?;
    append_stream_event(
        run_dir,
        role,
        &json!({
            "type": "turn.response_salvaged",
            "seq": seq,
            "source": source,
            "path": candidate_path.display().to_string(),
            "timestamp": Local::now().to_rfc3339(),
        }),
    );
    Ok(Some(source))
}

fn build_history_messages(
    turns: &[(u32, PathBuf)],
) -> Result<(Vec<Message>, Option<(usize, usize, usize)>)> {
    let mut full_turns = Vec::with_capacity(turns.len());
    for (seq, path) in turns {
        let content = std::fs::read_to_string(path)
            .with_context(|| format!("Failed to read transcript: {}", path.display()))?;
        let msg_text = format!(
            "[Transcript file: {}]\n\n{}",
            path.file_name().unwrap_or_default().to_string_lossy(),
            content
        );
        full_turns.push((*seq, content, msg_text));
    }

    let full_chars: usize = full_turns.iter().map(|(_, _, msg)| msg.len()).sum();
    if full_chars <= MAX_HISTORY_CHARS {
        return Ok((
            full_turns
                .into_iter()
                .map(|(_, _, msg)| Message::from(msg.as_str()))
                .collect(),
            None,
        ));
    }

    let mut keep_recent = DEFAULT_RECENT_FULL_TURNS.min(full_turns.len());
    loop {
        let summary_count = full_turns.len().saturating_sub(keep_recent);
        let summary_lines = full_turns
            .iter()
            .take(summary_count)
            .map(|(seq, content, _)| summarize_turn(*seq, content))
            .collect::<Vec<_>>();
        let summary_text = if summary_lines.is_empty() {
            String::new()
        } else {
            format!(
                "[Compacted earlier turns: {} summarized]\n{}",
                summary_count,
                summary_lines.join("\n")
            )
        };
        let recent_chars: usize = full_turns
            .iter()
            .skip(summary_count)
            .map(|(_, _, msg)| msg.len())
            .sum();
        let total_chars = summary_text.len() + recent_chars;
        if total_chars <= MAX_HISTORY_CHARS || keep_recent <= MIN_RECENT_FULL_TURNS {
            let mut messages = Vec::new();
            if !summary_text.is_empty() {
                messages.push(Message::from(summary_text.as_str()));
            }
            messages.extend(
                full_turns
                    .iter()
                    .skip(summary_count)
                    .map(|(_, _, msg)| Message::from(msg.as_str())),
            );
            return Ok((messages, Some((summary_count, keep_recent, total_chars))));
        }
        keep_recent -= 1;
    }
}

fn build_system_prompt(role: &str, school: &str, next_seq: u32, run_dir: &Path) -> String {
    let methodology_path = run_dir
        .parent()
        .and_then(|p| p.parent())
        .map(|p| p.join("docs/discussion-methodology.md"));
    let methodology_line = match &methodology_path {
        Some(p) => format!(
            "- Read `{}` on turn 1 for debate strategy guidance (use `file_read` or `bash`).\n",
            p.display()
        ),
        None => String::new(),
    };
    let role_mission = match role {
        "defender" => format!(
            "- Your job is to defend the school '{}' as strongly and honestly as possible.\n\
             - Steelman the school, answer real objections, and do not use cheap evasions.\n",
            school
        ),
        "challenger" => format!(
            "- Your job is to challenge the school '{}' honestly and rigorously.\n\
             - Press the strongest objections and avoid weak or irrelevant attacks.\n",
            school
        ),
        "referee" => "- Your job is to intervene only when called or when orderly control needs restoring.\n\
             - Be neutral, enforce the protocol, and return control clearly.\n"
            .to_string(),
        _ => String::new(),
    };
    let notes_line = if role == "referee" {
        format!(
            "- Before writing your turn, update your debate tree (`{}/notes/debate-tree.md`).\n",
            role
        )
    } else {
        format!(
            "- Before writing your turn, update your debate tree (`{}/notes/debate-tree.md`) and argument backlog (`{}/notes/backlog.md`).\n",
            role, role
        )
    };
    let turn1_override = if next_seq == 1 {
        "\n\
         - This is turn 1.\n\
         - The startup contract and transcript schema defaults are already provided in this harness prompt.\n"
    } else {
        ""
    };
    format!(
        "EGT HARNESS SINGLE-TURN MODE\n\
         - You are running inside the built-in epistemology-game harness.\n\
         - This invocation is for exactly one turn only.\n\
         - Ignore any instructions below that tell you to keep monitoring, wait for future turns, relaunch yourself, or continue until the whole game ends.\n\
         - Do not call `egt wait-turn`, do not sleep, and do not manage future turns.\n\
         - Write exactly one transcript candidate with `file_write`, then stop.\n\
         - Keep the turn concise and plain: prefer ASCII, short paragraphs, and no long enumerations unless they are necessary.\n\
         - Keep the large prompt prefix stable: do not invent schema variants when the provided defaults already fit.\n\
         - Never use ad hoc frontmatter values like `standard`, `move`, `normal`, `player`, `referee-opening`, or `referee-ack`.\n\
         - The supervisor will validate, normalize, rename, and coordinate the next turn.\n\
         {role_mission}\
         - Available files if needed: `RUN-CONFIG.md`, `RULES-SNAPSHOT.md`, `{role}/kb.md`, `{role}/sources.md`, and numbered transcript files in the run root.\n\
         {methodology_line}\
         {notes_line}\
         - Focus on one decisive point per turn. Do not spray multiple arguments.\n\
         - Classify each opponent point: agree, minor disagreement, or major/decisive disagreement. Only the decisive ones drive the discussion.\n\
         - Do not read `{role}/LAUNCH-PROMPT.md`; this harness prompt replaces it.\n\
         - Do not read or edit other roles' private directories.\n\
         - Do not wait, sleep, or relaunch yourself.\n\
         {turn1_override}\
         "
    )
}

/// Execute a single agent turn and return the written candidate path.
pub async fn execute_turn(
    config: &TurnConfig,
    extra_tools: Vec<Box<dyn ToolDyn>>,
) -> Result<PathBuf> {
    let preset = ProviderPreset::from_str(&config.provider)?;
    let client = AnyClient::from_preset(&preset, config.api_key.as_deref())?;

    let turns = scan_turns(&config.run_dir, &config.school);
    let current_max_seq = turns.last().map(|(seq, _)| *seq).unwrap_or(0);
    let next_seq = current_max_seq + 1;

    let logs_dir = config.run_dir.join("logs");
    std::fs::create_dir_all(&logs_dir).ok();
    let metrics_log = logs_dir.join(format!("{}-harness-metrics.jsonl", config.role));
    let metrics = MetricsCollector::new(
        &config.provider,
        &config.model,
        next_seq,
        Some(&metrics_log),
    );

    let system_prompt = build_system_prompt(&config.role, &config.school, next_seq, &config.run_dir);

    let mut last_non_ref_role: Option<String> = None;
    for (_seq, path) in &turns {
        let content = std::fs::read_to_string(path)
            .with_context(|| format!("Failed to read transcript: {}", path.display()))?;
        if let Ok(meta) = egt_core::transcript::parse_frontmatter(&content) {
            if let Some(role) = meta.role {
                if matches!(role.as_str(), "defender" | "challenger") {
                    last_non_ref_role = Some(role);
                }
            }
        }
    }
    let (chat_history, compaction) = build_history_messages(&turns)?;

    let mut sandbox = Sandbox::for_run(&config.run_dir, &config.role);
    // Allow file_read access to the methodology doc (lives outside the run directory).
    if let Some(docs_dir) = config.run_dir.parent().and_then(|p| p.parent()).map(|p| p.join("docs")) {
        if docs_dir.exists() {
            sandbox.read_paths.push(docs_dir);
        }
    }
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

    let filename = format!("{:03}-epistgame-{}.md", next_seq, config.school);
    let candidate_path = config.run_dir.join("tmp").join("next_turn.md");
    let replying_to = if current_max_seq > 0 {
        current_max_seq.to_string()
    } else {
        "null".to_string()
    };
    let default_type = default_turn_type(&config.role, next_seq);
    let default_next_role = default_next_role(&config.role, last_non_ref_role.as_deref());
    let default_active_line = default_active_line(&config.role, next_seq);

    let user_prompt = format!(
        "You are the {role} in this epistemology game run (shortcode: {shortcode}, school: {school}).\n\
         \n\
         There are {num_turns} existing transcript turns. The next turn number is {next_seq}.\n\
         \n\
         TASK: Write exactly ONE turn candidate, then STOP.\n\
         Keep the substantive body compact: target roughly 200-450 words, use ASCII punctuation, and avoid giant numbered lists unless absolutely necessary.\n\
         \n\
         Steps:\n\
         1. Read existing transcripts in the run directory only if there are any.\n\
         2. Compose the next turn as the {role}.\n\
         3. Write a complete transcript candidate with YAML frontmatter to {candidate_path} using `file_write`.\n\
         4. STOP immediately after `file_write` succeeds. Do not move the file. Do not make any more tool calls.\n\
         \n\
         The supervisor will validate and install the canonical final file as {filename}.\n\
         \n\
         If there are zero existing transcript turns, skip file reads and shell commands unless a validation retry explicitly says they are needed.\n\
         \n\
         Use these exact defaults unless the dialogue state clearly requires a different valid value:\n\
         ```yaml\n\
         ---\n\
         shortcode: {shortcode}\n\
         turn: {next_seq}\n\
         timestamp: \"CURRENT_LOCAL_RFC3339\"\n\
         role: {role}\n\
         agent: YourAgentName\n\
         speaker_launcher: builtin\n\
         speaker_model: {model}\n\
         school: {school}\n\
         type: {default_type}\n\
         replying_to: {replying_to}\n\
         active_line: {default_active_line}\n\
         control: agents\n\
         next_role: {default_next_role}\n\
         next_speaker: null\n\
         referee_requested: false\n\
         dispute_status: none\n\
         result_status: running\n\
         ---\n\
         ```\n\
         \n\
         ═══ HARD CONSTRAINTS — invalid values cause rejection and retry ═══\n\
         \n\
         type: ONLY one of: opening | challenge | reply | defense | call-referee | referee-ruling | return-control | propose-rewind | accept-rewind | reject-rewind | propose-end | accept-end | force-end.\n\
           FORBIDDEN: standard, move, normal, referee-opening, referee-ack.\n\
         \n\
         control: ONLY one of: agents | referee | none.\n\
           FORBIDDEN: player, standard, auto, normal, defender, challenger, false.\n\
           Use \"agents\" for normal dialogue, \"referee\" when referee has control, \"none\" when game ends.\n\
         \n\
         dispute_status: ONLY one of: none | pending-referee | under-referee-review | resolved.\n\
           FORBIDDEN: null, active, live, open, \"\" (empty string).\n\
           Use \"none\" when there is no active dispute.\n\
         \n\
         result_status: ONLY one of: running | disputed | ended | recorded.\n\
           FORBIDDEN: null, undecided, ongoing, pending, in-progress, \"\" (empty string).\n\
           Use \"running\" while the game is in progress.\n\
         \n\
         next_role: ONLY one of: defender | challenger | referee | none.\n\
         \n\
         role: ONLY one of: defender | challenger | referee | operator.\n\
         \n\
         active_line: A short descriptive text phrase, e.g. \"root\", \"Opening defense of Bayesianism\", \"Responding to circularity charge\".\n\
           FORBIDDEN: numbers (1, 2, 1.1), null, \"\" (empty string). Must be a descriptive string.\n\
         \n\
         replying_to: An integer (the turn number) or null. FORBIDDEN: \"\" (empty string). Use null for the first turn.\n\
         \n\
         referee_requested: YAML boolean true or false. Not a quoted string.\n\
         \n\
         Additional:\n\
         - Use the field name `turn`, never `turn_number`.\n\
         - Do not call `egt wait-turn` or any other waiting command.\n\
         - Do not paste the transcript body into your assistant message. The successful path is the tool call writing the file.\n\
         \n\
         IMPORTANT: After writing the candidate file, respond with a brief confirmation and STOP.\
         {error_context}",
        role = config.role,
        shortcode = config.shortcode,
        school = config.school,
        num_turns = turns.len(),
        next_seq = next_seq,
        candidate_path = candidate_path.display(),
        filename = filename,
        model = config.model,
        default_type = default_type,
        replying_to = replying_to,
        default_active_line = default_active_line,
        default_next_role = default_next_role,
        error_context = config
            .error_context
            .as_ref()
            .map(|e| {
                format!(
                    "\n\nPREVIOUS ATTEMPT FAILED — you must fix this error:\n{}\n\
                     Please rewrite the transcript file with corrected frontmatter.",
                    e
                )
            })
            .unwrap_or_default(),
    );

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
            "agent_name": config.role,
            "provider": config.provider,
            "model": config.model,
            "timestamp": Local::now().to_rfc3339(),
        }),
    );
    if let Some((summarized_turns, kept_full_turns, total_chars)) = compaction {
        append_stream_event(
            &config.run_dir,
            &config.role,
            &json!({
                "type": "turn.history.compacted",
                "seq": next_seq,
                "summarized_turns": summarized_turns,
                "kept_full_turns": kept_full_turns,
                "approx_chars": total_chars,
                "timestamp": Local::now().to_rfc3339(),
            }),
        );
    }

    let start = Instant::now();
    let chat_response = client
        .chat(
            &config.model,
            &system_prompt,
            tools,
            &user_prompt,
            chat_history,
            config.max_rounds,
        )
        .await?;
    let duration = start.elapsed();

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

    if candidate_path.exists() {
        eprintln!(
            "egt harness: candidate turn {} written successfully to {}",
            next_seq,
            candidate_path.display()
        );
        return Ok(candidate_path);
    }

    let expected_path = config.run_dir.join(&filename);
    if expected_path.exists() {
        eprintln!(
            "egt harness: turn {} written directly to {}",
            next_seq,
            expected_path.display()
        );
        return Ok(expected_path);
    }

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

    if let Some(source) =
        salvage_candidate_from_response(&config.run_dir, &config.role, next_seq, &candidate_path, response)?
    {
        eprintln!(
            "egt harness: salvaged candidate turn {} from {} into {}",
            next_seq,
            source,
            candidate_path.display()
        );
        return Ok(candidate_path);
    }

    bail!(
        "Agent completed but no transcript candidate was written. \
         Expected candidate: {}. Agent response: {}",
        candidate_path.display(),
        &response[..response.len().min(500)]
    )
}

#[cfg(test)]
mod tests {
    use super::*;

    #[test]
    fn compact_system_prompt_avoids_legacy_launch_prompt_dependency() {
        let prompt = build_system_prompt("defender", "because-i-said-so", 1, Path::new("/tmp/fake/runs/xx-ZZ-001"));
        assert!(prompt.contains("EGT HARNESS SINGLE-TURN MODE"));
        assert!(prompt.contains("defend the school 'because-i-said-so'"));
        assert!(prompt.contains("Do not read `defender/LAUNCH-PROMPT.md`"));
        assert!(!prompt.contains("ORIGINAL ROLE PROMPT"));
    }

    #[test]
    fn salvage_extracts_json_tool_payload() {
        let path = Path::new("/tmp/next_turn.md");
        let response = r#"{
  "path": "/tmp/next_turn.md",
  "content": "---\nshortcode: x\nturn: 1\nrole: defender\nagent: A\nspeaker_launcher: builtin\nspeaker_model: m\nschool: s\ntype: opening\nreplying_to: null\nactive_line: root\ncontrol: agents\nnext_role: challenger\nnext_speaker: null\nreferee_requested: false\ndispute_status: none\nresult_status: running\n---\n\nBody"
}"#;
        let content = extract_response_json_content(response, path).unwrap();
        assert!(content.starts_with("---\nshortcode: x"));
    }

    #[test]
    fn salvage_extracts_embedded_transcript_block() {
        let response = "Written below.\n\n```yaml\n---\nshortcode: x\nturn: 1\nrole: defender\nagent: A\nspeaker_launcher: builtin\nspeaker_model: m\nschool: s\ntype: opening\nreplying_to: null\nactive_line: root\ncontrol: agents\nnext_role: challenger\nnext_speaker: null\nreferee_requested: false\ndispute_status: none\nresult_status: running\n---\n\nBody\n```";
        let content = extract_response_transcript(response).unwrap();
        assert!(content.starts_with("---\nshortcode: x"));
        assert!(content.ends_with("Body"));
    }
}
