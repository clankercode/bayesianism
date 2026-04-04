use std::collections::HashMap;
use std::fs;
use std::path::PathBuf;

use anyhow::{Context, Result};
use clap::Args;
use serde::Serialize;
use serde_json::Value;

use egt_core::config::read_run_config;
use egt_core::paths::resolve_run_dir;
use egt_core::transcript::{parse_full_turn, scan_turns};
use egt_core::types::RunConfig;

/// Deep analysis of a single run.
#[derive(Debug, Args)]
pub struct AnalyzeArgs {
    /// Run directory path or shortcode.
    pub run: String,

    /// Output as JSON.
    #[arg(long)]
    pub json: bool,

    /// Output as markdown.
    #[arg(long)]
    pub markdown: bool,
}

// ---------------------------------------------------------------------------
// Data model for analysis output
// ---------------------------------------------------------------------------

#[derive(Debug, Serialize)]
struct AnalysisReport {
    header: HeaderInfo,
    config: ConfigInfo,
    turns: Vec<TurnInfo>,
    game_flow: GameFlowMetrics,
    #[serde(skip_serializing_if = "Option::is_none")]
    token_usage: Option<TokenUsage>,
    argument_trace: Vec<ArgumentTraceEntry>,
}

#[derive(Debug, Serialize)]
struct HeaderInfo {
    shortcode: String,
    school: String,
    status: String,
    turns: usize,
    winner: String,
    loser: String,
}

#[derive(Debug, Serialize)]
struct ConfigInfo {
    defender: AgentConfig,
    challenger: AgentConfig,
    #[serde(skip_serializing_if = "Option::is_none")]
    referee: Option<AgentConfig>,
}

#[derive(Debug, Serialize)]
struct AgentConfig {
    name: String,
    launcher: String,
    model: String,
}

#[derive(Debug, Serialize)]
struct TurnInfo {
    seq: u32,
    role: String,
    type_: String,
    active_line: String,
    words: usize,
}

#[derive(Debug, Serialize)]
struct GameFlowMetrics {
    defender_turns: usize,
    defender_avg_words: usize,
    challenger_turns: usize,
    challenger_avg_words: usize,
    referee_turns: usize,
    referee_avg_words: usize,
    total_words: usize,
    referee_interventions: usize,
    end_type: String,
}

#[derive(Debug, Serialize)]
struct TokenUsage {
    total_input_tokens: u64,
    total_output_tokens: u64,
    total_tokens: u64,
    by_role: HashMap<String, RoleTokens>,
}

#[derive(Debug, Serialize)]
struct RoleTokens {
    input_tokens: u64,
    output_tokens: u64,
}

#[derive(Debug, Serialize)]
struct ArgumentTraceEntry {
    seq: u32,
    role_abbrev: String,
    active_line: String,
}

// ---------------------------------------------------------------------------
// Entry point
// ---------------------------------------------------------------------------

pub fn run(args: &AnalyzeArgs) -> Result<()> {
    let run_dir = resolve_run_dir(&args.run)?;
    let report = build_report(&run_dir)?;

    if args.json {
        let json = serde_json::to_string_pretty(&report)
            .context("failed to serialize analysis to JSON")?;
        println!("{json}");
    } else if args.markdown {
        print_markdown(&report);
    } else {
        print_terminal(&report);
    }

    Ok(())
}

// ---------------------------------------------------------------------------
// Report construction
// ---------------------------------------------------------------------------

