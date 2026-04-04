use std::fs;
use std::io::Write as _;
use std::path::{Path, PathBuf};
use std::time::SystemTime;

use anyhow::{Context, Result};
use clap::Args;
use serde_json::Value;

use egt_core::config::read_run_config;
use egt_core::paths::{collect_run_dirs, find_runs_dir};
use egt_core::tmux;
use egt_core::transcript::{parse_frontmatter, scan_turns};
use egt_core::types::RunConfig;

/// Show status of runs.
#[derive(Debug, Args)]
pub struct StatusArgs {
    /// Path to a specific run directory. If omitted, scans all runs.
    run_dir: Option<PathBuf>,

    /// Write an INDEX.md file summarising all runs into the runs directory.
    #[arg(long)]
    write_index: bool,
}

pub fn run(args: &StatusArgs) -> Result<()> {
    match &args.run_dir {
        Some(dir) => {
            let dir = dir.canonicalize().with_context(|| {
                format!("Run directory does not exist: {}", dir.display())
            })?;
            show_single_run(&dir)
        }
        None => show_all_runs(args.write_index),
    }
}

pub struct RunStatus {
    pub shortcode: String,
    pub school: String,
    pub turn_count: u32,
    pub last_role: String,
    pub last_type: String,
    pub last_result_status: String,
    pub age: String,
    pub defender_alive: bool,
    pub challenger_alive: bool,
    pub referee_alive: bool,
    pub watchdog_alive: bool,
}

fn human_duration(d: std::time::Duration) -> String {
    let secs = d.as_secs();
    if secs < 60 {
        format!("{}s", secs)
    } else if secs < 3600 {
        format!("{}m", secs / 60)
    } else if secs < 86400 {
        let h = secs / 3600;
        let m = (secs % 3600) / 60;
        if m == 0 {
            format!("{}h", h)
        } else {
            format!("{}h{}m", h, m)
        }
    } else {
        let d = secs / 86400;
        let h = (secs % 86400) / 3600;
        if h == 0 {
            format!("{}d", d)
        } else {
            format!("{}d{}h", d, h)
        }
    }
}

fn alive_char(alive: bool) -> &'static str {
    if alive { "+" } else { "-" }
}

fn effective_result_status(
    persisted_status: Option<&str>,
    transcript_status: &str,
    watchdog_alive: bool,
) -> String {
    if matches!(transcript_status, "ended" | "recorded") {
        return transcript_status.to_string();
    }

    let persisted = persisted_status.unwrap_or(transcript_status);
    if watchdog_alive && persisted == "stalled" {
        "running".to_string()
    } else {
        persisted.to_string()
    }
}

pub fn compute_run_status(run_dir: &Path) -> Option<RunStatus> {
    let config = read_run_config(run_dir)?;
    let shortcode = config.get("SHORTCODE")?.to_string();
    let school = config.school()?.to_string();

    let turns = scan_turns(run_dir, &school);
    let turn_count = turns.len() as u32;

    let (last_role, last_type, transcript_status, age) = if let Some((_, last_path)) = turns.last()
    {
        let mtime = fs::metadata(last_path)
            .ok()
            .and_then(|m| m.modified().ok())
            .unwrap_or(SystemTime::UNIX_EPOCH);
        let elapsed = SystemTime::now()
            .duration_since(mtime)
            .unwrap_or_default();
        let age_str = human_duration(elapsed);

        match fs::read_to_string(last_path).ok().and_then(|c| parse_frontmatter(&c).ok()) {
            Some(meta) => (
                meta.role.unwrap_or_else(|| "?".into()),
                meta.type_.unwrap_or_else(|| "?".into()),
                meta.result_status.unwrap_or_else(|| "?".into()),
                age_str,
            ),
            None => ("?".into(), "?".into(), "?".into(), age_str),
        }
    } else {
        ("none".into(), "none".into(), "no-turns".into(), "-".into())
    };
    let defender_alive = tmux::has_session(&tmux::session_name(&shortcode, "defender"));
    let challenger_alive = tmux::has_session(&tmux::session_name(&shortcode, "challenger"));
    let referee_alive = tmux::has_session(&tmux::session_name(&shortcode, "referee"));
    let watchdog_alive = tmux::has_session(&tmux::session_name(&shortcode, "watchdog"));
    let persisted_status = read_result_status(run_dir);
    let last_result_status =
        effective_result_status(persisted_status.as_deref(), &transcript_status, watchdog_alive);

    Some(RunStatus {
        shortcode,
        school,
        turn_count,
        last_role,
        last_type,
        last_result_status,
        age,
        defender_alive,
        challenger_alive,
        referee_alive,
        watchdog_alive,
    })
}

