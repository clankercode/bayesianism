use std::collections::{BTreeMap, HashMap};

use anyhow::{Context, Result};
use clap::{Args, Subcommand};
use serde::Serialize;
use serde_json;

use egt_core::config::read_run_config;
use egt_core::paths::{find_runs_dir, resolve_run_dir};
use egt_core::results::ResultsDb;
use egt_core::transcript::{parse_full_turn, scan_turns};

// ─── CLI args ──────────────────────────────────────────────────────────────

#[derive(Debug, Args)]
pub struct CompareArgs {
    #[command(subcommand)]
    pub command: CompareCommand,
}

#[derive(Debug, Subcommand)]
pub enum CompareCommand {
    /// Compare schools side-by-side.
    Schools(CompareSchoolsArgs),
    /// Compare models (school-controlled).
    Models(CompareModelsArgs),
    /// Compare specific runs directly.
    Runs(CompareRunsArgs),
}

#[derive(Debug, Args)]
pub struct CompareSchoolsArgs {
    /// Sort column: school, n_runs, survival_rate, avg_turns, referee_pct.
    #[arg(long, default_value = "school")]
    pub sort: String,
    /// Output as JSON.
    #[arg(long)]
    pub json: bool,
    /// Minimum number of runs to include a school (default 1).
    #[arg(long, default_value_t = 1)]
    pub min_runs: u32,
}

#[derive(Debug, Args)]
pub struct CompareModelsArgs {
    /// Filter to a single school.
    #[arg(long)]
    pub school: Option<String>,
    /// Output as JSON.
    #[arg(long)]
    pub json: bool,
}

#[derive(Debug, Args)]
pub struct CompareRunsArgs {
    /// Shortcodes or paths of runs to compare.
    pub runs: Vec<String>,
    /// Output as JSON.
    #[arg(long)]
    pub json: bool,
    /// Show argument traces (active_line) side by side.
    #[arg(long)]
    pub active_lines: bool,
}

pub fn run(args: &CompareArgs) -> Result<()> {
    match &args.command {
        CompareCommand::Schools(a) => run_schools(a),
        CompareCommand::Models(a) => run_models(a),
        CompareCommand::Runs(a) => run_runs(a),
    }
}

// ─── Schools ───────────────────────────────────────────────────────────────

#[derive(Debug, Clone, Serialize)]
struct SchoolRow {
    school: String,
    n_runs: u32,
    survival_rate: f64,
    avg_turns: f64,
    referee_pct: f64,
}

fn run_schools(args: &CompareSchoolsArgs) -> Result<()> {
    let runs_dir = find_runs_dir()
        .context("Cannot find papers/epistemology-game/runs/. Run from within the repo.")?;
    let db = ResultsDb::load(&runs_dir)?;

    // Group results by school.
    let mut by_school: HashMap<String, Vec<usize>> = HashMap::new();
    for (i, r) in db.results.iter().enumerate() {
        by_school.entry(r.school.clone()).or_default().push(i);
    }

    let mut rows: Vec<SchoolRow> = Vec::new();
    for (school, indices) in &by_school {
        let n = indices.len() as u32;
        if n < args.min_runs {
            continue;
        }

        let mut defender_wins: u32 = 0;
        let mut referee_count: u32 = 0;
        let mut total_turns: u64 = 0;

        for &i in indices {
            let r = &db.results[i];
            if r.winner_role == "defender" {
                defender_wins += 1;
            }
            if r.referee_involved == "true" {
                referee_count += 1;
            }
            if let Ok(t) = r.final_turn.parse::<u64>() {
                total_turns += t;
            }
        }

        let survival_rate = if n > 0 {
            defender_wins as f64 / n as f64
        } else {
            0.0
        };
        let avg_turns = if n > 0 {
            total_turns as f64 / n as f64
        } else {
            0.0
        };
        let referee_pct = if n > 0 {
            referee_count as f64 / n as f64 * 100.0
        } else {
            0.0
        };

        rows.push(SchoolRow {
            school: school.clone(),
            n_runs: n,
            survival_rate,
            avg_turns,
            referee_pct,
        });
    }

    // Sort by requested field.
    match args.sort.as_str() {
        "n_runs" => rows.sort_by(|a, b| b.n_runs.cmp(&a.n_runs)),
        "survival_rate" => rows.sort_by(|a, b| {
            b.survival_rate
                .partial_cmp(&a.survival_rate)
                .unwrap_or(std::cmp::Ordering::Equal)
        }),
        "avg_turns" => rows.sort_by(|a, b| {
            b.avg_turns
                .partial_cmp(&a.avg_turns)
                .unwrap_or(std::cmp::Ordering::Equal)
        }),
        "referee_pct" => rows.sort_by(|a, b| {
            b.referee_pct
                .partial_cmp(&a.referee_pct)
                .unwrap_or(std::cmp::Ordering::Equal)
        }),
        _ => rows.sort_by(|a, b| a.school.cmp(&b.school)),
    }

    if args.json {
        let json =
            serde_json::to_string_pretty(&rows).context("Failed to serialize schools to JSON")?;
        println!("{}", json);
        return Ok(());
    }

    // Table output.
    if rows.is_empty() {
        println!("No schools with >= {} runs.", args.min_runs);
        return Ok(());
    }

    println!(
        "{:<24} {:>7} {:>14} {:>10} {:>12}",
        "SCHOOL", "N_RUNS", "SURVIVAL_RATE", "AVG_TURNS", "REFEREE_PCT"
    );
    println!("{}", "-".repeat(70));

    for r in &rows {
        println!(
            "{:<24} {:>7} {:>13.1}% {:>10.1} {:>11.1}%",
            truncate(&r.school, 24),
            r.n_runs,
            r.survival_rate * 100.0,
            r.avg_turns,
            r.referee_pct,
        );
    }

    println!();
    println!(
        "{} schools, {} total runs",
        rows.len(),
        rows.iter().map(|r| r.n_runs).sum::<u32>(),
    );

    Ok(())
}

