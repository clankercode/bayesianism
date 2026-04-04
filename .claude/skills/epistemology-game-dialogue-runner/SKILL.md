---
name: epistemology-game-dialogue-runner
description: Use when you want to scaffold or run a file-mediated dialogue for the epistemology game paper. Creates a shortcode-based run workspace, logs runs to a central registry, supports defender/challenger/referee roles, keeps transcript files append-only, and enforces atomic turn writes, immanent evaluation, referee control, end-agreement, and honest rewind rules.
---

# Epistemology Game Dialogue Runner

Run a defender/challenger dialogue, optionally with a referee, for one school of epistemology, with all communication through numbered markdown files in a run directory.

Read [papers/epistemology-game/docs/game-rules-sketch.md](/home/xertrov/src/bayesian-inconsistencies/papers/epistemology-game/docs/game-rules-sketch.md) before starting a run.

Use the canonical school index at [papers/epistemology-game/docs/epistemology-index.md](/home/xertrov/src/bayesian-inconsistencies/papers/epistemology-game/docs/epistemology-index.md). The machine-readable source of truth for abbreviations is [papers/epistemology-game/docs/epistemology-index.csv](/home/xertrov/src/bayesian-inconsistencies/papers/epistemology-game/docs/epistemology-index.csv).

## Defaults

Use these defaults unless the user specifies otherwise:

- roles: one `defender`, one `challenger`, optional `referee`
- defender goes first
- transcript files live in the run root and are named `<DDD>-epistgame-<school>.md`
- polling interval: 5 seconds
- per-wait timeout: 90 seconds per iteration, repeated as needed
- transcript is append-only
- rewind is allowed only by explicit proposal and acceptance
- end of game requires `propose-end` followed by `accept-end`
- every run gets a descriptive shortcode such as `biss-zzz-001`
- all runs are logged in `papers/epistemology-game/runs/registry.csv`
- completed runs append results to `papers/epistemology-game/runs/results.csv`

## School Index

- School slugs should be lower-kebab-case and should be registered in `papers/epistemology-game/docs/epistemology-index.csv`.
- Each registered school gets a stable abbreviation for shortcode use, for example `biss`, `bay`, `cr`, or `cf`.
- `create_run.sh` uses the registered abbreviation automatically when building default shortcodes.
- If a school is not yet registered, `create_run.sh` falls back to a heuristic abbreviation, but serious use should add the school to the canonical index first.

## Run Layout

Create runs under:

`papers/epistemology-game/runs/<shortcode>/`

The run root contains:

- `RUN-CONFIG.md` — frozen metadata for the run
- `RUN-CONFIG.env` — machine-readable shell config for scripts
- `RESULT.json` — canonical per-run results artifact
- `tmp/` — run-local temp directory for atomic writes
- `RULES-SNAPSHOT.md` — copied snapshot of the current game rules
- transcript files: `<DDD>-epistgame-<school>.md`
- `defender/` — private working area for defender
- `challenger/` — private working area for challenger
- `referee/` — private working area for referee, when enabled
- `logs/` — launcher stdout/stderr logs, pid files, plus:
  - `http.port` — web monitor port (written by supervisor)
  - `{role}.stream` — JSONL streaming events from the built-in harness
  - `watchdog.log` — supervisor log

Each role directory contains:

- `research/`
- `kb.md`
- `sources.md`
- `notes/`

Agents may read the run root and their own role directory. They should not read or edit the other role's private directory. All inter-agent communication must happen via the numbered transcript files.

## Required Turn Header

For new runs, YAML frontmatter is the canonical transcript header. Put control-state and other machine-readable metadata there.

Canonical structured form:

```markdown
---
shortcode: <eg-0007>
turn: <int>
timestamp: <ISO-8601>
role: defender | challenger | referee
agent: <name>
speaker_launcher: claude | codex | opencode
speaker_model: <model-id>
school: <school>
type: opening | challenge | reply | call-referee | referee-ruling | return-control | propose-rewind | accept-rewind | reject-rewind | propose-end | accept-end
replying_to: <int or null>
active_line: root | branch-from-<DDD>
control: agents | referee
next_role: defender | challenger | referee | none
next_speaker: <name or none>
referee_requested: true | false
dispute_status: none | pending-referee | under-referee-review | resolved
result_status: running | disputed | ended | recorded
---
```

