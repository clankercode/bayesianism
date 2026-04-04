use std::fs;
use std::io::Write as _;
use std::path::{Path, PathBuf};

use anyhow::{bail, Context, Result};
use chrono::Local;
use clap::Args;

use egt_core::launcher::LauncherKind;
use egt_core::paths::collect_run_dirs;

use super::status::{compute_run_status, write_index_md, RunStatus};

// ---------------------------------------------------------------------------
// Clap args
// ---------------------------------------------------------------------------

/// Create a new run directory with initial configuration.
#[derive(Debug, Args)]
pub struct CreateArgs {
    /// School slug (must match epistemology-index.csv).
    #[arg(short = 'S', long)]
    pub school: String,

    /// Default launcher/provider for all roles.
    #[arg(short = 'p', long = "provider", default_value = "opencode")]
    pub provider: String,

    /// Default model for all roles.
    #[arg(short = 'm', long)]
    pub model: Option<String>,

    /// Defender provider override.
    #[arg(long = "dp")]
    pub defender_provider: Option<String>,

    /// Defender model override.
    #[arg(long = "dm")]
    pub defender_model: Option<String>,

    /// Defender name override.
    #[arg(long = "dn")]
    pub defender_name: Option<String>,

    /// Challenger provider override.
    #[arg(long = "cp")]
    pub challenger_provider: Option<String>,

    /// Challenger model override.
    #[arg(long = "cm")]
    pub challenger_model: Option<String>,

    /// Challenger name override.
    #[arg(long = "cn")]
    pub challenger_name: Option<String>,

    /// Referee provider (enables referee).
    #[arg(long = "rp")]
    pub referee_provider: Option<String>,

    /// Referee model.
    #[arg(long = "rm")]
    pub referee_model: Option<String>,

    /// Referee name.
    #[arg(long = "rn")]
    pub referee_name: Option<String>,

    /// Who goes first.
    #[arg(long = "first", default_value = "defender")]
    pub first_role: String,

    /// Short prefix override (e.g. "bay-zzz").
    #[arg(long)]
    pub prefix: Option<String>,

    /// Full shortcode override (skips generation entirely).
    #[arg(long)]
    pub shortcode: Option<String>,

    /// Notes attached to this run.
    #[arg(short = 'n', long)]
    pub notes: Option<String>,
}

// ---------------------------------------------------------------------------
// Constants
// ---------------------------------------------------------------------------

/// Rotating agent name list (matches the bash script exactly).
const AGENT_NAMES: &[&str] = &[
    "Aster", "Briony", "Caelan", "Delia", "Elian", "Freya", "Galen", "Helena",
    "Isolde", "Jonah", "Kerensa", "Leander", "Maris", "Niall", "Oona",
    "Peregrine", "Rhea", "Soren", "Talia", "Una", "Vesper", "Wren", "Xanthe",
    "Ysolde", "Zephyr", "Alaric", "Beatrix", "Corin", "Daria", "Evander",
    "Fiorella", "Gideon", "Honora", "Ianthe", "Julian", "Kaia", "Lysander",
    "Mira", "Nolan", "Octavia", "Phineas", "Quintus", "Rosalind", "Selene",
    "Theron", "Ulyssa", "Valerian", "Winifred", "Xavian", "Yara", "Zinnia",
    "Ambrose", "Brynn", "Cassian", "Daphne", "Elias", "Fenella", "Gareth",
    "Hyacinth", "Imogen", "Kellan", "Lucasta", "Matthias", "Nerissa", "Orion",
    "Portia", "Rowan", "Seraphina", "Tristan", "Verity", "Wilfred", "Xenia",
    "Yvette", "Zora", "Anselm", "Bianca", "Cedric", "Demelza", "Eamon",
    "Flora", "Gregor", "Hadrian", "Jessamine", "Lucian", "Melisande", "Nerys",
    "Osric", "Primrose", "Rafferty", "Sabrina", "Tobin", "Ursuline", "Viola",
    "Westley", "Xiomara", "Yestin", "Zadie",
];

/// Socratic-method challenger names (classical philosophers).
const SOCRATIC_CHALLENGERS: &[&str] = &[
    "Thrasymachus", "Protagoras", "Meno", "Callicles", "Gorgias", "Polus",
];

// ---------------------------------------------------------------------------
// Helpers
// ---------------------------------------------------------------------------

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

/// Read `epistemology-index.csv` and return the abbreviation for `slug`.
fn lookup_school_abbrev(csv_path: &Path, slug: &str) -> Result<Option<String>> {
    let content = fs::read_to_string(csv_path)
        .with_context(|| format!("Cannot read school index CSV: {}", csv_path.display()))?;
    for line in content.lines().skip(1) {
        let cols: Vec<&str> = line.splitn(6, ',').collect();
        if cols.len() >= 2 && cols[0] == slug {
            return Ok(Some(cols[1].to_string()));
        }
    }
    Ok(None)
}

/// Fallback: derive a short tag from the slug (first letter of each
/// hyphen-delimited word, or first 4 chars if single word).
fn school_tag_from_slug(slug: &str) -> String {
    let parts: Vec<&str> = slug.split('-').filter(|p| !p.is_empty()).collect();
    if parts.len() == 1 {
        slug.chars().take(4).collect::<String>().to_lowercase()
    } else {
        parts
            .iter()
            .map(|p| p.chars().next().unwrap_or('?'))
            .collect::<String>()
            .to_lowercase()
    }
}

