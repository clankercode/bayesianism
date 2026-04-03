use std::fs;
use std::path::Path;

use crate::util::{self, Result};

const HELP: &str = r#"Check the current state of a run without waiting

Usage: agent-comms check-turn <RUN-DIR> [OPTIONS]

Options:
  -s, --school <SLUG>      School slug (auto-detected)
  -o, --output <MODE>      Output: text|json [default: text]
  -h, --help               Print help

Exit codes:
  0 Run is active, latest turn info printed
  1 Error reading run directory
  2 Run appears complete (result_status: recorded)

Examples:
  # Quick status check
  agent-comms check-turn ./runs/biss-zzz-001

  # JSON output for scripting
  agent-comms check-turn ./runs/biss-zzz-001 --output json | jq '.latest_turn.seq'
"#;

pub fn run(args: &[String]) -> Result<()> {
    let mut dir_path: Option<String> = None;
    let mut output_json = false;
    let mut school_override: Option<String> = None;

    let mut parser = lexopt::Parser::from_args(args.iter().map(|s| s.as_str()));
    while let Some(arg) = parser.next().map_err(|e| util::AppError(e.to_string()))? {
        use lexopt::Arg::*;
        match arg {
            Short('s') | Long("school") => {
                school_override = Some(parser.value().map_err(|e| util::AppError(e.to_string()))?.to_string_lossy().to_string());
            }
            Short('o') | Long("output") => {
                let val = parser.value().map_err(|e| util::AppError(e.to_string()))?;
                output_json = val.to_string_lossy() == "json";
            }
            Short('h') | Long("help") => {
                println!("{}", HELP);
                return Ok(());
            }
            lexopt::Arg::Value(val) => {
                if dir_path.is_none() {
                    dir_path = Some(val.to_string_lossy().to_string());
                }
            }
            _ => {}
        }
    }

    let dir_path = dir_path.ok_or_else(|| util::AppError("RUN-DIR is required".to_string()))?;
    
    if !Path::new(&dir_path).is_dir() {
        return util::err(format!("Not a directory: {}", dir_path));
    }

    let school = match school_override {
        Some(s) => s,
        None => util::get_school(Path::new(&dir_path))
            .ok_or_else(|| util::AppError(
                "Could not auto-detect school from RUN-CONFIG.env. Provide --school.".to_string()
            ))?,
    };

    // Scan all turns
    let mut turn_count = 0u32;
    let mut latest_seq = 0u32;
    let mut latest_filename: Option<String> = None;

    let entries = fs::read_dir(&dir_path).map_err(|e| util::AppError(format!("Failed to read directory: {}", e)))?;

    let suffix = format!("-epistgame-{}.md", school);

    for entry in entries {
        let entry = entry.map_err(|e| util::AppError(format!("Failed to read entry: {}", e)))?;
        let path = entry.path();

        if !path.is_file() {
            continue;
        }

        let filename = path.file_name()
            .and_then(|n| n.to_str())
            .unwrap_or("");

        if !filename.ends_with(&suffix) {
            continue;
        }

        let seq = util::extract_seq(filename)
            .ok_or_else(|| util::AppError(format!("Failed to parse sequence from: {}", filename)))?;

        turn_count += 1;
        if seq > latest_seq {
            latest_seq = seq;
            latest_filename = Some(filename.to_string());
        }
    }

    if output_json {
        if turn_count == 0 {
            println!(r#"{{"status":"empty","latest_turn":null,"turn_count":0}}"#);
        } else {
            println!(r#"{{"status":"active","latest_turn":{{"seq":{},"filename":"{}"}},"turn_count":{}}}"#,
                latest_seq, latest_filename.unwrap(), turn_count);
        }
    } else {
        println!("Run: {}", dir_path);
        println!("School: {}", school);
        if turn_count == 0 {
            println!("Status: No turns found");
        } else {
            println!("Turn count: {}", turn_count);
            println!("Latest turn: {} ({})", latest_seq, latest_filename.unwrap());
            println!("Status: Active");
        }
    }

    Ok(())
}
