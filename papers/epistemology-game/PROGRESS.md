# Progress Log: Epistemology Game

## 2026-04-03

- Promoted the idea into an active paper workspace at `papers/epistemology-game/`.
- Wrote the initial [PLAN.md](/home/xertrov/src/bayesian-inconsistencies/papers/epistemology-game/PLAN.md).
- Logged the nearest prior-art cluster in `shared/resources/search-log.md`: regress, criterion, epistemic circularity, and deep disagreement.
- Set the immediate critical path: clarify the game rules before drafting the paper proper.
- Next concrete task: write and test a concise rule set that can handle strong foundationalist, Bayesian, and CR/CF answers without rigging outcomes.
- Revised the plan to treat CR and CF separately and to require at least one direct CR-CF exchange later in the paper.
- Tightened the rules toward immanent evaluation: each epistemology must be assessed by its own standards, not by a rival framework's standards.
- Clarified that `justification` in this project is being used in the thin sense of basis or explanation for belief, not in the JTB sense.
- Tightened Rule 5 into an operational test: same epistemic standard, same admissible move type, and no meta-only rescue clause, with allowed and disallowed differences noted explicitly.
- Added a local skill for running file-mediated dialogue games: `.claude/skills/epistemology-game-dialogue-runner/`.
- First live run (`because-i-said-so`, 2026-04-03-test-01) showed that `spawn_agent` is not suitable for direct shared-file participation, so the practical live protocol currently requires bash-dispatched agents sharing the same run directory.
- The first live run also showed that YAML frontmatter is a natural transcript header format, so the protocol now explicitly allows either YAML frontmatter or the equivalent human-readable header form.
- Tightened that further: for new runs, YAML frontmatter is now the canonical place for control metadata such as `control`, `next_speaker`, `referee_requested`, and `result_status`.
- Added an explicit canonical turn schema in `papers/epistemology-game/runs/turn.schema.json`, including `shortcode`, `timestamp`, `speaker_launcher`, `speaker_model`, `next_role`, `next_speaker`, `referee_requested`, `dispute_status`, and `result_status`.
- Added descriptive shortcode support to `create_run.sh`, with default patterns like `biss-zzz-001` rather than opaque ids.
- Added `launch_glm_selfplay_batch.sh` for cheap parallel GLM-5.1 self-play runs, optionally with a GLM referee.
- Tightened future run prompts so end-state transitions must be encoded in frontmatter with `type: propose-end` and `type: accept-end`, not only described in prose.
- Added run-local `tmp/` directories and updated prompts so agents use them for atomic writes instead of `/tmp`.
- Added a canonical epistemology index in `papers/epistemology-game/docs/epistemology-index.md` and `papers/epistemology-game/docs/epistemology-index.csv`, with stable school abbreviations for shortcode generation.
- Updated `create_run.sh` to prefer indexed school abbreviations for default shortcodes and to record the school abbreviation in `RUN-CONFIG.md` and `RUN-CONFIG.env`.
- Simplified `launch_glm_selfplay_batch.sh` so it relies on `create_run.sh` for school-abbreviation-based shortcode generation instead of duplicating tag logic.
- Added a single-file local SPA viewer at `papers/epistemology-game/tools/run-monitor.html` for monitoring live runs, transcripts, logs, and artifacts from the `runs/` directory.

## 2026-04-04

- Refined the rule set again after reviewing newer runs: Rule 7.2 now treats infinite or merely promissory regress as a direct loss condition rather than a permissible "in-principle" escape.
- Added an explicit infinitism stress-point note to `docs/game-rules-sketch.md`: indefinite extendability does not count as resolving the self-application challenge in this game.
- Implemented the `egt-web` crate: an embedded web monitor for the supervisor, replacing the old File System API SPA approach with server-pushed WebSocket data.
  - New crate at `tools/egt/crates/egt-web/` with axum HTTP server, WS protocol v1, file watcher, and static asset serving.
  - `egt supervise` now starts a web monitor by default (random port, printed to stderr, saved to `logs/http.port`). Use `--no-http` to disable.
  - WebSocket protocol streams: run config/result, transcript turns, log tails, supervisor events, and LLM streaming events.
  - Frontend: dark-themed SPA (DM Mono + Literata, role-colored turn cards, live streaming cursor, log viewer, supervisor event feed) matching the existing `run-monitor.html` design language.
  - Built-in harness now writes JSONL streaming events (`turn.stream.start`/`turn.stream.end`) to `logs/{role}.stream`.
  - Legacy `tools/run-monitor.html` still works but is no longer the recommended monitoring approach.
  - See `docs/specs/2026-04-04-supervisor-web-monitor-design.md` for the full design spec.
