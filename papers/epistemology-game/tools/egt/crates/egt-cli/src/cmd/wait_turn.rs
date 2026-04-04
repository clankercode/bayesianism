use std::io::Write;
use std::path::PathBuf;
use std::time::{Duration, Instant};

use anyhow::{bail, Result};
use clap::Args;

use egt_core::config;
use egt_core::error::EXIT_TIMEOUT;
use egt_core::transcript;
use egt_core::types::OutputMode;
use egt_core::watcher::FileWatcher;

/// Wait for the next numbered turn file in an epistemology-game run.
///
/// Watches the run directory for turn files matching the pattern
/// `DDD-epistgame-<school>.md` and exits when one with a sequence
/// number greater than `--after` appears.
#[derive(Debug, Args)]
pub struct WaitTurnArgs {
    /// Path to the run directory.
    pub run_dir: PathBuf,

    /// Last seen turn number (wait for seq > N).
    #[arg(short, long, default_value_t = 0)]
    pub after: u32,

    /// School slug (auto-detected from RUN-CONFIG.env if omitted).
    #[arg(short, long)]
    pub school: Option<String>,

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

pub fn run(args: &WaitTurnArgs) -> Result<()> {
    if !args.run_dir.is_dir() {
        bail!("Not a directory: {}", args.run_dir.display());
    }

    let school = config::require_school(&args.run_dir, args.school.as_deref())?;
    let output_mode = parse_output_mode(&args.output)?;

    let timeout = if args.timeout == 0 {
        Duration::MAX
    } else {
        Duration::from_secs(args.timeout)
    };

    let start = Instant::now();
    let mut watcher = FileWatcher::new(&args.run_dir, args.poll_interval)?;

    loop {
        // Scan for matching turn files
        let turns = transcript::scan_turns(&args.run_dir, &school);
        if let Some((seq, path)) = turns.into_iter().find(|(seq, _)| *seq > args.after) {
            let elapsed = start.elapsed();
            let basename = path
                .file_name()
                .and_then(|n| n.to_str())
                .unwrap_or("")
                .to_string();

            eprintln!("# egt: found turn {} after {:.2}s", seq, elapsed.as_secs_f64());

            match output_mode {
                OutputMode::Seq => println!("{}", seq),
                OutputMode::Basename => println!("{}", basename),
                OutputMode::Json => {
                    println!(
                        r#"{{"path":"{}","seq":{},"basename":"{}","wait_duration_ms":{}}}"#,
                        path.display(),
                        seq,
                        basename,
                        elapsed.as_millis()
                    );
                }
                OutputMode::Path => println!("{}", path.display()),
            }
            return Ok(());
        }

        // Check timeout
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

        // Wait for next event or poll
        let remaining = timeout - elapsed;
        if !watcher.wait(remaining)? {
            std::process::exit(EXIT_TIMEOUT);
        }
    }
}

fn parse_output_mode(s: &str) -> Result<OutputMode> {
    match s {
        "path" => Ok(OutputMode::Path),
        "seq" => Ok(OutputMode::Seq),
        "basename" => Ok(OutputMode::Basename),
        "json" => Ok(OutputMode::Json),
        other => bail!("Unknown output mode: '{}'. Expected: path, seq, basename, json", other),
    }
}