// ─── Models ────────────────────────────────────────────────────────────────

/// A cell in the model x school matrix.
#[derive(Debug, Clone, Default, Serialize)]
struct ModelSchoolCell {
    wins: u32,
    losses: u32,
    total: u32,
}

#[derive(Debug, Clone, Serialize)]
struct ModelRow {
    model: String,
    schools: BTreeMap<String, ModelSchoolCell>,
    total_runs: u32,
    total_wins: u32,
}

fn run_models(args: &CompareModelsArgs) -> Result<()> {
    let runs_dir = find_runs_dir()
        .context("Cannot find papers/epistemology-game/runs/. Run from within the repo.")?;
    let db = ResultsDb::load(&runs_dir)?;

    // Collect all (model, school) participation from the registry, and
    // cross-reference with results to count wins/losses.
    //
    // For each registry row, both defender_model and challenger_model
    // participate. We look up the result row to see who won.
    let mut model_data: BTreeMap<String, BTreeMap<String, ModelSchoolCell>> = BTreeMap::new();

    for reg in &db.registry {
        let school = &reg.school;

        // Apply school filter if provided.
        if let Some(ref filter_school) = args.school {
            if school != filter_school {
                continue;
            }
        }

        let result = db.result_for_shortcode(&reg.shortcode);

        // Process defender model.
        if !reg.defender_model.is_empty() {
            let cell = model_data
                .entry(reg.defender_model.clone())
                .or_default()
                .entry(school.clone())
                .or_default();
            cell.total += 1;
            if let Some(r) = result {
                if r.winner_role == "defender" {
                    cell.wins += 1;
                } else if !r.winner_role.is_empty() {
                    cell.losses += 1;
                }
            }
        }

        // Process challenger model.
        if !reg.challenger_model.is_empty() {
            let cell = model_data
                .entry(reg.challenger_model.clone())
                .or_default()
                .entry(school.clone())
                .or_default();
            cell.total += 1;
            if let Some(r) = result {
                if r.winner_role == "challenger" {
                    cell.wins += 1;
                } else if !r.winner_role.is_empty() {
                    cell.losses += 1;
                }
            }
        }

        // Process referee model (if enabled).
        if reg.referee_enabled == "true" && !reg.referee_model.is_empty() {
            let cell = model_data
                .entry(reg.referee_model.clone())
                .or_default()
                .entry(school.clone())
                .or_default();
            cell.total += 1;
            // Referees don't win or lose — just participate.
        }
    }

    // Build rows for output.
    let rows: Vec<ModelRow> = model_data
        .into_iter()
        .map(|(model, schools)| {
            let total_runs: u32 = schools.values().map(|c| c.total).sum();
            let total_wins: u32 = schools.values().map(|c| c.wins).sum();
            ModelRow {
                model,
                schools,
                total_runs,
                total_wins,
            }
        })
        .collect();

    if args.json {
        let json =
            serde_json::to_string_pretty(&rows).context("Failed to serialize models to JSON")?;
        println!("{}", json);
        return Ok(());
    }

    if rows.is_empty() {
        println!("No model data found.");
        return Ok(());
    }

    // Collect all school names for columns.
    let mut all_schools: Vec<String> = rows
        .iter()
        .flat_map(|r| r.schools.keys().cloned())
        .collect::<std::collections::HashSet<_>>()
        .into_iter()
        .collect();
    all_schools.sort();

    // Print header.
    print!("{:<32}", "MODEL");
    for s in &all_schools {
        print!(" {:>16}", truncate(s, 16));
    }
    println!(" {:>7} {:>5}", "TOTAL", "WINS");
    println!("{}", "-".repeat(32 + all_schools.len() * 17 + 14));

    for r in &rows {
        print!("{:<32}", truncate(&r.model, 32));
        for s in &all_schools {
            if let Some(cell) = r.schools.get(s) {
                print!(" {:>5}W/{:<5}L/{:<3}", cell.wins, cell.losses, cell.total);
            } else {
                print!(" {:>16}", "-");
            }
        }
        println!(" {:>7} {:>5}", r.total_runs, r.total_wins);
    }

    Ok(())
}

