# Agent Communication Protocol (ACP) -- Research Notes

**Date:** 2026-04-04
**Purpose:** Evaluate ACP for building a WebSocket-based monitor that consumes streaming data from AI coding agents running epistemology game dialogues.

---

## Table of Contents

1. [Protocol Overview](#protocol-overview)
2. [Architecture](#architecture)
3. [Message Types and JSON Schemas](#message-types-and-json-schemas)
4. [Streaming Mechanism (SSE)](#streaming-mechanism-sse)
5. [Run Lifecycle and State Machine](#run-lifecycle-and-state-machine)
6. [API Endpoints (Complete Spec)](#api-endpoints-complete-spec)
7. [Agent Discovery](#agent-discovery)
8. [Sessions and Statefulness](#sessions-and-statefulness)
9. [Metadata: Thinking Tokens, Tool Calls, Citations](#metadata-thinking-tokens-tool-calls-citations)
10. [SDKs and Libraries](#sdks-and-libraries)
11. [Consuming ACP Streams from Rust](#consuming-acp-streams-from-rust)
12. [CLI Tool Integration (Claude Code, Codex, etc.)](#cli-tool-integration)
13. [Production Deployment](#production-deployment)
14. [Relationship to MCP and A2A](#relationship-to-mcp-and-a2a)
15. [Assessment for Epistemology Game Monitor](#assessment-for-epistemology-game-monitor)
16. [Pages Read](#pages-read)

---

## Protocol Overview

ACP (Agent Communication Protocol) is an open protocol from IBM, now governed under the **Linux Foundation AI & Data** organization. It provides a standardized RESTful API enabling interoperability between AI agents across different frameworks (LangChain, CrewAI, BeeAI, etc.).

**Key properties:**
- **REST/HTTP-based** -- standard HTTP methods, no specialized transport
- **MIME type system** for extensible content (text, images, audio, JSON, PDFs, etc.)
- **No SDK required** -- any HTTP client can interact; official Python and TypeScript SDKs provided
- **Three execution modes:** synchronous, asynchronous (polling), and streaming (SSE)
- **Stateful and stateless** operation patterns via optional sessions
- **Async-first** architecture supporting long-running tasks
- **Apache 2.0 license**

**Current version:** 0.2.0 (SDK v1.0.3)

**IMPORTANT:** The GitHub repository (https://github.com/i-am-bee/acp) was **archived on August 27, 2025**. ACP has been **absorbed into A2A (Agent-to-Agent)** under the Linux Foundation. The protocol documentation at agentcommunicationprotocol.dev remains available but the codebase is now read-only.

---

## Architecture

### Core Components

1. **ACP Client** -- any service making requests using the standardized protocol
2. **ACP Server** -- hosts one or more agents, exposes them via REST interface

A single process can act as both server (handling incoming requests) and client (making outbound requests to other agents).

### Deployment Patterns

| Pattern | Description |
|---------|-------------|
| Single-Agent | Client connects directly to one agent via HTTP |
| Multi-Agent Single Server | One server hosts multiple agents, each addressable by name |
| Distributed | Multiple independent servers, each hosting agents |
| Orchestration | Router agent acts as both server and client, decomposing tasks |

### Transport Layer

ACP uses **HTTP REST exclusively** as its transport. There is no WebSocket or stdio transport built into ACP itself. Streaming is accomplished via **Server-Sent Events (SSE)** over HTTP, not WebSocket.

The MCP adapter can bridge ACP agents to MCP's stdio transport, but ACP native communication is always HTTP.

---

## Message Types and JSON Schemas

### Message

```json
{
  "role": "user" | "agent" | "agent/{agent_name}",
  "parts": [ MessagePart, ... ],
  "created_at": "2026-01-01T00:00:00Z",
  "completed_at": "2026-01-01T00:00:00Z"
}
```

Role patterns: `user`, `agent`, or `agent/{name}` where name supports alphanumeric, underscores, hyphens.

### MessagePart

```json
{
  "name": null,
  "content_type": "text/plain",
  "content": "Hello world",
  "content_encoding": "plain",
  "content_url": null,
  "metadata": null
}
```

**Constraints:**
- `content_type` required (default: `text/plain`)
- Either `content` OR `content_url` -- never both
- `content_encoding`: `"plain"` (default) or `"base64"`
- `metadata`: optional, discriminated union of `CitationMetadata` or `TrajectoryMetadata` (keyed on `kind` field)
- When `name` is present, the part becomes an **Artifact** (a named output like a file)

### Artifact (extends MessagePart)

Same as MessagePart but `name` is required (not optional). Used for generated files, structured data outputs, etc.

### Common MIME Types

`text/plain`, `text/html`, `application/json`, `application/pdf`, `image/png`, `image/jpeg`, `*/*`

### Content Delivery Methods

- **Inline:** small text content in `content` field
- **URL-Referenced:** external resources via `content_url`
- **Base64-Encoded:** binary data (images, docs) with `content_encoding: "base64"`

---

## Streaming Mechanism (SSE)

**ACP uses Server-Sent Events (SSE) for streaming, NOT WebSocket.**

### How It Works

When creating a run with `mode: "stream"`, the server responds with `Content-Type: text/event-stream`. The client receives a sequence of SSE events, each containing a JSON-encoded Event object in the `data` field.

### Event Types

There are 11 event types, each with a `type` discriminator field:

#### Message Events
| Type | Payload | Description |
|------|---------|-------------|
| `message.created` | `{ type: "message.created", message: Message }` | New message initiated |
| `message.part` | `{ type: "message.part", part: MessagePart }` | Individual chunk/part of a message (this is how token-level streaming works) |
| `message.completed` | `{ type: "message.completed", message: Message }` | Message finalized with all parts |

#### Run Events
| Type | Payload | Description |
|------|---------|-------------|
| `run.created` | `{ type: "run.created", run: Run }` | Run instantiated |
| `run.in-progress` | `{ type: "run.in-progress", run: Run }` | Execution started |
| `run.awaiting` | `{ type: "run.awaiting", run: Run }` | Paused, waiting for external input |
| `run.completed` | `{ type: "run.completed", run: Run }` | Successful completion |
| `run.failed` | `{ type: "run.failed", run: Run }` | Execution error |
| `run.cancelled` | `{ type: "run.cancelled", run: Run }` | Client-initiated cancellation |

#### Other Events
| Type | Payload | Description |
|------|---------|-------------|
| `generic` | `{ type: "generic", generic: any }` | Custom untyped events |
| `error` | `{ type: "error", error: Error }` | Error occurrence |

### Streaming a Run (curl example)

```bash
curl -N -H "Accept: text/event-stream" -X POST http://localhost:8000/runs \
  -H "Content-Type: application/json" \
  -d '{"agent_name": "echo", "input": [{"role": "user", "parts": [{"content": "Hello"}]}], "mode": "stream"}'
```

### Streaming a Run (Python SDK)

```python
async with Client(base_url="http://localhost:8000") as client:
    async for event in client.run_stream(
        agent="echo",
        input=[Message(parts=[MessagePart(content="Hello")])]
    ):
        print(event)
```

### How Output Chunks Are Exposed

- **Text output:** Arrives as `message.part` events, each containing a `MessagePart` with `content_type: "text/plain"` and a chunk of text
- **Tool calls:** Exposed via `TrajectoryMetadata` on message parts (tool_name, tool_input, tool_output)
- **Thinking/reasoning tokens:** Exposed as `TrajectoryMetadata` with `message` field containing reasoning text, or as separate `message.part` events
- **Artifacts:** `message.part` events where the part has a `name` field

### Key Implementation Detail

The Python SDK uses `httpx-sse` (`aconnect_sse`) to consume SSE streams. The TypeScript SDK uses `eventsource-parser`. Under the hood, SSE is just a long-lived HTTP response with `text/event-stream` content type.

---

## Run Lifecycle and State Machine

```
created --> in-progress --> completed (terminal)
               |
               +--> awaiting --> (resume) --> in-progress
               |        |
               |        +--> cancelling --> cancelled (terminal)
               |        |
               |        +--> (timeout) --> failed (terminal)
               |
               +--> cancelling --> cancelled (terminal)
               |
               +--> failed (terminal)
```

### Run Object

```json
{
  "run_id": "uuid",
  "agent_name": "my-agent",
  "session_id": "uuid",
  "status": "created|in-progress|awaiting|cancelling|cancelled|completed|failed",
  "await_request": null,
  "output": [ Message, ... ],
  "error": null,
  "created_at": "2026-01-01T00:00:00Z",
  "finished_at": null
}
```

### Execution Modes

| Mode | Behavior |
|------|----------|
| `sync` | Blocks until completion, returns full Run object (200 OK) |
| `async` | Returns immediately with run_id (202 Accepted), client polls `GET /runs/{run_id}` |
| `stream` | Returns SSE event stream (200 OK with `text/event-stream`) |

### Await Mechanism

Agents can pause execution and request external input:

1. Agent yields `MessageAwaitRequest` with a message explaining what it needs
2. Run enters `awaiting` state; client receives `run.awaiting` event
3. Client sends `POST /runs/{run_id}` with `MessageAwaitResume` containing response
4. Run returns to `in-progress`

---

## API Endpoints (Complete Spec)

Base URL: `http://localhost:8000` (default)

### Health Check
```
GET /ping
Response: 200 OK { }
```

### Agent Discovery
```
GET /agents?limit=10&offset=0
Response: 200 OK { "agents": [ AgentManifest, ... ] }
```

```
GET /agents/{name}
Response: 200 OK AgentManifest
```

### Run Management

#### Create Run
```
POST /runs
Content-Type: application/json

{
  "agent_name": "my-agent",       // required, RFC 1123 DNS label
  "input": [ Message, ... ],      // required, min 1
  "session_id": "uuid",           // optional
  "session": Session,             // optional
  "mode": "sync|async|stream"     // optional
}

Response (sync):  200 OK  Run (application/json)
Response (async): 202 Accepted  Run (application/json)
Response (stream): 200 OK  Event[] (text/event-stream)
```

#### Get Run Status
```
GET /runs/{run_id}
Response: 200 OK  Run
```

#### Resume Run
```
POST /runs/{run_id}
{
  "run_id": "uuid",
  "await_resume": MessageAwaitResume,
  "mode": "sync|async|stream"
}

Response: same as create run based on mode
```

#### Cancel Run
```
POST /runs/{run_id}/cancel
Response: 202 Accepted  Run
```

#### List Run Events
```
GET /runs/{run_id}/events
Response: 200 OK  { "events": [ Event, ... ] }
```

### Sessions
```
GET /sessions/{session_id}
Response: 200 OK  Session
```

### Error Response Format
```json
{
  "code": "server_error|invalid_input|not_found",
  "message": "Human-readable description",
  "data": {}
}
```

---

## Agent Discovery

Four discovery mechanisms:

1. **Basic (Online):** Query `GET /agents` on a running ACP server
2. **Open Discovery (Online):** Well-known URL `https://domain/.well-known/agent.yml` with YAML manifest
3. **Registry-Based:** Centralized registries (BeeAI Platform, not in core spec yet)
4. **Embedded (Offline):** Metadata in container image labels or bundled files

### Agent Manifest Schema

```json
{
  "name": "data-analyzer",
  "description": "Analyzes datasets and generates insights",
  "input_content_types": ["text/plain", "application/json"],
  "output_content_types": ["text/plain", "application/json"],
  "metadata": {
    "annotations": {},
    "documentation": "...",
    "license": "Apache-2.0",
    "programming_language": "python",
    "natural_languages": ["en"],
    "framework": "beeai",
    "capabilities": [{ "name": "analysis", "description": "..." }],
    "domains": ["data-science"],
    "tags": ["ml", "analytics"],
    "created_at": "2026-01-01T00:00:00Z",
    "updated_at": "2026-01-01T00:00:00Z",
    "author": { "name": "...", "email": "...", "url": "..." },
    "contributors": [],
    "links": [{ "type": "source-code", "url": "..." }],
    "dependencies": [{ "type": "model", "name": "llama3.1" }],
    "recommended_models": ["ollama:llama3.1"]
  },
  "status": {
    "avg_run_tokens": 1500,
    "avg_run_time_seconds": 3.2,
    "success_rate": 95.5
  }
}
```

---

## Sessions and Statefulness

### Local Sessions

The client SDK provides a `session()` context manager for multi-turn conversations:

```python
async with Client(base_url="http://localhost:8000") as client, client.session() as session:
    run1 = await session.run_sync(agent="echo", input=[...])
    run2 = await session.run_sync(agent="echo", input=[...])  # shares session with run1
```

### Distributed Sessions

Session content is **referenced by HTTP URL** and stored on an arbitrary resource server (S3-compatible, etc.):

```python
class Session(BaseModel):
    id: UUID
    history: list[AnyHttpUrl]  # URLs to previous messages
    state: AnyHttpUrl          # URL to persisted session state
```

Only the lightweight session descriptor transfers between servers. Each server fetches history and state on demand via HTTP.

### Server-Side Session Access

```python
@server.agent()
async def stateful_agent(input: list[Message], context: Context):
    history = [message async for message in context.session.load_history()]
    state = await context.session.load_state()
    # ... agent logic ...
    context.session.state = await context.session.store_state(new_state)
```

---

## Metadata: Thinking Tokens, Tool Calls, Citations

ACP exposes agent internals through two metadata types attached to MessageParts:

### CitationMetadata

```json
{
  "kind": "citation",
  "start_index": 15,
  "end_index": 27,
  "url": "https://example.com/source",
  "title": "Source Title",
  "description": "Description of source"
}
```

Used for RAG source attribution. `start_index`/`end_index` mark the cited text range within the message.

### TrajectoryMetadata

```json
{
  "kind": "trajectory",
  "message": "I need to check the weather for San Francisco",
  "tool_name": "weather_api",
  "tool_input": { "location": "San Francisco, CA" },
  "tool_output": { "temperature": 72, "condition": "sunny" }
}
```

This is how ACP exposes:
- **Thinking/reasoning tokens:** via `message` field (agent's reasoning step)
- **Tool calls:** via `tool_name`, `tool_input`, `tool_output` fields
- **Multi-step reasoning chains:** multiple parts with trajectory metadata in sequence

**Note:** There is no dedicated "thinking token" event type. Reasoning is captured as trajectory metadata on message parts, or as regular text output depending on the agent implementation.

---

## SDKs and Libraries

### Python SDK

- **Package:** `acp-sdk` on PyPI
- **Version:** 1.0.3 (latest, Aug 2025)
- **Requires:** Python >= 3.11
- **Install:** `uv add acp-sdk` or `pip install acp-sdk`
- **Key dependencies:** `pydantic`, `httpx`, `httpx-sse`, `fastapi`, `opentelemetry-*`, `redis`, `psycopg`
- **Repo:** https://github.com/i-am-bee/acp/tree/main/python

Provides both server (`Server`, `@server.agent()` decorator) and client (`Client`) implementations.

### TypeScript SDK

- **Package:** `acp-sdk` on npm
- **Version:** 1.0.3
- **Install:** `npm install acp-sdk`
- **Key dependencies:** `eventsource-parser`, `@opentelemetry/api`, `uuid`
- **Repo:** https://github.com/i-am-bee/acp/tree/main/typescript

Provides client-only implementation (no server framework).

### Rust SDK

**There is no official Rust SDK for ACP.** The protocol is defined by an OpenAPI 3.1.1 specification, so a Rust client can be generated or hand-written using the spec.

---

## Consuming ACP Streams from Rust

Since there is no official Rust SDK, consuming ACP streams from Rust requires implementing SSE consumption against the REST API. Here is the approach:

### Strategy 1: HTTP + SSE with reqwest + eventsource-stream

```toml
[dependencies]
reqwest = { version = "0.12", features = ["json", "stream"] }
eventsource-stream = "0.2"
serde = { version = "1", features = ["derive"] }
serde_json = "1"
tokio = { version = "1", features = ["full"] }
futures-util = "0.3"
```

The approach:
1. Make a `POST /runs` request with `mode: "stream"` and `Accept: text/event-stream`
2. The response body is an SSE stream
3. Use `eventsource-stream` to parse SSE frames from the byte stream
4. Deserialize each event's `data` field as JSON into typed Event structs

### Key Rust types needed

```rust
#[derive(Debug, Deserialize)]
#[serde(tag = "type")]
enum Event {
    #[serde(rename = "message.created")]
    MessageCreated { message: Message },
    #[serde(rename = "message.part")]
    MessagePart { part: Part },
    #[serde(rename = "message.completed")]
    MessageCompleted { message: Message },
    #[serde(rename = "run.created")]
    RunCreated { run: Run },
    #[serde(rename = "run.in-progress")]
    RunInProgress { run: Run },
    #[serde(rename = "run.awaiting")]
    RunAwaiting { run: Run },
    #[serde(rename = "run.completed")]
    RunCompleted { run: Run },
    #[serde(rename = "run.failed")]
    RunFailed { run: Run },
    #[serde(rename = "run.cancelled")]
    RunCancelled { run: Run },
    #[serde(rename = "generic")]
    Generic { generic: serde_json::Value },
    #[serde(rename = "error")]
    Error { error: ErrorInfo },
}

#[derive(Debug, Deserialize)]
struct Message {
    role: String,
    parts: Vec<Part>,
    created_at: Option<String>,
    completed_at: Option<String>,
}

#[derive(Debug, Deserialize)]
struct Part {
    name: Option<String>,
    content_type: Option<String>,
    content: Option<String>,
    content_encoding: Option<String>,
    content_url: Option<String>,
    metadata: Option<serde_json::Value>,
}

#[derive(Debug, Deserialize)]
struct Run {
    run_id: String,
    agent_name: String,
    session_id: Option<String>,
    status: String,
    output: Vec<Message>,
    error: Option<ErrorInfo>,
    created_at: String,
    finished_at: Option<String>,
}

#[derive(Debug, Deserialize)]
struct ErrorInfo {
    code: String,
    message: String,
    data: Option<serde_json::Value>,
}
```

### Strategy 2: OpenAPI code generation

Use `openapi-generator` or `progenitor` to generate a Rust client from the OpenAPI spec at:
https://github.com/i-am-bee/acp/blob/main/docs/spec/openapi.yaml

This would give typed request/response structs but may not handle SSE streaming well -- SSE support varies by generator.

### Strategy 3: Minimal HTTP client

For a monitor that only needs to consume events, the simplest approach is:
1. Use `reqwest` to POST to `/runs` with streaming body
2. Read the response as a byte stream
3. Parse SSE frames manually (they are `data: {json}\n\n`)
4. Deserialize JSON into Event enum

---

## CLI Tool Integration

### ACP Does NOT Natively Integrate with CLI Coding Tools

ACP is designed for agent-to-agent HTTP communication. It does **not** have native integrations with:
- Claude Code
- Codex CLI
- OpenCode
- Other CLI-based AI coding tools

These tools have their own communication protocols (typically stdin/stdout, or custom HTTP APIs).

### Wrapping CLI Tools as ACP Agents

You can wrap any existing agent (including CLI tools) as an ACP server using the Python SDK:

```python
from acp_sdk.server import Server
from acp_sdk.models import Message, MessagePart

server = Server()

@server.agent()
async def my_cli_agent(input: list[Message], context):
    # Launch subprocess, capture output, yield results
    import asyncio
    proc = await asyncio.create_subprocess_exec(
        "my-cli-tool", "--input", str(input[0]),
        stdout=asyncio.subprocess.PIPE
    )
    stdout, _ = await proc.communicate()
    yield MessagePart(content=stdout.decode())

server.run()
```

### MCP-ACP Bridge

The `acp-mcp` adapter allows ACP agents to be exposed as MCP tools/resources, bridging the two protocols:

```bash
uvx acp-mcp http://localhost:8000  # Exposes ACP agents as MCP tools via stdio
```

This uses MCP's stdio transport. Available at: https://github.com/i-am-bee/acp-mcp

### Cursor IDE Integration

ACP docs can be loaded into Cursor (or similar IDEs) via `https://agentcommunicationprotocol.dev/llms-full.txt`, but this is for documentation context, not protocol integration.

---

## Production Deployment

### High Availability

ACP servers support multiple replicas behind a load balancer using shared storage backends:

| Backend | Use Case | Requirements |
|---------|----------|--------------|
| Memory (default) | Development only | None |
| Redis | Production HA | Redis 6.0+ |
| PostgreSQL | Production HA with ACID | PostgreSQL 12+ |

```python
# Redis HA setup
from acp_sdk.server import RedisStore, Server
from redis.asyncio import Redis

redis = Redis(host="redis-host", port=6379)
server = Server()

@server.agent()
async def my_agent(input): ...

server.run(store=RedisStore(redis=redis))
```

### Security

- TLS encryption
- Basic Auth, Bearer tokens, JWT
- Reverse proxy integration for access control

### Observability

- OpenTelemetry instrumentation (`configure_telemetry=True`)
- Jaeger and Phoenix for distributed tracing
- OTLP exporters for span data

### ASGI Deployment

For production, use the ASGI app factory for deployment with Uvicorn/FastAPI:

```python
app = server.create_app()  # Returns ASGI application
```

---

## Relationship to MCP and A2A

### Protocol Comparison

| Aspect | MCP (Anthropic) | ACP (IBM) | A2A (Google/LF) |
|--------|-----------------|-----------|-----------------|
| Scope | Intra-agent (LLM to tools) | Inter-agent (agent to agent) | Inter-agent (agent to agent) |
| Transport | stdio, HTTP+SSE | HTTP REST + SSE | HTTP REST + SSE |
| Launched | 2024 | March 2025 | April 2025 |
| Governance | Anthropic | Linux Foundation | Linux Foundation |

### ACP's Differentiators (vs A2A)

- REST-based, lightweight, no specialized runtime
- Offline agent discovery with build-time packaging
- MIME-type based messaging (vs predefined message types)
- BeeAI reference implementation for full lifecycle
- Native SDK with server creation + session management

### Current Status

**ACP has been absorbed into A2A under the Linux Foundation.** The GitHub repo was archived Aug 27, 2025. The documentation site remains live but the protocol is now part of A2A's broader initiative. The quickstart page notes: "ACP is now part of A2A under the Linux Foundation."

---

## Assessment for Epistemology Game Monitor

### Suitability

ACP provides a **standardized way to expose agents as HTTP services with SSE streaming**, which is relevant but has significant caveats for our use case:

### Pros
1. **Well-defined streaming protocol** -- SSE events with typed JSON payloads for message parts, run state changes, and errors
2. **Metadata for tool calls and reasoning** -- TrajectoryMetadata captures tool invocations and reasoning steps
3. **Session support** -- multi-turn conversations with history persistence
4. **Simple HTTP API** -- no special runtime, any HTTP client works
5. **OpenAPI spec available** -- can generate Rust types from spec

### Cons
1. **Archived/deprecated** -- repo archived Aug 2025, absorbed into A2A. May not receive updates.
2. **SSE, not WebSocket** -- ACP uses SSE for streaming, which is unidirectional (server-to-client). For a WebSocket-based monitor, we would need to either:
   - Consume SSE from ACP agents and relay via WebSocket to the frontend
   - Or skip ACP and use our own WebSocket protocol
3. **No Rust SDK** -- would need to implement SSE consumption manually
4. **No native CLI tool integration** -- Claude Code, Codex CLI, etc. don't speak ACP natively. We'd need to wrap them.
5. **Python-centric** -- the server SDK is Python-only; TypeScript SDK is client-only
6. **No thinking token events** -- reasoning is captured in metadata, not as distinct stream events. Token-by-token streaming of LLM output would need custom implementation inside the agent wrapper.

### Recommendation

For the epistemology game monitor, ACP's SSE streaming model provides a **useful reference architecture** but is probably not the right choice to adopt directly because:

1. Our agents (Claude Code, Codex CLI) don't speak ACP natively -- we'd need wrappers
2. We want WebSocket, not SSE (SSE is unidirectional; WebSocket allows bidirectional control)
3. The protocol is archived/deprecated in favor of A2A

**Better approach:** Design a custom WebSocket protocol inspired by ACP's event types (message.created, message.part, message.completed, run state changes) but tailored to our needs. The ACP event schema is well-designed and worth borrowing from.

---

## Pages Read

All pages from the ACP documentation site (https://agentcommunicationprotocol.dev):

### Introduction
- https://agentcommunicationprotocol.dev/introduction/welcome
- https://agentcommunicationprotocol.dev/introduction/quickstart
- https://agentcommunicationprotocol.dev/introduction/example-agents
- https://agentcommunicationprotocol.dev/introduction/whats-new

### Core Concepts
- https://agentcommunicationprotocol.dev/core-concepts/architecture
- https://agentcommunicationprotocol.dev/core-concepts/message-structure
- https://agentcommunicationprotocol.dev/core-concepts/message-metadata
- https://agentcommunicationprotocol.dev/core-concepts/agent-manifest
- https://agentcommunicationprotocol.dev/core-concepts/agent-run-lifecycle
- https://agentcommunicationprotocol.dev/core-concepts/agent-discovery
- https://agentcommunicationprotocol.dev/core-concepts/stateful-agents
- https://agentcommunicationprotocol.dev/core-concepts/distributed-sessions
- https://agentcommunicationprotocol.dev/core-concepts/errors
- https://agentcommunicationprotocol.dev/core-concepts/production-grade

### API Specification
- https://agentcommunicationprotocol.dev/spec/ping
- https://agentcommunicationprotocol.dev/spec/agents-list
- https://agentcommunicationprotocol.dev/spec/agents-get
- https://agentcommunicationprotocol.dev/spec/run-create
- https://agentcommunicationprotocol.dev/spec/run-get
- https://agentcommunicationprotocol.dev/spec/run-get-events
- https://agentcommunicationprotocol.dev/spec/run-resume
- https://agentcommunicationprotocol.dev/spec/run-cancel
- https://agentcommunicationprotocol.dev/spec/sessions-get

### How-To Guides
- https://agentcommunicationprotocol.dev/how-to/wrap-existing-agent
- https://agentcommunicationprotocol.dev/how-to/compose-agents
- https://agentcommunicationprotocol.dev/how-to/discover-and-run-agent
- https://agentcommunicationprotocol.dev/how-to/await-external-response
- https://agentcommunicationprotocol.dev/how-to/generate-artifacts
- https://agentcommunicationprotocol.dev/how-to/high-availability
- https://agentcommunicationprotocol.dev/how-to/debug

### Integrations
- https://agentcommunicationprotocol.dev/integrations/cursor
- https://agentcommunicationprotocol.dev/integrations/mcp-adapter

### About
- https://agentcommunicationprotocol.dev/about/mission-and-team
- https://agentcommunicationprotocol.dev/about/mcp-and-a2a
- https://agentcommunicationprotocol.dev/about/whats-next
- https://agentcommunicationprotocol.dev/about/contribute

### Source Code
- https://github.com/i-am-bee/acp (archived)
- https://github.com/i-am-bee/acp/blob/main/docs/spec/openapi.yaml (OpenAPI spec)
- https://github.com/i-am-bee/acp/tree/main/python (Python SDK)
- https://github.com/i-am-bee/acp/tree/main/typescript (TypeScript SDK)
- https://github.com/i-am-bee/acp-mcp (MCP adapter)
