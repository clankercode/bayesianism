#!/usr/bin/env bash
set -euo pipefail

# force_end_run.sh <run-dir> [reason]
#
# Force-terminates an in-progress epistemology-game run:
#   1. Kills all tmux sessions (defender, challenger, referee, watchdog)
#   2. Appends a force-end transcript turn
#   3. Marks the run as abandoned in registry.csv
#
# Does NOT call record_result.sh — use that separately if a result is wanted.
#
# Usage:
#   force_end_run.sh papers/epistemology-game/runs/bay-kkk-001
#   force_end_run.sh papers/epistemology-game/runs/fnd-zzz-003 "rule updates — redo required"

if [[ $# -lt 1 ]]; then
  echo "usage: $0 <run-dir> [reason]" >&2
  exit 2
fi

run_dir="$(realpath "$1")"
reason="${2:-force-ended by operator}"
config="$run_dir/RUN-CONFIG.env"
[[ -f "$config" ]] || { echo "missing $config" >&2; exit 1; }
source "$config"

root="$(realpath "$(dirname "$0")/../../../..")"
registry="$root/papers/epistemology-game/runs/registry.csv"

log() { printf '[%s] force_end(%s): %s\n' "$(date -Iseconds)" "$SHORTCODE" "$*"; }

# ── 1. Kill all tmux sessions ──────────────────────────────────────────────

for role in defender challenger referee watchdog; do
  session="${SHORTCODE}-${role}"
  if tmux has-session -t "$session" 2>/dev/null; then
    tmux kill-session -t "$session"
    log "killed tmux session: $session"
  fi
done

# Kill any nohup (claude/codex) processes via PID files
for role in defender challenger referee; do
  pidfile="$run_dir/logs/${role}.pid"
  [[ -f "$pidfile" ]] || continue
  pid=$(cat "$pidfile" 2>/dev/null || true)
  [[ -z "$pid" ]] && continue
  if kill -0 "$pid" 2>/dev/null; then
    kill "$pid" 2>/dev/null && log "killed pid $pid ($role)" || true
  fi
done

# ── 2. Determine next turn number ─────────────────────────────────────────

last_t=$(ls "$run_dir/"*-epistgame-*.md 2>/dev/null | sort | tail -1 || true)
if [[ -n "$last_t" ]]; then
  last_seq=$(basename "$last_t" | cut -d- -f1)
  next_seq=$(printf '%03d' $(( 10#$last_seq + 1 )))
  last_result=$(grep "^result_status:" "$last_t" | tail -1 | awk '{print $2}' || echo "running")
else
  next_seq="001"
  last_result="running"
fi

# If already ended/recorded, nothing to do
if [[ "$last_result" == "ended" || "$last_result" == "recorded" ]]; then
  log "run already has result_status: $last_result — nothing to do"
  exit 0
fi

# ── 3. Write force-end transcript turn ────────────────────────────────────

out_file="$run_dir/${next_seq}-epistgame-${SCHOOL}.md"
tmp_file="$run_dir/tmp/force-end-${next_seq}.md"
mkdir -p "$run_dir/tmp"
timestamp="$(date -u +%Y-%m-%dT%H:%M:%SZ)"

cat > "$tmp_file" <<EOF
---
shortcode: $SHORTCODE
turn: $((10#$next_seq))
timestamp: "$timestamp"
role: operator
agent: operator
speaker_launcher: manual
speaker_model: manual
school: $SCHOOL
type: force-end
replying_to: null
active_line: "Run force-ended by operator"
control: none
next_role: none
next_speaker: none
referee_requested: false
dispute_status: none
result_status: ended
---

This run was force-ended by the operator.

Reason: $reason

All agent processes have been terminated. The transcript is preserved up to turn $((10#$next_seq - 1)).
EOF

mv "$tmp_file" "$out_file"
log "wrote force-end turn: $out_file"

# ── 4. Update registry.csv ─────────────────────────────────────────────────

if [[ -f "$registry" ]]; then
  python3 - "$registry" "$SHORTCODE" <<'PYEOF'
import csv, sys
reg, code = sys.argv[1], sys.argv[2]
rows = []
with open(reg) as f:
    reader = csv.reader(f)
    header = next(reader)
    rows = list(reader)

status_col = header.index("status")
updated = False
for row in rows:
    if row[0] == code:
        row[status_col] = "abandoned"
        updated = True

with open(reg, "w", newline="") as f:
    writer = csv.writer(f)
    writer.writerow(header)
    writer.writerows(rows)

if updated:
    print(f"registry: {code} -> abandoned")
else:
    print(f"registry: {code} not found (entry may be missing)", file=sys.stderr)
PYEOF
fi

log "done"
