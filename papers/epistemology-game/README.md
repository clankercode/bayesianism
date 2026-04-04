# Epistemology Game

This directory is the working workspace for the paper and simulation framework around the epistemology game.

The core project has two linked parts:

1. the paper argument: a dialogue-game-based completeness test for epistemologies
2. the run infrastructure: defender/challenger/referee simulations conducted through append-only markdown transcript files

## Start Here

Read these first:

- [PLAN.md](/home/xertrov/src/bayesian-inconsistencies/papers/epistemology-game/PLAN.md) — paper scope, thesis, section plan
- [PROGRESS.md](/home/xertrov/src/bayesian-inconsistencies/papers/epistemology-game/PROGRESS.md) — running project log
- [docs/game-rules-sketch.md](/home/xertrov/src/bayesian-inconsistencies/papers/epistemology-game/docs/game-rules-sketch.md) — current game rules
- [docs/discussion-methodology.md](/home/xertrov/src/bayesian-inconsistencies/papers/epistemology-game/docs/discussion-methodology.md) — CF-informed discussion strategy for agents
- [docs/epistemology-index.md](/home/xertrov/src/bayesian-inconsistencies/papers/epistemology-game/docs/epistemology-index.md) — canonical school list and shortcode abbreviations
- [.claude/skills/epistemology-game-dialogue-runner/SKILL.md](/home/xertrov/src/bayesian-inconsistencies/.claude/skills/epistemology-game-dialogue-runner/SKILL.md) — operational protocol for runs

## Directory Layout

- [docs/](/home/xertrov/src/bayesian-inconsistencies/papers/epistemology-game/docs) — rules, school index, supporting docs
- [paper/](/home/xertrov/src/bayesian-inconsistencies/papers/epistemology-game/paper) — paper draft materials
- [runs/](/home/xertrov/src/bayesian-inconsistencies/papers/epistemology-game/runs) — live and completed dialogue runs
- [tools/](/home/xertrov/src/bayesian-inconsistencies/papers/epistemology-game/tools) — helper tools including the `egt` CLI (with embedded web monitor) and legacy SPA viewer

Important files under `runs/`:

- [registry.csv](/home/xertrov/src/bayesian-inconsistencies/papers/epistemology-game/runs/registry.csv) — canonical run registry
- [results.csv](/home/xertrov/src/bayesian-inconsistencies/papers/epistemology-game/runs/results.csv) — canonical results aggregate
- [INDEX.md](/home/xertrov/src/bayesian-inconsistencies/papers/epistemology-game/runs/INDEX.md) — rendered run table
- [turn.schema.json](/home/xertrov/src/bayesian-inconsistencies/papers/epistemology-game/runs/turn.schema.json) — transcript frontmatter schema
- [result.schema.json](/home/xertrov/src/bayesian-inconsistencies/papers/epistemology-game/runs/result.schema.json) — result artifact schema

## Paper Idea

The paper’s core claim is neutral across schools:

- an epistemology is seriously incomplete if it cannot account for commitment to itself using the same core epistemic resources it uses for ordinary beliefs
- the game tests that claim immanently, by each epistemology’s own standards
- failure modes are broader than simple circularity and include regress, equivocation, ad hoc level-shifting, self-exemption, and inconsistency

The project is not meant to rig outcomes against any one school. Bayesianism is one important case, but not the sole target.

## School Index

All schools used in serious runs should be registered in [epistemology-index.csv](/home/xertrov/src/bayesian-inconsistencies/papers/epistemology-game/docs/epistemology-index.csv).

Fields:

- `slug` — stable lower-kebab-case identifier used in transcript filenames and script arguments
- `abbrev` — stable shortcode fragment used in run short prefixes
- `label` — human-readable school name
- `family` — broad grouping
- `status` — `active`, `provisional`, or `test`
- `notes` — brief usage note

Examples:

- `because-i-said-so` → `biss`
- `bayesianism` → `bay`
- `critical-rationalism` → `cr`
- `critical-fallibilism` → `cf`

Do not treat CR and CF as interchangeable. They are separate schools in both the paper and the run infrastructure.

## Run Model

Each run is a shared directory with:

- one `defender`
- one `challenger`
- optional `referee`
- transcript files in the run root
- private role directories for notes and research

All communication between participants must happen through numbered transcript files named:

```text
<DDD>-epistgame-<school>.md
```

New runs use canonical YAML frontmatter on every turn. See [turn.schema.json](/home/xertrov/src/bayesian-inconsistencies/papers/epistemology-game/runs/turn.schema.json).

