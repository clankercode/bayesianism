//! Load and query results.csv and registry.csv files from a runs directory.

use std::collections::HashMap;
use std::path::Path;

use anyhow::{Context, Result};

/// A single row from `results.csv`.
#[derive(Debug, Clone, Default)]
pub struct ResultRow {
    pub shortcode: String,
    pub school: String,
    pub recorded_at: String,
    pub status: String,
    pub winner_role: String,
    pub winner_name: String,
    pub loser_role: String,
    pub loser_name: String,
    pub termination_reason: String,
    pub final_turn: String,
    pub referee_involved: String,
    pub referee_name: String,
    pub result_path: String,
}

/// A single row from `registry.csv`.
#[derive(Debug, Clone, Default)]
pub struct RegistryRow {
    pub shortcode: String,
    pub school: String,
    pub started_at: String,
    pub run_dir: String,
    pub defender_name: String,
    pub defender_launcher: String,
    pub defender_model: String,
    pub challenger_name: String,
    pub challenger_launcher: String,
    pub challenger_model: String,
    pub referee_enabled: String,
    pub referee_name: String,
    pub referee_launcher: String,
    pub referee_model: String,
    pub status: String,
    pub notes: String,
}

/// In-memory database of results and registry rows, indexed by shortcode.
pub struct ResultsDb {
    pub results: Vec<ResultRow>,
    pub registry: Vec<RegistryRow>,
    /// Maps shortcode -> index into `results`.
    pub by_shortcode_result: HashMap<String, usize>,
    /// Maps shortcode -> index into `registry`.
    pub by_shortcode_registry: HashMap<String, usize>,
}

// ---------------------------------------------------------------------------
// CSV parsing helpers
// ---------------------------------------------------------------------------

/// Parse a results.csv line (13 columns, but column 8 `termination_reason`
/// may contain commas).
///
/// Strategy: split from left on first 8 commas (columns 0-7), then split
/// from right on last 4 commas (columns 9-12). Everything remaining in the
/// middle is `termination_reason`.
fn parse_result_row(line: &str) -> Option<ResultRow> {
    // Split from left: first 8 fields (columns 0-7).
    let mut parts_left: Vec<&str> = Vec::with_capacity(8);
    let mut rest = line;
    for _ in 0..8 {
        let idx = rest.find(',')?;
        parts_left.push(&rest[..idx]);
        rest = &rest[idx + 1..];
    }

    // `rest` now starts at column 8 (termination_reason) and continues
    // through column 12.  Split from the right on the last 4 commas to
    // peel off columns 12, 11, 10, 9.
    let mut parts_right: Vec<&str> = Vec::with_capacity(4);
    let mut end = rest;
    for _ in 0..4 {
        let idx = end.rfind(',')?;
        parts_right.push(&end[idx + 1..]);
        end = &end[..idx];
    }
    parts_right.reverse(); // now [col9, col10, col11, col12]

    // Everything left in `end` is the termination_reason (column 8).
    Some(ResultRow {
        shortcode: parts_left[0].to_string(),
        school: parts_left[1].to_string(),
        recorded_at: parts_left[2].to_string(),
        status: parts_left[3].to_string(),
        winner_role: parts_left[4].to_string(),
        winner_name: parts_left[5].to_string(),
        loser_role: parts_left[6].to_string(),
        loser_name: parts_left[7].to_string(),
        termination_reason: end.to_string(),
        final_turn: parts_right[0].to_string(),
        referee_involved: parts_right[1].to_string(),
        referee_name: parts_right[2].to_string(),
        result_path: parts_right[3].to_string(),
    })
}

/// Parse a registry.csv line (16 columns, but column 15 `notes` may contain
/// commas).
///
/// Strategy: split from left on first 15 commas (columns 0-14). Everything
/// remaining is `notes`.
fn parse_registry_row(line: &str) -> Option<RegistryRow> {
    let mut parts: Vec<&str> = Vec::with_capacity(15);
    let mut rest = line;
    for _ in 0..15 {
        let idx = rest.find(',')?;
        parts.push(&rest[..idx]);
        rest = &rest[idx + 1..];
    }

    Some(RegistryRow {
        shortcode: parts[0].to_string(),
        school: parts[1].to_string(),
        started_at: parts[2].to_string(),
        run_dir: parts[3].to_string(),
        defender_name: parts[4].to_string(),
        defender_launcher: parts[5].to_string(),
        defender_model: parts[6].to_string(),
        challenger_name: parts[7].to_string(),
        challenger_launcher: parts[8].to_string(),
        challenger_model: parts[9].to_string(),
        referee_enabled: parts[10].to_string(),
        referee_name: parts[11].to_string(),
        referee_launcher: parts[12].to_string(),
        referee_model: parts[13].to_string(),
        status: parts[14].to_string(),
        notes: rest.to_string(),
    })
}

/// Returns true if a line looks like a CSV header (starts with "shortcode,").
fn is_header(line: &str) -> bool {
    line.starts_with("shortcode,")
}

