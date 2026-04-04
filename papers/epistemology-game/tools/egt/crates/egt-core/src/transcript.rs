//! Transcript parsing and normalization utilities.

use std::fs;
use std::path::{Path, PathBuf};

use anyhow::{anyhow, bail, Context, Result};
use chrono::{DateTime, Local};
use serde::Serialize;
use serde_yaml::{Mapping, Value};

use crate::types::{FullTurnMeta, RunConfig, TurnMeta};

const TURN_TYPES: &[&str] = &[
    "opening",
    "challenge",
    "reply",
    "call-referee",
    "referee-ruling",
    "return-control",
    "propose-rewind",
    "accept-rewind",
    "reject-rewind",
    "propose-end",
    "accept-end",
    "force-end",
];

const TURN_ROLES: &[&str] = &["defender", "challenger", "referee", "operator"];
const TURN_CONTROLS: &[&str] = &["agents", "referee", "none"];
const NEXT_ROLES: &[&str] = &["defender", "challenger", "referee", "none"];
const TURN_DISPUTE_STATUS: &[&str] = &[
    "none",
    "pending-referee",
    "under-referee-review",
    "resolved",
];
const TURN_RESULT_STATUS: &[&str] = &["running", "disputed", "ended", "recorded"];
const TURN_LAUNCHERS: &[&str] = &["claude", "codex", "opencode", "kimi", "builtin", "manual"];

#[derive(Debug, Clone)]
pub struct FinalizeTurnRequest<'a> {
    pub run_dir: &'a Path,
    pub school: &'a str,
    pub expected_seq: u32,
    pub role: &'a str,
    pub agent: &'a str,
    pub speaker_launcher: &'a str,
    pub speaker_model: &'a str,
    pub candidate_path: &'a Path,
}

#[derive(Debug, Serialize)]
struct CanonicalTurn {
    shortcode: String,
    turn: u32,
    timestamp: String,
    role: String,
    agent: String,
    speaker_launcher: String,
    speaker_model: String,
    school: String,
    #[serde(rename = "type")]
    type_: String,
    replying_to: Option<u32>,
    active_line: String,
    control: String,
    next_role: String,
    next_speaker: Option<String>,
    referee_requested: bool,
    dispute_status: String,
    result_status: String,
}

pub fn extract_seq(filename: &str) -> Option<u32> {
    if filename.len() < 3 {
        return None;
    }
    filename[..3].parse::<u32>().ok()
}

pub fn parse_frontmatter(content: &str) -> Result<TurnMeta> {
    let (yaml, _) = split_frontmatter(content)?;
    let meta: TurnMeta =
        serde_yaml::from_str(yaml).context("Failed to parse frontmatter YAML")?;
    Ok(meta)
}

pub fn split_frontmatter(content: &str) -> Result<(&str, &str)> {
    let trimmed = content.trim_start();
    if !trimmed.starts_with("---") {
        return Err(anyhow!("No frontmatter found (file does not start with ---)"));
    }

    let after_first = &trimmed[3..];
    let closing = after_first
        .find("\n---")
        .ok_or_else(|| anyhow!("No closing --- found for frontmatter"))?;

    let yaml_str = after_first[..closing].trim();
    let body_start = closing + 4; // skip "\n---"
    let body = if body_start < after_first.len() {
        let rest = &after_first[body_start..];
        rest.strip_prefix('\n').unwrap_or(rest)
    } else {
        ""
    };

    Ok((yaml_str, body))
}

/// Parse the full YAML frontmatter from a turn file into [`FullTurnMeta`].
///
/// Reads the file at `path`, splits it into frontmatter and body, and
/// deserializes all canonical fields. Returns `(FullTurnMeta, body_text)`.
pub fn parse_full_turn(path: &Path) -> Result<(FullTurnMeta, String)> {
    let content = fs::read_to_string(path)
        .with_context(|| format!("Failed to read turn file: {}", path.display()))?;
    let (yaml_str, body) = split_frontmatter(&content)?;
    let meta: FullTurnMeta =
        serde_yaml::from_str(yaml_str).context("Failed to parse full frontmatter YAML")?;
    Ok((meta, body.to_string()))
}

