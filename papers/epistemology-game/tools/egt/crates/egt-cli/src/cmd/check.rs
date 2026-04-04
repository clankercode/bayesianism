use std::path::PathBuf;

use anyhow::{bail, Result};
use clap::Args;

use egt_core::config;
use egt_core::transcript;

/// Check the current state of a run without waiting.
///
/// Scans the run directory for turn files and reports the latest
/// turn number, total turn count, and run status.
#[derive(Debug, Args)]
pub struct CheckArgs {
    /// Path to the run directory.
    pub run_dir: PathBuf,

    /// School slug (auto-detected from RUN-CONFIG.env if omitted).
    #[arg(short, long)]
    pub school: Option<String>,

    /// Output format: text or json.
    #[arg(short, long, default_value = "text")]
    pub output: String,
}

pub fn run(args: &CheckArgs) -> Result<()> {
    if !args.run_dir.is_dir() {
        bail!("Not a directory: {}", args.run_dir.display());
    }

    let school = config::require_school(&args.run_dir, args.school.as_deref())?;
    let turns = transcript::scan_turns(&args.run_dir, &school);
    let turn_count = turns.len() as u32;
    let output_json = args.output == "json";

    if output_json {
        if turn_count == 0 {
            println!(r#"{{"status":"empty","latest_turn":null,"turn_count":0}}"#);
        } else {
            let (latest_seq, latest_path) = turns.last().unwrap();
            let latest_filename = latest_path
                .file_name()
                .and_then(|n| n.to_str())
                .unwrap_or("");
            println!(
                r#"{{"status":"active","latest_turn":{{"seq":{},"filename":"{}"}},"turn_count":{}}}"#,
                latest_seq, latest_filename, turn_count
            );
        }
    } else {
        println!("Run: {}", args.run_dir.display());
        println!("School: {}", school);
        if turn_count == 0 {
            println!("Status: No turns found");
        } else {
            let (latest_seq, latest_path) = turns.last().unwrap();
            let latest_filename = latest_path
                .file_name()
                .and_then(|n| n.to_str())
                .unwrap_or("");
            println!("Turn count: {}", turn_count);
            println!("Latest turn: {} ({})", latest_seq, latest_filename);
            println!("Status: Active");
        }
    }

    Ok(())
}
