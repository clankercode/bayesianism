use std::collections::{BTreeMap, HashMap};
use std::fmt::Write as _;
use std::fs;
use std::path::{Path, PathBuf};

use anyhow::{Context, Result};
use clap::Args;

use egt_core::config::read_run_config;
use egt_core::paths::{collect_run_dirs, find_runs_dir};
use egt_core::results::ResultsDb;
use egt_core::transcript::{scan_turns, split_frontmatter};

// ---------------------------------------------------------------------------
// CLI arguments
// ---------------------------------------------------------------------------

/// Show aggregate statistics across all runs.
#[derive(Debug, Args)]
pub struct SummaryArgs {
    /// Filter to a specific school.
    #[arg(long)]
    pub school: Option<String>,

    /// Filter to a specific model.
    #[arg(long)]
    pub model: Option<String>,

    /// Output as JSON.
    #[arg(long)]
    pub json: bool,

    /// Include turn-level stats (slower — scans transcript files).
    #[arg(long)]
    pub turns: bool,
}

// ---------------------------------------------------------------------------
// Aggregate data structures
// ---------------------------------------------------------------------------

#[derive(Debug, Default)]
struct SchoolStats {
    runs: u32,
    completed: u32,
    defender_wins: u32,
    total_turns: u32,
    turn_count: u32, // how many results had a parseable final_turn
    referee_count: u32,
}

#[derive(Debug, Default)]
struct RoleSummary {
    defender_wins: u32,
    challenger_wins: u32,
    draws: u32,
}

#[derive(Debug, Default)]
struct TurnLevelStats {
    total_turns: u32,
    total_words: u64,
}

// ---------------------------------------------------------------------------
// Entry point
// ---------------------------------------------------------------------------

pub fn run(args: &SummaryArgs) -> Result<()> {
    let runs_dir = find_runs_dir().context("Cannot find runs directory")?;
    let db = ResultsDb::load(&runs_dir)?;

    // ── Apply filters ──────────────────────────────────────────────────
    let results: Vec<_> = db
        .results
        .iter()
        .filter(|r| match &args.school {
            Some(s) => r.school == *s,
            None => true,
        })
        .filter(|r| {
            match &args.model {
                Some(m) => {
                    // Check if the model appears in the registry for this shortcode
                    match db.registry_for_shortcode(&r.shortcode) {
                        Some(reg) => reg.defender_model == *m || reg.challenger_model == *m,
                        None => false,
                    }
                }
                None => true,
            }
        })
        .collect();

    let registry: Vec<_> = db
        .registry
        .iter()
        .filter(|r| match &args.school {
            Some(s) => r.school == *s,
            None => true,
        })
        .filter(|r| match &args.model {
            Some(m) => r.defender_model == *m || r.challenger_model == *m,
            None => true,
        })
        .collect();

    // ── 1. Overview ────────────────────────────────────────────────────
    let total_registered = registry.len() as u32;
    let total_completed = results
        .iter()
        .filter(|r| r.status == "complete" || r.status == "recorded")
        .count() as u32;
    let unique_schools: Vec<_> = {
        let mut s: Vec<&str> = registry.iter().map(|r| r.school.as_str()).collect();
        s.sort();
        s.dedup();
        s
    };

    // ── 2. Per-school stats ────────────────────────────────────────────
    let mut school_map: BTreeMap<String, SchoolStats> = BTreeMap::new();
    for r in &results {
        let entry = school_map.entry(r.school.clone()).or_default();
        entry.runs += 1;
        if r.status == "complete" || r.status == "recorded" {
            entry.completed += 1;
        }
        if r.winner_role == "defender" {
            entry.defender_wins += 1;
        }
        if let Ok(ft) = r.final_turn.parse::<u32>() {
            entry.total_turns += ft;
            entry.turn_count += 1;
        }
        if r.referee_involved == "true" {
            entry.referee_count += 1;
        }
    }

    // ── 3. Role summary ───────────────────────────────────────────────
    let mut role = RoleSummary::default();
    for r in &results {
        match r.winner_role.as_str() {
            "defender" => role.defender_wins += 1,
            "challenger" => role.challenger_wins += 1,
            "" => role.draws += 1,
            _ => {} // other values treated as misc
        }
    }

    // ── 4. Termination breakdown ───────────────────────────────────────
    let mut termination: BTreeMap<String, u32> = BTreeMap::new();
    for r in &results {
        if !r.termination_reason.is_empty() {
            *termination.entry(r.termination_reason.clone()).or_default() += 1;
        }
    }

    // ── 5. Model distribution ──────────────────────────────────────────
    let mut model_counts: BTreeMap<String, u32> = BTreeMap::new();
    for r in &registry {
        if !r.defender_model.is_empty() {
            *model_counts.entry(r.defender_model.clone()).or_default() += 1;
        }
        if !r.challenger_model.is_empty() {
            *model_counts.entry(r.challenger_model.clone()).or_default() += 1;
        }
    }

    // ── 6. Untested schools ────────────────────────────────────────────
    let untested = find_untested_schools(&runs_dir, &unique_schools);

    // ── 7. Turn-level stats (slow path) ────────────────────────────────
    let turn_stats = if args.turns {
        Some(compute_turn_level_stats(&runs_dir, &args.school)?)
    } else {
        None
    };

    // ── Output ─────────────────────────────────────────────────────────
    if args.json {
        print_json(
            total_registered,
            total_completed,
            &unique_schools,
            &school_map,
            &role,
            &termination,
            &model_counts,
            &untested,
            turn_stats.as_ref(),
        );
    } else {
        print_tables(
            total_registered,
            total_completed,
            &unique_schools,
            &school_map,
            &role,
            &termination,
            &model_counts,
            &untested,
            turn_stats.as_ref(),
        );
    }

    Ok(())
}

