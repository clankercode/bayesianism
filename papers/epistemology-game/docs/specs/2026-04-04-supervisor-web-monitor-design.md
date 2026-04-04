# Supervisor Web Monitor — Design Spec

**Date:** 2026-04-04  
**Status:** Draft  
**Scope:** Single-run web monitor embedded in `egt supervise`

## Problem

The `egt supervise` command monitors agent health for a running epistemology game dialogue. Currently all visibility is via tmux attach and CLI commands. There's an existing `run-monitor.html` SPA that reads run directories via the browser File System API, but it requires local filesystem access and can't show live LLM streaming data.

We want the supervisor to host a web-based monitor that streams all run data over WebSocket — transcripts, logs, supervisor events, and LLM streaming tokens — in real time.

## Architecture

### New crate: egt-web

A new workspace member `egt-web` provides the HTTP + WebSocket server. It depends on `egt-core` for types and transcript parsing.

**Dependencies:** axum, tokio, tokio-tungstenite (via axum), serde/serde_json, notify (file watching).

**Public API:**
```rust
pub async fn start_server(
    run_dir: PathBuf,
    port: u16,  // 0 = random
) -> Result<(Arc<AppState>, u16)>;  // returns actual bound port
```

### Shared state

```rust
pub struct AppState {
    pub run_dir: PathBuf,
    config: RwLock<HashMap<String, String>>,
    result: RwLock<Option<serde_json::Value>>,
    turns: RwLock<Vec<TurnData>>,
    broadcast: broadcast::Sender<WsMessage>,
    supervisor_snapshot: RwLock<SupervisorSnapshot>,
}
```

Methods on `AppState` for the supervisor to push events:
- `broadcast_supervisor_health(&self, obs: &RunObservation)`
- `broadcast_supervisor_action(&self, action: &Action)`
- `broadcast_turn_stream_start/chunk/tool_call/tool_result/end(...)`

### Supervisor integration

`supervise::run()` becomes async. The main loop changes:

1. Call `egt_web::start_server(run_dir, port)` at startup
2. Write bound port to `{run_dir}/logs/http.port`
3. Print `http://localhost:{port}` to stderr
4. Replace `std::thread::sleep(30s)` with `tokio::time::sleep(10ms)`
5. Each iteration: push health + action events to AppState

New CLI flags:
- `--http-port <N>` — explicit port (default: 0 = random high port)
- `--no-http` — disable web server entirely
- Remove: `--http-port 0` no longer means "disabled"

### File watcher

A background tokio task watches the run directory using `notify`:
- New `NNN-epistgame-*.md` files → parse and broadcast `turn.full`
- `RESULT.json` changes → broadcast `run.result`
- Log file growth (`logs/{role}.log`) → read new bytes, broadcast `log.line` per line
- Stream file growth (`logs/{role}.stream`) → read new lines, broadcast `turn.stream.*` events

### LLM streaming via shared file

Each agent process (harness or future ACP-wrapped CLI agent) appends JSONL events to `logs/{role}.stream`. Each line is a JSON object matching a `turn.stream.*` WS message type. The file watcher tails these files and broadcasts events to WS clients.

This keeps IPC consistent with the file-based architecture — no in-process coupling, sockets, or HTTP callbacks needed. Any agent that writes the correct JSONL format gets streaming support automatically.

**Stream file format (`logs/{role}.stream`):**
```jsonl
{"type":"turn.stream.start","seq":3,"role":"defender","agent_name":"Tamsin"}
{"type":"turn.stream.chunk","seq":3,"content":"The key ","chunk_type":"output"}
{"type":"turn.stream.chunk","seq":3,"content":"insight here","chunk_type":"output"}
{"type":"turn.stream.tool_call","seq":3,"tool_name":"FileRead","tool_input":{"path":"rules.md"}}
{"type":"turn.stream.tool_result","seq":3,"tool_name":"FileRead","output":"...","is_error":false}
{"type":"turn.stream.end","seq":3}
```

### Asset serving

HTTP routes:
- `GET /` → `index.html`
- `GET /assets/*` → CSS, JS, fonts
- `GET /ws/v1` → WebSocket upgrade
- `GET /health` → `{ "ok": true, "shortcode": "..." }`

Feature flag `embed-assets` (default in release profile):
- **Enabled:** Assets compiled into binary via `include_bytes!`
- **Disabled:** Assets served from `egt-web/static/` directory at runtime

## WebSocket Protocol v1

### Connection URL

`ws://{host}:{port}/ws/v1`

Major version in URL path. Breaking changes require `/ws/v2`. Minor additions (new fields, new message types) are backward-compatible within v1.

### Message format

All messages are JSON objects with a `type` discriminator:

```json
{ "type": "message.type.name", ...fields }
```

### Server → Client messages

#### Connection

| Type | Fields | Description |
|------|--------|-------------|
| `hello` | `protocol_version`, `server_version`, `shortcode`, `school` | Sent immediately after upgrade |

#### Run state

Sent as snapshot on connect, then incrementally on change.

| Type | Fields | Description |
|------|--------|-------------|
| `run.config` | `config: { key: value, ... }` | Full RUN-CONFIG.env contents |
| `run.result` | `result: { ... } \| null` | RESULT.json (null if no file yet) |
| `run.status` | `status: { agents: { role: { alive, log_size, ... } } }` | Current supervisor view |

