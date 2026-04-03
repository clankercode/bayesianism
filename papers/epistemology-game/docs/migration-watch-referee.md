# Migration: Watch-Referee Model

**Status:** unexecuted — document only  
**New script already written:** `.claude/skills/epistemology-game-dialogue-runner/scripts/watch_referee.sh`

## What changes and why

The current model launches the referee upfront alongside the defender and challenger. The referee is expected to poll for `call-referee` turns itself (via a "Waiting and persistence" section added to the referee prompt). This is fragile: LLM agents aren't natural daemons, and a referee that exits early silently stalls the run.

The new model makes the referee **on-demand**: `watch_referee.sh` is a plain bash daemon that polls for referee-triggering turns and re-launches the referee agent fresh each time. The referee agent only needs to read the full transcript, act, and exit — no loop-management burden.

---

## Files that need changes

### 1. `create_run.sh` — referee prompt template

**Location:** lines 393–438 (the `if [[ "$referee_enabled" == "true" ]]; then ... EOF` block)

**What to change:**  
Remove the "Waiting and persistence" section entirely. Under on-demand launch, the referee is always invoked *after* a triggering turn already exists. It should:

- read startup files
- read the full transcript
- act (rule, record, or both)
- exit

The referee prompt should say this directly. Something like:

> You have been launched because a turn in the transcript requires your action.
> Read the full transcript now. Then act on the most recent turn that requires a referee response.
> If the game has ended (result_status: ended), write or update RESULT.json and call record_result.sh.
> After completing your action, exit.

The current "Waiting and persistence" language (lines 435–440) is the only thing that needs to go. The rest of the referee prompt is fine.

---

### 2. `launch_run.sh` — referee launch block

**Location:** lines 54–56

```bash
if [[ "${REFEREE_ENABLED:-false}" == "true" ]]; then
  launch_role referee "$REFEREE_LAUNCHER" "$REFEREE_MODEL" "$run_dir/referee/LAUNCH-PROMPT.md"
fi
```

**What to change:**  
Two options, pick one:

**Option A (simplest):** Delete this block entirely. Referee is never launched upfront; `watch_referee.sh` handles it.

**Option B (flag-gated):** Add a `--skip-referee` flag so old behaviour is still reachable but the default becomes no-upfront-referee. This is more defensive if any workflow relies on the current behaviour.

The watcher should be started here instead (or in the batch script), in its own tmux session:

```bash
session="${SHORTCODE}-ref-watcher"
tmux new-session -d -s "$session" \
  "bash -lc '$scripts_root/watch_referee.sh \"$run_dir\" >> \"$run_dir/logs/referee-watcher.log\" 2>&1'"
```

---

### 3. `launch_glm_selfplay_batch.sh` — no referee launch, add watcher

**Location:** entire script; specifically the `launch_script` call on line 37

**What to change:**  
Currently passes `--referee-launcher` and `--referee-model` to `create_run.sh` when `with-referee`, then calls `launch_run.sh` which launches the referee upfront.

After the migration:
- `create_run.sh` still needs to be called with `--referee-*` args (so the run is configured with referee info, the prompt is generated, the dirs are created)
- `launch_run.sh` should no longer launch the referee
- `launch_glm_selfplay_batch.sh` should start `watch_referee.sh` in a tmux session for each referee-enabled run, after `launch_run.sh` returns

---

### 4. `SKILL.md` — orchestrator checklist and dispatcher guidance

**Location:** "Minimal Orchestrator Checklist" and "Dispatcher Guidance" sections

**What to change:**

In the orchestrator checklist, step 4 currently reads:
> 4. launch bash participants with `scripts/launch_run.sh`
>    or relaunch only a specific role with `scripts/launch_run.sh <run-dir> referee`

The second line references a per-role relaunch flag that doesn't actually exist in `launch_run.sh`. Either implement it or remove it. Under the watch model, it should read:
> 4. launch bash participants with `scripts/launch_run.sh`
>    for referee-enabled runs, also start `scripts/watch_referee.sh <run-dir>` in a tmux session

The "Dispatcher Guidance" section should mention `watch_referee.sh` as the preferred way to handle referee lifecycle.

The "Agent Setup" section for the referee should note it will be launched on-demand and should not expect to poll.

---

### 5. `papers/epistemology-game/README.md` — live run workflow

**Location:** "Live Run Workflow" section, steps 2 and 4

**What to change:**

Step 2 ("Launch the run") currently describes all three roles being started by `launch_run.sh`. Should add a note that for referee-enabled runs, `watch_referee.sh` should be started separately.

Step 4 ("Record results") currently describes running `record_result.sh` manually. Should note that `watch_referee.sh` triggers this automatically via the referee agent when `accept-end` is detected, so manual recording is only needed as a fallback.

The "Important Current Caveats" section should drop or update any caveats about the referee being launched upfront.

---

## What does NOT need to change

- `wait_for_new_turn.sh` — used by `watch_referee.sh` as-is, no changes needed
- `record_result.sh` — called by the referee agent, unchanged
- `render_runs_index.sh` — unchanged
- `turn.schema.json` / `result.schema.json` — unchanged
- `RUN-CONFIG.env` format — unchanged; `watch_referee.sh` sources it already
- Defender and challenger prompt templates — unchanged
- The `game-rules-sketch.md` rules document — unchanged

---

## Sequencing

If executing, suggested order:

1. Update referee prompt template in `create_run.sh` (remove waiting loop)
2. Update `launch_run.sh` (remove or gate upfront referee launch, add watcher start)
3. Update `launch_glm_selfplay_batch.sh` (add watcher start per run)
4. Update `SKILL.md` orchestrator checklist
5. Update `README.md` workflow docs
6. Test with a fresh `biss` run before running substantive schools