pub fn scan_turns(dir: &Path, school: &str) -> Vec<(u32, PathBuf)> {
    let suffix = format!("-epistgame-{}.md", school);
    let mut turns = Vec::new();

    let entries = match fs::read_dir(dir) {
        Ok(e) => e,
        Err(_) => return turns,
    };

    for entry in entries.flatten() {
        let path = entry.path();
        if !path.is_file() {
            continue;
        }

        let filename = match path.file_name().and_then(|n| n.to_str()) {
            Some(f) => f,
            None => continue,
        };

        if !filename.ends_with(&suffix) {
            continue;
        }

        if let Some(seq) = extract_seq(filename) {
            turns.push((seq, path));
        }
    }

    turns.sort_by_key(|(seq, _)| *seq);
    turns
}

pub fn canonical_turn_filename(seq: u32, school: &str) -> String {
    format!("{:03}-epistgame-{}.md", seq, school)
}

pub fn agent_name_for_role(config: &RunConfig, role: &str) -> Option<String> {
    let key = match role {
        "defender" => "DEFENDER_NAME",
        "challenger" => "CHALLENGER_NAME",
        "referee" => "REFEREE_NAME",
        "operator" => return Some("operator".to_string()),
        _ => return None,
    };
    config.get(key).map(str::to_string)
}

pub fn finalize_turn_file(request: &FinalizeTurnRequest<'_>, config: &RunConfig) -> Result<PathBuf> {
    let candidate_path = request.candidate_path;
    let content = fs::read_to_string(candidate_path).with_context(|| {
        format!("Failed to read candidate turn: {}", candidate_path.display())
    })?;

    let (yaml_str, body) = split_frontmatter(&content)?;
    let value: Value = serde_yaml::from_str(yaml_str).context("Failed to parse turn frontmatter")?;
    let mapping = value
        .as_mapping()
        .ok_or_else(|| anyhow!("Turn frontmatter must be a YAML mapping"))?;

    let canonical = match build_canonical_turn(mapping, body, request, config) {
        Ok(canonical) => canonical,
        Err(err) => {
            let invalid_path = quarantine_invalid(candidate_path, request.run_dir)?;
            bail!(
                "Invalid turn quarantined to {}: {}",
                invalid_path.display(),
                err
            );
        }
    };

    let mut rendered = format!(
        "---\n{}---",
        serde_yaml::to_string(&canonical).context("Failed to serialize normalized turn")?
    );
    if body.is_empty() || body.starts_with('\n') {
        rendered.push_str(body);
    } else {
        rendered.push('\n');
        rendered.push_str(body);
    }

    let final_filename = canonical_turn_filename(request.expected_seq, request.school);
    let final_path = request.run_dir.join(&final_filename);
    if final_path.exists() && final_path != candidate_path {
        let invalid_path = quarantine_invalid(candidate_path, request.run_dir)?;
        bail!(
            "Expected turn path already exists ({}). Candidate quarantined to {}",
            final_path.display(),
            invalid_path.display()
        );
    }

    let tmp_dir = request.run_dir.join("tmp");
    fs::create_dir_all(&tmp_dir).context("Failed to create tmp/ directory")?;
    let tmp_path = tmp_dir.join(format!("{}.normalized.tmp", final_filename));
    fs::write(&tmp_path, rendered)
        .with_context(|| format!("Failed to write normalized turn: {}", tmp_path.display()))?;
    fs::rename(&tmp_path, &final_path).with_context(|| {
        format!(
            "Failed to move normalized turn into place: {}",
            final_path.display()
        )
    })?;

    if candidate_path != final_path && candidate_path.exists() {
        fs::remove_file(candidate_path).ok();
    }

    Ok(final_path)
}