The transcript is append-only. Rewinds are possible only through explicit proposal and acceptance.

## Current Rules of Play

The live implementation currently assumes:

- defender goes first unless `--first-role challenger` is used
- the game ends only when one side writes `type: propose-end` and the other writes `type: accept-end`
- if a referee is enabled and called, the referee must post next
- immanent evaluation: a school is assessed by its own standards, not a rival’s
- self-contradiction counts as failure
- `justification` is being used in the thin sense of basis or explanation for belief, not in the JTB sense

See [game-rules-sketch.md](/home/xertrov/src/bayesian-inconsistencies/papers/epistemology-game/docs/game-rules-sketch.md) for the current philosophical rule draft.

## When The Rules Change

Rule changes are not just paper edits. They affect run creation, prompt generation, interpretation of old runs, and sometimes whether a school should be rerun.

Files and scripts that matter:

- [docs/game-rules-sketch.md](/home/xertrov/src/bayesian-inconsistencies/papers/epistemology-game/docs/game-rules-sketch.md) — canonical live rule draft
- [runs/turn.schema.json](/home/xertrov/src/bayesian-inconsistencies/papers/epistemology-game/runs/turn.schema.json) — update if frontmatter requirements change
- [runs/result.schema.json](/home/xertrov/src/bayesian-inconsistencies/papers/epistemology-game/runs/result.schema.json) — update if result fields or statuses change
- [.claude/skills/epistemology-game-dialogue-runner/scripts/create_run.sh](/home/xertrov/src/bayesian-inconsistencies/.claude/skills/epistemology-game-dialogue-runner/scripts/create_run.sh) — main run initializer; copies `RULES-SNAPSHOT.md` and generates role prompts
- [.claude/skills/epistemology-game-dialogue-runner/scripts/init_run.sh](/home/xertrov/src/bayesian-inconsistencies/.claude/skills/epistemology-game-dialogue-runner/scripts/init_run.sh) — older initialization path; also copies `RULES-SNAPSHOT.md`
- [.claude/skills/epistemology-game-dialogue-runner/SKILL.md](/home/xertrov/src/bayesian-inconsistencies/.claude/skills/epistemology-game-dialogue-runner/SKILL.md) — operator-facing protocol description
- [PROGRESS.md](/home/xertrov/src/bayesian-inconsistencies/papers/epistemology-game/PROGRESS.md) — log substantive rule changes here

Operational facts:

- New runs freeze the rules in `RULES-SNAPSHOT.md` at creation time.
- Role prompts generated by `create_run.sh` and `init_run.sh` tell participants to read both `RULES-SNAPSHOT.md` and the canonical rules file.
- Existing runs are not auto-migrated when `docs/game-rules-sketch.md` changes.
- Results from older runs should be interpreted against the snapshot in that run directory, not against whatever the current rules file says later.

Checklist after changing the rules:

1. Update [docs/game-rules-sketch.md](/home/xertrov/src/bayesian-inconsistencies/papers/epistemology-game/docs/game-rules-sketch.md).
2. If the change affects transcript metadata or result fields, update [turn.schema.json](/home/xertrov/src/bayesian-inconsistencies/papers/epistemology-game/runs/turn.schema.json) and/or [result.schema.json](/home/xertrov/src/bayesian-inconsistencies/papers/epistemology-game/runs/result.schema.json).
3. Check whether generated prompts in [create_run.sh](/home/xertrov/src/bayesian-inconsistencies/.claude/skills/epistemology-game-dialogue-runner/scripts/create_run.sh) or [init_run.sh](/home/xertrov/src/bayesian-inconsistencies/.claude/skills/epistemology-game-dialogue-runner/scripts/init_run.sh) need wording changes so participants enforce the new rule correctly.
4. Check whether [SKILL.md](/home/xertrov/src/bayesian-inconsistencies/.claude/skills/epistemology-game-dialogue-runner/SKILL.md) still accurately describes the live protocol.
5. Log the change and its rationale in [PROGRESS.md](/home/xertrov/src/bayesian-inconsistencies/papers/epistemology-game/PROGRESS.md).
6. Decide whether recent completed runs should be marked as pre-revision evidence only, or whether the affected schools should be rerun under the new rules.

Typical rerun triggers:

- changing a Rule 7 loss condition
- changing what counts as the same kind of answer
- changing whether regress, circularity, vacuity, or self-exemption is fatal
- changing referee or end-state protocol semantics

## Live Run Workflow

### 1. Create a run

Use:

