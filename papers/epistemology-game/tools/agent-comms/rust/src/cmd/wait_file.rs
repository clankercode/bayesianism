use anyhow::{Context, Result};
use clap::Parser;
use regex::Regex;
use std::fs;
use std::path::PathBuf;
use std::time::{Duration, Instant};

use crate::util::ExitCode;
use crate::watcher::FileWatcher;

/// Wait for a file matching pattern and sequence criteria
///
/// Generic command with full flexibility. For epistemology-game runs,
/// consider using 'wait-turn' instead which has pre-configured defaults.
///
/// Examples:
///   # Wait for any markdown file
///   agent-comms wait-file ./runs --pattern '*.md'
///
///   # Wait for turn files with sequence > 5
///   agent-comms wait-file ./runs \
///     --pattern '^[0-9]{3}-.*\.md$' \
///     --seq-pattern '^(\d{3})-' \
///     --after 5
#[derive(Parser)]
pub struct Args {
    /// Directory to watch
    #[arg(value_name = "DIRECTORY")]
    pub dir: PathBuf,

    /// File pattern to match (regex)
    #[arg(short, long, default_value = ".*")]
    pub pattern: String,

    /// Pattern with capture group to extract sequence number
    /// Example: '^(\d{3})-' extracts 001 from '001-file.md'
    #[arg(short, long)]
    pub seq_pattern: Option<String>,

    /// Only return files with sequence > N
    #[arg(short, long, default_value = "0")]
    pub after: u32,

    /// Maximum wait time in seconds (0 = forever)
    #[arg(short, long, default_value = "240")]
    pub timeout: u64,

    /// Polling interval in milliseconds (fallback mode)
    #[arg(long, default_value = "100")]
    pub poll_interval: u64,

    /// Output format
    #[arg(short, long, default_value = "path", value_parser = ["path", "seq", "basename", "json"])]
    pub output: String,

    /// Sort order for multiple matches
    #[arg(long, default_value = "seq", value_parser = ["seq", "name", "mtime"])]
    pub sort: String,

    /// Keep watching and output each new match
    #[arg(long)]
    pub continuous: bool,
}

pub fn run(args: Args) -> Result<()> {
    // Validate directory
    if !args.dir.is_dir() {
        return Err(anyhow::anyhow!(
            "Not a directory: {}",
            args.dir.display()
        ));
    }

    // Compile pattern
    let pattern = Regex::new(&args.pattern)
        .with_context(|| format!("Invalid pattern: {}", args.pattern))?;

    // Compile sequence pattern if provided
    let seq_pattern = args
        .seq_pattern
        .as_ref()
        .map(|p| Regex::new(p).with_context(|| format!("Invalid seq-pattern: {}", p)))
        .transpose()?;

    let timeout = if args.timeout == 0 {
        Duration::MAX
    } else {
        Duration::from_secs(args.timeout)
    };

    let start = Instant::now();
    let mut last_after = args.after;

    // Create watcher
    let mut watcher = FileWatcher::new(&args.dir, args.poll_interval)?;

    loop {
        // Check current files
        if let Some(result) = scan_and_find(
            &args.dir,
            &pattern,
            seq_pattern.as_ref(),
            last_after,
            &args.sort,
            &args.output,
        )? {
            println!("{}", result.output);

            if !args.continuous {
                return Ok(());
            }

            // Update last_after for continuous mode
            if let Some(seq) = result.seq {
                last_after = seq;
            }
        }

        // Check timeout
        let elapsed = start.elapsed();
        if elapsed >= timeout {
            return Err(ExitCode(124).into());
        }

        // Wait for next event or poll
        let remaining = timeout - elapsed;
        let should_check = watcher.wait(remaining)?;

        if !should_check {
            // Timeout reached during wait
            return Err(ExitCode(124).into());
        }
    }
}

struct MatchResult {
    output: String,
    seq: Option<u32>,
}

fn scan_and_find(
    dir: &PathBuf,
    pattern: &Regex,
    seq_pattern: Option<&Regex>,
    after: u32,
    sort: &str,
    output_format: &str,
) -> Result<Option<MatchResult>> {
    let mut matches: Vec<(PathBuf, u32, u32)> = Vec::new(); // (path, seq, mtime_secs)

    for entry in fs::read_dir(dir).context("Failed to read directory")? {
        let entry = entry?;
        let path = entry.path();

        if !path.is_file() {
            continue;
        }

        let filename = path
            .file_name()
            .and_then(|n| n.to_str())
            .unwrap_or("");

        if !pattern.is_match(filename) {
            continue;
        }

        // Extract sequence number
        let seq = if let Some(sp) = seq_pattern {
            sp.captures(filename)
                .and_then(|caps| caps.get(1))
                .and_then(|m| m.as_str().parse::<u32>().ok())
        } else {
            None
        };

        // Check if sequence > after
        let seq_val = seq.unwrap_or(0);
        if seq_val <= after {
            continue;
        }

        // Get mtime for sorting
        let mtime = entry
            .metadata()
            .ok()
            .and_then(|m| m.modified().ok())
            .and_then(|t| t.duration_since(std::time::UNIX_EPOCH).ok())
            .map(|d| d.as_secs() as u32)
            .unwrap_or(0);

        matches.push((path, seq_val, mtime));
    }

    if matches.is_empty() {
        return Ok(None);
    }

    // Sort matches
    match sort {
        "seq" => matches.sort_by_key(|m| m.1),
        "mtime" => matches.sort_by_key(|m| m.2),
        _ => matches.sort_by(|a, b| a.0.cmp(&b.0)), // name
    }

    // Take first match
    let (path, seq, _) = &matches[0];

    let output = match output_format {
        "seq" => seq.to_string(),
        "basename" => path
            .file_name()
            .and_then(|n| n.to_str())
            .unwrap_or("")
            .to_string(),
        "json" => {
            let basename = path.file_name().and_then(|n| n.to_str()).unwrap_or("");
            format!(
                r#"{{"path":"{}","seq":{},"basename":"{}"}}"#,
                path.display(),
                seq,
                basename
            )
        }
        _ => path.to_string_lossy().to_string(),
    };

    Ok(Some(MatchResult {
        output,
        seq: Some(*seq),
    }))
}