fn build_canonical_turn(
    mapping: &Mapping,
    body: &str,
    request: &FinalizeTurnRequest<'_>,
    config: &RunConfig,
) -> Result<CanonicalTurn> {
    let shortcode = config
        .get("SHORTCODE")
        .ok_or_else(|| anyhow!("SHORTCODE not set in RUN-CONFIG.env"))?
        .to_string();

    let timestamp = normalize_timestamp(
        mapping.get(Value::String("timestamp".to_string())),
        request.speaker_launcher,
    );
    let replying_to = normalize_replying_to(mapping.get(Value::String("replying_to".to_string())))?;
    let type_ = normalize_type(mapping, request, replying_to)?;
    let next_role = normalize_next_role(mapping, request)?;
    let referee_requested = normalize_bool_with_default(
        mapping.get(Value::String("referee_requested".to_string())),
        matches!(type_.as_str(), "call-referee"),
    )?;
    let control = normalize_control(mapping, &type_, &next_role, referee_requested)?;
    let dispute_status = normalize_dispute_status(mapping, &control, referee_requested)?;
    let result_status = normalize_result_status(mapping, &type_, &control)?;
    let active_line = normalize_active_line(
        mapping.get(Value::String("active_line".to_string())),
        body,
        request.role,
        request.expected_seq,
    )?;
    let next_speaker = normalize_next_speaker(mapping.get(Value::String("next_speaker".to_string())))?;

    ensure_allowed("role", request.role, TURN_ROLES)?;
    ensure_allowed("speaker_launcher", request.speaker_launcher, TURN_LAUNCHERS)?;

    Ok(CanonicalTurn {
        shortcode,
        turn: request.expected_seq,
        timestamp,
        role: request.role.to_string(),
        agent: request.agent.to_string(),
        speaker_launcher: request.speaker_launcher.to_string(),
        speaker_model: request.speaker_model.to_string(),
        school: request.school.to_string(),
        type_,
        replying_to,
        active_line,
        control,
        next_role,
        next_speaker,
        referee_requested,
        dispute_status,
        result_status,
    })
}

fn quarantine_invalid(candidate_path: &Path, run_dir: &Path) -> Result<PathBuf> {
    let invalid_dir = run_dir.join("invalid");
    fs::create_dir_all(&invalid_dir).context("Failed to create invalid/ directory")?;

    let basename = candidate_path
        .file_name()
        .and_then(|name| name.to_str())
        .unwrap_or("invalid-turn.md");
    let timestamp = Local::now().format("%Y%m%dT%H%M%S%3f").to_string();
    let invalid_path = invalid_dir.join(format!("{}-{}", timestamp, basename));

    if candidate_path.exists() {
        fs::rename(candidate_path, &invalid_path).with_context(|| {
            format!(
                "Failed to quarantine invalid turn {}",
                candidate_path.display()
            )
        })?;
    }

    Ok(invalid_path)
}

fn string_like(value: &Value) -> Option<String> {
    match value {
        Value::String(s) => Some(s.clone()),
        Value::Number(n) => Some(n.to_string()),
        Value::Bool(b) => Some(b.to_string()),
        _ => None,
    }
}

fn normalize_timestamp(value: Option<&Value>, speaker_launcher: &str) -> String {
    if speaker_launcher == "builtin" {
        return Local::now().format("%Y-%m-%dT%H:%M:%S%:z").to_string();
    }
    if let Some(Value::String(raw)) = value {
        if DateTime::parse_from_rfc3339(raw).is_ok() {
            return raw.clone();
        }
    }
    Local::now().format("%Y-%m-%dT%H:%M:%S%:z").to_string()
}

fn normalize_type(
    mapping: &Mapping,
    request: &FinalizeTurnRequest<'_>,
    replying_to: Option<u32>,
) -> Result<String> {
    let raw = mapping
        .get(Value::String("type".to_string()))
        .and_then(string_like)
        .unwrap_or_default();
    let normalized = raw.trim().to_ascii_lowercase();

    let value = if normalized.is_empty() {
        inferred_type(request.role, request.expected_seq, replying_to)
    } else if TURN_TYPES.iter().any(|allowed| normalized == *allowed) {
        normalized
    } else {
        match normalized.as_str() {
            "standard" | "normal" | "move" | "statement" => {
                inferred_type(request.role, request.expected_seq, replying_to)
            }
            "defense" => "reply".to_string(),
            "referee-ack" | "referee-acknowledgment" | "referee-observation"
            | "referee-opening" | "referee-initial" | "referee-note"
            | "observation" | "error-correction" => "referee-ruling".to_string(),
            _ => bail!(
                "Field 'type' has invalid value '{}'; expected one of: {}",
                raw,
                TURN_TYPES.join(", ")
            ),
        }
    };

    ensure_allowed("type", &value, TURN_TYPES)?;
    Ok(value)
}