// ---------------------------------------------------------------------------
// Untested schools detection
// ---------------------------------------------------------------------------

/// Look for `epistemology-index.csv` and find schools not present in the
/// registry. Returns `None` if the index file is not found.
fn find_untested_schools(runs_dir: &Path, tested_schools: &[&str]) -> Option<Vec<String>> {
    // Look in runs_dir itself, its parent, or sibling locations
    let candidates: [Option<PathBuf>; 3] = [
        Some(runs_dir.join("epistemology-index.csv")),
        runs_dir.parent().map(|p| p.join("epistemology-index.csv")),
        runs_dir
            .parent()
            .and_then(|p| p.parent())
            .map(|p| p.join("epistemology-index.csv")),
    ];

    let index_path = candidates
        .iter()
        .filter_map(|c: &Option<PathBuf>| c.as_ref())
        .find(|p: &&PathBuf| p.exists())?;

    let content = fs::read_to_string(index_path).ok()?;
    let mut index_schools: Vec<String> = Vec::new();

    for (i, line) in content.lines().enumerate() {
        let line = line.trim();
        if i == 0 || line.is_empty() {
            continue; // skip header
        }
        // First column is the school slug
        if let Some(slug) = line.split(',').next() {
            let slug = slug.trim();
            if !slug.is_empty() {
                index_schools.push(slug.to_string());
            }
        }
    }

    let untested: Vec<String> = index_schools
        .into_iter()
        .filter(|s| !tested_schools.contains(&s.as_str()))
        .collect();

    if untested.is_empty() {
        None
    } else {
        Some(untested)
    }
}

// ---------------------------------------------------------------------------
// Turn-level stats (slow path)
// ---------------------------------------------------------------------------

fn compute_turn_level_stats(
    runs_dir: &Path,
    school_filter: &Option<String>,
) -> Result<TurnLevelStats> {
    let mut stats = TurnLevelStats::default();
    let run_dirs = collect_run_dirs(runs_dir);

    for run_dir in &run_dirs {
        let config = match read_run_config(run_dir) {
            Some(c) => c,
            None => continue,
        };
        let school = match config.school() {
            Some(s) => s.to_string(),
            None => continue,
        };

        if let Some(filter) = school_filter {
            if school != *filter {
                continue;
            }
        }

        let turns = scan_turns(run_dir, &school);
        for (_seq, path) in &turns {
            let content = match fs::read_to_string(path) {
                Ok(c) => c,
                Err(_) => continue,
            };
            let body = match split_frontmatter(&content) {
                Ok((_yaml, body)) => body,
                Err(_) => continue,
            };

            stats.total_turns += 1;
            stats.total_words += body.split_whitespace().count() as u64;
        }
    }

    Ok(stats)
}

// ---------------------------------------------------------------------------
// Table output
// ---------------------------------------------------------------------------

