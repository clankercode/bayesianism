use std::fs;
use std::io::Write as _;
use std::path::{Path, PathBuf};

use anyhow::{bail, Context, Result};
use chrono::Local;
use clap::Args;

use egt_core::config::read_run_config;
use egt_core::transcript::{parse_frontmatter, scan_turns};

/// Record the result of a completed run.
///
/// Reads metadata from `RUN-CONFIG.env`, updates `RESULT.json`, appends
/// a row to `runs/results.csv`, and updates the registry status.
#[derive(Debug, Args)]
pub struct RecordArgs {
    /// Path to the run directory.
    pub run_dir: PathBuf,

    /// Verdict: pass, fail, or draw.
    #[arg(long)]
    pub verdict: Option<String>,

    /// Reason for the verdict.
    #[arg(long)]
    pub reason: Option<String>,

    /// Winner role (defender or challenger).
    #[arg(long)]
    pub winner: Option<String>,

    /// Loser role (defender or challenger).
    #[arg(long)]
    pub loser: Option<String>,
}

/// Walk up from `start` looking for the repo root that contains
/// `papers/epistemology-game/runs/`.
fn find_repo_root(start: &Path) -> Result<PathBuf> {
    let mut dir = start.to_path_buf();
    loop {
        if dir.join("papers/epistemology-game/runs").is_dir()
            || dir.join("papers/epistemology-game/docs").is_dir()
        {
            return Ok(dir);
        }
        if !dir.pop() {
            bail!(
                "Cannot find repo root (looking for papers/epistemology-game/) \
                 starting from {}",
                start.display()
            );
        }
    }
}

/// Produce a JSON string value or "null" for an Option.
fn json_str_or_null(opt: Option<&str>) -> String {
    match opt {
        Some(s) => format!("\"{}\"", s.replace('\\', "\\\\").replace('"', "\\\"")),
        None => "null".to_string(),
    }
}

/// Produce a JSON int value or "null" for an Option<u32>.
fn json_int_or_null(opt: Option<u32>) -> String {
    match opt {
        Some(n) => n.to_string(),
        None => "null".to_string(),
    }
}

