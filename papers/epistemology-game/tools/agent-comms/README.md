# agent-comms

Fast CLI for inter-agent file-based communication. Designed for the epistemology-game dialogue system, but useful for any file-based agent coordination.

## Features

- **Two-tier command structure**:
  - **Specialized commands** (`wait-turn`, `check-turn`, etc.) - Pre-configured for epistemology-game runs
  - **Generic commands** (`wait-file`, `wait-content`, etc.) - Full flexibility with explicit flags
  
- **Fast startup**: ~2-5ms (vs ~50-100ms for bash scripts)
- **Event-driven watching**: Uses inotify on Linux (with polling fallback)
- **Small binary**: ~440KB stripped (was ~1MB before optimization)
- **Compatible exit codes**: 0=success, 124=timeout (matches bash timeout)
- **Status output**: Prints to stderr why it stopped (found file/timeout) and duration waited

## Installation

```bash
# Build optimized release
cd rust
cargo build --release
strip target/release/agent-comms

# Binary: ~440KB
./target/release/agent-comms
```

## Usage Examples

### wait-turn (specialized)

Wait for the next turn file in an epistemology-game run:

```bash
# Auto-detects school from RUN-CONFIG.env
agent-comms wait-turn ./runs/biss-zzz-001 --after 005

# Or specify school explicitly
agent-comms wait-turn ./runs/my-run --school foundationalism --after 10

# Get just the sequence number for shell scripts
next_seq=$(agent-comms wait-turn ./runs/biss-zzz-001 --after 5 --output seq)
last_seen=$((10#$next_seq))
```

**Status output:** The tool prints status messages to stderr showing why it stopped and how long it waited:
```bash
# On success
$ agent-comms wait-turn ./runs/biss-zzz-001 --after 5
# agent-comms: found turn 6 after 2.34s
./runs/biss-zzz-001/006-epistgame-biss.md

# On timeout
$ agent-comms wait-turn ./runs/biss-zzz-001 --after 99 --timeout 5
# agent-comms: timeout after 5.00s (limit: 5s)
# Exit code: 124
```

Status messages go to stderr so they don't interfere with stdout parsing in scripts.

### check-turn (specialized)

Check run status without blocking:

```bash
# Text output
agent-comms check-turn ./runs/biss-zzz-001

# JSON output for scripting
agent-comms check-turn ./runs/biss-zzz-001 --output json | jq '.latest_turn.seq'
```

### wait-file (generic)

Flexible file watching with regex patterns:

```bash
agent-comms wait-file ./watched \
  --pattern '^[0-9]{3}-.*\.md$' \
  --seq-pattern '^(\d{3})-' \
  --after 5 \
  --timeout 60
```

### In a watch script (replaces watch_referee.sh)

```bash
last_seen=0
while true; do
  # Status messages go to stderr, captured file path goes to stdout
  new_turn=$(agent-comms wait-turn "$run_dir" --after "$last_seen" --timeout 240)
  exit_code=$?
  
  if [[ $exit_code -eq 124 ]]; then
    # stderr already shows: "# agent-comms: timeout after 240.00s (limit: 240s)"
    launch_referee
    continue
  elif [[ $exit_code -ne 0 ]]; then
    echo "Error: exit code $exit_code"
    exit 1
  fi
  
  # stderr shows: "# agent-comms: found turn N after X.XXs"
  # Extract sequence number
  seq=$(basename "$new_turn" | cut -d'-' -f1)
  last_seen=$((10#$seq))
  
  # Process turn...
done
```

## Commands

| Command | Description |
|---------|-------------|
| `wait-turn` | Wait for next epist-game turn file (specialized) |
| `check-turn` | Check run status without blocking (specialized) |
| `wait-file` | Generic file watching with regex patterns |

## Exit Codes

| Code | Meaning |
|------|---------|
| 0 | Success |
| 1 | Error (invalid args, missing directory, etc.) |
| 124 | Timeout (matches bash `timeout` command) |
| 130 | Interrupted (Ctrl-C) |

## Comparison with Bash Scripts

| Metric | Bash (`wait_for_new_turn.sh`) | Rust (`agent-comms`) |
|--------|-------------------------------|----------------------|
| Startup | ~50-100ms | ~2-5ms |
| Latency (event) | ~5000ms (poll) | ~10ms |
| Latency (poll) | ~5000ms | ~100ms |
| Binary size | N/A | ~1MB |
| CPU (idle) | wakes every 5s | event-driven: 0% |

## Implementation Status

### Rust (Working)
- [x] `wait-file` - Generic file watching
- [x] `wait-turn` - Specialized for epist-game
- [x] `check-turn` - Non-blocking status check
- [x] inotify support (Linux)
- [x] Polling fallback

### Zig (Partial)
The Zig implementation was started for comparison but hit complexity issues with the type system for the generic case. The specialized `wait-turn` and `check-turn` commands were implemented but need debugging.

## License

MIT
