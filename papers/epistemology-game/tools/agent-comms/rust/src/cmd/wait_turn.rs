
use std::fs;
use std::io::Write;
use std::path::Path;
use std::time::{Duration, Instant};

use crate::util::{self, Result};
use crate::watcher::FileWatcher;

const HELP: &str = r#"Wait for the next numbered turn file in an epistemology-game run

Usage: agent-comms wait-turn <RUN-DIR> [OPTIONS]

Arguments:
  <RUN-DIR>    Path to the run directory

Options:
  -a, --after <N>          Last seen turn number [default: 0]
  -s, --school <SLUG>      School slug (auto-detected from RUN-CONFIG.env)
  -t, --timeout <SEC>      Timeout in seconds [default: 240]
      --poll-interval <MS> Polling interval [default: 100]
  -o, --output <MODE>      Output: path|seq|basename|json [default: path]
  -h, --help               Print help

Exit codes:
  0   Success - next turn file found
  124 Timeout - no new turn within timeout period
  1   Error - invalid directory, missing config, etc.

Examples:
  # Wait for turn 006 in a biss run
  agent-comms wait-turn ./runs/biss-zzz-001 --after 005

  # Output just the sequence number for shell loops
  next=$(agent-comms wait-turn ./runs/biss-zzz-001 --after 5 --output seq)

File format expected:
  <DDD>-epistgame-<school>.md where DDD is a 3-digit zero-padded number
  Example: 001-epistgame-biss.md
"#;

pub fn run(args: &[String]) -> Result<()> {
    let mut dir_path: Option<String> = None;
    let mut after: u32 = 0;
    let mut timeout_sec: u64 = 240;
    let mut poll_interval_ms: u64 = 100;
    let mut output_mode = OutputMode::Path;
    let mut school_override: Option<String> = None;

    // Parse arguments with lexopt
    let mut parser = lexopt::Parser::from_args(args.iter().map(|s| s.as_str()));
    while let Some(arg) = parser.next().map_err(|e| util::AppError(e.to_string()))? {
        use lexopt::Arg::*;
        match arg {
            Short('a') | Long("after") => {
                let val = parser.value().map_err(|e| util::AppError(e.to_string()))?;
                let val_str = val.to_string_lossy();
                after = val_str.parse().map_err(|_| util::AppError(format!("Invalid --after: {}", val_str)))?;
            }
            Short('s') | Long("school") => {
                school_override = Some(parser.value().map_err(|e| util::AppError(e.to_string()))?.to_string_lossy().to_string());
            }
            Short('t') | Long("timeout") => {
                let val = parser.value().map_err(|e| util::AppError(e.to_string()))?;
                let val_str = val.to_string_lossy();
                timeout_sec = val_str.parse().map_err(|_| util::AppError(format!("Invalid --timeout: {}", val_str)))?;
            }
            Long("poll-interval") => {
                let val = parser.value().map_err(|e| util::AppError(e.to_string()))?;
                let val_str = val.to_string_lossy();
                poll_interval_ms = val_str.parse().map_err(|_| util::AppError(format!("Invalid --poll-interval: {}", val_str)))?;
            }
            Short('o') | Long("output") => {
                let val = parser.value().map_err(|e| util::AppError(e.to_string()))?;
                let val_str = val.to_string_lossy();
                output_mode = match val_str.as_ref() {
                    "seq" => OutputMode::Seq,
                    "basename" => OutputMode::Basename,
                    "json" => OutputMode::Json,
                    "path" => OutputMode::Path,
                    _ => return util::err(format!("Unknown output mode: {}", val_str)),
                };
            }
            Short('h') | Long("help") => {
                println!("{}", HELP);
                return Ok(());
            }
            Value(val) => {
                if dir_path.is_none() {
                    dir_path = Some(val.to_string_lossy().to_string());
                }
            }
            _ => {}
        }
    }

    let dir_path = dir_path.ok_or_else(|| util::AppError("RUN-DIR is required".to_string()))?;
    
    // Validate directory
    if !Path::new(&dir_path).is_dir() {
        return util::err(format!("Not a directory: {}", dir_path));
    }

    // Get school
    let school = match school_override {
        Some(s) => s,
        None => util::get_school(Path::new(&dir_path))
            .ok_or_else(|| util::AppError(
                "Could not auto-detect school from RUN-CONFIG.env. Provide --school or ensure SCHOOL is set.".to_string()
            ))?,
    };

    let timeout = if timeout_sec == 0 {
        Duration::MAX
    } else {
        Duration::from_secs(timeout_sec)
    };

    let start = Instant::now();
    let last_after = after;

    // Create watcher
    let mut watcher = FileWatcher::new(Path::new(&dir_path), poll_interval_ms)?;

    loop {
        // Check current files
        if let Some(result) = scan_and_find(
            &dir_path,
            &school,
            last_after,
        )? {
            let elapsed = start.elapsed();
            let secs = elapsed.as_secs_f64();
            
            // Print status to stderr
            eprintln!("# agent-comms: found turn {} after {:.2}s", result.seq, secs);
            
            match output_mode {
                OutputMode::Seq => println!("{}", result.seq),
                OutputMode::Basename => println!("{}", result.basename),
                OutputMode::Json => {
                    println!(r#"{{"path":"{}","seq":{},"basename":"{}","wait_duration_ms":{}}}"#, 
                        result.path, result.seq, result.basename, elapsed.as_millis());
                }
                OutputMode::Path => println!("{}", result.path),
            }
            return Ok(());
        }
        


        // Check timeout
        let elapsed = start.elapsed();
        if elapsed >= timeout {
            let secs = elapsed.as_secs_f64();
            eprintln!("# agent-comms: timeout after {:.2}s (limit: {}s)", secs, timeout_sec);
            std::io::stderr().flush().ok();
            std::process::exit(124);
        }

        // Wait for next event or poll
        let remaining = timeout - elapsed;
        if !watcher.wait(remaining)? {
            std::process::exit(124);
        }
    }
}

#[derive(Clone, Copy)]
enum OutputMode {
    Path,
    Seq,
    Basename,
    Json,
}

struct MatchResult {
    path: String,
    basename: String,
    seq: u32,
}

fn scan_and_find(
    dir: &str,
    school: &str,
    after: u32,
) -> Result<Option<MatchResult>> {
    let mut best_match: Option<MatchResult> = None;

    let entries = fs::read_dir(dir).map_err(|e| util::AppError(format!("Failed to read directory: {}", e)))?;

    for entry in entries {
        let entry = entry.map_err(|e| util::AppError(format!("Failed to read entry: {}", e)))?;
        let path = entry.path();

        if !path.is_file() {
            continue;
        }

        let filename = path.file_name()
            .and_then(|n| n.to_str())
            .unwrap_or("");

        // Check pattern: DDD-epistgame-<school>.md
        let suffix = format!("-epistgame-{}.md", school);
        if !filename.ends_with(&suffix) {
            continue;
        }

        let seq = util::extract_seq(filename)
            .ok_or_else(|| util::AppError(format!("Failed to parse sequence from: {}", filename)))?;

        if seq <= after {
            continue;
        }

        // Keep the lowest seq match
        if best_match.is_none() || seq < best_match.as_ref().unwrap().seq {
            best_match = Some(MatchResult {
                path: path.to_string_lossy().to_string(),
                basename: filename.to_string(),
                seq,
            });
        }
    }

    Ok(best_match)
}