fn show_all_runs(write_index: bool) -> Result<()> {
    let runs_dir =
        find_runs_dir().context("Could not find papers/epistemology-game/runs/ directory. Run from within the repo or provide a RUN_DIR argument.")?;

    let dirs = collect_run_dirs(&runs_dir);
    if dirs.is_empty() {
        eprintln!("No runs found in {}", runs_dir.display());
        return Ok(());
    }

    let mut statuses: Vec<RunStatus> = Vec::new();
    for dir in &dirs {
        if let Some(status) = compute_run_status(dir) {
            statuses.push(status);
        }
    }

    if statuses.is_empty() {
        eprintln!("No valid runs found.");
        return Ok(());
    }

    // Print table header
    println!(
        "{:<16} {:<22} {:>5} {:<12} {:<12} {:<10} {:>6}  D C R W",
        "SHORTCODE", "SCHOOL", "TURNS", "LAST_ROLE", "LAST_TYPE", "STATUS", "AGE"
    );
    println!("{}", "-".repeat(100));

    for s in &statuses {
        println!(
            "{:<16} {:<22} {:>5} {:<12} {:<12} {:<10} {:>6}  {} {} {} {}",
            s.shortcode,
            truncate(&s.school, 22),
            s.turn_count,
            truncate(&s.last_role, 12),
            truncate(&s.last_type, 12),
            truncate(&s.last_result_status, 10),
            s.age,
            alive_char(s.defender_alive),
            alive_char(s.challenger_alive),
            alive_char(s.referee_alive),
            alive_char(s.watchdog_alive),
        );
    }

    // Summary
    let active = statuses
        .iter()
        .filter(|s| {
            s.last_result_status != "ended"
                && s.last_result_status != "recorded"
                && s.last_result_status != "stalled"
        })
        .count();
    let ended = statuses.len() - active;
    println!();
    println!(
        "{} runs total: {} active, {} ended/recorded/stalled",
        statuses.len(),
        active,
        ended
    );

    if write_index {
        write_index_md(&runs_dir, &statuses)?;
        println!("Wrote {}", runs_dir.join("INDEX.md").display());
    }

    Ok(())
}

/// Write an INDEX.md file summarising all runs into the given directory.
///
/// The file is written atomically (write to a temporary file, then rename)
/// so that concurrent readers never see a partial file.
pub fn write_index_md(runs_dir: &Path, statuses: &[RunStatus]) -> Result<()> {
    use std::io::BufWriter;

    let index_path = runs_dir.join("INDEX.md");
    let tmp_path = runs_dir.join(".INDEX.md.tmp");

    let file = fs::File::create(&tmp_path)
        .with_context(|| format!("Failed to create temp index file: {}", tmp_path.display()))?;
    let mut w = BufWriter::new(file);

    writeln!(w, "# Epistemology Game — Run Index")?;
    writeln!(w)?;
    writeln!(w, "*Auto-generated by `egt status --write-index`*")?;
    writeln!(w)?;
    writeln!(
        w,
        "| Shortcode | School | Turns | Last Role | Last Type | Status | Age |"
    )?;
    writeln!(
        w,
        "|-----------|--------|------:|-----------|-----------|--------|----:|"
    )?;

    for s in statuses {
        writeln!(
            w,
            "| {} | {} | {} | {} | {} | {} | {} |",
            s.shortcode,
            s.school,
            s.turn_count,
            s.last_role,
            s.last_type,
            s.last_result_status,
            s.age,
        )?;
    }

    // Flush before rename
    w.into_inner()
        .map_err(|e| anyhow::anyhow!("Failed to flush index file: {}", e))?;

    fs::rename(&tmp_path, &index_path).with_context(|| {
        format!(
            "Failed to rename {} -> {}",
            tmp_path.display(),
            index_path.display()
        )
    })?;

    Ok(())
}

fn truncate(s: &str, max: usize) -> String {
    if s.len() <= max {
        s.to_string()
    } else {
        format!("{}~", &s[..max - 1])
    }
}

