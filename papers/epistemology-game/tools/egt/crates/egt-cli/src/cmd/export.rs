use std::collections::BTreeMap;
use std::fs;
use std::path::Path;

use anyhow::{Context, Result};
use clap::{Args, Subcommand};
use serde_json::{json, Value};

use egt_core::config::read_run_config;
use egt_core::paths::{collect_run_dirs, find_runs_dir, resolve_run_dir};
use egt_core::results::ResultsDb;
use egt_core::transcript::{parse_full_turn, scan_turns, split_frontmatter};

/// Export run data in various formats.
#[derive(Debug, Args)]
pub struct ExportArgs {
    #[command(subcommand)]
    pub command: ExportCommand,
}

#[derive(Debug, Subcommand)]
pub enum ExportCommand {
    /// Export a full run transcript.
    Transcript(TranscriptArgs),
    /// Export denormalized results.
    Results(ResultsExportArgs),
    /// Export per-turn data across runs.
    Turns(TurnsArgs),
    /// Export harness metrics.
    Metrics(MetricsArgs),
}

#[derive(Debug, Args)]
pub struct TranscriptArgs {
    /// Run directory or shortcode.
    pub run: String,
    /// Output as JSON instead of markdown.
    #[arg(long)]
    pub json: bool,
}

#[derive(Debug, Args)]
pub struct ResultsExportArgs {
    /// Output as JSON.
    #[arg(long)]
    pub json: bool,
    /// Output as CSV (default).
    #[arg(long)]
    pub csv: bool,
}

#[derive(Debug, Args)]
pub struct TurnsArgs {
    /// Filter to school.
    #[arg(long)]
    pub school: Option<String>,
    /// Filter to shortcode.
    #[arg(long)]
    pub shortcode: Option<String>,
    /// Output as JSON.
    #[arg(long)]
    pub json: bool,
    /// Output as CSV (default).
    #[arg(long)]
    pub csv: bool,
}

#[derive(Debug, Args)]
pub struct MetricsArgs {
    /// Filter to shortcode.
    #[arg(long)]
    pub shortcode: Option<String>,
}

pub fn run(args: &ExportArgs) -> Result<()> {
    match &args.command {
        ExportCommand::Transcript(a) => run_transcript(a),
        ExportCommand::Results(a) => run_results(a),
        ExportCommand::Turns(a) => run_turns(a),
        ExportCommand::Metrics(a) => run_metrics(a),
    }
}

// ---------------------------------------------------------------------------
// Transcript
// ---------------------------------------------------------------------------

fn run_transcript(args: &TranscriptArgs) -> Result<()> {
    let run_dir = resolve_run_dir(&args.run)?;
    let config = read_run_config(&run_dir)
        .with_context(|| format!("Cannot read RUN-CONFIG.env in {}", run_dir.display()))?;
    let school = config.school().unwrap_or("unknown").to_string();

    let turns = scan_turns(&run_dir, &school);
    if turns.is_empty() {
        eprintln!(
            "No turns found for school '{}' in {}",
            school,
            run_dir.display()
        );
        return Ok(());
    }

    if args.json {
        transcript_json(&run_dir, &config, &turns)
    } else {
        transcript_markdown(&config, &turns)
    }
}

fn transcript_markdown(
    config: &egt_core::types::RunConfig,
    turns: &[(u32, std::path::PathBuf)],
) -> Result<()> {
    // Config header
    println!("# Transcript: {}", config.get("SHORTCODE").unwrap_or("?"));
    println!();
    println!("- **School:** {}", config.school().unwrap_or("?"));
    println!(
        "- **Defender:** {}",
        config.get("DEFENDER_NAME").unwrap_or("?")
    );
    println!(
        "- **Challenger:** {}",
        config.get("CHALLENGER_NAME").unwrap_or("?")
    );
    if config.get("REFEREE_ENABLED") == Some("true") {
        println!(
            "- **Referee:** {}",
            config.get("REFEREE_NAME").unwrap_or("?")
        );
    }
    println!("- **Started:** {}", config.get("STARTED_AT").unwrap_or("?"));
    println!();

    for (i, (_seq, path)) in turns.iter().enumerate() {
        if i > 0 {
            println!("---");
            println!();
        }
        let content = fs::read_to_string(path)
            .with_context(|| format!("Failed to read turn file: {}", path.display()))?;

        // Echo frontmatter fields as a brief header
        if let Ok((yaml_str, body)) = split_frontmatter(&content) {
            println!("**Turn {}**", _seq);
            // Print key frontmatter fields inline
            for line in yaml_str.lines() {
                let line = line.trim();
                if !line.is_empty() {
                    println!("> {}", line);
                }
            }
            println!();
            print!("{}", body);
            if !body.ends_with('\n') {
                println!();
            }
        } else {
            // No frontmatter — print raw
            print!("{}", content);
            if !content.ends_with('\n') {
                println!();
            }
        }
        println!();
    }
    Ok(())
}