fn build_report(run_dir: &PathBuf) -> Result<AnalysisReport> {
    let config = read_run_config(run_dir)
        .with_context(|| format!("Cannot read RUN-CONFIG.env in {}", run_dir.display()))?;

    let shortcode = config.get("SHORTCODE").unwrap_or("?").to_string();
    let school = config.school().unwrap_or("?").to_string();

    // Read RESULT.json if it exists
    let result_json = read_result_json(run_dir);

    // Build header
    let header = build_header(&shortcode, &school, &result_json);

    // Build config section
    let config_info = build_config_info(&config);

    // Scan and parse all turns
    let turn_files = scan_turns(run_dir, &school);
    let mut turns: Vec<TurnInfo> = Vec::new();
    let mut argument_trace: Vec<ArgumentTraceEntry> = Vec::new();

    for (seq, path) in &turn_files {
        match parse_full_turn(path) {
            Ok((meta, body)) => {
                let role = meta.role.clone().unwrap_or_else(|| "?".into());
                let type_ = meta.type_.clone().unwrap_or_else(|| "?".into());
                let active_line = meta.active_line.clone().unwrap_or_default();
                let words = count_words(&body);

                turns.push(TurnInfo {
                    seq: *seq,
                    role: role.clone(),
                    type_: type_.clone(),
                    active_line: active_line.clone(),
                    words,
                });

                if !active_line.is_empty() {
                    argument_trace.push(ArgumentTraceEntry {
                        seq: *seq,
                        role_abbrev: abbreviate_role(&role),
                        active_line,
                    });
                }
            }
            Err(e) => {
                eprintln!(
                    "Warning: failed to parse turn {} ({}): {}",
                    seq,
                    path.display(),
                    e
                );
            }
        }
    }

    // Compute game flow metrics
    let game_flow = compute_game_flow(&turns, &result_json);

    // Try to load token usage from harness metrics
    let token_usage = load_token_usage(run_dir);

    // Fix up turn count in header now that we know it
    let mut header = header;
    header.turns = turns.len();

    Ok(AnalysisReport {
        header,
        config: config_info,
        turns,
        game_flow,
        token_usage,
        argument_trace,
    })
}

fn read_result_json(run_dir: &PathBuf) -> Option<Value> {
    let result_path = run_dir.join("RESULT.json");
    let content = fs::read_to_string(&result_path).ok()?;
    serde_json::from_str(&content).ok()
}

fn build_header(shortcode: &str, school: &str, result_json: &Option<Value>) -> HeaderInfo {
    let (status, winner, loser) = match result_json {
        Some(v) => {
            let status = v
                .get("status")
                .and_then(|s| s.as_str())
                .unwrap_or("unknown")
                .to_string();

            let winner_role = v.get("winner_role").and_then(|s| s.as_str()).unwrap_or("");
            let winner_name = v.get("winner_name").and_then(|s| s.as_str()).unwrap_or("");
            let winner = if winner_role.is_empty() && winner_name.is_empty() {
                "none".to_string()
            } else {
                format!("{winner_role} ({winner_name})")
            };

            let loser_role = v.get("loser_role").and_then(|s| s.as_str()).unwrap_or("");
            let loser_name = v.get("loser_name").and_then(|s| s.as_str()).unwrap_or("");
            let loser = if loser_role.is_empty() && loser_name.is_empty() {
                "none".to_string()
            } else {
                format!("{loser_role} ({loser_name})")
            };

            (status, winner, loser)
        }
        None => (
            "in-progress".to_string(),
            "n/a".to_string(),
            "n/a".to_string(),
        ),
    };

    // Turn count will be filled in later; use 0 as placeholder
    HeaderInfo {
        shortcode: shortcode.to_string(),
        school: school.to_string(),
        status,
        turns: 0,
        winner,
        loser,
    }
}