fn show_single_run(run_dir: &Path) -> Result<()> {
    let config = read_run_config(run_dir)
        .with_context(|| format!("Cannot read RUN-CONFIG.env in {}", run_dir.display()))?;

    let shortcode = config
        .get("SHORTCODE")
        .unwrap_or("?")
        .to_string();
    let school = config.school().unwrap_or("?").to_string();

    println!("Run:       {}", shortcode);
    println!("School:    {}", school);
    println!("Directory: {}", run_dir.display());
    println!();

    // Agent details
    print_agent_detail(&config, "Defender");
    print_agent_detail(&config, "Challenger");

    let referee_enabled = config.get("REFEREE_ENABLED").unwrap_or("false");
    if referee_enabled == "true" {
        print_agent_detail(&config, "Referee");
    } else {
        println!("Referee:   disabled");
    }
    println!();

    // Turn info
    let turns = scan_turns(run_dir, &school);
    let mut transcript_status = "no-turns".to_string();
    println!("Turns: {}", turns.len());

    if let Some((_, last_path)) = turns.last() {
        if let Ok(content) = fs::read_to_string(last_path) {
            if let Ok(meta) = parse_frontmatter(&content) {
                transcript_status = meta.result_status.clone().unwrap_or_else(|| "?".into());
                println!(
                    "Last turn: seq={}, role={}, type={}, result_status={}",
                    meta.seq,
                    meta.role.as_deref().unwrap_or("?"),
                    meta.type_.as_deref().unwrap_or("?"),
                    meta.result_status.as_deref().unwrap_or("?"),
                );

                if let Some(next) = &meta.next_role {
                    println!("Next role: {}", next);
                }
            }
        }

        // Time since last turn
        if let Ok(m) = fs::metadata(last_path) {
            if let Ok(mtime) = m.modified() {
                let elapsed = SystemTime::now()
                    .duration_since(mtime)
                    .unwrap_or_default();
                println!("Last turn age: {}", human_duration(elapsed));
            }
        }
    }
    println!();

    let watchdog_alive = tmux::has_session(&tmux::session_name(&shortcode, "watchdog"));
    let displayed_status = effective_result_status(
        read_result_status(run_dir).as_deref(),
        &transcript_status,
        watchdog_alive,
    );
    println!("Run status: {}", displayed_status);
    println!();

    // Liveness
    println!("Agent liveness:");
    print_liveness(&shortcode, "defender");
    print_liveness(&shortcode, "challenger");
    print_liveness(&shortcode, "referee");
    print_liveness(&shortcode, "watchdog");

    // Check PID files too
    let logs_dir = run_dir.join("logs");
    if logs_dir.is_dir() {
        println!();
        println!("PID files:");
        if let Ok(entries) = fs::read_dir(&logs_dir) {
            let mut found_pid = false;
            for entry in entries.flatten() {
                let path = entry.path();
                if path.extension().and_then(|e| e.to_str()) == Some("pid") {
                    found_pid = true;
                    let role_name = path
                        .file_stem()
                        .and_then(|s| s.to_str())
                        .unwrap_or("?");
                    if let Ok(contents) = fs::read_to_string(&path) {
                        let pid_str = contents.trim();
                        if let Ok(pid) = pid_str.parse::<u32>() {
                            let alive = tmux::pid_is_alive(pid);
                            println!(
                                "  {}: PID {} ({})",
                                role_name,
                                pid,
                                if alive { "alive" } else { "dead" }
                            );
                        } else {
                            println!("  {}: invalid PID in file", role_name);
                        }
                    }
                }
            }
            if !found_pid {
                println!("  (none)");
            }
        }
    }

    Ok(())
}

fn read_result_status(run_dir: &Path) -> Option<String> {
    let path = run_dir.join("RESULT.json");
    let content = fs::read_to_string(path).ok()?;
    let value: Value = serde_json::from_str(&content).ok()?;
    value.get("status")?.as_str().map(str::to_string)
}

fn print_agent_detail(config: &RunConfig, role: &str) {
    let upper = role.to_uppercase();
    let name = config.get(&format!("{}_NAME", upper)).unwrap_or("?");
    let launcher = config.get(&format!("{}_LAUNCHER", upper)).unwrap_or("?");
    let model = config.get(&format!("{}_MODEL", upper)).unwrap_or("?");
    println!(
        "{:<11} {} (launcher: {}, model: {})",
        format!("{}:", role),
        name,
        launcher,
        model
    );
}

fn print_liveness(shortcode: &str, role: &str) {
    let session = tmux::session_name(shortcode, role);
    let alive = tmux::has_session(&session);
    println!(
        "  {:<12} {} (session: {})",
        format!("{}:", role),
        if alive { "ALIVE" } else { "dead" },
        session
    );
}

#[cfg(test)]
mod tests {
    use super::effective_result_status;

    #[test]
    fn terminal_transcript_status_overrides_stale_result_file() {
        assert_eq!(
            effective_result_status(Some("stalled"), "ended", false),
            "ended"
        );
        assert_eq!(
            effective_result_status(Some("stalled"), "recorded", false),
            "recorded"
        );
    }

    #[test]
    fn live_watchdog_overrides_stalled_result_file() {
        assert_eq!(
            effective_result_status(Some("stalled"), "running", true),
            "running"
        );
    }
}