impl ResultsDb {
    /// Load from the runs directory containing `results.csv` and
    /// `registry.csv`.  Either or both files may be absent (treated as
    /// empty).
    pub fn load(runs_dir: &Path) -> Result<Self> {
        let results_path = runs_dir.join("results.csv");
        let registry_path = runs_dir.join("registry.csv");

        let results = if results_path.exists() {
            let text = std::fs::read_to_string(&results_path)
                .with_context(|| format!("reading {}", results_path.display()))?;
            Self::parse_results_csv(&text)?
        } else {
            Vec::new()
        };

        let registry = if registry_path.exists() {
            let text = std::fs::read_to_string(&registry_path)
                .with_context(|| format!("reading {}", registry_path.display()))?;
            Self::parse_registry_csv(&text)?
        } else {
            Vec::new()
        };

        let by_shortcode_result: HashMap<String, usize> = results
            .iter()
            .enumerate()
            .map(|(i, r)| (r.shortcode.clone(), i))
            .collect();

        let by_shortcode_registry: HashMap<String, usize> = registry
            .iter()
            .enumerate()
            .map(|(i, r)| (r.shortcode.clone(), i))
            .collect();

        Ok(Self {
            results,
            registry,
            by_shortcode_result,
            by_shortcode_registry,
        })
    }

    /// Parse the full text of a `results.csv` into rows.
    fn parse_results_csv(text: &str) -> Result<Vec<ResultRow>> {
        let mut rows = Vec::new();
        for (line_no, line) in text.lines().enumerate() {
            let line = line.trim();
            if line.is_empty() || is_header(line) {
                continue;
            }
            let row = parse_result_row(line).with_context(|| {
                format!("results.csv line {}: failed to parse", line_no + 1)
            })?;
            rows.push(row);
        }
        Ok(rows)
    }

    /// Parse the full text of a `registry.csv` into rows.
    fn parse_registry_csv(text: &str) -> Result<Vec<RegistryRow>> {
        let mut rows = Vec::new();
        for (line_no, line) in text.lines().enumerate() {
            let line = line.trim();
            if line.is_empty() || is_header(line) {
                continue;
            }
            let row = parse_registry_row(line).with_context(|| {
                format!("registry.csv line {}: failed to parse", line_no + 1)
            })?;
            rows.push(row);
        }
        Ok(rows)
    }

    /// Return all result rows for a given school name.
    pub fn results_for_school(&self, school: &str) -> Vec<&ResultRow> {
        self.results.iter().filter(|r| r.school == school).collect()
    }

    /// Look up a registry row by shortcode.
    pub fn registry_for_shortcode(&self, code: &str) -> Option<&RegistryRow> {
        self.by_shortcode_registry
            .get(code)
            .map(|&i| &self.registry[i])
    }

    /// Look up a result row by shortcode.
    pub fn result_for_shortcode(&self, code: &str) -> Option<&ResultRow> {
        self.by_shortcode_result
            .get(code)
            .map(|&i| &self.results[i])
    }
}

// ---------------------------------------------------------------------------
// Tests
// ---------------------------------------------------------------------------

#[cfg(test)]
mod tests {
    use super::*;

    const RESULTS_CSV: &str = "\
shortcode,school,recorded_at,status,winner_role,winner_name,loser_role,loser_name,termination_reason,final_turn,referee_involved,referee_name,result_path
biss-zzz-001,because-i-said-so,2026-04-04T00:29:25+11:00,complete,challenger,Ivo,defender,Tamsin,self-application-failure,9,true,Mira,papers/epistemology-game/runs/biss-zzz-001/RESULT.json
biss-z5t-001,because-i-said-so,2026-04-04T00:37:22+11:00,ended,challenger,Ivo,defender,Tamsin,Referee ruled BISS fails self-application demand on vicious circularity (Rule 7.1) and vacuous standard (Rule 7.7),15,true,Mira,/home/xertrov/src/bayesian-inconsistencies/papers/epistemology-game/runs/biss-z5t-001/RESULT.json
fnd-zzz-001,foundationalism,2026-04-04T01:22:08+11:00,complete,defender,Tamsin,challenger,Ivo,foundationalism-survived-self-application,22,true,Mira,/home/xertrov/src/bayesian-inconsistencies/papers/epistemology-game/runs/fnd-zzz-001/RESULT.json
";

    const REGISTRY_CSV: &str = "\
shortcode,school,started_at,run_dir,defender_name,defender_launcher,defender_model,challenger_name,challenger_launcher,challenger_model,referee_enabled,referee_name,referee_launcher,referee_model,status,notes
biss-zzz-001,because-i-said-so,2026-04-03T23:41:06+11:00,/path/to/runs/biss-zzz-001,Tamsin,opencode,zai-coding-plan/glm-5.1,Ivo,opencode,zai-coding-plan/glm-5.1,true,Mira,opencode,zai-coding-plan/glm-5.1,complete,fresh all-glm referee test
fnd-zzz-001,foundationalism,2026-04-04T00:55:46+11:00,/path/to/runs/fnd-zzz-001,Tamsin,opencode,glm-5-turbo,Ivo,opencode,glm-5-turbo,true,Mira,opencode,glm-5-turbo,complete,foundationalism glm-5-turbo
";