fn build_config_info(config: &RunConfig) -> ConfigInfo {
    let defender = AgentConfig {
        name: config.get("DEFENDER_NAME").unwrap_or("?").to_string(),
        launcher: config.get("DEFENDER_LAUNCHER").unwrap_or("?").to_string(),
        model: config.get("DEFENDER_MODEL").unwrap_or("?").to_string(),
    };
    let challenger = AgentConfig {
        name: config.get("CHALLENGER_NAME").unwrap_or("?").to_string(),
        launcher: config.get("CHALLENGER_LAUNCHER").unwrap_or("?").to_string(),
        model: config.get("CHALLENGER_MODEL").unwrap_or("?").to_string(),
    };
    let referee = if config.get("REFEREE_ENABLED").unwrap_or("false") == "true" {
        Some(AgentConfig {
            name: config.get("REFEREE_NAME").unwrap_or("?").to_string(),
            launcher: config.get("REFEREE_LAUNCHER").unwrap_or("?").to_string(),
            model: config.get("REFEREE_MODEL").unwrap_or("?").to_string(),
        })
    } else {
        None
    };

    ConfigInfo {
        defender,
        challenger,
        referee,
    }
}

fn compute_game_flow(turns: &[TurnInfo], result_json: &Option<Value>) -> GameFlowMetrics {
    let mut def_turns = 0usize;
    let mut def_words = 0usize;
    let mut chal_turns = 0usize;
    let mut chal_words = 0usize;
    let mut ref_turns = 0usize;
    let mut ref_words = 0usize;
    let mut total_words = 0usize;

    for t in turns {
        total_words += t.words;
        match t.role.as_str() {
            "defender" => {
                def_turns += 1;
                def_words += t.words;
            }
            "challenger" => {
                chal_turns += 1;
                chal_words += t.words;
            }
            "referee" => {
                ref_turns += 1;
                ref_words += t.words;
            }
            _ => {}
        }
    }

    let end_type = match result_json {
        Some(v) => v
            .get("termination_reason")
            .and_then(|s| s.as_str())
            .or_else(|| v.get("status").and_then(|s| s.as_str()))
            .unwrap_or("unknown")
            .to_string(),
        None => {
            // Try to infer from last turn
            turns
                .last()
                .map(|t| t.type_.clone())
                .unwrap_or_else(|| "unknown".to_string())
        }
    };

    GameFlowMetrics {
        defender_turns: def_turns,
        defender_avg_words: if def_turns > 0 {
            def_words / def_turns
        } else {
            0
        },
        challenger_turns: chal_turns,
        challenger_avg_words: if chal_turns > 0 {
            chal_words / chal_turns
        } else {
            0
        },
        referee_turns: ref_turns,
        referee_avg_words: if ref_turns > 0 {
            ref_words / ref_turns
        } else {
            0
        },
        total_words,
        referee_interventions: ref_turns,
        end_type,
    }
}

fn load_token_usage(run_dir: &PathBuf) -> Option<TokenUsage> {
    let logs_dir = run_dir.join("logs");
    if !logs_dir.is_dir() {
        return None;
    }

    let entries = fs::read_dir(&logs_dir).ok()?;
    let mut found_any = false;
    let mut total_input: u64 = 0;
    let mut total_output: u64 = 0;
    let mut by_role: HashMap<String, RoleTokens> = HashMap::new();

    for entry in entries.flatten() {
        let path = entry.path();
        let filename = match path.file_name().and_then(|n| n.to_str()) {
            Some(f) => f.to_string(),
            None => continue,
        };
        if !filename.ends_with("-harness-metrics.jsonl") {
            continue;
        }

        // Extract role from filename: e.g. "defender-harness-metrics.jsonl"
        let role = match filename.strip_suffix("-harness-metrics.jsonl") {
            Some(r) => r.to_string(),
            None => continue,
        };
        let content = match fs::read_to_string(&path) {
            Ok(c) => c,
            Err(_) => continue,
        };

        let mut role_input: u64 = 0;
        let mut role_output: u64 = 0;

        for line in content.lines() {
            let line = line.trim();
            if line.is_empty() {
                continue;
            }
            if let Ok(v) = serde_json::from_str::<Value>(line) {
                if let Some(input) = v.get("input_tokens").and_then(|t| t.as_u64()) {
                    role_input += input;
                }
                if let Some(output) = v.get("output_tokens").and_then(|t| t.as_u64()) {
                    role_output += output;
                }
            }
        }

        if role_input > 0 || role_output > 0 {
            found_any = true;
            total_input += role_input;
            total_output += role_output;
            by_role.insert(
                role,
                RoleTokens {
                    input_tokens: role_input,
                    output_tokens: role_output,
                },
            );
        }
    }

    if !found_any {
        return None;
    }

    Some(TokenUsage {
        total_input_tokens: total_input,
        total_output_tokens: total_output,
        total_tokens: total_input + total_output,
        by_role,
    })
}