#### Transcript

| Type | Fields | Description |
|------|--------|-------------|
| `turn.full` | `seq`, `role`, `frontmatter: {}`, `body: ""` | Complete canonical turn. Sent for backfill and after streaming ends. |
| `turn.stream.start` | `seq`, `role`, `agent_name` | A new turn is being generated |
| `turn.stream.chunk` | `seq`, `content`, `chunk_type: "output"\|"thinking"` | Incremental LLM tokens |
| `turn.stream.tool_call` | `seq`, `tool_name`, `tool_input` | Tool invocation during generation |
| `turn.stream.tool_result` | `seq`, `tool_name`, `output`, `is_error` | Tool result |
| `turn.stream.end` | `seq` | Generation complete; `turn.full` follows |

#### Logs

| Type | Fields | Description |
|------|--------|-------------|
| `log.line` | `role`, `line`, `timestamp` | New log line (ANSI stripped) |

#### Supervisor

| Type | Fields | Description |
|------|--------|-------------|
| `supervisor.action` | `action_type`, `role`, `message` | Supervisor took an action |
| `supervisor.health` | `roles: { defender: {...}, challenger: {...}, referee: {...} }` | Periodic health |

### Client → Server messages

| Type | Fields | Description |
|------|--------|-------------|
| `subscribe` | `turns`, `logs`, `stream`, `supervisor` (all bool, default true) | Filter which streams to receive |

### Compatibility rules

1. Both sides MUST ignore unknown `type` values silently
2. Both sides MUST ignore unknown fields within known message types
3. New message types and new fields can be added in v1 without breaking clients
4. Removing fields, changing field semantics, or removing message types requires v2

### Connection lifecycle

1. Client connects to `/ws/v1`
2. Server sends `hello`
3. Server sends snapshot: `run.config`, `run.result`, then `turn.full` for each existing turn, then `run.status`
4. Server streams live events as they occur
5. Client may send `subscribe` at any time to filter
6. On disconnect: client auto-reconnects with exponential backoff
7. On reconnect: server sends fresh snapshot (client replaces state)

## Frontend

### Technology

Single HTML file with embedded CSS and JS (dev mode: separate files). Dependencies bundled into the static assets (no CDN — the monitor must work without internet):
- marked.js (markdown rendering)
- KaTeX (math rendering, including fonts)

### Visual design

Matches existing `run-monitor.html`:
- **Background:** `#0b0b0f`, surfaces: `#131318`, `#1a1a22`
- **Text:** `#dddde4` primary, `#8888a0` secondary
- **Role colors:** green `#34d399` (defender), amber `#fbbf24` (challenger), gray `#6b7280` (referee)
- **Fonts:** DM Mono (UI/code), Literata (transcript prose)
- **Layout:** Two-column, responsive collapse below ~1120px

### Page structure

```
┌─────────────────────────────────────────────────────┐
│  Header: [shortcode] [school] [status] [agents]     │
├──────────────────────────┬──────────────────────────┤
│                          │  Run Config (collapsible) │
│  Transcript Timeline     │  Supervisor Status        │
│                          │  Log Viewer (tabs)        │
│  [turn cards with role   │    [defender]             │
│   colors, streaming      │    [challenger]           │
│   cursor, thinking       │    [referee]              │
│   blocks]                │                          │
│                          │                          │
├──────────────────────────┴──────────────────────────┤
│  Connection: ● Connected                   [v1.0.0] │
└─────────────────────────────────────────────────────┘
```

### Streaming UX

During LLM generation:
- `turn.stream.start` creates a new turn card with pulsing border
- `turn.stream.chunk` (output) appends to the card's content area
- `turn.stream.chunk` (thinking) appends to a collapsible "thinking" section (hidden by default, "Show thinking" toggle)
- `turn.stream.tool_call` shows tool name + input in a styled block
- `turn.stream.tool_result` shows tool output (collapsible if long)
- `turn.stream.end` stops the pulsing border
- `turn.full` replaces the assembled content with the canonical rendered markdown

### Reconnection

On WS disconnect:
1. Show "Disconnected" indicator (red)
2. Reconnect with exponential backoff: 100ms, 200ms, 400ms, ... up to 10s
3. On reconnect: clear all state, receive fresh snapshot from server
4. Show "Reconnecting..." indicator (yellow) during backoff

## Port Selection

Priority order:
1. `--http-port <N>` CLI flag (explicit port)
2. `EGT_HTTP_PORT` env var
3. Default: `TcpListener::bind("0.0.0.0:0")` (OS assigns random high port)

On bind:
- Write port number to `{run_dir}/logs/http.port`
- Print to stderr: `egt supervise: monitor at http://localhost:{port}`

## Future work (out of scope for v1)

- **ACP integration:** Run CLI agents in ACP mode for structured streaming (pending ACP/A2A stabilization)
- **Multi-run browser:** `egt monitor` command that discovers running supervisors via `logs/http.port` files
- **Authentication:** Currently no auth (localhost only). Future: token-based auth for remote access
- **Bidirectional control:** Client sends commands (pause, restart agent) via WS
- **Persistence:** Save WS event history for post-mortem analysis