Recommended rule: if a piece of state matters to the protocol, put it in frontmatter rather than only in prose.

Canonical meanings:

- `shortcode`: stable run id used across registry, result files, and directory layout
- `timestamp`: when the turn was written
- `speaker_launcher` / `speaker_model`: exact agent implementation for later simulation analysis
- `control`: who currently controls turn order
- `next_role` / `next_speaker`: who is expected to post next
- `referee_requested`: whether the referee has been formally called and not yet dismissed
- `dispute_status`: whether a live procedural dispute is pending or resolved
- `result_status`: high-level lifecycle state of the run

Legacy fallback for older runs:

```markdown
# Turn <DDD>

- Speaker: <name>
- Role: defender | challenger
- School: <school>
- Turn type: opening | challenge | reply | call-referee | referee-ruling | return-control | propose-rewind | accept-rewind | reject-rewind | propose-end | accept-end
- Replying to: <DDD or none>
- Active line: root | branch-from-<DDD>
- Control: agents | referee
- Next speaker: <name or none>
- Status: continue | propose-end | accept-end
```

Then the body of the turn.

## Atomic Writes

Transcript files must be written in one go. Write to a temp file first, then `mv` it into place.

Use the run-local `tmp/` directory for temporary files during atomic writes. Do not use `/tmp`.

Use the `egt` CLI tool (preferred) or the legacy helper scripts:

**`egt` commands** (compiled Rust binary at `papers/epistemology-game/tools/egt/target/release/egt`):

- `egt create` — create a new run directory with all scaffolding
- `egt launch <run-dir> [-w]` — launch agents in tmux; `-w` starts a supervisor watchdog
- `egt supervise <run-dir>` — monitor agents for stalls/crashes, auto-relaunch, trigger referee; starts a web monitor by default (URL printed to stderr, port saved to `logs/http.port`). Use `--http-port <N>` for a fixed port, `--no-http` to disable.
- `egt kill <run-dir> [reason]` — force-end a run cleanly
- `egt status [run-dir]` — show status of all or one run
- `egt wait-turn <run-dir>` — wait for next turn file (90s default timeout)
- `egt check <run-dir>` — non-blocking run state check
- `egt completions <shell>` — generate shell completions (bash/zsh/fish)

**Legacy bash scripts** (still functional, being phased out):

- `scripts/create_run.sh`
- `scripts/launch_run.sh`
- `scripts/launch_glm_selfplay_batch.sh`
- `scripts/record_result.sh`
- `scripts/render_runs_index.sh`
- `scripts/wait_for_new_turn.sh`

## Honest Rewind Rule

If an agent believes the dialogue can be honestly saved by resuming from an earlier point, it must:

1. write a `propose-rewind` turn
2. name the target earlier turn explicitly
3. explain why the rewind corrects a real mistake rather than merely dodging a loss
4. wait for `accept-rewind` or `reject-rewind`

If accepted, the transcript remains append-only, but later turns must mark the new active line as `branch-from-<DDD>`.

## Referee Mode

Any participant may call for the referee by writing a `call-referee` turn. Once that happens:

1. the next transcript file must be written by the referee
2. `control` becomes `referee`
3. every later turn while referee control is active must name both `next_role` and `next_speaker`
4. the referee may solicit clarification, rule on disputes, reject dishonest rewinds, or return control to one agent
5. the referee may retake control at any time by posting another `referee-ruling`

The referee resolves process disputes, not substantive philosophical questions by fiat. Its job is to enforce the agreed protocol and keep the dialogue orderly.

The referee should use Paths Forward principles (see `papers/epistemology-game/docs/paths-forward.md`) when evaluating whether agents are engaging productively. PF violations are process defects that the referee can rule on; they do not by themselves trigger game loss conditions but sustained evasion may lead to unaddressed criticisms being treated as conceded.

## End Rule

The game ends only when both agents agree. Operationally:

1. one agent writes `propose-end`
2. the other writes `accept-end`
3. both agents then stop
4. if a referee is enabled, the referee writes or updates `RESULT.json` and calls `egt record` (or legacy `scripts/record_result.sh`)

If the second agent thinks the game is not over, it must explain why in a normal reply rather than silently stopping.

When the end is accepted:

- the accepting turn should set `result_status: ended`
- the referee's recording step should update the per-run artifact and global results files, after which the last referee turn or result-recording update should set `result_status: recorded`
- proposing end must use `type: propose-end` in frontmatter
- accepting end must use `type: accept-end` in frontmatter
- do not rely on prose alone to signal an end-state transition