fn inferred_type(role: &str, expected_seq: u32, replying_to: Option<u32>) -> String {
    match role {
        "referee" => "referee-ruling".to_string(),
        _ if expected_seq == 1 => "opening".to_string(),
        "challenger" => {
            if replying_to.is_some() {
                "challenge".to_string()
            } else {
                "challenge".to_string()
            }
        }
        _ => "reply".to_string(),
    }
}

fn normalize_control(
    mapping: &Mapping,
    type_: &str,
    next_role: &str,
    referee_requested: bool,
) -> Result<String> {
    let raw = mapping
        .get(Value::String("control".to_string()))
        .and_then(string_like)
        .unwrap_or_default();
    let normalized = raw.trim().to_ascii_lowercase();

    let value = if normalized.is_empty() {
        inferred_control(type_, next_role, referee_requested)
    } else if TURN_CONTROLS.iter().any(|allowed| normalized == *allowed) {
        normalized
    } else {
        match normalized.as_str() {
            "player" | "players" | "normal" | "standard" | "participant" | "participants" => {
                "agents".to_string()
            }
            _ => bail!(
                "Field 'control' has invalid value '{}'; expected one of: {}",
                raw,
                TURN_CONTROLS.join(", ")
            ),
        }
    };

    ensure_allowed("control", &value, TURN_CONTROLS)?;
    Ok(value)
}

fn inferred_control(type_: &str, next_role: &str, referee_requested: bool) -> String {
    if matches!(type_, "call-referee" | "referee-ruling") || referee_requested || next_role == "referee" {
        "referee".to_string()
    } else if next_role == "none" && matches!(type_, "accept-end" | "force-end") {
        "none".to_string()
    } else {
        "agents".to_string()
    }
}

fn normalize_next_role(mapping: &Mapping, request: &FinalizeTurnRequest<'_>) -> Result<String> {
    let raw = mapping
        .get(Value::String("next_role".to_string()))
        .and_then(string_like)
        .unwrap_or_default();
    let normalized = raw.trim().to_ascii_lowercase();

    let value = if normalized.is_empty() {
        inferred_next_role(request.role)
    } else if NEXT_ROLES.iter().any(|allowed| normalized == *allowed) {
        normalized
    } else {
        match normalized.as_str() {
            "player" | "players" | "opponent" => inferred_next_role(request.role),
            _ => bail!(
                "Field 'next_role' has invalid value '{}'; expected one of: {}",
                raw,
                NEXT_ROLES.join(", ")
            ),
        }
    };

    ensure_allowed("next_role", &value, NEXT_ROLES)?;
    Ok(value)
}

fn inferred_next_role(role: &str) -> String {
    match role {
        "defender" => "challenger".to_string(),
        "challenger" => "defender".to_string(),
        "referee" => "defender".to_string(),
        _ => "none".to_string(),
    }
}

fn normalize_next_speaker(value: Option<&Value>) -> Result<Option<String>> {
    match value {
        Some(Value::Null) | None => Ok(None),
        Some(Value::String(s)) if s == "none" || s.trim().is_empty() => Ok(None),
        Some(Value::String(s)) => Ok(Some(s.clone())),
        _ => bail!("Field 'next_speaker' must be a string or null"),
    }
}

fn normalize_replying_to(value: Option<&Value>) -> Result<Option<u32>> {
    match value {
        Some(Value::Null) | None => Ok(None),
        Some(Value::Number(n)) => {
            let Some(num) = n.as_u64() else {
                bail!("Field 'replying_to' must be a positive integer or null");
            };
            if num == 0 {
                bail!("Field 'replying_to' must be at least 1");
            }
            Ok(Some(num as u32))
        }
        Some(Value::String(s)) if s == "null" || s == "none" || s.trim().is_empty() => Ok(None),
        Some(Value::String(s)) => {
            let parsed = s
                .parse::<u32>()
                .with_context(|| format!("Field 'replying_to' must be an integer or null, got '{}'", s))?;
            if parsed == 0 {
                bail!("Field 'replying_to' must be at least 1");
            }
            Ok(Some(parsed))
        }
        _ => bail!("Field 'replying_to' must be an integer or null"),
    }
}

fn normalize_bool_with_default(value: Option<&Value>, default: bool) -> Result<bool> {
    match value {
        Some(Value::Bool(v)) => Ok(*v),
        Some(Value::String(s)) if s == "true" => Ok(true),
        Some(Value::String(s)) if s == "false" => Ok(false),
        Some(Value::Null) | None => Ok(default),
        _ => bail!("Field 'referee_requested' must be a boolean"),
    }
}

