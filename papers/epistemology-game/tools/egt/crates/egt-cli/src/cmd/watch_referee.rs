use std::path::PathBuf;
use std::time::Duration;

use anyhow::{Context, Result};
use clap::Args;

use egt_core::config::read_run_config;
use egt_core::transcript::{parse_frontmatter, scan_turns};

/// Watch for referee triggers and automatically invoke the referee.
///
/// Polls the transcript for conditions that require referee intervention
/// (e.g., `next_role: referee`, `referee_requested: true`, `type: call-referee`,
/// `type: accept-end`) and spawns `egt step --role referee` when detected.
#[derive(Debug, Args)]
pub struct WatchRefereeArgs {
    /// Path to the run directory.
    pub run_dir: PathBuf,

    /// Seconds between poll cycles.
    #[arg(long, default_value_t = 10)]
    pub poll_interval: u64,
}

pub fn run(args: &WatchRefereeArgs) -> Result<()> {
    let run_dir = args.run_dir.canonicalize()?;
    let config = read_run_config(&run_dir).context("failed to read RUN-CONFIG.env")?;
    let shortcode = config.get("SHORTCODE").context("no SHORTCODE")?.to_string();
    let school = config.school().context("no SCHOOL")?.to_string();

    eprintln!(
        "egt watch-referee: watching {} (poll={}s)",
        shortcode, args.poll_interval
    );

    let mut last_processed_seq: u32 = 0;

    loop {
        let turns = scan_turns(&run_dir, &school);

        // Process any new turns since last check
        for (seq, path) in &turns {
            if *seq <= last_processed_seq {
                continue;
            }

            // Read the turn's frontmatter
            let content = match std::fs::read_to_string(path) {
                Ok(c) => c,
                Err(_) => continue,
            };
            let meta = match parse_frontmatter(&content) {
                Ok(m) => m,
                Err(_) => continue,
            };

            // Check if game is over
            if let Some(status) = &meta.result_status {
                if status == "ended" || status == "recorded" {
                    eprintln!("egt watch-referee: game over at turn {}", seq);
                    return Ok(());
                }
            }

            // Check for referee triggers
            let needs_referee = meta.next_role.as_deref() == Some("referee")
                || meta.referee_requested.as_deref() == Some("true")
                || meta.type_.as_deref() == Some("call-referee")
                || meta.type_.as_deref() == Some("accept-end");

            if needs_referee {
                eprintln!(
                    "egt watch-referee: referee trigger at turn {} (type={}, next_role={})",
                    seq,
                    meta.type_.as_deref().unwrap_or("?"),
                    meta.next_role.as_deref().unwrap_or("?")
                );

                // Spawn `egt step --role referee`
                let exe = std::env::current_exe().context("cannot find egt binary")?;
                let status = std::process::Command::new(&exe)
                    .arg("step")
                    .arg(&run_dir)
                    .arg("--role")
                    .arg("referee")
                    .status()
                    .context("failed to spawn egt step")?;

                if status.success() {
                    eprintln!("egt watch-referee: referee step completed successfully");
                } else {
                    eprintln!(
                        "egt watch-referee: referee step failed (exit={})",
                        status.code().unwrap_or(-1)
                    );
                }
            }

            last_processed_seq = *seq;
        }

        std::thread::sleep(Duration::from_secs(args.poll_interval));
    }
}
