#!/usr/bin/env bash
set -euo pipefail

# watch_referee.sh <run-dir>
#
# Standalone referee watcher for epistemology-game runs.
# Polls the transcript and re-launches the referee agent whenever:
#   - a turn has  type: call-referee
#   - a turn has  type: accept-end        (referee records result)
#   - a turn has  next_role: referee
#
# Exits when it sees result_status: recorded in any turn.
#
# This script does not modify any existing workflow. Run it instead of
# (or alongside) having launch_run.sh start the referee upfront:
#
#   tmux new-session -d -s "${SHORTCODE}-ref-watcher" \
#     "bash /path/to/watch_referee.sh /path/to/run-dir >> /path/to/run-dir/logs/referee-watcher.log 2>&1"
#
# The referee is launched synchronously: the watcher waits for it to
# exit before resuming polling. This avoids concurrent referee instances.

if [[ $# -ne 1 ]]; then
  echo "usage: $0 <run-dir>" >&2
  exit 2
fi

run_dir="$(realpath "$1")"
config="$run_dir/RUN-CONFIG.env"
[[ -f "$config" ]] || { echo "missing $config" >&2; exit 1; }
source "$config"

if [[ "${REFEREE_ENABLED:-false}" != "true" ]]; then
  echo "referee not enabled for this run" >&2
  exit 0
fi

[[ -f "$run_dir/referee/LAUNCH-PROMPT.md" ]] || {
  echo "missing $run_dir/referee/LAUNCH-PROMPT.md" >&2
  exit 1
}

scripts_root="$(cd "$(dirname "$0")" && pwd)"
wait_script="$scripts_root/wait_for_new_turn.sh"
mkdir -p "$run_dir/logs"
ref_log="$run_dir/logs/referee.log"

log() {
  printf '[%s] watch_referee: %s\n' "$(date -Iseconds)" "$*"
}

needs_referee() {
  local f="$1"
  grep -qE "^(type: call-referee|type: accept-end|next_role: referee)$" "$f" 2>/dev/null
}

launch_referee() {
  local prompt="$run_dir/referee/LAUNCH-PROMPT.md"
  local cmd
  case "$REFEREE_LAUNCHER" in
    claude)
      cmd="cd \"$run_dir\" && claude -p --model \"$REFEREE_MODEL\" --dangerously-skip-permissions < \"$prompt\""
      ;;
    codex)
      cmd="codex exec --model \"$REFEREE_MODEL\" --dangerously-bypass-approvals-and-sandbox -C \"$run_dir\" - < \"$prompt\""
      ;;
    opencode)
      cmd="opencode run --thinking --model \"$REFEREE_MODEL\" --dir \"$run_dir\" < \"$prompt\""
      ;;
    *)
      log "ERROR: unsupported launcher '$REFEREE_LAUNCHER'"
      return 1
      ;;
  esac
  log "launching referee ($REFEREE_LAUNCHER / $REFEREE_MODEL)"
  bash -lc "$cmd" >> "$ref_log" 2>&1
  local rc=$?
  log "referee exited (code $rc)"
  return $rc
}

last_seen=0
pending_propose_end=false
log "started — run: $SHORTCODE  school: $SCHOOL  referee: $REFEREE_NAME ($REFEREE_LAUNCHER/$REFEREE_MODEL)"

while true; do
  if $pending_propose_end; then
    # After a propose-end, give one bounded wait for the accept-end.
    # If it times out the other party has gone silent — launch the referee.
    new_turn="$("$wait_script" "$run_dir" "$SCHOOL" "$last_seen" 240 2>/dev/null || true)"
    if [[ -z "$new_turn" ]]; then
      log "propose-end unanswered after timeout — launching referee to intervene"
      launch_referee || log "WARNING: referee launch returned non-zero"
      pending_propose_end=false
      continue
    fi
    pending_propose_end=false
  else
    # Normal case: wait indefinitely in 240-second chunks
    new_turn=""
    until [[ -n "$new_turn" ]]; do
      new_turn="$("$wait_script" "$run_dir" "$SCHOOL" "$last_seen" 240 2>/dev/null || true)"
    done
  fi

  base="$(basename "$new_turn")"
  seq="${base%%-*}"
  last_seen="$seq"
  log "turn $seq: $base"

  # Exit once the game is fully recorded
  if grep -q "^result_status: recorded" "$new_turn" 2>/dev/null; then
    log "result_status: recorded — exiting"
    exit 0
  fi

  # Track propose-end so next iteration uses bounded wait
  if grep -q "^type: propose-end$" "$new_turn" 2>/dev/null; then
    pending_propose_end=true
  fi

  if needs_referee "$new_turn"; then
    type_line="$(grep -m1 '^type:' "$new_turn" 2>/dev/null || echo 'type: unknown')"
    log "referee triggered ($type_line)"
    launch_referee || log "WARNING: referee launch returned non-zero"
  fi
done