// ─── Runs ──────────────────────────────────────────────────────────────────

#[derive(Debug, Clone, Serialize)]
struct RunSnapshot {
    shortcode: String,
    school: String,
    status: String,
    turns: u32,
    winner: String,
    loser: String,
    termination_reason: String,
    referee_involved: String,
    defender_model: String,
    challenger_model: String,
    #[serde(skip_serializing_if = "Vec::is_empty")]
    active_lines: Vec<ActiveLineEntry>,
}

#[derive(Debug, Clone, Serialize)]
struct ActiveLineEntry {
    seq: u32,
    role: String,
    active_line: String,
}

fn run_runs(args: &CompareRunsArgs) -> Result<()> {
    if args.runs.is_empty() {
        anyhow::bail!("Provide at least one shortcode or path to compare.");
    }

    let runs_dir = find_runs_dir()
        .context("Cannot find papers/epistemology-game/runs/. Run from within the repo.")?;
    let db = ResultsDb::load(&runs_dir)?;

    let mut snapshots: Vec<RunSnapshot> = Vec::new();

    for run_ref in &args.runs {
        let run_dir =
            resolve_run_dir(run_ref).with_context(|| format!("Cannot resolve run: {}", run_ref))?;

        let config = read_run_config(&run_dir)
            .with_context(|| format!("Cannot read RUN-CONFIG.env in {}", run_dir.display()))?;

        let shortcode = config.get("SHORTCODE").unwrap_or("?").to_string();
        let school = config.school().unwrap_or("?").to_string();
        let defender_model = config.get("DEFENDER_MODEL").unwrap_or("?").to_string();
        let challenger_model = config.get("CHALLENGER_MODEL").unwrap_or("?").to_string();

        // Get result data from the database or RESULT.json.
        let (status, winner, loser, termination_reason, referee_involved, final_turn) =
            if let Some(r) = db.result_for_shortcode(&shortcode) {
                (
                    r.status.clone(),
                    r.winner_role.clone(),
                    r.loser_role.clone(),
                    r.termination_reason.clone(),
                    r.referee_involved.clone(),
                    r.final_turn.parse::<u32>().unwrap_or(0),
                )
            } else {
                // Fall back to scanning turns.
                let turns = scan_turns(&run_dir, &school);
                let turn_count = turns.len() as u32;
                (
                    "unknown".to_string(),
                    "".to_string(),
                    "".to_string(),
                    "".to_string(),
                    "".to_string(),
                    turn_count,
                )
            };

        // Scan turns for count and (optionally) active lines.
        let turns = scan_turns(&run_dir, &school);
        let turn_count = if final_turn > 0 {
            final_turn
        } else {
            turns.len() as u32
        };

        let mut active_lines_vec: Vec<ActiveLineEntry> = Vec::new();
        if args.active_lines {
            for (seq, path) in &turns {
                match parse_full_turn(path) {
                    Ok((meta, _body)) => {
                        if let Some(line) = &meta.active_line {
                            active_lines_vec.push(ActiveLineEntry {
                                seq: *seq,
                                role: meta.role.clone().unwrap_or_default(),
                                active_line: line.clone(),
                            });
                        }
                    }
                    Err(_) => {}
                }
            }
        }

        snapshots.push(RunSnapshot {
            shortcode,
            school,
            status,
            turns: turn_count,
            winner,
            loser,
            termination_reason,
            referee_involved,
            defender_model,
            challenger_model,
            active_lines: active_lines_vec,
        });
    }

    if args.json {
        let json = serde_json::to_string_pretty(&snapshots)
            .context("Failed to serialize run comparison to JSON")?;
        println!("{}", json);
        return Ok(());
    }

    // ── Aligned table: field | run1 | run2 | ... ───────────────────────

    // Determine column widths.
    let label_width = 20;
    let col_width = snapshots
        .iter()
        .map(|s| s.shortcode.len().max(16))
        .max()
        .unwrap_or(16)
        .max(16);

    // Print header row.
    print!("{:<width$}", "FIELD", width = label_width);
    for s in &snapshots {
        print!(" | {:<width$}", s.shortcode, width = col_width);
    }
    println!();
    print!("{}", "-".repeat(label_width));
    for _ in &snapshots {
        print!("-+-{}", "-".repeat(col_width));
    }
    println!();

    // Helper: print one field row.
    let fields: Vec<(&str, Box<dyn Fn(&RunSnapshot) -> String>)> = vec![
        ("school", Box::new(|s: &RunSnapshot| s.school.clone())),
        ("status", Box::new(|s: &RunSnapshot| s.status.clone())),
        ("turns", Box::new(|s: &RunSnapshot| s.turns.to_string())),
        ("winner", Box::new(|s: &RunSnapshot| s.winner.clone())),
        ("loser", Box::new(|s: &RunSnapshot| s.loser.clone())),
        (
            "termination_reason",
            Box::new(|s: &RunSnapshot| truncate(&s.termination_reason, col_width)),
        ),
        (
            "referee_involved",
            Box::new(|s: &RunSnapshot| s.referee_involved.clone()),
        ),
        (
            "defender_model",
            Box::new(|s: &RunSnapshot| truncate(&s.defender_model, col_width)),
        ),
        (
            "challenger_model",
            Box::new(|s: &RunSnapshot| truncate(&s.challenger_model, col_width)),
        ),
    ];

    for (label, extractor) in &fields {
        print!("{:<width$}", label, width = label_width);
        for s in &snapshots {
            let val = extractor(s);
            print!(" | {:<width$}", val, width = col_width);
        }
        println!();
    }

    // ── Active lines (if requested) ────────────────────────────────────

    if args.active_lines {
        println!();
        println!("ACTIVE LINES (turn-by-turn):");
        println!(
            "{}",
            "-".repeat(label_width + (col_width + 3) * snapshots.len())
        );

        // Find max turn across all runs.
        let max_seq = snapshots
            .iter()
            .flat_map(|s| s.active_lines.iter().map(|a| a.seq))
            .max()
            .unwrap_or(0);

        // Build lookup: run_index -> seq -> active_line string.
        let lookups: Vec<HashMap<u32, String>> = snapshots
            .iter()
            .map(|s| {
                s.active_lines
                    .iter()
                    .map(|a| {
                        (
                            a.seq,
                            format!("[{}] {}", a.role, truncate(&a.active_line, col_width - 6)),
                        )
                    })
                    .collect()
            })
            .collect();

        for seq in 1..=max_seq {
            print!("{:<width$}", format!("turn {}", seq), width = label_width);
            for lookup in &lookups {
                let val = lookup.get(&seq).map(|s| s.as_str()).unwrap_or("");
                print!(" | {:<width$}", val, width = col_width);
            }
            println!();
        }
    }

    Ok(())
}

// ─── Helpers ───────────────────────────────────────────────────────────────

fn truncate(s: &str, max: usize) -> String {
    if s.len() <= max {
        s.to_string()
    } else if max > 1 {
        format!("{}~", &s[..max - 1])
    } else {
        "~".to_string()
    }
}