    #[test]
    fn parse_results_basic() {
        let rows = ResultsDb::parse_results_csv(RESULTS_CSV).unwrap();
        assert_eq!(rows.len(), 3);
        assert_eq!(rows[0].shortcode, "biss-zzz-001");
        assert_eq!(rows[0].termination_reason, "self-application-failure");
        assert_eq!(rows[0].final_turn, "9");
        assert_eq!(rows[0].result_path, "papers/epistemology-game/runs/biss-zzz-001/RESULT.json");
    }

    #[test]
    fn parse_results_termination_reason_with_commas() {
        let rows = ResultsDb::parse_results_csv(RESULTS_CSV).unwrap();
        assert_eq!(rows[1].shortcode, "biss-z5t-001");
        assert_eq!(
            rows[1].termination_reason,
            "Referee ruled BISS fails self-application demand on vicious circularity (Rule 7.1) and vacuous standard (Rule 7.7)"
        );
        assert_eq!(rows[1].final_turn, "15");
        assert_eq!(rows[1].referee_name, "Mira");
    }

    #[test]
    fn parse_registry_basic() {
        let rows = ResultsDb::parse_registry_csv(REGISTRY_CSV).unwrap();
        assert_eq!(rows.len(), 2);
        assert_eq!(rows[0].shortcode, "biss-zzz-001");
        assert_eq!(rows[0].defender_name, "Tamsin");
        assert_eq!(rows[0].notes, "fresh all-glm referee test");
        assert_eq!(rows[1].notes, "foundationalism glm-5-turbo");
    }

    #[test]
    fn parse_registry_empty_notes() {
        let line = "x,school,time,/dir,D,l,m,C,l,m,true,R,l,m,running,";
        let row = parse_registry_row(line).unwrap();
        assert_eq!(row.shortcode, "x");
        assert_eq!(row.status, "running");
        assert_eq!(row.notes, "");
    }

    #[test]
    fn parse_registry_notes_with_commas() {
        let line = "x,school,time,/dir,D,l,m,C,l,m,true,R,l,m,ended,note with, commas, inside";
        let row = parse_registry_row(line).unwrap();
        assert_eq!(row.notes, "note with, commas, inside");
    }

    #[test]
    fn results_for_school_filter() {
        let rows = ResultsDb::parse_results_csv(RESULTS_CSV).unwrap();
        let by_shortcode_result: HashMap<String, usize> = rows
            .iter()
            .enumerate()
            .map(|(i, r)| (r.shortcode.clone(), i))
            .collect();
        let db = ResultsDb {
            results: rows,
            registry: Vec::new(),
            by_shortcode_result,
            by_shortcode_registry: HashMap::new(),
        };

        let biss = db.results_for_school("because-i-said-so");
        assert_eq!(biss.len(), 2);
        let fnd = db.results_for_school("foundationalism");
        assert_eq!(fnd.len(), 1);
        let empty = db.results_for_school("nonexistent");
        assert_eq!(empty.len(), 0);
    }

    #[test]
    fn shortcode_lookups() {
        let rows = ResultsDb::parse_results_csv(RESULTS_CSV).unwrap();
        let reg_rows = ResultsDb::parse_registry_csv(REGISTRY_CSV).unwrap();
        let by_shortcode_result: HashMap<String, usize> = rows
            .iter()
            .enumerate()
            .map(|(i, r)| (r.shortcode.clone(), i))
            .collect();
        let by_shortcode_registry: HashMap<String, usize> = reg_rows
            .iter()
            .enumerate()
            .map(|(i, r)| (r.shortcode.clone(), i))
            .collect();
        let db = ResultsDb {
            results: rows,
            registry: reg_rows,
            by_shortcode_result,
            by_shortcode_registry,
        };

        assert!(db.result_for_shortcode("biss-zzz-001").is_some());
        assert!(db.result_for_shortcode("nonexistent").is_none());
        assert!(db.registry_for_shortcode("fnd-zzz-001").is_some());
        assert!(db.registry_for_shortcode("nonexistent").is_none());
    }

    #[test]
    fn load_missing_dir_is_ok() {
        // Loading from a nonexistent directory should still succeed with empty data,
        // since both files are optional.
        let db = ResultsDb::load(Path::new("/tmp/definitely-does-not-exist-egt-test")).unwrap();
        assert!(db.results.is_empty());
        assert!(db.registry.is_empty());
    }

    #[test]
    fn skips_empty_lines() {
        let csv = "\
shortcode,school,recorded_at,status,winner_role,winner_name,loser_role,loser_name,termination_reason,final_turn,referee_involved,referee_name,result_path

biss-zzz-001,because-i-said-so,2026-04-04T00:29:25+11:00,complete,challenger,Ivo,defender,Tamsin,self-application-failure,9,true,Mira,path

";
        let rows = ResultsDb::parse_results_csv(csv).unwrap();
        assert_eq!(rows.len(), 1);
    }
}