fn transcript_json(
    run_dir: &Path,
    config: &egt_core::types::RunConfig,
    turns: &[(u32, std::path::PathBuf)],
) -> Result<()> {
    // Config as JSON object
    let config_obj: Value = {
        let mut map = serde_json::Map::new();
        let mut entries: Vec<_> = config.entries.iter().collect();
        entries.sort_by_key(|(k, _)| (*k).clone());
        for (k, v) in entries {
            map.insert(k.clone(), Value::String(v.clone()));
        }
        Value::Object(map)
    };

    // Result (from RESULT.json if it exists)
    let result_path = run_dir.join("RESULT.json");
    let result_obj: Value = if result_path.exists() {
        let text = fs::read_to_string(&result_path)
            .with_context(|| format!("Failed to read {}", result_path.display()))?;
        serde_json::from_str(&text)
            .with_context(|| format!("Failed to parse {}", result_path.display()))?
    } else {
        Value::Null
    };

    // Turns array
    let mut turns_arr = Vec::new();
    for (_seq, path) in turns {
        let (meta, body) = parse_full_turn(path)
            .with_context(|| format!("Failed to parse turn: {}", path.display()))?;

        let mut turn_obj = serde_json::Map::new();
        turn_obj.insert("seq".into(), json!(meta.seq));
        turn_obj.insert("role".into(), json!(meta.role.as_deref().unwrap_or("")));
        turn_obj.insert("type".into(), json!(meta.type_.as_deref().unwrap_or("")));
        turn_obj.insert("agent".into(), json!(meta.agent.as_deref().unwrap_or("")));
        turn_obj.insert(
            "timestamp".into(),
            json!(meta.timestamp.as_deref().unwrap_or("")),
        );
        turn_obj.insert(
            "active_line".into(),
            json!(meta.active_line.as_deref().unwrap_or("")),
        );
        turn_obj.insert(
            "replying_to".into(),
            match meta.replying_to {
                Some(n) => json!(n),
                None => Value::Null,
            },
        );
        turn_obj.insert(
            "result_status".into(),
            json!(meta.result_status.as_deref().unwrap_or("")),
        );
        // Include extra fields
        for (k, v) in &meta.extra {
            turn_obj.insert(k.clone(), yaml_to_json(v));
        }
        turn_obj.insert("body".into(), json!(body));
        turns_arr.push(Value::Object(turn_obj));
    }

    let output = json!({
        "config": config_obj,
        "result": result_obj,
        "turns": turns_arr,
    });

    println!("{}", serde_json::to_string_pretty(&output)?);
    Ok(())
}

/// Convert a serde_yaml::Value to a serde_json::Value.
fn yaml_to_json(v: &serde_yaml::Value) -> Value {
    match v {
        serde_yaml::Value::Null => Value::Null,
        serde_yaml::Value::Bool(b) => json!(b),
        serde_yaml::Value::Number(n) => {
            if let Some(i) = n.as_i64() {
                json!(i)
            } else if let Some(u) = n.as_u64() {
                json!(u)
            } else if let Some(f) = n.as_f64() {
                json!(f)
            } else {
                Value::Null
            }
        }
        serde_yaml::Value::String(s) => json!(s),
        serde_yaml::Value::Sequence(seq) => Value::Array(seq.iter().map(yaml_to_json).collect()),
        serde_yaml::Value::Mapping(map) => {
            let mut obj = serde_json::Map::new();
            for (k, v) in map {
                let key = match k {
                    serde_yaml::Value::String(s) => s.clone(),
                    other => format!("{:?}", other),
                };
                obj.insert(key, yaml_to_json(v));
            }
            Value::Object(obj)
        }
        serde_yaml::Value::Tagged(tagged) => yaml_to_json(&tagged.value),
    }
}

// ---------------------------------------------------------------------------
// Results
// ---------------------------------------------------------------------------

fn run_results(args: &ResultsExportArgs) -> Result<()> {
    let runs_dir =
        find_runs_dir().context("Cannot find papers/epistemology-game/runs/ directory.")?;
    let db = ResultsDb::load(&runs_dir)?;

    let use_json = args.json && !args.csv;

    if use_json {
        results_json(&db)
    } else {
        results_csv(&db)
    }
}