fn print_tables(
    total_registered: u32,
    total_completed: u32,
    unique_schools: &[&str],
    school_map: &BTreeMap<String, SchoolStats>,
    role: &RoleSummary,
    termination: &BTreeMap<String, u32>,
    model_counts: &BTreeMap<String, u32>,
    untested: &Option<Vec<String>>,
    turn_stats: Option<&TurnLevelStats>,
) {
    println!("=== Epistemology Game Summary ===");
    println!();

    // ── Overview ───────────────────────────────────────────────────────
    println!("Overview:");
    println!("  Registered runs: {}", total_registered);
    println!("  Completed runs:  {}", total_completed);
    println!("  Schools tested:  {}", unique_schools.len());
    println!();

    // ── Per-School Results ─────────────────────────────────────────────
    if !school_map.is_empty() {
        println!("Per-School Results:");
        println!(
            "  {:<26} {:>5} {:>5} {:>9} {:>10} {:>8}",
            "SCHOOL", "RUNS", "DONE", "SURVIVAL", "AVG_TURNS", "REFEREE"
        );
        for (school, s) in school_map {
            let survival = if s.completed > 0 {
                format!(
                    "{:.1}%",
                    (s.defender_wins as f64 / s.completed as f64) * 100.0
                )
            } else {
                "N/A".to_string()
            };
            let avg_turns = if s.turn_count > 0 {
                format!("{:.1}", s.total_turns as f64 / s.turn_count as f64)
            } else {
                "N/A".to_string()
            };
            let referee_pct = if s.runs > 0 {
                format!("{:.1}%", (s.referee_count as f64 / s.runs as f64) * 100.0)
            } else {
                "N/A".to_string()
            };
            println!(
                "  {:<26} {:>5} {:>5} {:>9} {:>10} {:>8}",
                truncate(school, 26),
                s.runs,
                s.completed,
                survival,
                avg_turns,
                referee_pct,
            );
        }
        println!();
    }

    // ── Role Summary ──────────────────────────────────────────────────
    println!("Role Summary:");
    println!("  Defender wins:  {:>4}", role.defender_wins);
    println!("  Challenger wins:{:>4}", role.challenger_wins);
    println!("  Draws:          {:>4}", role.draws);
    println!();

    // ── Termination Reasons ───────────────────────────────────────────
    if !termination.is_empty() {
        println!("Termination Reasons:");
        // Sort by count descending
        let mut sorted: Vec<_> = termination.iter().collect();
        sorted.sort_by(|a, b| b.1.cmp(a.1));
        for (reason, count) in sorted {
            println!("  {}: {}", reason, count);
        }
        println!();
    }

    // ── Model Distribution ────────────────────────────────────────────
    if !model_counts.is_empty() {
        println!("Model Distribution:");
        println!("  {:<40} {:>5}", "MODEL", "RUNS");
        // Sort by count descending
        let mut sorted: Vec<_> = model_counts.iter().collect();
        sorted.sort_by(|a, b| b.1.cmp(a.1));
        for (model, count) in sorted {
            println!("  {:<40} {:>5}", truncate(model, 40), count);
        }
        println!();
    }

    // ── Untested Schools ──────────────────────────────────────────────
    match untested {
        Some(schools) => {
            println!("Untested Schools ({}):", schools.len());
            for s in schools {
                println!("  - {}", s);
            }
            println!();
        }
        None => {
            // No epistemology-index.csv found; skip silently
        }
    }

    // ── Turn-Level Stats ──────────────────────────────────────────────
    if let Some(ts) = turn_stats {
        println!("Turn-Level Stats:");
        println!("  Total turns scanned: {}", ts.total_turns);
        println!("  Total words:         {}", ts.total_words);
        if ts.total_turns > 0 {
            println!(
                "  Mean words/turn:     {:.1}",
                ts.total_words as f64 / ts.total_turns as f64
            );
        }
        println!();
    }
}

fn truncate(s: &str, max: usize) -> String {
    if s.len() <= max {
        s.to_string()
    } else {
        format!("{}~", &s[..max - 1])
    }
}

// ---------------------------------------------------------------------------
// JSON output
// ---------------------------------------------------------------------------