fn normalize_dispute_status(
    mapping: &Mapping,
    control: &str,
    referee_requested: bool,
) -> Result<String> {
    let raw = mapping
        .get(Value::String("dispute_status".to_string()))
        .and_then(string_like)
        .unwrap_or_default();
    let normalized = raw.trim().to_ascii_lowercase();

    let value = if normalized.is_empty() {
        inferred_dispute_status(control, referee_requested)
    } else if TURN_DISPUTE_STATUS.iter().any(|allowed| normalized == *allowed) {
        normalized
    } else {
        match normalized.as_str() {
            "active" | "open" => inferred_dispute_status(control, referee_requested),
            "pending" => "pending-referee".to_string(),
            "under-review" => "under-referee-review".to_string(),
            _ => bail!(
                "Field 'dispute_status' has invalid value '{}'; expected one of: {}",
                raw,
                TURN_DISPUTE_STATUS.join(", ")
            ),
        }
    };

    ensure_allowed("dispute_status", &value, TURN_DISPUTE_STATUS)?;
    Ok(value)
}

fn inferred_dispute_status(control: &str, referee_requested: bool) -> String {
    if control == "referee" || referee_requested {
        "pending-referee".to_string()
    } else {
        "none".to_string()
    }
}

fn normalize_result_status(mapping: &Mapping, type_: &str, control: &str) -> Result<String> {
    let raw = mapping
        .get(Value::String("result_status".to_string()))
        .and_then(string_like)
        .unwrap_or_default();
    let normalized = raw.trim().to_ascii_lowercase();

    let value = if normalized.is_empty() {
        inferred_result_status(type_, control)
    } else if TURN_RESULT_STATUS.iter().any(|allowed| normalized == *allowed) {
        normalized
    } else {
        match normalized.as_str() {
            "ongoing" | "pending" | "active" => inferred_result_status(type_, control),
            _ => bail!(
                "Field 'result_status' has invalid value '{}'; expected one of: {}",
                raw,
                TURN_RESULT_STATUS.join(", ")
            ),
        }
    };

    ensure_allowed("result_status", &value, TURN_RESULT_STATUS)?;
    Ok(value)
}

fn inferred_result_status(type_: &str, control: &str) -> String {
    if matches!(type_, "accept-end" | "force-end") && control == "none" {
        "ended".to_string()
    } else if control == "referee" && matches!(type_, "call-referee" | "referee-ruling") {
        "disputed".to_string()
    } else {
        "running".to_string()
    }
}

fn normalize_active_line(
    value: Option<&Value>,
    body: &str,
    role: &str,
    expected_seq: u32,
) -> Result<String> {
    if let Some(v) = value {
        if let Some(raw) = string_like(v) {
            let trimmed = raw.trim();
            if !trimmed.is_empty() && trimmed != "null" {
                return Ok(trimmed.to_string());
            }
        }
    }

    let derived = body
        .lines()
        .map(str::trim)
        .find(|line| !line.is_empty())
        .map(slugify_line)
        .filter(|line| !line.is_empty())
        .unwrap_or_else(|| format!("{}-turn-{:03}", role, expected_seq));

    if derived.is_empty() {
        bail!("Field 'active_line' must be a non-empty string");
    }

    Ok(derived)
}

fn slugify_line(line: &str) -> String {
    let line = line.trim_start_matches('#').trim();
    let mut out = String::new();
    let mut last_dash = false;
    for ch in line.chars() {
        if ch.is_ascii_alphanumeric() {
            out.push(ch.to_ascii_lowercase());
            last_dash = false;
        } else if !last_dash {
            out.push('-');
            last_dash = true;
        }
        if out.len() >= 48 {
            break;
        }
    }
    out.trim_matches('-').to_string()
}

fn ensure_allowed(field: &str, value: &str, allowed: &[&str]) -> Result<()> {
    if allowed.iter().any(|allowed_value| value == *allowed_value) {
        Ok(())
    } else {
        bail!(
            "Field '{}' has invalid value '{}'; expected one of: {}",
            field,
            value,
            allowed.join(", ")
        )
    }
}

