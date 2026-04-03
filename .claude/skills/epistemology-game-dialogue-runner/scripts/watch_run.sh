#!/usr/bin/env bash
set -euo pipefail

# watch_run.sh <run-dir>
#
# Watchdog for epistemology-game runs.
# Detects when defender or challenger agents die mid-game and relaunches them.
# Does NOT manage the referee — use watch_referee.sh for that.
#
# Runs in its own tmux session: ${SHORTCODE}-watchdog
# Logs to: logs/watchdog.log
#
# Recovery strategy by launcher:
#   kimi:      try `kimi -r <last-session-id>` first; if rate-limited, back off
#              300s and retry; after 3 rate-limit failures, fresh relaunch;
#              if fresh relaunch also rate-limited, give up that role.
#   opencode:  fresh relaunch via launch_run.sh
#   claude:    fresh relaunch via launch_run.sh (uses PID for liveness check)
#   codex:     fresh relaunch via launch_run.sh (uses PID for liveness check)

if [[ $# -ne 1 ]]; then
  echo "usage: $0 <run-dir>" >&2
  exit 2
fi

run_dir="$(realpath "$1")"
config="$run_dir/RUN-CONFIG.env"
[[ -f "$config" ]] || { echo "missing $config" >&2; exit 1; }
source "$config"

scripts_root="$(cd "$(dirname "$0")" && pwd)"
mkdir -p "$run_dir/logs" "$run_dir/tmp"

watchdog_log="$run_dir/logs/watchdog.log"
lockfile="$run_dir/logs/watchdog.lock"

# Acquire exclusive lock — prevent concurrent watchdog instances for this run
exec 9>"$lockfile"
flock -n 9 || { echo "watchdog already running for $SHORTCODE — exiting" >&2; exit 1; }

log() {
  printf '[%s] watchdog(%s): %s\n' "$(date -Iseconds)" "$SHORTCODE" "$*" >> "$watchdog_log"
}

# Retry counters per role (tracks consecutive rate-limit failures)
declare -A rate_limit_count=([defender]=0 [challenger]=0)
declare -A gave_up=([defender]=false [challenger]=false)

# --- Termination detection ---

game_is_over() {
  local last_t
  last_t=$(ls "$run_dir/"*-epistgame-*.md 2>/dev/null | sort | tail -1 || true)
  [[ -z "$last_t" ]] && return 1
  grep -qE "^result_status: (ended|recorded)" "$last_t" 2>/dev/null
}

# --- Liveness check ---

is_role_alive() {
  local role="$1"
  local launcher_var="${role^^}_LAUNCHER"
  local launcher="${!launcher_var}"

  case "$launcher" in
    opencode|kimi)
      tmux has-session -t "${SHORTCODE}-${role}" 2>/dev/null
      ;;
    claude|codex)
      local pidfile="$run_dir/logs/${role}.pid"
      [[ -f "$pidfile" ]] || return 1
      local pid; pid=$(cat "$pidfile")
      kill -0 "$pid" 2>/dev/null
      ;;
    *)
      # Unknown launcher — assume dead to be safe
      return 1
      ;;
  esac
}

# --- Helpers ---

# Get most recent kimi session ID from role log
get_kimi_session_id() {
  local role="$1"
  local role_log="$run_dir/logs/${role}.log"
  [[ -f "$role_log" ]] || return 1
  grep "To resume this session: kimi -r" "$role_log" | tail -1 | awk '{print $NF}'
}

# Check if the most recent exit from a role log was a kimi rate-limit error
prior_exit_was_rate_limited() {
  local role="$1"
  local role_log="$run_dir/logs/${role}.log"
  [[ -f "$role_log" ]] || return 1
  # Get line number of the last EXIT marker
  local exit_lineno
  exit_lineno=$(grep -n "^EXIT" "$role_log" | tail -1 | cut -d: -f1 || true)
  [[ -z "$exit_lineno" ]] && return 1
  # Check the 30 lines before EXIT for rate-limit signatures
  local start=$(( exit_lineno > 30 ? exit_lineno - 30 : 1 ))
  sed -n "${start},${exit_lineno}p" "$role_log" | grep -q "rate_limit_reached_error\|usage limit"
}

# Append a relaunch separator to the role log
append_separator() {
  local role_log="$1" kind="$2"
  if [[ -s "$role_log" ]]; then
    printf '\n\n=== %s %s ===\n\n' "$kind" "$(date -u +%Y-%m-%dT%H:%M:%SZ)" >> "$role_log"
  fi
}

# Clean up stale tmp files that may have been orphaned by a crashed write
cleanup_stale_tmp() {
  local role="$1"
  local role_log="$run_dir/logs/${role}.log"
  # Remove any epistgame tmp files older than the role's log (leftover from crash)
  if [[ -f "$role_log" ]]; then
    find "$run_dir/tmp" -maxdepth 1 -name "*-epistgame-*.md" \
      ! -newer "$role_log" -delete 2>/dev/null || true
  else
    find "$run_dir/tmp" -maxdepth 1 -name "*-epistgame-*.md" -delete 2>/dev/null || true
  fi
}

