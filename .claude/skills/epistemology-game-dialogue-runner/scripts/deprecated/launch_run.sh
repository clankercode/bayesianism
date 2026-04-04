#!/usr/bin/env bash
set -euo pipefail

if [[ $# -lt 1 ]]; then
  echo "usage: launch_run.sh <run-dir> [defender|challenger|referee ...] [--watchdog]" >&2
  exit 2
fi

run_dir="$1"
shift
config="$run_dir/RUN-CONFIG.env"
[[ -f "$config" ]] || { echo "missing $config" >&2; exit 1; }
source "$config"

mkdir -p "$run_dir/logs"
mkdir -p "$run_dir/tmp"

# Parse optional --watchdog flag from remaining args
start_watchdog=false
role_args=()
for arg in "$@"; do
  if [[ "$arg" == "--watchdog" ]]; then
    start_watchdog=true
  else
    role_args+=("$arg")
  fi
done

roles=("${role_args[@]+"${role_args[@]}"}")
if [[ ${#roles[@]} -eq 0 ]]; then
  roles=(defender challenger)
  if [[ "${REFEREE_ENABLED:-false}" == "true" ]]; then
    roles+=(referee)
  fi
fi

should_launch() {
  local target="$1"
  local role
  for role in "${roles[@]}"; do
    if [[ "$role" == "$target" ]]; then
      return 0
    fi
  done
  return 1
}

launch_role() {
  local role="$1" launcher="$2" model="$3" prompt="$4"
  local log="$run_dir/logs/$role.log"
  local pidfile="$run_dir/logs/$role.pid"
  local sessionfile="$run_dir/logs/$role.session"
  local cmd=""
  case "$launcher" in
    claude)
      cmd="cd \"$run_dir\" && claude -p --model \"$model\" --dangerously-skip-permissions < \"$prompt\""
      ;;
    codex)
      cmd="codex exec --model \"$model\" --dangerously-bypass-approvals-and-sandbox -C \"$run_dir\" - < \"$prompt\""
      ;;
    opencode)
      cmd="opencode run --thinking --model \"$model\" --dir \"$run_dir\" < \"$prompt\""
      ;;
    kimi)
      cmd="kimi --work-dir \"$run_dir\" --yolo --thinking --prompt \"\$(cat \"$prompt\")\""
      ;;
    *)
      echo "unsupported launcher: $launcher" >&2
      exit 1
      ;;
  esac
  if [[ -s "$log" ]]; then
    printf '\n\n=== RELAUNCH %s ===\n\n' "$(date -u +%Y-%m-%dT%H:%M:%SZ)" >> "$log"
  fi
  if [[ "$launcher" == "opencode" || "$launcher" == "kimi" ]]; then
    local session="${SHORTCODE}-${role}"
    tmux has-session -t "$session" 2>/dev/null && tmux kill-session -t "$session"
    tmux new-session -d -s "$session" "bash -lc '$cmd >> \"$log\" 2>&1; status=\$?; printf \"\\nEXIT %s\\n\" \"\$status\" >> \"$log\"'"
    tmux display-message -p -t "$session" '#{pane_pid}' > "$pidfile"
    printf '%s\n' "$session" > "$sessionfile"
  else
    nohup bash -lc "$cmd" >> "$log" 2>&1 &
    echo $! > "$pidfile"
  fi
}

if should_launch defender; then
  launch_role defender "$DEFENDER_LAUNCHER" "$DEFENDER_MODEL" "$run_dir/defender/LAUNCH-PROMPT.md"
fi

if should_launch challenger; then
  launch_role challenger "$CHALLENGER_LAUNCHER" "$CHALLENGER_MODEL" "$run_dir/challenger/LAUNCH-PROMPT.md"
fi

if [[ "${REFEREE_ENABLED:-false}" == "true" ]] && should_launch referee; then
  launch_role referee "$REFEREE_LAUNCHER" "$REFEREE_MODEL" "$run_dir/referee/LAUNCH-PROMPT.md"
fi

if [[ "$start_watchdog" == "true" ]]; then
  scripts_root="$(cd "$(dirname "$0")" && pwd)"
  watchdog_script="$scripts_root/watch_run.sh"
  watchdog_session="${SHORTCODE}-watchdog"
  watchdog_log="$run_dir/logs/watchdog.log"
  tmux has-session -t "$watchdog_session" 2>/dev/null && tmux kill-session -t "$watchdog_session" || true
  tmux new-session -d -s "$watchdog_session" \
    "bash -lc '$watchdog_script \"$run_dir\" >> \"$watchdog_log\" 2>&1'"
  echo "watchdog started: $watchdog_session" >&2
fi

echo "$run_dir"