fn results_csv(db: &ResultsDb) -> Result<()> {
    // Header: all result fields + registry fields (excluding duplicate shortcode/school)
    println!(
        "shortcode,school,recorded_at,status,winner_role,winner_name,\
         loser_role,loser_name,termination_reason,final_turn,\
         referee_involved,referee_name,result_path,\
         started_at,run_dir,defender_name,defender_launcher,defender_model,\
         challenger_name,challenger_launcher,challenger_model,\
         referee_enabled,reg_referee_name,referee_launcher,referee_model,\
         reg_status,notes"
    );

    for res in &db.results {
        let reg = db.registry_for_shortcode(&res.shortcode);
        let empty = egt_core::results::RegistryRow::default();
        let r = reg.unwrap_or(&empty);

        println!(
            "{},{},{},{},{},{},{},{},{},{},{},{},{},{},{},{},{},{},{},{},{},{},{},{},{},{},{}",
            res.shortcode,
            res.school,
            res.recorded_at,
            res.status,
            res.winner_role,
            res.winner_name,
            res.loser_role,
            res.loser_name,
            csv_escape(&res.termination_reason),
            res.final_turn,
            res.referee_involved,
            res.referee_name,
            res.result_path,
            r.started_at,
            r.run_dir,
            r.defender_name,
            r.defender_launcher,
            r.defender_model,
            r.challenger_name,
            r.challenger_launcher,
            r.challenger_model,
            r.referee_enabled,
            r.referee_name,
            r.referee_launcher,
            r.referee_model,
            r.status,
            csv_escape(&r.notes),
        );
    }
    Ok(())
}

fn results_json(db: &ResultsDb) -> Result<()> {
    let mut rows = Vec::new();
    for res in &db.results {
        let reg = db.registry_for_shortcode(&res.shortcode);

        let mut obj = serde_json::Map::new();
        obj.insert("shortcode".into(), json!(res.shortcode));
        obj.insert("school".into(), json!(res.school));
        obj.insert("recorded_at".into(), json!(res.recorded_at));
        obj.insert("status".into(), json!(res.status));
        obj.insert("winner_role".into(), json!(res.winner_role));
        obj.insert("winner_name".into(), json!(res.winner_name));
        obj.insert("loser_role".into(), json!(res.loser_role));
        obj.insert("loser_name".into(), json!(res.loser_name));
        obj.insert("termination_reason".into(), json!(res.termination_reason));
        obj.insert("final_turn".into(), json!(res.final_turn));
        obj.insert("referee_involved".into(), json!(res.referee_involved));
        obj.insert("referee_name".into(), json!(res.referee_name));
        obj.insert("result_path".into(), json!(res.result_path));

        if let Some(r) = reg {
            obj.insert("started_at".into(), json!(r.started_at));
            obj.insert("run_dir".into(), json!(r.run_dir));
            obj.insert("defender_name".into(), json!(r.defender_name));
            obj.insert("defender_launcher".into(), json!(r.defender_launcher));
            obj.insert("defender_model".into(), json!(r.defender_model));
            obj.insert("challenger_name".into(), json!(r.challenger_name));
            obj.insert("challenger_launcher".into(), json!(r.challenger_launcher));
            obj.insert("challenger_model".into(), json!(r.challenger_model));
            obj.insert("referee_enabled".into(), json!(r.referee_enabled));
            obj.insert("reg_referee_name".into(), json!(r.referee_name));
            obj.insert("referee_launcher".into(), json!(r.referee_launcher));
            obj.insert("referee_model".into(), json!(r.referee_model));
            obj.insert("reg_status".into(), json!(r.status));
            obj.insert("notes".into(), json!(r.notes));
        }

        rows.push(Value::Object(obj));
    }

    println!("{}", serde_json::to_string_pretty(&rows)?);
    Ok(())
}

/// Escape a value for CSV output: wrap in quotes if it contains commas,
/// quotes, or newlines.
fn csv_escape(s: &str) -> String {
    if s.contains(',') || s.contains('"') || s.contains('\n') {
        format!("\"{}\"", s.replace('"', "\"\""))
    } else {
        s.to_string()
    }
}

// ---------------------------------------------------------------------------
// Turns
// ---------------------------------------------------------------------------

fn run_turns(args: &TurnsArgs) -> Result<()> {
    let runs_dir =
        find_runs_dir().context("Cannot find papers/epistemology-game/runs/ directory.")?;
    let dirs = collect_run_dirs(&runs_dir);

    let use_json = args.json && !args.csv;

    // Collect turn rows
    let mut rows: Vec<BTreeMap<String, String>> = Vec::new();

    for dir in &dirs {
        let config = match read_run_config(dir) {
            Some(c) => c,
            None => continue,
        };
        let shortcode = match config.get("SHORTCODE") {
            Some(s) => s.to_string(),
            None => continue,
        };
        let school = match config.school() {
            Some(s) => s.to_string(),
            None => continue,
        };

        // Apply filters
        if let Some(ref filter_school) = args.school {
            if school != *filter_school {
                continue;
            }
        }
        if let Some(ref filter_shortcode) = args.shortcode {
            if shortcode != *filter_shortcode {
                continue;
            }
        }

        let turns = scan_turns(dir, &school);
        for (_seq, path) in &turns {
            match parse_full_turn(path) {
                Ok((meta, body)) => {
                    let word_count = body.split_whitespace().count();
                    let mut row = BTreeMap::new();
                    row.insert("shortcode".into(), shortcode.clone());
                    row.insert("school".into(), school.clone());
                    row.insert("seq".into(), meta.seq.to_string());
                    row.insert("role".into(), meta.role.unwrap_or_default());
                    row.insert("type".into(), meta.type_.unwrap_or_default());
                    row.insert("agent".into(), meta.agent.unwrap_or_default());
                    row.insert("active_line".into(), meta.active_line.unwrap_or_default());
                    row.insert("word_count".into(), word_count.to_string());
                    row.insert("timestamp".into(), meta.timestamp.unwrap_or_default());
                    rows.push(row);
                }
                Err(e) => {
                    eprintln!("warning: failed to parse {}: {}", path.display(), e);
                }
            }
        }
    }

    eprintln!("{} turns collected", rows.len());

    if use_json {
        turns_json(&rows)
    } else {
        turns_csv(&rows)
    }
}