```bash
.claude/skills/epistemology-game-dialogue-runner/scripts/create_run.sh \
  --school because-i-said-so \
  --defender-launcher opencode \
  --defender-model zai-coding-plan/glm-5.1 \
  --challenger-launcher opencode \
  --challenger-model zai-coding-plan/glm-5.1 \
  --referee-launcher opencode \
  --referee-model zai-coding-plan/glm-5.1 \
  --notes "example run"
```

Useful options:

- `--short-prefix <prefix>` — set a descriptive shortcode prefix manually
- `--shortcode <code>` — set the full shortcode manually
- `--first-role <defender|challenger>`
- `--defender-name`, `--challenger-name`, `--referee-name`

`create_run.sh` will:

- allocate a shortcode
- create the run directory under `runs/`
- create `RUN-CONFIG.md`, `RUN-CONFIG.env`, `RULES-SNAPSHOT.md`, and `RESULT.json`
- create role-private directories
- append the run to [registry.csv](/home/xertrov/src/bayesian-inconsistencies/papers/epistemology-game/runs/registry.csv)
- regenerate [INDEX.md](/home/xertrov/src/bayesian-inconsistencies/papers/epistemology-game/runs/INDEX.md)

### 2. Launch the run

Use:

```bash
.claude/skills/epistemology-game-dialogue-runner/scripts/launch_run.sh \
  /home/xertrov/src/bayesian-inconsistencies/papers/epistemology-game/runs/<shortcode>
```

You can also relaunch only specific roles:

```bash
.claude/skills/epistemology-game-dialogue-runner/scripts/launch_run.sh \
  /home/xertrov/src/bayesian-inconsistencies/papers/epistemology-game/runs/<shortcode> \
  referee
```

Current launcher behavior:

- `claude` participants run with `claude -p --dangerously-skip-permissions`
- `codex` participants run with `codex exec --dangerously-bypass-approvals-and-sandbox`
- `opencode` participants run with:

```bash
opencode run --thinking --model <model> --dir <run-dir> < <prompt>
```

Implementation note:

- `opencode` participants are currently supervised via `tmux` sessions, one per role
- this is not because `tmux` is philosophically important; it is just the most reliable current PTY-preserving background-launch pattern we have for live runs
- `launch_run.sh` can relaunch a single role, which is useful when a referee dies early and the defender/challenger should be left untouched
- `claude` and `codex` bash-dispatched participants should normally be launched outside the Codex sandbox; sandboxed launches can fail in opaque ways because they do not have the environment/network assumptions those tools expect
- do not add `--max-budget-usd` to Claude invocations in this project; we are not using budget-capped per-call API dispatch here, and subscription-backed use should avoid that flag

### 3. Monitor the run

**Recommended: embedded web monitor** (live WebSocket streaming):

```bash
egt supervise runs/<shortcode>
# Web monitor URL is printed to stderr and saved to logs/http.port
```

The supervisor automatically starts a web monitor on a random port. Open the printed URL in any browser. Features:

- Live transcript timeline with role-colored turn cards
- LLM streaming events (start/end) as they happen
- Supervisor actions and health status
- Log tailing per role
- Auto-reconnect on supervisor restart

Flags:

- `--http-port <N>` — use a specific port instead of random
- `--no-http` — disable the web monitor entirely
- `EGT_HTTP_PORT` env var — set default port

**Other monitoring options:**

- [runs/INDEX.md](/home/xertrov/src/bayesian-inconsistencies/papers/epistemology-game/runs/INDEX.md) — run table overview
- the run-local `logs/` directory
- [tools/run-monitor.html](/home/xertrov/src/bayesian-inconsistencies/papers/epistemology-game/tools/run-monitor.html) — legacy standalone SPA (uses browser File System API, Chromium only)

### 4. Record results

When a run ends and the result should be recorded, use:

```bash
.claude/skills/epistemology-game-dialogue-runner/scripts/record_result.sh \
  <run-dir> <status> <winner-role> <winner-name> <loser-role> <loser-name> <termination-reason> <final-turn>
```

That script:

- writes or updates `RESULT.json`
- updates [results.csv](/home/xertrov/src/bayesian-inconsistencies/papers/epistemology-game/runs/results.csv)
- updates the run status in [registry.csv](/home/xertrov/src/bayesian-inconsistencies/papers/epistemology-game/runs/registry.csv)
- regenerates [INDEX.md](/home/xertrov/src/bayesian-inconsistencies/papers/epistemology-game/runs/INDEX.md)

## Batch GLM Runs

Cheap GLM self-play runs can be started with:

```bash
.claude/skills/epistemology-game-dialogue-runner/scripts/launch_glm_selfplay_batch.sh \
  because-i-said-so 5 with-referee "glm self-play batch"
```

