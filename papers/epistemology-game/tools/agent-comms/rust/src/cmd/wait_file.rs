use std::fs;
use std::io::Write;
use std::path::Path;
use std::time::{Duration, Instant};

use crate::util::{self, Result};
use crate::watcher::FileWatcher;

const HELP: &str = r#"Wait for a file matching pattern and sequence criteria

Usage: agent-comms wait-file <DIRECTORY> [OPTIONS]

Options:
  -p, --pattern <PATTERN>    File pattern to match (glob) [default: *]
  -s, --seq-pattern <PAT>    Extract sequence (e.g., '???-') [default: ???-]
  -a, --after <N>            Wait for sequence > N [default: 0]
  -t, --timeout <SEC>        Max wait time [default: 240]
      --poll-interval <MS>   Polling interval [default: 100]
  -o, --output <MODE>        Output: path|seq|basename|json [default: path]
  -h, --help                 Print help

Exit codes:
  0   Success
  124 Timeout
  1   Error

Examples:
  # Wait for markdown files
  agent-comms wait-file ./runs --pattern '*.md'

  # Wait for numbered files
  agent-comms wait-file ./runs --pattern '???-*.md' --after 5
"#;

pub fn run(args: &[String]) -> Result<()> {
    let mut dir_path: Option<String> = None;
    let mut pattern: String = "*".to_string();
    let mut after: u32 = 0;
    let mut timeout_sec: u64 = 240;
    let mut poll_interval_ms: u64 = 100;
    let mut output_mode = OutputMode::Path;

    let mut parser = lexopt::Parser::from_args(args.iter().map(|s| s.as_str()));
    while let Some(arg) = parser.next().map_err(|e| util::AppError(e.to_string()))? {
        use lexopt::Arg::*;
        match arg {
            Short('p') | Long("pattern") => {
                pattern = parser.value().map_err(|e| util::AppError(e.to_string()))?.to_string_lossy().to_string();
            }
            Short('s') | Long("seq-pattern") => {
                let _val = parser.value().map_err(|e| util::AppError(e.to_string()))?;
                // seq-pattern is used implicitly when we extract seq from filename
            }
            Short('a') | Long("after") => {
                let val = parser.value().map_err(|e| util::AppError(e.to_string()))?;
                let val_str = val.to_string_lossy();
                after = val_str.parse().map_err(|_| util::AppError(format!("Invalid --after: {}", val_str)))?;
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

    let dir_path = dir_path.ok_or_else(|| util::AppError("DIRECTORY is required".to_string()))?;
    
    if !Path::new(&dir_path).is_dir() {
        return util::err(format!("Not a directory: {}", dir_path));
    }

    let timeout = if timeout_sec == 0 {
        Duration::MAX
    } else {
        Duration::from_secs(timeout_sec)
    };

    let start = Instant::now();

    let mut watcher = FileWatcher::new(Path::new(&dir_path), poll_interval_ms)?;

    loop {
        if let Some(result) = scan_and_find(&dir_path, &pattern, after)? {
            let elapsed = start.elapsed();
            let secs = elapsed.as_secs_f64();
            
            eprintln!("# agent-comms: found file '{}' after {:.2}s", result.basename, secs);
            
            match output_mode {
                OutputMode::Seq => {
                    if let Some(seq) = util::extract_seq(&result.basename) {
                        println!("{}", seq);
                    } else {
                        println!("0");
                    }
                }
                OutputMode::Basename => println!("{}", result.basename),
                OutputMode::Json => {
                    let seq = util::extract_seq(&result.basename).unwrap_or(0);
                    println!(r#"{{"path":"{}","seq":{},"basename":"{}","wait_duration_ms":{}}}"#, 
                        result.path, seq, result.basename, elapsed.as_millis());
                }
                OutputMode::Path => println!("{}", result.path),
            }
            return Ok(());
        }
        


        let elapsed = start.elapsed();
        if elapsed >= timeout {
            let secs = elapsed.as_secs_f64();
            eprintln!("# agent-comms: timeout after {:.2}s (limit: {}s)", secs, timeout_sec);
            std::io::stderr().flush().ok();
            std::process::exit(124);
        }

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
}

fn scan_and_find(dir: &str, pattern: &str, after: u32) -> Result<Option<MatchResult>> {
    let mut best_match: Option<MatchResult> = None;
    let mut best_seq = u32::MAX;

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

        if !util::glob_match(pattern, filename) {
            continue;
        }

        // Try to extract sequence
        if let Some(seq) = util::extract_seq(filename) {
            if seq <= after {
                continue;
            }
            if seq < best_seq {
                best_seq = seq;
                best_match = Some(MatchResult {
                    path: path.to_string_lossy().to_string(),
                    basename: filename.to_string(),
                });
            }
        } else if best_match.is_none() {
            // No sequence, just take first match
            best_match = Some(MatchResult {
                path: path.to_string_lossy().to_string(),
                basename: filename.to_string(),
            });
        }
    }

    Ok(best_match)
}