fn turns_csv(rows: &[BTreeMap<String, String>]) -> Result<()> {
    let columns = [
        "shortcode",
        "school",
        "seq",
        "role",
        "type",
        "agent",
        "active_line",
        "word_count",
        "timestamp",
    ];
    println!("{}", columns.join(","));
    for row in rows {
        let vals: Vec<String> = columns
            .iter()
            .map(|c| csv_escape(row.get(*c).map(|s| s.as_str()).unwrap_or("")))
            .collect();
        println!("{}", vals.join(","));
    }
    Ok(())
}

fn turns_json(rows: &[BTreeMap<String, String>]) -> Result<()> {
    let arr: Vec<Value> = rows
        .iter()
        .map(|row| {
            let mut obj = serde_json::Map::new();
            for (k, v) in row {
                // Attempt to parse seq and word_count as numbers
                if k == "seq" || k == "word_count" {
                    if let Ok(n) = v.parse::<u64>() {
                        obj.insert(k.clone(), json!(n));
                        continue;
                    }
                }
                obj.insert(k.clone(), json!(v));
            }
            Value::Object(obj)
        })
        .collect();
    println!("{}", serde_json::to_string_pretty(&arr)?);
    Ok(())
}

// ---------------------------------------------------------------------------
// Metrics
// ---------------------------------------------------------------------------

fn run_metrics(args: &MetricsArgs) -> Result<()> {
    let runs_dir =
        find_runs_dir().context("Cannot find papers/epistemology-game/runs/ directory.")?;
    let dirs = collect_run_dirs(&runs_dir);

    let mut count = 0u64;

    for dir in &dirs {
        let config = match read_run_config(dir) {
            Some(c) => c,
            None => continue,
        };
        let shortcode = match config.get("SHORTCODE") {
            Some(s) => s.to_string(),
            None => continue,
        };
        let school = match config.school() {
            Some(s) => s.to_string(),
            None => continue,
        };

        // Apply shortcode filter
        if let Some(ref filter) = args.shortcode {
            if shortcode != *filter {
                continue;
            }
        }

        let logs_dir = dir.join("logs");
        if !logs_dir.is_dir() {
            continue;
        }

        // Glob for metrics JSONL files
        let entries = match fs::read_dir(&logs_dir) {
            Ok(e) => e,
            Err(_) => continue,
        };

        for entry in entries.flatten() {
            let path = entry.path();
            let filename = match path.file_name().and_then(|n| n.to_str()) {
                Some(f) => f.to_string(),
                None => continue,
            };

            if !(filename.ends_with("-metrics.jsonl")
                || filename.ends_with("-harness-metrics.jsonl"))
            {
                continue;
            }

            let text = match fs::read_to_string(&path) {
                Ok(t) => t,
                Err(e) => {
                    eprintln!("warning: failed to read {}: {}", path.display(), e);
                    continue;
                }
            };

            for line in text.lines() {
                let line = line.trim();
                if line.is_empty() {
                    continue;
                }

                // Try to parse as JSON and inject shortcode/school
                match serde_json::from_str::<Value>(line) {
                    Ok(Value::Object(mut map)) => {
                        map.insert("shortcode".into(), json!(shortcode));
                        map.insert("school".into(), json!(school));
                        println!("{}", Value::Object(map));
                        count += 1;
                    }
                    Ok(other) => {
                        // Wrap non-object JSON with metadata
                        let wrapper = json!({
                            "shortcode": shortcode,
                            "school": school,
                            "data": other,
                        });
                        println!("{}", wrapper);
                        count += 1;
                    }
                    Err(e) => {
                        eprintln!("warning: invalid JSON in {}: {}", path.display(), e);
                    }
                }
            }
        }
    }

    eprintln!("{} metric events exported", count);
    Ok(())
}
