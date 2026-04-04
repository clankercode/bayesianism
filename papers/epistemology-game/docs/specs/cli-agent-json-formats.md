# CLI Agent JSON Streaming Formats

> Specification for consuming structured output from CLI coding agents
> used as epistemology game participants.

## Overview

When CLI agents are launched with JSON output flags, they emit JSONL
(one JSON object per line) on stdout. The egt harness currently launches
agents via tmux sessions (see `egt-core/src/launcher.rs`), capturing
output to log files. Adding JSON stream parsing would let the web UI
(`egt-web`) provide richer live monitoring: token counts, tool calls,
thinking blocks, and progress indicators.

This document records the known output formats for each supported
launcher (`LauncherKind` in `egt-core/src/launcher.rs`) and proposes an
internal `.stream` JSONL format that normalises them for the web UI.

### Current launcher commands (without JSON flags)

These are the commands `build_command()` currently emits:

| Launcher | Command pattern |
|----------|----------------|
| Claude   | `claude -p --model "<model>" --dangerously-skip-permissions < "<prompt>"` |
| Codex    | `codex exec --model "<model>" --dangerously-bypass-approvals-and-sandbox -C "<dir>" - < "<prompt>"` |
| OpenCode | `opencode run --thinking --model "<model>" --dir "<dir>" < "<prompt>"` |
| Kimi     | `kimi --work-dir "<dir>" --yolo --thinking --prompt "$(cat "<prompt>")"` |

---

## Claude Code

### Launch flag

```
claude -p --output-format stream-json --model "<model>" --dangerously-skip-permissions < "<prompt>"
```

The `-p` (print/pipe) flag disables interactive mode. Adding
`--output-format stream-json` switches stdout from plain text to JSONL.

### Event schema

Each line is a self-contained JSON object. The top-level `type` field
discriminates event kinds. Known event types:

#### `system` -- session initialisation

```jsonc
{
  "type": "system",
  "subtype": "init",
  "session_id": "sess_abc123",
  "tools": ["Read", "Write", "Bash", ...],
  "model": "claude-opus-4-6-20250415",
  "cwd": "/path/to/workdir"
}
```

#### `assistant` -- model output

The primary event. Contains an array of content blocks:

```jsonc
{
  "type": "assistant",
  "message": {
    "id": "msg_01...",
    "role": "assistant",
    "model": "claude-opus-4-6-20250415",
    "content": [
      {
        "type": "thinking",
        "thinking": "Let me consider the problem..."
      },
      {
        "type": "text",
        "text": "Here is my analysis..."
      },
      {
        "type": "tool_use",
        "id": "toolu_01...",
        "name": "Bash",
        "input": { "command": "ls -la" }
      }
    ],
    "stop_reason": "tool_use",
    "usage": {
      "input_tokens": 1234,
      "output_tokens": 567,
      "cache_read_input_tokens": 1000,
      "cache_creation_input_tokens": 234
    }
  },
  // cost_usd may appear at the top level
  "cost_usd": 0.0342,
  "duration_ms": 8523
}
```

Content block types:
- `thinking` -- extended thinking / reasoning (when model supports it)
- `text` -- visible text output
- `tool_use` -- tool invocation with `name` and `input`
- `tool_result` -- result of a tool call (may appear in a subsequent event)

#### `tool_result` -- tool execution result

```jsonc
{
  "type": "tool_result",
  "tool_use_id": "toolu_01...",
  "content": "file1.txt\nfile2.txt\n",
  "is_error": false
}
```

<!-- TODO: Capture actual stream-json output from a live Claude Code
     session and verify/update these schemas. The above is reconstructed
     from documentation and observed patterns. -->

#### `result` -- final output

Emitted once at the end of the session:

```jsonc
{
  "type": "result",
  "result": "Here is the final text output...",
  "cost_usd": 0.1523,
  "duration_ms": 45200,
  "duration_api_ms": 38100,
  "num_turns": 5,
  "is_error": false,
  "usage": {
    "input_tokens": 12000,
    "output_tokens": 3400,
    "cache_read_input_tokens": 9500,
    "cache_creation_input_tokens": 2500
  },
  "session_id": "sess_abc123"
}
```

