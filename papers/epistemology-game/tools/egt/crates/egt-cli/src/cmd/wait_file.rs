use std::io::Write;
use std::path::PathBuf;
use std::time::{Duration, Instant};

use anyhow::{bail, Result};
use clap::Args;

use egt_core::error::EXIT_TIMEOUT;
use egt_core::glob::glob_match;
use egt_core::transcript::extract_seq;
use egt_core::types::OutputMode;
use egt_core::watcher::FileWatcher;

/// Wait for a file matching a glob pattern and optional sequence criteria.
///
/// A more general version of `wait-turn` that works with any filename
/// pattern, not just epistemology-game turn files.
#[derive(Debug, Args)]
pub struct WaitFileArgs {
    /// Directory to watch.
    pub directory: PathBuf,

    /// Glob pattern to match filenames against.
    #[arg(short, long, default_value = "*")]
    pub pattern: String,

    /// Wait for sequence > N (extracted from first 3 digits of filename).
    #[arg(short, long, default_value_t = 0)]
    pub after: u32,

    /// Timeout in seconds (0 = wait forever).
    #[arg(short, long, default_value_t = 90)]
    pub timeout: u64,

    /// Polling interval in milliseconds.
    #[arg(long, default_value_t = 100)]
    pub poll_interval: u64,

    /// Output format: path, seq, basename, or json.
    #[arg(short, long, default_value = "path")]
    pub output: String,
}

pub fn run(args: &WaitFileArgs) -> Result<()> {
    if !args.directory.is_dir() {
        bail!("Not a directory: {}", args.directory.display());
    }

    let output_mode = parse_output_mode(&args.output)?;

    let timeout = if args.timeout == 0 {
        Duration::MAX
    } else {
        Duration::from_secs(args.timeout)
    };

    let start = Instant::now();
    let mut watcher = FileWatcher::new(&args.directory, args.poll_interval)?;

    loop {
        if let Some(result) = scan_and_find(&args.directory, &args.pattern, args.after)? {
            let elapsed = start.elapsed();
            eprintln!(
                "# egt: found file '{}' after {:.2}s",
                result.basename,
                elapsed.as_secs_f64()
            );

            match output_mode {
                OutputMode::Seq => {
                    let seq = extract_seq(&result.basename).unwrap_or(0);
                    println!("{}", seq);
                }
                OutputMode::Basename => println!("{}", result.basename),
                OutputMode::Json => {
                    let seq = extract_seq(&result.basename).unwrap_or(0);
                    println!(
                        r#"{{"path":"{}","seq":{},"basename":"{}","wait_duration_ms":{}}}"#,
                        result.path.display(),
                        seq,
                        result.basename,
                        elapsed.as_millis()
                    );
                }
                OutputMode::Path => println!("{}", result.path.display()),
            }
            return Ok(());
        }

        let elapsed = start.elapsed();
        if elapsed >= timeout {
            eprintln!(
                "# egt: timeout after {:.2}s (limit: {}s)",
                elapsed.as_secs_f64(),
                args.timeout
            );
            std::io::stderr().flush().ok();
            std::process::exit(EXIT_TIMEOUT);
        }

        let remaining = timeout - elapsed;
        if !watcher.wait(remaining)? {
            std::process::exit(EXIT_TIMEOUT);
        }
    }
}

struct MatchResult {
    path: PathBuf,
    basename: String,
}

fn scan_and_find(dir: &PathBuf, pattern: &str, after: u32) -> Result<Option<MatchResult>> {
    let mut best_match: Option<MatchResult> = None;
    let mut best_seq = u32::MAX;

    let entries = std::fs::read_dir(dir)?;

    for entry in entries {
        let entry = entry?;
        let path = entry.path();

        if !path.is_file() {
            continue;
        }

        let filename = match path.file_name().and_then(|n| n.to_str()) {
            Some(f) => f.to_string(),
            None => continue,
        };

        if !glob_match(pattern, &filename) {
            continue;
        }

        if let Some(seq) = extract_seq(&filename) {
            if seq <= after {
                continue;
            }
            if seq < best_seq {
                best_seq = seq;
                best_match = Some(MatchResult {
                    path,
                    basename: filename,
                });
            }
        } else if best_match.is_none() {
            best_match = Some(MatchResult {
                path,
                basename: filename,
            });
        }
    }

    Ok(best_match)
}

fn parse_output_mode(s: &str) -> Result<OutputMode> {
    match s {
        "path" => Ok(OutputMode::Path),
        "seq" => Ok(OutputMode::Seq),
        "basename" => Ok(OutputMode::Basename),
        "json" => Ok(OutputMode::Json),
        other => bail!(
            "Unknown output mode: '{}'. Expected: path, seq, basename, json",
            other
        ),
    }
}