# Launch a role in a tmux session using the given command
launch_in_tmux() {
  local role="$1" cmd="$2"
  local role_log="$run_dir/logs/${role}.log"
  local session="${SHORTCODE}-${role}"
  tmux has-session -t "$session" 2>/dev/null && tmux kill-session -t "$session" || true
  tmux new-session -d -s "$session" \
    "bash -lc '$cmd >> \"$role_log\" 2>&1; status=\$?; printf \"\\nEXIT %s\\n\" \"\$status\" >> \"$role_log\"'"
  tmux display-message -p -t "$session" '#{pane_pid}' > "$run_dir/logs/${role}.pid"
  printf '%s\n' "$session" > "$run_dir/logs/${role}.session"
}

# --- Recovery ---

# Try kimi -r resume; return 0=started, 1=rate-limited, 2=other failure
try_kimi_resume() {
  local role="$1" session_id="$2"
  local role_log="$run_dir/logs/${role}.log"
  local session="${SHORTCODE}-${role}"

  log "trying kimi -r $session_id for $role"
  append_separator "$role_log" "KIMI-RESUME"

  launch_in_tmux "$role" "kimi -r '$session_id' --work-dir '$run_dir' --yolo --thinking"

  # Wait 30s to see if the session survives initial startup
  sleep 30

  if tmux has-session -t "$session" 2>/dev/null; then
    log "kimi resume running for $role"
    return 0
  fi

  # Session died within 30s — diagnose
  if grep -q "rate_limit_reached_error\|usage limit" <(tail -40 "$role_log" 2>/dev/null) 2>/dev/null; then
    log "kimi -r for $role: rate limited"
    return 1
  else
    log "kimi -r for $role: failed (non-rate-limit) — session_id may be expired or invalid"
    return 2
  fi
}

fresh_relaunch() {
  local role="$1"
  local role_log="$run_dir/logs/${role}.log"
  log "fresh relaunching $role via launch_run.sh"
  append_separator "$role_log" "FRESH-RELAUNCH"
  "$scripts_root/launch_run.sh" "$run_dir" "$role"
  rate_limit_count[$role]=0
  log "fresh relaunch of $role complete"
}

recover_role() {
  local role="$1"
  local launcher_var="${role^^}_LAUNCHER"
  local launcher="${!launcher_var}"

  log "agent $role ($launcher) appears dead — recovering"
  cleanup_stale_tmp "$role"

  if [[ "$launcher" == "kimi" ]]; then
    local session_id
    session_id=$(get_kimi_session_id "$role" || true)

    if [[ -n "$session_id" ]] && (( rate_limit_count[$role] < 3 )); then
      local rc
      try_kimi_resume "$role" "$session_id" && return 0
      rc=$?

      if [[ $rc -eq 1 ]]; then
        # Rate limited
        (( rate_limit_count[$role]++ )) || true
        log "rate limit #${rate_limit_count[$role]} for $role — sleeping 300s before retry"
        sleep 300
        return 0  # next loop iteration will retry
      else
        # Session expired or other non-rate-limit failure → fresh relaunch
        fresh_relaunch "$role"
        return 0
      fi
    elif (( rate_limit_count[$role] >= 3 )); then
      log "3 consecutive rate-limit failures for $role — attempting fresh relaunch as last resort"
      fresh_relaunch "$role" || {
        log "GIVING UP on $role — persistent rate limit, manual intervention required"
        gave_up[$role]=true
      }
    else
      # No session ID found
      log "no kimi session ID found for $role — fresh relaunching"
      fresh_relaunch "$role"
    fi

  elif [[ "$launcher" == "opencode" || "$launcher" == "claude" || "$launcher" == "codex" ]]; then
    fresh_relaunch "$role"
  else
    log "WARNING: unknown launcher '$launcher' for $role — cannot recover"
  fi
}

# --- Main loop ---

log "started — run: $SHORTCODE  school: $SCHOOL"
log "defender: $DEFENDER_NAME ($DEFENDER_LAUNCHER)  challenger: $CHALLENGER_NAME ($CHALLENGER_LAUNCHER)"

while true; do
  if game_is_over; then
    log "game ended — exiting watchdog"
    exit 0
  fi

  for role in defender challenger; do
    ${gave_up[$role]} && continue

    if ! is_role_alive "$role"; then
      # Re-check game over before recovering (race: game may have just ended)
      if game_is_over; then
        log "game ended (detected before recovering $role) — exiting"
        exit 0
      fi
      recover_role "$role"
    fi
  done

  sleep 30
done