### Notes

- The `--output-format stream-json` flag is supported in Claude Code
  v1.0+.
- Events are emitted incrementally as the model generates, making them
  suitable for real-time monitoring.
- When extended thinking is enabled, `thinking` content blocks appear
  before `text` blocks within the same `assistant` event.

---

## OpenCode

### Launch flag

```
opencode run --thinking --format json --model "<model>" --dir "<dir>" < "<prompt>"
```

Adding `--format json` switches from interactive TUI to JSONL output.

### Event schema

OpenCode emits JSONL events. The exact schema depends on the OpenCode
version; the following is based on observed patterns and available
documentation.

<!-- TODO: Capture actual --format json output from a live OpenCode
     session. The schemas below are provisional. -->

#### `session.start`

```jsonc
{
  "type": "session.start",
  "session_id": "oc_sess_...",
  "model": "glm-5-turbo",
  "provider": "zai-coding",
  "timestamp": "2026-04-04T12:00:00Z"
}
```

#### `message`

```jsonc
{
  "type": "message",
  "role": "assistant",
  "content": "Here is my response...",
  "thinking": "Let me reason through this...",
  "model": "glm-5-turbo",
  "usage": {
    "input_tokens": 800,
    "output_tokens": 200,
    "total_tokens": 1000
  }
}
```

#### `tool.call`

```jsonc
{
  "type": "tool.call",
  "tool": "bash",
  "input": { "command": "cat file.txt" },
  "call_id": "call_..."
}
```

#### `tool.result`

```jsonc
{
  "type": "tool.result",
  "call_id": "call_...",
  "output": "file contents here",
  "is_error": false
}
```

#### `session.end`

```jsonc
{
  "type": "session.end",
  "session_id": "oc_sess_...",
  "total_tokens": 5000,
  "duration_ms": 32000,
  "timestamp": "2026-04-04T12:05:00Z"
}
```

### Notes

- OpenCode uses tmux sessions (`uses_tmux() -> true` in launcher.rs).
  Log capture comes from tmux pipe-pane, not direct stdout.
- The `--thinking` flag enables chain-of-thought output. When combined
  with `--format json`, thinking content appears in the `thinking` field
  of message events.
- Provider is typically `zai-coding` (ZAI Coding Plan / GLM models).

---

## Kimi

### Launch flag

```
kimi --work-dir "<dir>" --yolo --thinking --print --output-format stream-json --prompt "$(cat "<prompt>")"
```

Adding `--print --output-format stream-json` switches from TUI to JSONL
stdout output. (The `--print` flag may be required alongside
`--output-format`.)

### Event schema

Kimi's JSONL format is similar to Claude Code's, as it models its CLI
interface after the Anthropic pattern.

<!-- TODO: Capture actual stream-json output from a live Kimi session
     and verify/update these schemas. The below is provisional. -->

#### `system`

```jsonc
{
  "type": "system",
  "subtype": "init",
  "session_id": "kimi_sess_...",
  "model": "kimi-k2",
  "tools": ["file_read", "file_write", "bash", ...],
  "cwd": "/path/to/workdir"
}
```

#### `assistant`

```jsonc
{
  "type": "assistant",
  "message": {
    "role": "assistant",
    "content": [
      {
        "type": "thinking",
        "thinking": "Reasoning about the problem..."
      },
      {
        "type": "text",
        "text": "The solution is..."
      },
      {
        "type": "tool_use",
        "id": "tool_...",
        "name": "bash",
        "input": { "command": "ls" }
      }
    ],
    "usage": {
      "input_tokens": 500,
      "output_tokens": 150
    }
  }
}
```

#### `tool_result`

```jsonc
{
  "type": "tool_result",
  "tool_use_id": "tool_...",
  "content": "output text",
  "is_error": false
}
```