#[cfg(test)]
mod tests {
    use super::*;
    use std::collections::HashMap;
    use std::time::{SystemTime, UNIX_EPOCH};

    fn unique_test_dir(name: &str) -> PathBuf {
        let nanos = SystemTime::now()
            .duration_since(UNIX_EPOCH)
            .unwrap()
            .as_nanos();
        let dir = std::env::temp_dir().join(format!("egt-core-{}-{}", name, nanos));
        fs::create_dir_all(&dir).unwrap();
        dir
    }

    fn test_run_config() -> RunConfig {
        let mut entries = HashMap::new();
        entries.insert("SHORTCODE".into(), "bay-bbb-001".into());
        entries.insert("DEFENDER_NAME".into(), "Aster".into());
        RunConfig { entries }
    }

    #[test]
    fn test_extract_seq() {
        assert_eq!(extract_seq("001-file.md"), Some(1));
        assert_eq!(extract_seq("042-test.md"), Some(42));
        assert_eq!(extract_seq("ab"), None);
        assert_eq!(extract_seq("abc-file.md"), None);
    }

    #[test]
    fn test_parse_frontmatter() {
        let content = "---\nseq: 3\nrole: defender\ntype: opening\n---\n# Hello\n";
        let meta = parse_frontmatter(content).unwrap();
        assert_eq!(meta.seq, 3);
        assert_eq!(meta.role.as_deref(), Some("defender"));
        assert_eq!(meta.type_.as_deref(), Some("opening"));
    }

    #[test]
    fn test_parse_frontmatter_minimal() {
        let content = "---\nseq: 1\n---\nBody text\n";
        let meta = parse_frontmatter(content).unwrap();
        assert_eq!(meta.seq, 1);
        assert!(meta.role.is_none());
    }

    #[test]
    fn test_no_frontmatter() {
        let content = "# Just a heading\n";
        assert!(parse_frontmatter(content).is_err());
    }

    #[test]
    fn test_parse_full_frontmatter() {
        let content = r#"---
shortcode: bay-zzz-001
turn: 21
timestamp: 2026-04-04T04:34:00+11:00
role: defender
agent: Ambrose
speaker_launcher: opencode
speaker_model: zai-coding-plan/glm-5-turbo
school: bayesianism
type: accept-end
replying_to: 20
active_line: "Ambrose accepts end."
control: agents
next_role: none
next_speaker: null
referee_requested: false
dispute_status: none
result_status: ended
---

Body text here.
"#;
        let meta = parse_frontmatter(content).unwrap();
        assert_eq!(meta.seq, 21);
        assert_eq!(meta.role.as_deref(), Some("defender"));
        assert_eq!(meta.type_.as_deref(), Some("accept-end"));
        assert_eq!(meta.result_status.as_deref(), Some("ended"));
    }

    #[test]
    fn test_finalize_turn_normalizes_metadata() {
        let run_dir = unique_test_dir("finalize-ok");
        let candidate = run_dir.join("candidate.md");
        let content = r#"---
turn: 999
timestamp: "not-a-time"
role: challenger
agent: SomeoneElse
speaker_launcher: codex
speaker_model: wrong
school: wrong-school
type: standard
replying_to: "1"
active_line: null
control: player
next_role: challenger
next_speaker: none
referee_requested: "false"
dispute_status: active
result_status: ongoing
---

Body text.
"#;
        fs::write(&candidate, content).unwrap();

        let request = FinalizeTurnRequest {
            run_dir: &run_dir,
            school: "bayesianism",
            expected_seq: 7,
            role: "defender",
            agent: "Aster",
            speaker_launcher: "builtin",
            speaker_model: "gpt-5.4",
            candidate_path: &candidate,
        };

        let final_path = finalize_turn_file(&request, &test_run_config()).unwrap();
        let normalized = fs::read_to_string(final_path).unwrap();

        assert!(normalized.contains("turn: 7"));
        assert!(normalized.contains("role: defender"));
        assert!(normalized.contains("agent: Aster"));
        assert!(normalized.contains("speaker_launcher: builtin"));
        assert!(normalized.contains("speaker_model: gpt-5.4"));
        assert!(normalized.contains("school: bayesianism"));
        assert!(normalized.contains("type: reply"));
        assert!(normalized.contains("control: agents"));
        assert!(normalized.contains("result_status: running"));
        assert!(normalized.contains("replying_to: 1"));
        assert!(normalized.contains("Body text."));
        assert!(!normalized.contains("timestamp: 2026-04-04T04:34:00+11:00"));
    }