// ---------------------------------------------------------------------------
// Helpers
// ---------------------------------------------------------------------------

fn count_words(text: &str) -> usize {
    text.split_whitespace().count()
}

fn abbreviate_role(role: &str) -> String {
    match role {
        "defender" => "def".to_string(),
        "challenger" => "chal".to_string(),
        "referee" => "ref".to_string(),
        other => other.to_string(),
    }
}

fn truncate_str(s: &str, max: usize) -> String {
    if s.len() <= max {
        s.to_string()
    } else {
        format!("{}...", &s[..max.saturating_sub(3)])
    }
}

// ---------------------------------------------------------------------------
// Terminal output
// ---------------------------------------------------------------------------

fn print_terminal(report: &AnalysisReport) {
    // Reconstruct turn count from actual turns
    let turn_count = report.turns.len();

    // Header
    println!("=== Run Analysis: {} ===", report.header.shortcode);
    println!("School:    {}", report.header.school);
    println!("Status:    {}", report.header.status);
    println!("Turns:     {}", turn_count);
    println!("Winner:    {}", report.header.winner);
    println!("Loser:     {}", report.header.loser);
    println!();

    // Config
    println!("Configuration:");
    println!(
        "  Defender:    {} (launcher: {}, model: {})",
        report.config.defender.name, report.config.defender.launcher, report.config.defender.model,
    );
    println!(
        "  Challenger:  {} (launcher: {}, model: {})",
        report.config.challenger.name,
        report.config.challenger.launcher,
        report.config.challenger.model,
    );
    if let Some(ref referee) = report.config.referee {
        println!(
            "  Referee:     {} (launcher: {}, model: {})",
            referee.name, referee.launcher, referee.model,
        );
    }
    println!();

    // Turn Trace
    println!("Turn Trace:");
    println!(
        "  {:>3}  {:<12} {:<13} {:<55} {:>5}",
        "SEQ", "ROLE", "TYPE", "ACTIVE_LINE", "WORDS"
    );
    for t in &report.turns {
        println!(
            "  {:>3}  {:<12} {:<13} {:<55} {:>5}",
            t.seq,
            t.role,
            t.type_,
            truncate_str(&t.active_line, 55),
            t.words,
        );
    }
    println!();

    // Game Flow
    let gf = &report.game_flow;
    println!("Game Flow:");
    println!(
        "  Defender turns:    {:>2}  (avg {} words)",
        gf.defender_turns, gf.defender_avg_words,
    );
    println!(
        "  Challenger turns:  {:>2}  (avg {} words)",
        gf.challenger_turns, gf.challenger_avg_words,
    );
    println!(
        "  Referee turns:     {:>2}  (avg {} words)",
        gf.referee_turns, gf.referee_avg_words,
    );
    println!("  Total words:       {}", gf.total_words);
    println!("  Referee interventions: {}", gf.referee_interventions,);
    println!("  End type:          {}", gf.end_type);
    println!();

    // Token Usage
    if let Some(ref tu) = report.token_usage {
        println!("Token Usage:");
        println!("  Total input tokens:  {}", tu.total_input_tokens);
        println!("  Total output tokens: {}", tu.total_output_tokens);
        println!("  Total tokens:        {}", tu.total_tokens);
        for (role, tokens) in &tu.by_role {
            println!(
                "  {}: input={}, output={}",
                role, tokens.input_tokens, tokens.output_tokens,
            );
        }
        println!();
    }

    // Argument Trace
    if !report.argument_trace.is_empty() {
        println!("Argument Trace (active_line sequence):");
        for entry in &report.argument_trace {
            println!(
                "  [{}] {}: \"{}\"",
                entry.seq, entry.role_abbrev, entry.active_line,
            );
        }
        println!();
    }
}