#### `result`

```jsonc
{
  "type": "result",
  "result": "Final output text...",
  "is_error": false,
  "duration_ms": 25000,
  "usage": {
    "input_tokens": 4000,
    "output_tokens": 1200
  }
}
```

### Notes

- Kimi also uses tmux sessions (`uses_tmux() -> true`).
- The `--yolo` flag auto-approves tool calls (analogous to Claude
  Code's `--dangerously-skip-permissions`).
- Kimi's CLI may support `--output-format jsonl` as an alias for
  `--output-format stream-json`. Verify with `kimi --help`.

---

## Codex

### Launch flag

None available. Codex (`codex exec`) does not support structured JSON
streaming output.

```
codex exec --model "<model>" --dangerously-bypass-approvals-and-sandbox -C "<dir>" - < "<prompt>"
```

### Event schema

**N/A** -- Codex outputs unstructured text to stdout.

### Passthrough adapter

Since Codex lacks structured output, we treat its output as a single
text blob. The adapter wraps the entire stdout capture in minimal
stream events:

```jsonc
// Synthesised start event
{ "type": "turn.stream.start", "source": "codex", "adapter": "passthrough" }

// One chunk per captured output block (or the entire output as one chunk)
{ "type": "turn.stream.chunk", "text": "...codex stdout..." }

// Synthesised end event
{ "type": "turn.stream.end", "source": "codex", "adapter": "passthrough" }
```

This provides uniform handling in the web UI even when the underlying
agent doesn't support rich events.

---

## Mapping to internal `.stream` format

The egt web UI (see `egt-web/src/protocol.rs`) currently uses a
WebSocket protocol with event types like `turn.new`, `run.status`, and
`supervisor.action`. For richer streaming, we propose an internal
`.stream` JSONL format that normalises events from all agent backends.

### Proposed event types

| Event type              | Description                                | Fields |
|-------------------------|--------------------------------------------|--------|
| `turn.stream.start`    | Agent begins generating a turn             | `source`, `model`, `session_id?`, `timestamp` |
| `turn.stream.thinking` | Extended thinking / reasoning block        | `text`, `timestamp` |
| `turn.stream.chunk`    | Visible text output chunk                  | `text`, `timestamp` |
| `turn.stream.tool_call`| Tool invocation                            | `tool`, `input`, `call_id`, `timestamp` |
| `turn.stream.tool_result` | Tool execution result                   | `call_id`, `output`, `is_error`, `timestamp` |
| `turn.stream.usage`    | Token usage update                         | `input_tokens`, `output_tokens`, `cached_tokens?`, `cost_usd?` |
| `turn.stream.end`      | Agent finished generating                  | `source`, `is_error`, `duration_ms`, `timestamp` |

### Mapping: Claude Code -> `.stream`

| Claude Code event          | `.stream` event           | Notes |
|---------------------------|---------------------------|-------|
| `system` (subtype=init)   | `turn.stream.start`       | Extract model, session_id |
| `assistant` with `thinking` block | `turn.stream.thinking` | One event per thinking block |
| `assistant` with `text` block    | `turn.stream.chunk`    | One event per text block |
| `assistant` with `tool_use` block | `turn.stream.tool_call` | Extract name, input |
| `tool_result`             | `turn.stream.tool_result` | Map tool_use_id -> call_id |
| `assistant` with `usage`  | `turn.stream.usage`       | Emitted with each assistant event |
| `result`                  | `turn.stream.end`         | Extract duration_ms, is_error |

### Mapping: OpenCode -> `.stream`

| OpenCode event        | `.stream` event           | Notes |
|----------------------|---------------------------|-------|
| `session.start`      | `turn.stream.start`       | Extract model, session_id |
| `message` (content)  | `turn.stream.chunk`       | Map content field |
| `message` (thinking) | `turn.stream.thinking`    | Map thinking field |
| `tool.call`          | `turn.stream.tool_call`   | Map tool, input, call_id |
| `tool.result`        | `turn.stream.tool_result` | Map call_id, output |
| `session.end`        | `turn.stream.end`         | Extract duration_ms |

### Mapping: Kimi -> `.stream`

| Kimi event                    | `.stream` event           | Notes |
|------------------------------|---------------------------|-------|
| `system` (subtype=init)     | `turn.stream.start`       | Same mapping as Claude Code |
| `assistant` with `thinking`  | `turn.stream.thinking`    | Same mapping as Claude Code |
| `assistant` with `text`      | `turn.stream.chunk`       | Same mapping as Claude Code |
| `assistant` with `tool_use`  | `turn.stream.tool_call`   | Same mapping as Claude Code |
| `tool_result`                | `turn.stream.tool_result` | Same mapping as Claude Code |
| `result`                     | `turn.stream.end`         | Same mapping as Claude Code |

### Mapping: Codex -> `.stream`

| Codex output | `.stream` event           | Notes |
|-------------|---------------------------|-------|
| (start)     | `turn.stream.start`       | Synthesised by passthrough adapter |
| stdout text | `turn.stream.chunk`       | Entire output or chunked by newlines |
| (end)       | `turn.stream.end`         | Synthesised by passthrough adapter |

No `tool_call`, `tool_result`, or `thinking` events are available for
Codex.

---

## Implementation notes

### Where to add JSON flags

In `egt-core/src/launcher.rs`, `build_command()` should accept an
optional `json_output: bool` parameter. When true, the command string
includes the appropriate flag:

```rust
// Sketch -- not yet implemented
Self::Claude => {
    let json_flag = if json_output { " --output-format stream-json" } else { "" };
    format!(r#"cd "{rd}" && claude -p{json_flag} --model "{model}" ..."#)
}
```

### Stream file location

Each role's stream events should be written to:
```
<run_dir>/logs/<role>.stream.jsonl
```

This parallels the existing `<role>.log` and `<role>-harness-metrics.jsonl`
files. The web UI can tail this file or consume events via the supervisor's
broadcast channel.

### Integration with egt-web

The current `ServerMessage` enum in `egt-web/src/protocol.rs` would gain
a new variant:

```rust
#[serde(rename = "turn.stream")]
TurnStream {
    event_type: String,  // "chunk", "tool_call", etc.
    data: serde_json::Value,
}
```

This wraps normalised `.stream` events for WebSocket broadcast.

---

## Open questions

1. **Incremental vs. batch events:** Claude Code's `assistant` events
   contain multiple content blocks. Should we split these into separate
   `.stream` events (one per block) or emit a single event with an array?
   Current proposal: split into separate events for uniformity.

2. **Streaming granularity:** Claude Code's `--output-format stream-json`
   emits events per assistant turn (after the full response), not per
   token. For true streaming (token-by-token), a different approach may
   be needed. Verify actual streaming behaviour.

3. **OpenCode JSON flag name:** The exact flag may be `--format json`,
   `--output json`, or `--json`. Needs verification with
   `opencode run --help`.

4. **Kimi JSON flag:** The exact flag combination (`--print
   --output-format stream-json` vs. `--output-format jsonl`) needs
   verification with `kimi --help`.

5. **Error events:** Should adapter errors (e.g., malformed JSON from
   the agent) be emitted as `.stream` events? Proposed: yes, as
   `turn.stream.error` with an `error` field.

---

## Verification checklist

When a tool is available for live testing, capture output and update
this spec:

- [ ] `claude -p --output-format stream-json --model claude-sonnet-4-20250514 <<< "say hello"` -- capture and verify event types
- [ ] `opencode run --format json --model glm-5-turbo <<< "say hello"` -- capture and verify
- [ ] `kimi --print --output-format stream-json --prompt "say hello"` -- capture and verify
- [ ] Confirm Codex has no JSON output mode: `codex exec --help | grep -i json`
- [ ] Update all `jsonc` examples above with actual captured output