pub fn run(args: &RecordArgs) -> Result<()> {
    let run_dir = args.run_dir.canonicalize().with_context(|| {
        format!("Cannot resolve run directory: {}", args.run_dir.display())
    })?;

    if !run_dir.is_dir() {
        bail!("Not a directory: {}", run_dir.display());
    }

    // ── 1. Read RUN-CONFIG.env ──────────────────────────────────────────
    let cfg = read_run_config(&run_dir)
        .with_context(|| format!("Cannot read RUN-CONFIG.env in {}", run_dir.display()))?;

    let shortcode = cfg
        .get("SHORTCODE")
        .context("SHORTCODE not set in RUN-CONFIG.env")?
        .to_string();
    let school = cfg
        .school()
        .context("SCHOOL not set in RUN-CONFIG.env")?
        .to_string();
    let defender_name = cfg.get("DEFENDER_NAME").unwrap_or("").to_string();
    let challenger_name = cfg.get("CHALLENGER_NAME").unwrap_or("").to_string();
    let referee_enabled = cfg
        .get("REFEREE_ENABLED")
        .map(|v| v == "true")
        .unwrap_or(false);
    let referee_name = cfg.get("REFEREE_NAME").unwrap_or("").to_string();

    // ── 2. Scan transcript for last turn info ───────────────────────────
    let turns = scan_turns(&run_dir, &school);
    let (final_turn, last_result_status) = if let Some((seq, path)) = turns.last() {
        let content = fs::read_to_string(path)
            .with_context(|| format!("Cannot read last turn file: {}", path.display()))?;
        match parse_frontmatter(&content) {
            Ok(meta) => (Some(*seq), meta.result_status),
            Err(_) => (Some(*seq), None),
        }
    } else {
        (None, None)
    };

    // ── 3. Determine verdict and related fields ─────────────────────────
    let verdict = args.verdict.as_deref().unwrap_or_else(|| {
        last_result_status.as_deref().unwrap_or("recorded")
    });

    let reason = args.reason.clone().unwrap_or_default();

    // Determine winner/loser names from roles
    let (winner_role, winner_name, loser_role, loser_name) = match verdict {
        "pass" => {
            let wr = args.winner.as_deref().unwrap_or("defender");
            let lr = args.loser.as_deref().unwrap_or("challenger");
            let wn = if wr == "defender" { &defender_name } else { &challenger_name };
            let ln = if lr == "defender" { &defender_name } else { &challenger_name };
            (Some(wr.to_string()), Some(wn.to_string()), Some(lr.to_string()), Some(ln.to_string()))
        }
        "fail" => {
            let wr = args.winner.as_deref().unwrap_or("challenger");
            let lr = args.loser.as_deref().unwrap_or("defender");
            let wn = if wr == "defender" { &defender_name } else { &challenger_name };
            let ln = if lr == "defender" { &defender_name } else { &challenger_name };
            (Some(wr.to_string()), Some(wn.to_string()), Some(lr.to_string()), Some(ln.to_string()))
        }
        "draw" => (None, None, None, None),
        _ => {
            // For other statuses (ended, recorded, etc.), use explicit args if given
            match (&args.winner, &args.loser) {
                (Some(wr), Some(lr)) => {
                    let wn = if wr == "defender" { &defender_name } else { &challenger_name };
                    let ln = if lr == "defender" { &defender_name } else { &challenger_name };
                    (Some(wr.clone()), Some(wn.to_string()), Some(lr.clone()), Some(ln.to_string()))
                }
                (Some(wr), None) => {
                    let wn = if wr == "defender" { &defender_name } else { &challenger_name };
                    (Some(wr.clone()), Some(wn.to_string()), None, None)
                }
                _ => (None, None, None, None),
            }
        }
    };

    let recorded_at = Local::now().format("%Y-%m-%dT%H:%M:%S%:z").to_string();

    // ── 4. Write RESULT.json ────────────────────────────────────────────
    let result_json = format!(
        r#"{{
  "shortcode": "{}",
  "school": "{}",
  "status": "recorded",
  "winner_role": {},
  "winner_name": {},
  "loser_role": {},
  "loser_name": {},
  "termination_reason": {},
  "final_turn": {},
  "referee_involved": {},
  "referee_name": {},
  "recorded_at": "{}"
}}
"#,
        shortcode,
        school,
        json_str_or_null(winner_role.as_deref()),
        json_str_or_null(winner_name.as_deref()),
        json_str_or_null(loser_role.as_deref()),
        json_str_or_null(loser_name.as_deref()),
        json_str_or_null(if reason.is_empty() { None } else { Some(reason.as_str()) }),
        json_int_or_null(final_turn),
        referee_enabled,
        json_str_or_null(if referee_name.is_empty() { None } else { Some(referee_name.as_str()) }),
        recorded_at,
    );

    // Write atomically via tmp file
    let tmp_dir = run_dir.join("tmp");
    fs::create_dir_all(&tmp_dir).ok();
    let tmp_result = tmp_dir.join("RESULT.json.tmp");
    fs::write(&tmp_result, &result_json)
        .context("Failed to write temporary RESULT.json")?;
    fs::rename(&tmp_result, run_dir.join("RESULT.json"))
        .context("Failed to move RESULT.json into place")?;

    eprintln!("egt record: wrote RESULT.json for {}", shortcode);

    // ── 5. Find repo root and update CSVs ───────────────────────────────
    let cwd = std::env::current_dir().context("Cannot determine current directory")?;
    let root = find_repo_root(&cwd)
        .or_else(|_| find_repo_root(&run_dir))?;

    let runs_root = root.join("papers/epistemology-game/runs");
    let results_csv = runs_root.join("results.csv");
    let registry_csv = runs_root.join("registry.csv");

    // CSV-safe values (replace commas in reason)
    let csv_winner_role = winner_role.as_deref().unwrap_or("");
    let csv_winner_name = winner_name.as_deref().unwrap_or("");
    let csv_loser_role = loser_role.as_deref().unwrap_or("");
    let csv_loser_name = loser_name.as_deref().unwrap_or("");
    let csv_final_turn = final_turn.map(|n| n.to_string()).unwrap_or_default();
    let csv_referee_name_str = if referee_name.is_empty() { "" } else { &referee_name };
    let result_path = run_dir.join("RESULT.json");
    let result_path_str = result_path.display().to_string();

    // ── 5a. Update results.csv ──────────────────────────────────────────
    // Format: shortcode,school,recorded_at,status,winner_role,winner_name,
    //         loser_role,loser_name,termination_reason,final_turn,
    //         referee_involved,referee_name,result_path
    if results_csv.exists() {
        let content = fs::read_to_string(&results_csv)
            .context("Cannot read results.csv")?;

        let lines: Vec<&str> = content.lines().collect();
        let header = if lines.is_empty() {
            "shortcode,school,recorded_at,status,winner_role,winner_name,loser_role,loser_name,termination_reason,final_turn,referee_involved,referee_name,result_path"
        } else {
            lines[0]
        };

        // Remove any existing row for this shortcode
        let filtered: Vec<&str> = lines
            .iter()
            .skip(1)
            .filter(|line| {
                !line.starts_with(&format!("{},", shortcode))
            })
            .copied()
            .collect();

        let new_row = format!(
            "{},{},{},recorded,{},{},{},{},{},{},{},{},{}",
            shortcode,
            school,
            recorded_at,
            csv_winner_role,
            csv_winner_name,
            csv_loser_role,
            csv_loser_name,
            reason.replace(',', " -"),
            csv_final_turn,
            referee_enabled,
            csv_referee_name_str,
            result_path_str,
        );

        let tmp_results = runs_root.join("results.csv.tmp");
        {
            let mut f = fs::File::create(&tmp_results)
                .context("Cannot create temporary results.csv")?;
            writeln!(f, "{}", header)?;
            for line in &filtered {
                writeln!(f, "{}", line)?;
            }
            writeln!(f, "{}", new_row)?;
        }
        fs::rename(&tmp_results, &results_csv)
            .context("Failed to move results.csv into place")?;

        eprintln!("egt record: updated results.csv");
    } else {
        // Create fresh results.csv
        let header = "shortcode,school,recorded_at,status,winner_role,winner_name,loser_role,loser_name,termination_reason,final_turn,referee_involved,referee_name,result_path";
        let new_row = format!(
            "{},{},{},recorded,{},{},{},{},{},{},{},{},{}",
            shortcode,
            school,
            recorded_at,
            csv_winner_role,
            csv_winner_name,
            csv_loser_role,
            csv_loser_name,
            reason.replace(',', " -"),
            csv_final_turn,
            referee_enabled,
            csv_referee_name_str,
            result_path_str,
        );

        let mut f = fs::File::create(&results_csv)
            .context("Cannot create results.csv")?;
        writeln!(f, "{}", header)?;
        writeln!(f, "{}", new_row)?;

        eprintln!("egt record: created results.csv");
    }

    // ── 5b. Update registry.csv status ──────────────────────────────────
    if registry_csv.exists() {
        let content = fs::read_to_string(&registry_csv)
            .context("Cannot read registry.csv")?;

        let mut output_lines = Vec::new();
        for (line_num, line) in content.lines().enumerate() {
            if line_num == 0 {
                // Header — pass through
                output_lines.push(line.to_string());
                continue;
            }
            // Check if this line is for our shortcode
            if line.starts_with(&format!("{},", shortcode)) {
                // Replace the status field (column index 14, 0-indexed)
                let cols: Vec<&str> = line.splitn(16, ',').collect();
                if cols.len() >= 16 {
                    let mut new_cols: Vec<String> = cols.iter().map(|c| c.to_string()).collect();
                    new_cols[14] = "recorded".to_string();
                    output_lines.push(new_cols.join(","));
                } else {
                    // Fewer columns than expected — pass through unchanged
                    output_lines.push(line.to_string());
                }
            } else {
                output_lines.push(line.to_string());
            }
        }

        let tmp_registry = runs_root.join("registry.csv.tmp");
        {
            let mut f = fs::File::create(&tmp_registry)
                .context("Cannot create temporary registry.csv")?;
            for line in &output_lines {
                writeln!(f, "{}", line)?;
            }
        }
        fs::rename(&tmp_registry, &registry_csv)
            .context("Failed to move registry.csv into place")?;

        eprintln!("egt record: updated registry.csv status to 'recorded'");
    }

    // ── 6. Run render script (best-effort) ──────────────────────────────
    let render_script = root.join(
        ".claude/skills/epistemology-game-dialogue-runner/scripts/render_runs_index.sh",
    );
    if render_script.exists() {
        let _ = std::process::Command::new("bash")
            .arg(&render_script)
            .status();
    }

    eprintln!(
        "egt record: recorded result for {} (verdict: {}, final turn: {})",
        shortcode,
        verdict,
        final_turn.map(|n| n.to_string()).unwrap_or_else(|| "?".to_string()),
    );

    Ok(())
}