// ---------------------------------------------------------------------------
// Markdown output
// ---------------------------------------------------------------------------

fn print_markdown(report: &AnalysisReport) {
    let turn_count = report.turns.len();

    println!("# Run Analysis: {}", report.header.shortcode);
    println!();
    println!("| Field | Value |");
    println!("|-------|-------|");
    println!("| School | {} |", report.header.school);
    println!("| Status | {} |", report.header.status);
    println!("| Turns | {} |", turn_count);
    println!("| Winner | {} |", report.header.winner);
    println!("| Loser | {} |", report.header.loser);
    println!();

    // Config
    println!("## Configuration");
    println!();
    println!("| Role | Name | Launcher | Model |");
    println!("|------|------|----------|-------|");
    println!(
        "| Defender | {} | {} | {} |",
        report.config.defender.name, report.config.defender.launcher, report.config.defender.model,
    );
    println!(
        "| Challenger | {} | {} | {} |",
        report.config.challenger.name,
        report.config.challenger.launcher,
        report.config.challenger.model,
    );
    if let Some(ref referee) = report.config.referee {
        println!(
            "| Referee | {} | {} | {} |",
            referee.name, referee.launcher, referee.model,
        );
    }
    println!();

    // Turn Trace
    println!("## Turn Trace");
    println!();
    println!("| SEQ | Role | Type | Active Line | Words |");
    println!("|----:|------|------|-------------|------:|");
    for t in &report.turns {
        // Escape pipes in active_line for markdown tables
        let escaped_line = t.active_line.replace('|', "\\|");
        println!(
            "| {} | {} | {} | {} | {} |",
            t.seq,
            t.role,
            t.type_,
            truncate_str(&escaped_line, 60),
            t.words,
        );
    }
    println!();

    // Game Flow
    println!("## Game Flow");
    println!();
    println!("| Metric | Value |");
    println!("|--------|------:|");
    let gf = &report.game_flow;
    println!(
        "| Defender turns | {} (avg {} words) |",
        gf.defender_turns, gf.defender_avg_words,
    );
    println!(
        "| Challenger turns | {} (avg {} words) |",
        gf.challenger_turns, gf.challenger_avg_words,
    );
    println!(
        "| Referee turns | {} (avg {} words) |",
        gf.referee_turns, gf.referee_avg_words,
    );
    println!("| Total words | {} |", gf.total_words);
    println!("| Referee interventions | {} |", gf.referee_interventions,);
    println!("| End type | {} |", gf.end_type);
    println!();

    // Token Usage
    if let Some(ref tu) = report.token_usage {
        println!("## Token Usage");
        println!();
        println!("| Metric | Value |");
        println!("|--------|------:|");
        println!("| Total input tokens | {} |", tu.total_input_tokens);
        println!("| Total output tokens | {} |", tu.total_output_tokens);
        println!("| Total tokens | {} |", tu.total_tokens);
        for (role, tokens) in &tu.by_role {
            println!("| {} input | {} |", role, tokens.input_tokens,);
            println!("| {} output | {} |", role, tokens.output_tokens,);
        }
        println!();
    }

    // Argument Trace
    if !report.argument_trace.is_empty() {
        println!("## Argument Trace");
        println!();
        for entry in &report.argument_trace {
            println!(
                "- **[{}] {}:** \"{}\"",
                entry.seq, entry.role_abbrev, entry.active_line,
            );
        }
        println!();
    }
}