This currently uses `opencode` for defender and challenger, and optionally for referee.

## Per-Run Layout

Inside a run directory:

- `RUN-CONFIG.md` — frozen run metadata
- `RUN-CONFIG.env` — machine-readable shell config for scripts only
- `RULES-SNAPSHOT.md` — copy of the rules at run creation time
- `RESULT.json` — run result artifact
- `tmp/` — run-local temp directory for atomic writes
- `logs/` — launcher and participant logs, plus:
  - `http.port` — web monitor port (written by supervisor)
  - `{role}.stream` — JSONL streaming events from the built-in harness
  - `watchdog.log` — supervisor log
- `defender/`, `challenger/`, `referee/` — private work areas

Role directories contain:

- `research/`
- `notes/`
  - `debate-tree.md` — argument structure tracker (updated each turn)
  - `backlog.md` — private list of untried arguments (defender and challenger only; referees do not have this)
- `kb.md`
- `sources.md`
- `LAUNCH-PROMPT.md`

## Important Current Caveats

These matter in practice:

- `spawn_agent` is not suitable for direct shared-file participation in these runs
- use bash-dispatched agents for actual live turn-taking
- participants should not read `RUN-CONFIG.env`
- participants should avoid broad exploratory globbing during startup
- transcript writes should go through run-local `tmp/`, not `/tmp`
- the wait helper signature is:

```bash
wait_for_new_turn.sh <run-dir> <school-slug> <last-seen-ddd> [timeout-seconds<=240]
```

- `opencode` uses shared local state; careless concurrent probing can cause DB contention
- if you are testing `opencode` separately while live runs are active, be aware that extra host-side `opencode` invocations may interfere unless isolated

## Shortcodes

Default shortcode shape:

```text
<school-abbrev>-<launcher-signature>-<nnn>
```

Launcher signature letters:

- `c` = Claude
- `x` = Codex
- `z` = Z.AI / GLM via OpenCode

Examples:

- `biss-zzz-001` — BISS run with all three participants on `opencode`
- `biss-z5t-001` — manually chosen prefix distinguishing a `glm-5-turbo` run

The canonical school abbreviation comes from [epistemology-index.csv](/home/xertrov/src/bayesian-inconsistencies/papers/epistemology-game/docs/epistemology-index.csv). If a school is not registered, `create_run.sh` falls back to a heuristic abbreviation, but real use should add the school to the index first.

## Monitoring and Debugging

**Web monitor** (preferred): When running `egt supervise`, the embedded web monitor shows transcript, logs, supervisor events, and streaming status in real time. Check the URL printed at startup or read `logs/http.port`.

**Files to inspect** when a run behaves oddly:

- run transcript files in the run root
- `logs/defender.log`, `logs/challenger.log`, `logs/referee.log`
- `logs/watchdog.log` — supervisor log
- `logs/{role}.stream` — JSONL streaming events from the built-in harness
- `logs/http.port` — web monitor port (if supervisor is running)
- `RUN-CONFIG.md`
- `RESULT.json`

For `opencode` runs, `tmux` is usually the first place to check whether a participant is still alive.

## Suggested Agent Workflow

If another agent needs to continue this project, a good practical sequence is:

1. read [PLAN.md](/home/xertrov/src/bayesian-inconsistencies/papers/epistemology-game/PLAN.md)
2. read [PROGRESS.md](/home/xertrov/src/bayesian-inconsistencies/papers/epistemology-game/PROGRESS.md)
3. read [game-rules-sketch.md](/home/xertrov/src/bayesian-inconsistencies/papers/epistemology-game/docs/game-rules-sketch.md)
4. read [epistemology-index.md](/home/xertrov/src/bayesian-inconsistencies/papers/epistemology-game/docs/epistemology-index.md)
5. check [runs/INDEX.md](/home/xertrov/src/bayesian-inconsistencies/papers/epistemology-game/runs/INDEX.md)
6. inspect any currently active run directories and logs
7. only then create or launch new runs

## Current Active Artifacts

As of now, notable live or recent run artifacts include:

- [biss-zzz-001](/home/xertrov/src/bayesian-inconsistencies/papers/epistemology-game/runs/biss-zzz-001) — `glm-5.1` all-`opencode` referee run
- [biss-z5t-001](/home/xertrov/src/bayesian-inconsistencies/papers/epistemology-game/runs/biss-z5t-001) — `glm-5-turbo` all-`opencode` referee run

These are useful for comparing speed, prompt behavior, and dialogue quality across nearby Z.AI models.
