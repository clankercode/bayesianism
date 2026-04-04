use std::time::{Duration, SystemTime};

use anyhow::{Context, Result};
use clap::Args;

use egt_core::config::read_run_config;
use egt_core::kill;
use egt_core::paths::{collect_run_dirs, find_runs_dir};
use egt_core::tmux;
use egt_core::transcript::{parse_frontmatter, scan_turns};

/// Clean up stale or hung runs.
#[derive(Debug, Args)]
pub struct CleanArgs {
    /// Only show what would be cleaned (default).
    #[arg(long)]
    pub dry_run: bool,

    /// Actually clean stale runs.
    #[arg(long)]
    pub force: bool,

    /// Age threshold in hours for considering a run stale.
    #[arg(long, default_value_t = 2)]
    pub age_hours: u64,
}

pub fn run(args: &CleanArgs) -> Result<()> {
    let runs_dir = find_runs_dir().context("Cannot find runs directory")?;

    let dirs = collect_run_dirs(&runs_dir);
    let mut stale_runs = Vec::new();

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

        // Check if run has ended
        let turns = scan_turns(dir, &school);
        if let Some((_, last_path)) = turns.last() {
            if let Ok(content) = std::fs::read_to_string(last_path) {
                if let Ok(meta) = parse_frontmatter(&content) {
                    if let Some(status) = &meta.result_status {
                        if status == "ended" || status == "recorded" {
                            continue; // Already ended, not stale
                        }
                    }
                }
            }
        }

        // Check if any tmux sessions are alive
        let roles = ["defender", "challenger", "referee", "watchdog"];
        let any_alive = roles
            .iter()
            .any(|role| tmux::has_session(&tmux::session_name(&shortcode, role)));

        if any_alive {
            continue; // Still running
        }

        // Check last turn age
        let last_modified = turns
            .last()
            .and_then(|(_, p)| std::fs::metadata(p).ok()?.modified().ok());

        let age = last_modified
            .map(|t| SystemTime::now().duration_since(t).unwrap_or_default())
            .unwrap_or_default();

        let threshold = Duration::from_secs(args.age_hours * 3600);
        if age < threshold && !turns.is_empty() {
            continue; // Not old enough to be considered stale
        }

        stale_runs.push((dir.clone(), shortcode, school, turns.len(), age));
    }

    if stale_runs.is_empty() {
        println!("No stale runs found.");
        return Ok(());
    }

    println!("Found {} stale run(s):", stale_runs.len());
    for (dir, shortcode, school, turn_count, age) in &stale_runs {
        let hours = age.as_secs() / 3600;
        println!(
            "  {} ({}) — {} turns, last activity {}h ago, dir: {}",
            shortcode,
            school,
            turn_count,
            hours,
            dir.display()
        );
    }

    if !args.force {
        println!();
        println!("Use --force to force-end these runs.");
        return Ok(());
    }

    // Force-end stale runs
    for (dir, shortcode, school, turn_count, _) in &stale_runs {
        let last_seq = *turn_count as u32;
        let result = kill::write_force_end_turn(
            dir,
            school,
            shortcode,
            "cleaned up by egt clean — stale run with no live processes",
            last_seq,
        )?;
        match result {
            Some(path) => println!("  Force-ended {}: {}", shortcode, path.display()),
            None => println!("  {} was already ended", shortcode),
        }
    }

    Ok(())
}