    #[test]
    fn test_finalize_turn_quarantines_invalid_candidate() {
        let run_dir = unique_test_dir("finalize-invalid");
        let candidate = run_dir.join("bad.md");
        let content = r#"---
turn: 1
timestamp: "2026-04-04T00:00:00+11:00"
role: defender
agent: Aster
speaker_launcher: builtin
speaker_model: gpt-5.4
school: bayesianism
type: truly-invalid-type
replying_to: null
active_line: "Broken."
control: agents
next_role: challenger
next_speaker: null
referee_requested: false
dispute_status: none
result_status: running
---
"#;
        fs::write(&candidate, content).unwrap();

        let request = FinalizeTurnRequest {
            run_dir: &run_dir,
            school: "bayesianism",
            expected_seq: 1,
            role: "defender",
            agent: "Aster",
            speaker_launcher: "builtin",
            speaker_model: "gpt-5.4",
            candidate_path: &candidate,
        };

        let err = finalize_turn_file(&request, &test_run_config()).unwrap_err();
        assert!(err.to_string().contains("Invalid turn quarantined"));
        assert!(!candidate.exists());

        let invalid_entries: Vec<_> = fs::read_dir(run_dir.join("invalid"))
            .unwrap()
            .collect();
        assert_eq!(invalid_entries.len(), 1);
    }

    #[test]
    fn test_split_frontmatter() {
        let content = "---\nseq: 1\nrole: defender\n---\nBody text\n";
        let (yaml, body) = split_frontmatter(content).unwrap();
        assert_eq!(yaml, "seq: 1\nrole: defender");
        assert_eq!(body, "Body text\n");
    }

    #[test]
    fn test_split_frontmatter_no_body() {
        let content = "---\nseq: 1\n---";
        let (yaml, body) = split_frontmatter(content).unwrap();
        assert_eq!(yaml, "seq: 1");
        assert_eq!(body, "");
    }

    #[test]
    fn test_full_turn_meta_deserialization() {
        let content = r#"---
shortcode: bay-zzz-001
turn: 21
timestamp: 2026-04-04T04:34:00+11:00
role: defender
agent: Ambrose
speaker_launcher: opencode
speaker_model: zai-coding-plan/glm-5-turbo
school: bayesianism
type: accept-end
replying_to: 20
active_line: "Ambrose accepts end."
control: agents
next_role: none
next_speaker: null
referee_requested: false
dispute_status: none
result_status: ended
---

Body text here.
"#;
        let (yaml_str, body) = split_frontmatter(content).unwrap();
        assert_eq!(body, "\nBody text here.\n");

        let meta: FullTurnMeta = serde_yaml::from_str(yaml_str).unwrap();
        assert_eq!(meta.shortcode.as_deref(), Some("bay-zzz-001"));
        assert_eq!(meta.seq, 21);
        assert_eq!(meta.timestamp.as_deref(), Some("2026-04-04T04:34:00+11:00"));
        assert_eq!(meta.role.as_deref(), Some("defender"));
        assert_eq!(meta.agent.as_deref(), Some("Ambrose"));
        assert_eq!(meta.speaker_launcher.as_deref(), Some("opencode"));
        assert_eq!(meta.speaker_model.as_deref(), Some("zai-coding-plan/glm-5-turbo"));
        assert_eq!(meta.school.as_deref(), Some("bayesianism"));
        assert_eq!(meta.type_.as_deref(), Some("accept-end"));
        assert_eq!(meta.replying_to, Some(20));
        assert_eq!(meta.active_line.as_deref(), Some("Ambrose accepts end."));
        assert_eq!(meta.control.as_deref(), Some("agents"));
        assert_eq!(meta.next_role.as_deref(), Some("none"));
        assert!(meta.next_speaker.is_none()); // null -> None
        assert_eq!(meta.referee_requested.as_deref(), Some("false"));
        assert_eq!(meta.dispute_status.as_deref(), Some("none"));
        assert_eq!(meta.result_status.as_deref(), Some("ended"));
        assert!(meta.extra.is_empty());
    }
}