## Agent Setup

The defender should be instructed to defend the named school as strongly and honestly as possible under the current rules.

The challenger should be instructed to pressure-test the school honestly and rigorously, granting legitimate repairs but refusing evasions. It should proactively plan multiple lines of challenge, keep those avenues in its own notes, and conduct the live dialogue in a relatively DFS style rather than branching too widely at once. It should do research and brainstorming where useful, reread the key turns carefully before conceding, and try to exhaust the serious options before proposing end.

Both agents should:

- read `RUN-CONFIG.md` first
- read `RULES-SNAPSHOT.md` and the canonical rules file first
- avoid `RUN-CONFIG.env` entirely; it is for scripts, not participants
- avoid broad exploratory globbing during startup; use the explicit startup file list in the generated prompts
- announce themselves by name in their first turn
- keep source notes in their own `sources.md`
- append relevant external resources to `shared/resources/search-log.md` if they encounter genuinely relevant literature

If a referee is enabled, the referee should:

- read the full transcript before ruling on a dispute
- enforce the control and next-speaker fields strictly once referee mode is active
- write the canonical result artifact at run end
- record result fields in the known schema so later analysis can be scripted cleanly

## Turn Schema

For new infrastructure and batch work, treat `papers/epistemology-game/runs/turn.schema.json` as the authoritative machine-readable schema for transcript frontmatter.

## Dispatcher Guidance

For the bash-dispatched participant, use the `subagent-via-bash` skill. Prefer:

- `claude -p --model opus --dangerously-skip-permissions`
- fallback: `opencode run --thinking --model zai-coding-plan/glm-5.1`

Important operational note: bash-dispatched Claude and Codex participants should normally be launched outside the Codex sandbox. In practice, sandboxed launches can fail to reach their backend, lose access they expect, or exit prematurely in ways that are hard to diagnose from the parent session. Treat outside-sandbox launch as the default for live dialogue participants unless you have a specific reason to keep them sandboxed.

Important limitation discovered in testing: `spawn_agent` workers do not share this live workspace in the way a file-mediated dialogue requires. They are therefore not suitable as direct participants in a shared-directory, append-only transcript run.

So:

- use bash-dispatched agents for actual live file-to-file dialogue
- if you want GPT-5.4 as one participant, use `codex exec` in bash rather than `spawn_agent`
- reserve `spawn_agent` for side analysis, protocol drafting, or post-run review rather than direct turn-taking

## Minimal Orchestrator Checklist

Using `egt` (preferred):

1. `egt create -S <school> -p opencode -m <model> [-r opencode --rm <ref-model>]`
2. `egt launch <run-dir> -w` — launches all agents with supervisor watchdog
3. open the web monitor URL printed by the supervisor (or read `logs/http.port`) for live monitoring
4. `egt status` — check progress across all runs from the CLI
5. supervisor auto-detects stalls, crashes, and referee triggers
6. `egt kill <run-dir> [reason]` — force-end if needed
7. if a referee is enabled, ensure `RESULT.json` and `results.csv` are written

Using legacy bash scripts:

1. create a shortcode-backed run with `scripts/create_run.sh`
2. choose names, models, and whether a referee is enabled
3. assign roles and first player
4. launch bash participants with `scripts/launch_run.sh`
   or relaunch only a specific role with `scripts/launch_run.sh <run-dir> referee`
5. monitor until both agree the game is over
6. if a referee is enabled, ensure `RESULT.json` and `results.csv` are written
7. preserve the full transcript, including abandoned lines and rewind proposals

## Shortcodes

Default shortcode shape:

`<school-tag>-<launcher-signature>-<nnn>`

Examples:

- `biss-zzz-001` — `because-i-said-so`, all three participants using Z.AI / GLM via `opencode`
- `biss-cxz-001` — BISS with Claude defender, Codex challenger, Z.AI referee

`<school-tag>` comes from the canonical school index when the school is registered there.

Launcher signature letters:

- `c` = Claude
- `x` = Codex
- `z` = Z.AI / GLM via OpenCode

`create_run.sh` also supports:

- `--short-prefix <prefix>` if you want to control the descriptive prefix
- `--shortcode <code>` if you want to set the full shortcode manually
