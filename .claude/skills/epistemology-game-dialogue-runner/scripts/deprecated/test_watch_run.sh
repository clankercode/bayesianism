#!/usr/bin/env bash
# test_watch_run.sh — tests for watch_run.sh
# Run from anywhere; uses a temporary test run directory
set -euo pipefail

SCRIPTS="$(cd "$(dirname "$0")" && pwd)"
ROOT="/home/xertrov/src/bayesian-inconsistencies"
RUNS="$ROOT/papers/epistemology-game/runs"

pass() { printf '[PASS] %s\n' "$*"; }
fail() { printf '[FAIL] %s\n' "$*"; exit 1; }

# ─── Helpers ────────────────────────────────────────────────────────────────

# Build a minimal stub run directory (no real agents)
make_test_run() {
  local dir="$1" shortcode="${2:-test-zzz-000}"
  mkdir -p "$dir/logs" "$dir/tmp" "$dir/defender" "$dir/challenger"

  cat > "$dir/RUN-CONFIG.env" <<EOF
SHORTCODE=$shortcode
SCHOOL=test-school
DEFENDER_NAME=TestDefender
DEFENDER_LAUNCHER=opencode
DEFENDER_MODEL=test-model
CHALLENGER_NAME=TestChallenger
CHALLENGER_LAUNCHER=opencode
CHALLENGER_MODEL=test-model
REFEREE_ENABLED=false
EOF

  # Stub launch prompts
  echo "test defender prompt" > "$dir/defender/LAUNCH-PROMPT.md"
  echo "test challenger prompt" > "$dir/challenger/LAUNCH-PROMPT.md"
}

# Write a transcript file with given result_status
write_transcript() {
  local dir="$1" n="$2" status="$3"
  printf -- "---\nresult_status: %s\n---\n" "$status" \
    > "$dir/$(printf '%03d' "$n")-epistgame-test-school.md"
}

# Start a dummy tmux session that sleeps forever
start_fake_session() {
  local session="$1"
  tmux has-session -t "$session" 2>/dev/null && tmux kill-session -t "$session" || true
  tmux new-session -d -s "$session" "sleep 9999"
}

# ─── Test 1: termination detection ──────────────────────────────────────────
test_termination_detection() {
  local dir; dir=$(mktemp -d)
  trap "rm -rf '$dir'" EXIT
  make_test_run "$dir" "tst-zzz-001"

  # Write a transcript with result_status: ended
  write_transcript "$dir" 1 ended

  # Watchdog should detect it and exit immediately (not loop)
  timeout 10 "$SCRIPTS/watch_run.sh" "$dir" && pass "termination detection" || fail "termination detection (exit code $?)"
  trap - EXIT
  rm -rf "$dir"
}

# ─── Test 2: lockfile prevents double-start ──────────────────────────────────
test_lockfile() {
  local dir; dir=$(mktemp -d)
  trap "rm -rf '$dir'" EXIT
  make_test_run "$dir" "tst-zzz-002"
  write_transcript "$dir" 1 running

  # Start first watchdog in background (it will loop since game is running)
  "$SCRIPTS/watch_run.sh" "$dir" &
  local pid1=$!
  sleep 2  # give it time to acquire lock

  # Second instance should exit immediately with non-zero
  if "$SCRIPTS/watch_run.sh" "$dir" 2>/dev/null; then
    kill "$pid1" 2>/dev/null || true
    fail "lockfile (second instance should have been rejected)"
  else
    pass "lockfile (second instance correctly rejected)"
  fi
  kill "$pid1" 2>/dev/null || true
  trap - EXIT
  rm -rf "$dir"
}

# ─── Test 3: dead opencode session triggers relaunch ────────────────────────
test_opencode_relaunch() {
  local dir; dir=$(mktemp -d)
  trap "rm -rf '$dir'" EXIT
  make_test_run "$dir" "tst-zzz-003"
  write_transcript "$dir" 1 running

  # Create a minimal fake LAUNCH-PROMPT and override launch_run.sh behavior
  # by placing a mock in PATH that just logs the call
  local mock_dir; mock_dir=$(mktemp -d)
  cat > "$mock_dir/launch_run.sh" <<'MOCK'
#!/usr/bin/env bash
echo "MOCK launch_run.sh called: $*" >> "$1/logs/watchdog-mock.log"
# Start a real tmux session that sleeps so the watchdog sees it as alive
run_dir="$1"; role="$3"
source "$run_dir/RUN-CONFIG.env"
session="${SHORTCODE}-${role}"
tmux has-session -t "$session" 2>/dev/null && tmux kill-session -t "$session" || true
tmux new-session -d -s "$session" "sleep 9999"
MOCK
  chmod +x "$mock_dir/launch_run.sh"
  ln -s "$SCRIPTS/watch_run.sh" "$mock_dir/watch_run.sh"

  # Start a defender tmux session, then kill it
  local session="tst-zzz-003-defender"
  start_fake_session "$session"

  # Start watchdog with mock launch_run.sh on PATH
  PATH="$mock_dir:$PATH" "$mock_dir/watch_run.sh" "$dir" &
  local wd_pid=$!
  sleep 2  # watchdog acquires lock and first polls

  # Kill the defender session
  tmux kill-session -t "$session" 2>/dev/null || true

  # Wait for watchdog to detect and call relaunch (up to 60s)
  local waited=0
  while (( waited < 60 )); do
    if grep -q "MOCK launch_run.sh" "$dir/logs/watchdog-mock.log" 2>/dev/null; then
      pass "opencode relaunch triggered within ${waited}s"
      kill "$wd_pid" 2>/dev/null || true
      tmux kill-session -t "$session" 2>/dev/null || true
      trap - EXIT
      rm -rf "$dir" "$mock_dir"
      return 0
    fi
    sleep 2
    (( waited += 2 ))
  done

  kill "$wd_pid" 2>/dev/null || true
  fail "opencode relaunch not triggered within 60s"
  trap - EXIT
  rm -rf "$dir" "$mock_dir"
}

# ─── Test 4: game-over race (game ends while recovering) ────────────────────
test_game_over_race() {
  local dir; dir=$(mktemp -d)
  trap "rm -rf '$dir'" EXIT
  make_test_run "$dir" "tst-zzz-004"
  write_transcript "$dir" 1 running

  # Start watchdog
  "$SCRIPTS/watch_run.sh" "$dir" &
  local wd_pid=$!
  sleep 2

  # Write ended transcript — watchdog should notice on next poll
  write_transcript "$dir" 2 ended

  # Watchdog should exit cleanly within ~35s
  local waited=0
  while (( waited < 40 )); do
    if ! kill -0 "$wd_pid" 2>/dev/null; then
      pass "watchdog exits when game ends (detected in ${waited}s)"
      trap - EXIT
      rm -rf "$dir"
      return 0
    fi
    sleep 2
    (( waited += 2 ))
  done

  kill "$wd_pid" 2>/dev/null || true
  fail "watchdog did not exit after game ended within 40s"
  trap - EXIT
  rm -rf "$dir"
}

# ─── Run all tests ───────────────────────────────────────────────────────────
echo "Running watch_run.sh tests..."
test_termination_detection
test_lockfile
test_opencode_relaunch
test_game_over_race
echo "All tests passed."