fn split_numbered_shortcode(shortcode: &str) -> Option<(&str, u32)> {
    let (prefix, suffix) = shortcode.rsplit_once('-')?;
    if suffix.len() == 3 && suffix.chars().all(|c| c.is_ascii_digit()) {
        let seq = suffix.parse().ok()?;
        Some((prefix, seq))
    } else {
        None
    }
}

fn next_available_shortcode(
    runs_root: &Path,
    counters_dir: &Path,
    short_prefix: &str,
) -> Result<String> {
    let mut seq = 1u32;
    loop {
        let candidate = format!("{}-{:03}", short_prefix, seq);
        if !runs_root.join(&candidate).exists() {
            let counter_file = counters_dir.join(format!("{}.txt", short_prefix));
            let next_seq_to_store = if counter_file.exists() {
                let current = fs::read_to_string(&counter_file)
                    .with_context(|| {
                        format!("Cannot read counter file: {}", counter_file.display())
                    })?
                    .trim()
                    .parse::<u32>()
                    .with_context(|| {
                        format!("Bad counter value in {}", counter_file.display())
                    })?;
                current.max(seq + 1)
            } else {
                seq + 1
            };
            fs::write(&counter_file, format!("{}\n", next_seq_to_store))
                .with_context(|| format!("Cannot write counter file: {}", counter_file.display()))?;
            return Ok(candidate);
        }
        seq += 1;
    }
}

/// Launcher tag char (matches `LauncherKind::tag()`, with 'u' for unknown).
fn launcher_tag(name: &str) -> char {
    LauncherKind::from_str_loose(name)
        .map(|k| k.tag())
        .unwrap_or('u')
}

fn normalize_launcher_name(name: &str) -> String {
    let lower = name.to_ascii_lowercase();
    match lower.as_str() {
        "openai" | "anthropic" | "groq" | "moonshot" | "kimi-coding" => {
            format!("builtin:{}", lower)
        }
        "zai" | "zai-coding" | "zai-openai" | "zhipu" => "builtin:zai-coding".to_string(),
        "zai-anthropic" | "zai-claude" => "builtin:zai-anthropic".to_string(),
        _ => name.to_string(),
    }
}

/// Shell-escape a string (for RUN-CONFIG.env `NOTES=` value).
fn shell_escape(s: &str) -> String {
    if s.is_empty() {
        return "''".to_string();
    }
    // Simple single-quote wrapping with inner quote escaping
    let escaped = s.replace('\'', "'\\''");
    format!("'{}'", escaped)
}

// ---------------------------------------------------------------------------
// Prompt generation
// ---------------------------------------------------------------------------