fn print_json(
    total_registered: u32,
    total_completed: u32,
    unique_schools: &[&str],
    school_map: &BTreeMap<String, SchoolStats>,
    role: &RoleSummary,
    termination: &BTreeMap<String, u32>,
    model_counts: &BTreeMap<String, u32>,
    untested: &Option<Vec<String>>,
    turn_stats: Option<&TurnLevelStats>,
) {
    let mut out = String::with_capacity(4096);

    out.push_str("{\n");

    // Overview
    out.push_str("  \"overview\": {\n");
    let _ = write!(out, "    \"registered_runs\": {},\n", total_registered);
    let _ = write!(out, "    \"completed_runs\": {},\n", total_completed);
    let _ = write!(out, "    \"schools_tested\": {}\n", unique_schools.len());
    out.push_str("  },\n");

    // Per-school
    out.push_str("  \"per_school\": {\n");
    let school_count = school_map.len();
    for (i, (school, s)) in school_map.iter().enumerate() {
        let survival = if s.completed > 0 {
            format!("{:.4}", s.defender_wins as f64 / s.completed as f64)
        } else {
            "null".to_string()
        };
        let avg_turns = if s.turn_count > 0 {
            format!("{:.1}", s.total_turns as f64 / s.turn_count as f64)
        } else {
            "null".to_string()
        };
        let referee_pct = if s.runs > 0 {
            format!("{:.4}", s.referee_count as f64 / s.runs as f64)
        } else {
            "null".to_string()
        };
        let _ = write!(out, "    \"{}\": {{ ", json_escape(school));
        let _ = write!(out, "\"runs\": {}, ", s.runs);
        let _ = write!(out, "\"completed\": {}, ", s.completed);
        let _ = write!(out, "\"survival_rate\": {}, ", survival);
        let _ = write!(out, "\"avg_turns\": {}, ", avg_turns);
        let _ = write!(out, "\"referee_pct\": {} ", referee_pct);
        if i + 1 < school_count {
            out.push_str("},\n");
        } else {
            out.push_str("}\n");
        }
    }
    out.push_str("  },\n");

    // Role summary
    out.push_str("  \"role_summary\": {\n");
    let _ = write!(out, "    \"defender_wins\": {},\n", role.defender_wins);
    let _ = write!(out, "    \"challenger_wins\": {},\n", role.challenger_wins);
    let _ = write!(out, "    \"draws\": {}\n", role.draws);
    out.push_str("  },\n");

    // Termination
    out.push_str("  \"termination_reasons\": {\n");
    let term_count = termination.len();
    for (i, (reason, count)) in termination.iter().enumerate() {
        let _ = write!(out, "    \"{}\": {}", json_escape(reason), count);
        if i + 1 < term_count {
            out.push_str(",\n");
        } else {
            out.push('\n');
        }
    }
    out.push_str("  },\n");

    // Model distribution
    out.push_str("  \"model_distribution\": {\n");
    let model_count = model_counts.len();
    for (i, (model, count)) in model_counts.iter().enumerate() {
        let _ = write!(out, "    \"{}\": {}", json_escape(model), count);
        if i + 1 < model_count {
            out.push_str(",\n");
        } else {
            out.push('\n');
        }
    }
    out.push_str("  },\n");

    // Untested schools
    match untested {
        Some(schools) => {
            out.push_str("  \"untested_schools\": [");
            for (i, s) in schools.iter().enumerate() {
                if i > 0 {
                    out.push_str(", ");
                }
                let _ = write!(out, "\"{}\"", json_escape(s));
            }
            out.push(']');
        }
        None => {
            out.push_str("  \"untested_schools\": null");
        }
    }

    // Turn stats
    match turn_stats {
        Some(ts) => {
            out.push_str(",\n  \"turn_stats\": {\n");
            let _ = write!(out, "    \"total_turns\": {},\n", ts.total_turns);
            let _ = write!(out, "    \"total_words\": {},\n", ts.total_words);
            if ts.total_turns > 0 {
                let _ = write!(
                    out,
                    "    \"mean_words_per_turn\": {:.1}\n",
                    ts.total_words as f64 / ts.total_turns as f64
                );
            } else {
                out.push_str("    \"mean_words_per_turn\": null\n");
            }
            out.push_str("  }\n");
        }
        None => {
            out.push('\n');
        }
    }

    out.push_str("}\n");
    print!("{}", out);
}

/// Minimal JSON string escaping.
fn json_escape(s: &str) -> String {
    s.replace('\\', "\\\\")
        .replace('"', "\\\"")
        .replace('\n', "\\n")
        .replace('\r', "\\r")
        .replace('\t', "\\t")
}