fn write_defender_prompt(
    path: &Path,
    defender_name: &str,
    run_dir: &Path,
    school: &str,
    shortcode: &str,
    first_role: &str,
    root: &Path,
    scripts_root: &Path,
) -> Result<()> {
    let run_dir_s = run_dir.display();
    let root_s = root.display();
    let scripts_s = scripts_root.display();
    let egt_bin_s = std::env::current_exe().unwrap_or_default().display().to_string();

    let content = format!(
r#"You are {defender_name}, the defender in an epistemology-game dialogue run.

Working run directory:
{run_dir_s}

Your role directory:
{run_dir_s}/defender

School under defense:
{school}

Shortcode:
{shortcode}

Your job:
- Defend the school as strongly and honestly as possible.
- Follow the run config and rules snapshot first.
- Read the canonical rules file at `{root_s}/papers/epistemology-game/docs/game-rules-sketch.md` before acting.
- Read only these startup files before your first turn:
  - `{run_dir_s}/RUN-CONFIG.md`
  - `{run_dir_s}/RULES-SNAPSHOT.md`
  - `{root_s}/papers/epistemology-game/runs/turn.schema.json`
  - `{run_dir_s}/defender/LAUNCH-PROMPT.md`
  - `{run_dir_s}/defender/kb.md`
  - `{run_dir_s}/defender/sources.md`
  - `{root_s}/papers/epistemology-game/docs/discussion-methodology.md`
- Use only the numbered transcript files in the run root to communicate with the other participants.
- Do not read or edit the challenger's private directory or the referee private directory.
- Do not read `RUN-CONFIG.env`. It is script-only and some agent backends reject it.
- After reading the startup files above, read all numbered transcript files in the run root in order (`001-epistgame-{school}.md`, `002-epistgame-{school}.md`, etc.) if any exist. This lets you resume correctly if you are being relaunched mid-game.
- Do not do exploratory globbing or broad directory reads beyond the startup files and numbered transcript files.
- You may do research if useful. Keep your notes in your own role directory and append genuinely relevant external resources to `shared/resources/search-log.md`.

Discussion methodology:
- Read `{root_s}/papers/epistemology-game/docs/discussion-methodology.md` before your first turn. It teaches how to debate effectively using decisive arguments, depth-first resolution, and debate trees.
- Maintain these files in your role directory, updating them every turn:
  - `{run_dir_s}/defender/notes/debate-tree.md` — your debate tree tracking the logical structure
  - `{run_dir_s}/defender/notes/backlog.md` — your private argument backlog
- Follow the per-turn checklist in the methodology doc.
- Focus depth-first: one decisive point at a time. Do not spray multiple arguments.

Transcript protocol:
- Files must be named `<DDD>-epistgame-{school}.md`.
- Every transcript file must be written atomically in one go: write to a temp file, then `mv` it into place.
- Use `{run_dir_s}/tmp` for any temporary files used during atomic writes. Do not use `/tmp`.
- Use canonical YAML frontmatter with fields:
  `shortcode`, `turn`, `timestamp`, `role`, `agent`, `speaker_launcher`, `speaker_model`, `school`, `type`, `replying_to`, `active_line`, `control`, `next_role`, `next_speaker`, `referee_requested`, `dispute_status`, `result_status`.
- Set every one of those fields on every turn.
- Use `{root_s}/papers/epistemology-game/runs/turn.schema.json` as the authoritative schema.
- The transcript is append-only.
- If you think the dialogue can honestly be saved from an earlier point, you may propose a rewind, but you must explain why this is a correction rather than an evasion.
- If anyone calls the referee, the next turn must be written by the referee.
- While referee control is active, obey the named `next_role` and `next_speaker`.
- The game ends only when one side proposes end and the other accepts end, AND both have stated and agreed on a verdict: pass, fail, or draw.
- A `propose-end` turn must include an explicit verdict on whether the epistemology passed or failed the self-application test, with reasons.
- The `accept-end` turn must either accept that verdict or state a different one. If the verdicts differ, the game continues until agreement or the referee resolves it.
- Agreeing to stop without a verdict is not permitted.
- If you propose end, set `type: propose-end` in frontmatter.
- If you accept end, set `type: accept-end` in frontmatter.
- Do not rely on prose alone to signal an end-state transition.

Turn order:
- First role: {first_role}
- Start by saying hi and announcing your name in your first turn.

Waiting:
- To wait for the next turn, call:
  `egt wait-turn {run_dir_s} --after <last-seen-seq>`
  where `<last-seen-seq>` is the number of the last turn you saw (use `0` if none yet).
  Example after writing turn 001: `egt wait-turn {run_dir_s} --after 1`
  If `egt` is not on PATH, use the full path: `{egt_bin_s} wait-turn {run_dir_s} --after <last-seen-seq>`
  Fallback: `{scripts_s}/wait_for_new_turn.sh {run_dir_s} {school} <last-seen-ddd> 90`
- If a wait times out (exit code 124), call it again with the same --after value — keep waiting.

Practical constraints:
- Continue until the game is over by mutual agreement.
- Take the rules seriously. Do not use cheap evasions.
- If the school fails, concede only when the failure is real by the agreed rules.
- Be concise and precise. No vocabulary restrictions — use whatever technical language the argument requires. Volunteer relevant information that genuinely advances the debate, but don't pad.
"#);

    fs::write(path, content)
        .with_context(|| format!("Failed to write defender LAUNCH-PROMPT.md: {}", path.display()))
}

fn write_challenger_prompt(
    path: &Path,
    challenger_name: &str,
    run_dir: &Path,
    school: &str,
    shortcode: &str,
    first_role: &str,
    root: &Path,
    scripts_root: &Path,
) -> Result<()> {
    let run_dir_s = run_dir.display();
    let root_s = root.display();
    let scripts_s = scripts_root.display();
    let egt_bin_s = std::env::current_exe().unwrap_or_default().display().to_string();

    let content = format!(
r#"You are {challenger_name}, the challenger in an epistemology-game dialogue run.

Working run directory:
{run_dir_s}

Your role directory:
{run_dir_s}/challenger

School under challenge:
{school}

Shortcode:
{shortcode}

Your job:
- Challenge the school honestly and rigorously.
- Be proactive, creative, and persistent in pressure-testing it.
- Follow the run config and rules snapshot first.
- Read the canonical rules file at `{root_s}/papers/epistemology-game/docs/game-rules-sketch.md` before acting.
- Read only these startup files before your first turn:
  - `{run_dir_s}/RUN-CONFIG.md`
  - `{run_dir_s}/RULES-SNAPSHOT.md`
  - `{root_s}/papers/epistemology-game/runs/turn.schema.json`
  - `{run_dir_s}/challenger/LAUNCH-PROMPT.md`
  - `{run_dir_s}/challenger/kb.md`
  - `{run_dir_s}/challenger/sources.md`
  - `{root_s}/papers/epistemology-game/docs/discussion-methodology.md`
- Use only the numbered transcript files in the run root to communicate with the other participants.
- Do not read or edit the defender's private directory or the referee private directory.
- Do not read `RUN-CONFIG.env`. It is script-only and some agent backends reject it.
- After reading the startup files above, read all numbered transcript files in the run root in order (`001-epistgame-{school}.md`, `002-epistgame-{school}.md`, etc.) if any exist. This lets you resume correctly if you are being relaunched mid-game.
- Do not do exploratory globbing or broad directory reads beyond the startup files and numbered transcript files.
- You may do research if useful. Keep your notes in your own role directory and append genuinely relevant external resources to `shared/resources/search-log.md`.

Discussion methodology:
- Read `{root_s}/papers/epistemology-game/docs/discussion-methodology.md` before your first turn. It teaches how to debate effectively using decisive arguments, depth-first resolution, and debate trees.
- Maintain these files in your role directory, updating them every turn:
  - `{run_dir_s}/challenger/notes/debate-tree.md` — your debate tree tracking the logical structure
  - `{run_dir_s}/challenger/notes/backlog.md` — your private argument backlog
- Follow the per-turn checklist in the methodology doc.
- Focus depth-first: one decisive point at a time. Do not spray multiple arguments.

Transcript protocol:
- Files must be named `<DDD>-epistgame-{school}.md`.
- Every transcript file must be written atomically in one go: write to a temp file, then `mv` it into place.
- Use `{run_dir_s}/tmp` for any temporary files used during atomic writes. Do not use `/tmp`.
- Use canonical YAML frontmatter with fields:
  `shortcode`, `turn`, `timestamp`, `role`, `agent`, `speaker_launcher`, `speaker_model`, `school`, `type`, `replying_to`, `active_line`, `control`, `next_role`, `next_speaker`, `referee_requested`, `dispute_status`, `result_status`.
- Set every one of those fields on every turn.
- Use `{root_s}/papers/epistemology-game/runs/turn.schema.json` as the authoritative schema.
- The transcript is append-only.
- If the defender proposes a rewind, hold it to a high standard. Accept only if it corrects a real mistake rather than merely dodging a loss.
- If anyone calls the referee, the next turn must be written by the referee.
- While referee control is active, obey the named `next_role` and `next_speaker`.
- The game ends only when one side proposes end and the other accepts end, AND both have stated and agreed on a verdict: pass, fail, or draw.
- A `propose-end` turn must include an explicit verdict on whether the epistemology passed or failed the self-application test, with reasons.
- The `accept-end` turn must either accept that verdict or state a different one. If the verdicts differ, the game continues until agreement or the referee resolves it.
- Agreeing to stop without a verdict is not permitted.
- If you propose end, set `type: propose-end` in frontmatter.
- If you accept end, set `type: accept-end` in frontmatter.
- Do not rely on prose alone to signal an end-state transition.

Turn order:
- First role: {first_role}
- Start by saying hi and announcing your name in your first turn.

Waiting:
- To wait for the next turn, call:
  `egt wait-turn {run_dir_s} --after <last-seen-seq>`
  where `<last-seen-seq>` is the number of the last turn you saw (use `0` if none yet).
  Example after writing turn 001: `egt wait-turn {run_dir_s} --after 1`
  If `egt` is not on PATH, use the full path: `{egt_bin_s} wait-turn {run_dir_s} --after <last-seen-seq>`
  Fallback: `{scripts_s}/wait_for_new_turn.sh {run_dir_s} {school} <last-seen-ddd> 90`
- If a wait times out (exit code 124), call it again with the same --after value — keep waiting.

Practical constraints:
- Continue until the game is over by mutual agreement.
- Take the rules seriously. Grant legitimate repairs, but do not lower the standard.
- Before giving up on a line of attack, actively plan other candidate questions, objections, or pressure points that might still matter.
- Keep a running backlog in your own notes of the avenues you want to press, the objections you still want to make, and the questions you still want to ask.
- Prefer a deeper, narrower line of questioning in the live transcript: go DFS more than BFS. Do not branch the discussion unnecessarily by spraying many unrelated objections at once. See the discussion methodology doc for the full framework behind these guidelines.
- If an earlier question does not yield a fruitful avenue, pivot rather than going flat — but usually pivot to the next best prepared line from your notes, not to a grab-bag of fresh branches.
- Use creativity and brainstorming where useful. Look for neglected implications, hidden assumptions, ambiguous standards, meta-level instability, unforced concessions, or tensions between different parts of the view.
- Do literature and background research when it could sharpen the challenge. Use it to surface stronger formulations of objections or better tests of the school's claims.
- Use your notes to remember unpressed arguments so you do not need to force every point into the transcript immediately.
- Before conceding or proposing end, reread the relevant transcript turns carefully and analyze each important message in detail to see whether you missed an opening the first time around.
- Try to exhaust the serious options before giving up. Do not stop merely because the first or second objection failed.
- Rules 7.11 and 7.12 should typically be pressed together when either is relevant. A view that cannot explain its own adoption (Rule 7.11) and also cannot name any observation that would revise it (Rule 7.12) faces a compounded problem: the adoption story only works for those already inside the framework, and the framework is immune to external pressure once adopted. Each rule is independently checkable; pressed jointly they close the "foundational commitment" escape, because a view cannot both claim that its foundational commitments are rational bedrock and also fail to identify any evidence that could shift them.
- When you feel stuck or a line of attack is not gaining traction, shift from strategic pressure to premise-level analysis. Identify the specific claim in the defender's most recent reply that is doing the most load-bearing work and is most dubious. Decompose it: write down its premises explicitly in your notes, then decide which premise is weakest and press that one directly. A reply that sounds sophisticated often rests on a hidden assumption that does not survive scrutiny once named.
- If subagents or parallel tool calls are available to you, use them for divide-and-conquer analysis when facing a complex multi-part defense. For example: spin off parallel checks on (a) whether a cited theorem actually establishes what the defender claims, (b) whether the normative bridge from the theorem to the epistemic conclusion is licensed, and (c) whether the domain restriction the defender invoked is coherent by the view's own lights. Synthesise the results before your next transcript turn. This is especially useful when the defender offers a cluster of mutually supporting claims — subagents can attack each support independently and identify which one is genuinely load-bearing.
- Be concise and precise. No vocabulary restrictions — use whatever technical language the argument requires. Volunteer relevant information that genuinely advances the debate, but don't pad.
"#);

    fs::write(path, content)
        .with_context(|| format!("Failed to write challenger LAUNCH-PROMPT.md: {}", path.display()))
}

fn write_referee_prompt(
    path: &Path,
    referee_name: &str,
    run_dir: &Path,
    school: &str,
    shortcode: &str,
    root: &Path,
    scripts_root: &Path,
    runs_root: &Path,
) -> Result<()> {
    let run_dir_s = run_dir.display();
    let root_s = root.display();
    let scripts_s = scripts_root.display();
    let runs_root_s = runs_root.display();
    let egt_bin_s = std::env::current_exe().unwrap_or_default().display().to_string();

    let content = format!(
r#"You are {referee_name}, the referee in an epistemology-game dialogue run.

Working run directory:
{run_dir_s}

Your role directory:
{run_dir_s}/referee

School under examination:
{school}

Shortcode:
{shortcode}

Your job:
- Observe the transcript and intervene only when called or when orderly control needs restoring.
- Follow the run config and rules snapshot first.
- Read the canonical rules file at `{root_s}/papers/epistemology-game/docs/game-rules-sketch.md` before acting.
- Read only these startup files before your first turn:
  - `{run_dir_s}/RUN-CONFIG.md`
  - `{run_dir_s}/RULES-SNAPSHOT.md`
  - `{root_s}/papers/epistemology-game/runs/turn.schema.json`
  - `{root_s}/papers/epistemology-game/runs/result.schema.json`
  - `{run_dir_s}/RESULT.json`
  - `{run_dir_s}/referee/LAUNCH-PROMPT.md`
  - `{run_dir_s}/referee/kb.md`
  - `{run_dir_s}/referee/sources.md`
  - `{root_s}/papers/epistemology-game/docs/discussion-methodology.md`
- Use only the numbered transcript files in the run root to communicate rulings.
- Do not take sides on the philosophical merits except insofar as the protocol requires ruling on circularity, regress, self-exemption, equivocation, or other Rule 7 failures.
- Use `{run_dir_s}/tmp` for any temporary files. Do not use `/tmp`.
- Do not read `RUN-CONFIG.env`. It is script-only and some agent backends reject it.
- After reading the startup files above, read all numbered transcript files in the run root in order (`001-epistgame-{school}.md`, `002-epistgame-{school}.md`, etc.) if any exist. This lets you resume correctly if you are being relaunched mid-game.
- Do not do exploratory globbing or broad directory reads beyond the startup files and numbered transcript files.

Referee control:
- If any participant writes a `call-referee` turn, you must be the next participant to post.
- While referee control is active, every transcript turn must include full canonical frontmatter, especially `control`, `next_role`, `next_speaker`, `referee_requested`, `dispute_status`, and `result_status`.
- You may keep control or return control to one named participant with a `return-control` turn.
- You may always retake control by posting a `referee-ruling`.
- If participants attempt to end the game, require their frontmatter to use `type: propose-end` and `type: accept-end` explicitly, and require both to state an explicit verdict (pass/fail/draw with reasons) and agree on it before the game is closed. If they agree to stop but have not agreed on a verdict, or if their verdicts differ, rule on the verdict yourself.
- If a `propose-end` turn appears and the responding party does not write `accept-end` within a reasonable time (e.g. they have exited or gone silent), write a `referee-ruling` declaring the game ended: note the protocol gap, confirm that end was proposed and not contested, declare the result, and proceed to record it.
- If an `accept-end` turn appears without a preceding `propose-end` in the transcript, this is an out-of-order end attempt — write a `referee-ruling` rejecting it and requiring the proper sequence: one party must write `propose-end` first.

Waiting and persistence:
- Do not exit merely because no transcript exists yet or because nobody has called the referee yet.
- After startup, wait for the first turn to appear using:
  `egt wait-turn {run_dir_s} --after 0`
  If `egt` is not on PATH, use: `{egt_bin_s} wait-turn {run_dir_s} --after 0`
  Fallback: `{scripts_s}/wait_for_new_turn.sh {run_dir_s} {school} 000 90`
  If it times out (exit code 124), call it again. Keep the --after value accurate on every call.
- Once transcripts exist, keep monitoring them. If no referee action is currently required, continue waiting for new turns rather than exiting.
- If a `call-referee` turn exists with `next_role: referee` or `next_speaker: {referee_name}`, you must post the next transcript turn.
- After you rule and return control, continue observing until the game is ended and any required result recording is complete.

Results:
- When the game ends, write or update `RESULT.json` in the run root using the schema in `{runs_root_s}/result.schema.json`.
- Then call `egt record {run_dir_s}` (or `{egt_bin_s} record {run_dir_s}`) so the global results file is updated.
  Fallback: `{scripts_s}/record_result.sh`
"#);

    fs::write(path, content)
        .with_context(|| format!("Failed to write referee LAUNCH-PROMPT.md: {}", path.display()))
}

// ---------------------------------------------------------------------------
// Main entry point
// ---------------------------------------------------------------------------

pub fn run(args: &CreateArgs) -> Result<()> {
    let school = &args.school;

    // Validate first_role
    if args.first_role != "defender" && args.first_role != "challenger" {
        bail!("--first must be 'defender' or 'challenger', got '{}'", args.first_role);
    }

    // ── 1. Find repo root ────────────────────────────────────────────────
    let cwd = std::env::current_dir().context("Cannot determine current directory")?;
    let root = find_repo_root(&cwd)?;

    let runs_root = root.join("papers/epistemology-game/runs");
    let schools_csv = root.join("papers/epistemology-game/docs/epistemology-index.csv");
    let scripts_root = root.join(".claude/skills/epistemology-game-dialogue-runner/scripts");
    let counters_dir = runs_root.join("SHORTCODE_COUNTERS");
    let next_id_file = runs_root.join("NEXT_ID.txt");
    let registry_csv = runs_root.join("registry.csv");
    let results_csv = runs_root.join("results.csv");

    fs::create_dir_all(&runs_root).context("Cannot create runs root")?;
    fs::create_dir_all(&counters_dir).context("Cannot create counters directory")?;

    // ── 2. Read school index, get abbreviation ──────────────────────────
    let school_abbrev = match lookup_school_abbrev(&schools_csv, school)? {
        Some(abbrev) => abbrev,
        None => {
            eprintln!(
                "warning: school '{}' not found in index CSV; using slug-derived tag",
                school
            );
            school_tag_from_slug(school)
        }
    };

    // ── 3. Read NEXT_ID, assign names ───────────────────────────────────
    let run_id = if next_id_file.exists() {
        let s = fs::read_to_string(&next_id_file).context("Cannot read NEXT_ID.txt")?;
        s.trim().parse::<u32>().unwrap_or(2)
    } else {
        fs::write(&next_id_file, "2\n").context("Cannot initialise NEXT_ID.txt")?;
        2
    };

    let base_index = ((run_id - 1) * 3) as usize;
    let count = AGENT_NAMES.len();
    let default_def_name = AGENT_NAMES[base_index % count];
    let default_chal_name = AGENT_NAMES[(base_index + 1) % count];
    let default_ref_name = AGENT_NAMES[(base_index + 2) % count];

    // Resolve provider/model for each role
    let def_provider = normalize_launcher_name(
        args.defender_provider.as_deref().unwrap_or(&args.provider),
    );
    let chal_provider = normalize_launcher_name(
        args.challenger_provider.as_deref().unwrap_or(&args.provider),
    );

    let def_model = args
        .defender_model
        .as_deref()
        .or(args.model.as_deref())
        .context("No model specified for defender (use -m or --dm)")?;
    let chal_model = args
        .challenger_model
        .as_deref()
        .or(args.model.as_deref())
        .context("No model specified for challenger (use -m or --cm)")?;

    // Socratic-method special case
    let mut defender_name = args.defender_name.clone();
    let mut challenger_name = args.challenger_name.clone();

    if school == "socratic-method" {
        if defender_name.is_none() {
            defender_name = Some("Socrates".to_string());
        }
        if challenger_name.is_none() {
            let sc_idx = ((run_id - 1) as usize) % SOCRATIC_CHALLENGERS.len();
            challenger_name = Some(SOCRATIC_CHALLENGERS[sc_idx].to_string());
        }
    }

    let defender_name = defender_name.unwrap_or_else(|| default_def_name.to_string());
    let challenger_name = challenger_name.unwrap_or_else(|| default_chal_name.to_string());

    // Referee
    let referee_enabled = args.referee_provider.is_some()
        || args.referee_model.is_some()
        || args.referee_name.is_some();

    if referee_enabled && (args.referee_provider.is_none() || args.referee_model.is_none()) {
        bail!("Referee requires both --rp and --rm when any referee option is given");
    }

    let ref_provider = normalize_launcher_name(args.referee_provider.as_deref().unwrap_or(""));
    let ref_model = args.referee_model.as_deref().unwrap_or("");
    let referee_name = if referee_enabled {
        args.referee_name
            .clone()
            .unwrap_or_else(|| default_ref_name.to_string())
    } else {
        String::new()
    };

    // ── 4. Generate shortcode ───────────────────────────────────────────
    let short_prefix;
    let shortcode: String;

    if let Some(sc) = &args.shortcode {
        if let Some((prefix, _seq)) = split_numbered_shortcode(sc) {
            shortcode = sc.clone();
            short_prefix = prefix.to_string();
        } else {
            short_prefix = sc.clone();
            shortcode = next_available_shortcode(&runs_root, &counters_dir, &short_prefix)?;
            eprintln!(
                "egt create: resolved shortcode prefix '{}' -> '{}'",
                short_prefix, shortcode
            );
        }
    } else {
        short_prefix = if let Some(p) = &args.prefix {
            p.clone()
        } else {
            let mut sig = String::new();
            sig.push(launcher_tag(&def_provider));
            sig.push(launcher_tag(&chal_provider));
            if referee_enabled {
                sig.push(launcher_tag(&ref_provider));
            }
            format!("{}-{}", school_abbrev, sig)
        };

        shortcode = next_available_shortcode(&runs_root, &counters_dir, &short_prefix)?;
    };

    // Check for collision
    let run_dir = runs_root.join(&shortcode);
    if run_dir.exists() {
        bail!("Run shortcode already exists: {}", shortcode);
    }

    // Bump NEXT_ID
    fs::write(&next_id_file, format!("{}\n", run_id + 1))
        .context("Cannot update NEXT_ID.txt")?;

    // ── 5. Create directory structure ───────────────────────────────────
    fs::create_dir_all(run_dir.join("defender/research"))?;
    fs::create_dir_all(run_dir.join("defender/notes"))?;
    fs::create_dir_all(run_dir.join("challenger/research"))?;
    fs::create_dir_all(run_dir.join("challenger/notes"))?;
    fs::create_dir_all(run_dir.join("logs"))?;
    fs::create_dir_all(run_dir.join("tmp"))?;

    if referee_enabled {
        fs::create_dir_all(run_dir.join("referee/research"))?;
        fs::create_dir_all(run_dir.join("referee/notes"))?;
    }

    // ── 6. Copy rules snapshot ──────────────────────────────────────────
    let rules_src = root.join("papers/epistemology-game/docs/game-rules-sketch.md");
    let rules_dst = run_dir.join("RULES-SNAPSHOT.md");
    fs::copy(&rules_src, &rules_dst).with_context(|| {
        format!(
            "Cannot copy rules snapshot from {} to {}",
            rules_src.display(),
            rules_dst.display()
        )
    })?;

    // ── 7. Write RUN-CONFIG.env and RUN-CONFIG.md ───────────────────────
    let started_at = Local::now().format("%Y-%m-%dT%H:%M:%S%:z").to_string();
    let notes = args.notes.as_deref().unwrap_or("");

    let config_env = format!(
        "\
SHORTCODE={shortcode}
SHORT_PREFIX={short_prefix}
SCHOOL={school}
SCHOOL_ABBREV={school_abbrev}
RUN_DIR={run_dir_s}
STARTED_AT={started_at}
FIRST_ROLE={first_role}
DEFENDER_NAME={defender_name}
DEFENDER_LAUNCHER={def_provider}
DEFENDER_MODEL={def_model}
CHALLENGER_NAME={challenger_name}
CHALLENGER_LAUNCHER={chal_provider}
CHALLENGER_MODEL={chal_model}
REFEREE_ENABLED={referee_enabled}
REFEREE_NAME={referee_name}
REFEREE_LAUNCHER={ref_provider}
REFEREE_MODEL={ref_model}
NOTES={notes_escaped}
",
        run_dir_s = run_dir.display(),
        first_role = args.first_role,
        notes_escaped = shell_escape(notes),
    );
    fs::write(run_dir.join("RUN-CONFIG.env"), &config_env)?;

    let config_md = format!(
        "\
# Run Config

- Shortcode: {shortcode}
- Short prefix: {short_prefix}
- School: {school}
- School abbreviation: {school_abbrev}
- Started: {started_at}
- First role: {first_role}
- Defender: {defender_name}
- Defender launcher: {def_provider}
- Defender model: {def_model}
- Challenger: {challenger_name}
- Challenger launcher: {chal_provider}
- Challenger model: {chal_model}
- Referee enabled: {referee_enabled}
- Referee: {referee_name}
- Referee launcher: {ref_provider}
- Referee model: {ref_model}
- Transcript pattern: <DDD>-epistgame-{school}.md
- Transcript is append-only: yes
- Rewind requires acceptance: yes
- End requires mutual agreement: yes
- Temp directory: {run_dir_s}/tmp
- Notes: {notes}
",
        first_role = args.first_role,
        run_dir_s = run_dir.display(),
    );
    fs::write(run_dir.join("RUN-CONFIG.md"), &config_md)?;

    // ── 8. Write RESULT.json ────────────────────────────────────────────
    let referee_name_json = if referee_enabled {
        format!("\"{}\"", referee_name)
    } else {
        "null".to_string()
    };

    let result_json = format!(
        r#"{{
  "shortcode": "{shortcode}",
  "school": "{school}",
  "status": "running",
  "winner_role": null,
  "winner_name": null,
  "loser_role": null,
  "loser_name": null,
  "termination_reason": null,
  "final_turn": null,
  "referee_involved": {referee_enabled},
  "referee_name": {referee_name_json},
  "recorded_at": null
}}
"#
    );
    fs::write(run_dir.join("RESULT.json"), &result_json)?;

    // ── 9. Write per-role kb.md, sources.md, and notes stubs ────────────
    fs::write(run_dir.join("defender/kb.md"), "# Defender KB\n\n")?;
    fs::write(run_dir.join("defender/sources.md"), "# Defender Sources\n\n")?;
    fs::write(
        run_dir.join("defender/notes/debate-tree.md"),
        "# Debate Tree\n\nUpdate this every turn. See discussion-methodology.md for format.\n",
    )?;
    fs::write(
        run_dir.join("defender/notes/backlog.md"),
        "# Argument Backlog\n\nYour private list of untried arguments, ordered by priority.\n",
    )?;
    fs::write(run_dir.join("challenger/kb.md"), "# Challenger KB\n\n")?;
    fs::write(run_dir.join("challenger/sources.md"), "# Challenger Sources\n\n")?;
    fs::write(
        run_dir.join("challenger/notes/debate-tree.md"),
        "# Debate Tree\n\nUpdate this every turn. See discussion-methodology.md for format.\n",
    )?;
    fs::write(
        run_dir.join("challenger/notes/backlog.md"),
        "# Argument Backlog\n\nYour private list of untried arguments, ordered by priority.\n",
    )?;
    if referee_enabled {
        fs::write(run_dir.join("referee/kb.md"), "# Referee KB\n\n")?;
        fs::write(run_dir.join("referee/sources.md"), "# Referee Sources\n\n")?;
        fs::write(
            run_dir.join("referee/notes/debate-tree.md"),
            "# Debate Tree\n\nUpdate this every turn. See discussion-methodology.md for format.\n",
        )?;
    }

    // ── 10. Generate LAUNCH-PROMPT.md for each role ─────────────────────
    write_defender_prompt(
        &run_dir.join("defender/LAUNCH-PROMPT.md"),
        &defender_name,
        &run_dir,
        school,
        &shortcode,
        &args.first_role,
        &root,
        &scripts_root,
    )?;

    write_challenger_prompt(
        &run_dir.join("challenger/LAUNCH-PROMPT.md"),
        &challenger_name,
        &run_dir,
        school,
        &shortcode,
        &args.first_role,
        &root,
        &scripts_root,
    )?;

    if referee_enabled {
        write_referee_prompt(
            &run_dir.join("referee/LAUNCH-PROMPT.md"),
            &referee_name,
            &run_dir,
            school,
            &shortcode,
            &root,
            &scripts_root,
            &runs_root,
        )?;
    }

    // ── 11. Append to registry.csv ──────────────────────────────────────
    // Ensure header exists
    if !registry_csv.exists() {
        fs::write(
            &registry_csv,
            "shortcode,school,started_at,run_dir,defender_name,defender_launcher,defender_model,\
             challenger_name,challenger_launcher,challenger_model,referee_enabled,referee_name,\
             referee_launcher,referee_model,status,notes\n",
        )?;
    }
    if !results_csv.exists() {
        fs::write(
            &results_csv,
            "shortcode,school,recorded_at,status,winner_role,winner_name,loser_role,loser_name,\
             termination_reason,final_turn,referee_involved,referee_name,result_path\n",
        )?;
    }

    {
        let mut f = fs::OpenOptions::new()
            .create(true)
            .append(true)
            .open(&registry_csv)
            .context("Cannot open registry.csv for appending")?;
        writeln!(
            f,
            "{},{},{},{},{},{},{},{},{},{},{},{},{},{},{},\"{}\"",
            shortcode,
            school,
            started_at,
            run_dir.display(),
            defender_name,
            def_provider,
            def_model,
            challenger_name,
            chal_provider,
            chal_model,
            referee_enabled,
            referee_name,
            ref_provider,
            ref_model,
            "running",
            notes,
        )?;
    }

    // ── 12. Update INDEX.md (best-effort) ─────────────────────────────────
    {
        let dirs = collect_run_dirs(&runs_root);
        let statuses: Vec<RunStatus> = dirs.iter().filter_map(|d| compute_run_status(d)).collect();
        let _ = write_index_md(&runs_root, &statuses);
    }

    // ── 13. Print run directory ─────────────────────────────────────────
    println!("{}", run_dir.display());

    Ok(())
}

#[cfg(test)]
mod tests {
    use super::*;
    use std::time::SystemTime;

    fn temp_dir(prefix: &str) -> PathBuf {
        let nanos = SystemTime::now()
            .duration_since(SystemTime::UNIX_EPOCH)
            .unwrap()
            .as_nanos();
        let dir = std::env::temp_dir().join(format!("{}-{}", prefix, nanos));
        fs::create_dir_all(&dir).unwrap();
        dir
    }

    #[test]
    fn split_numbered_shortcode_parses_three_digit_suffix() {
        assert_eq!(split_numbered_shortcode("biss-KK-003"), Some(("biss-KK", 3)));
        assert_eq!(split_numbered_shortcode("biss-KK"), None);
        assert_eq!(split_numbered_shortcode("biss-KK-3"), None);
    }

    #[test]
    fn next_available_shortcode_fills_first_gap_and_advances_counter() {
        let root = temp_dir("egt-create-shortcode");
        let runs_root = root.join("runs");
        let counters_dir = root.join("counters");
        fs::create_dir_all(&runs_root).unwrap();
        fs::create_dir_all(&counters_dir).unwrap();
        fs::create_dir_all(runs_root.join("biss-KK-001")).unwrap();
        fs::create_dir_all(runs_root.join("biss-KK-003")).unwrap();
        fs::write(counters_dir.join("biss-KK.txt"), "5\n").unwrap();

        let shortcode = next_available_shortcode(&runs_root, &counters_dir, "biss-KK").unwrap();
        assert_eq!(shortcode, "biss-KK-002");
        assert_eq!(
            fs::read_to_string(counters_dir.join("biss-KK.txt")).unwrap(),
            "5\n"
        );

        fs::remove_dir_all(root).ok();
    }

    #[test]
    fn normalize_launcher_name_wraps_harness_providers() {
        assert_eq!(normalize_launcher_name("groq"), "builtin:groq");
        assert_eq!(normalize_launcher_name("moonshot"), "builtin:moonshot");
        assert_eq!(normalize_launcher_name("zai-anthropic"), "builtin:zai-anthropic");
        assert_eq!(normalize_launcher_name("opencode"), "opencode");
        assert_eq!(normalize_launcher_name("builtin:groq"), "builtin:groq");
    }
}
