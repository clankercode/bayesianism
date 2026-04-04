# Epistemology Game — Agent Context

## egt CLI

The `egt` tool at `tools/egt/` manages runs. Binary at `tools/egt/target/release/egt` or `~/.local/bin/egt`.

Key commands:
- `egt create -S <school> -p <provider> -m <model>` — create a run
- `egt supervise <run-dir>` — step-driven supervisor with embedded web monitor
- `egt step <run-dir> --role <role>` — execute one turn
- `egt status` — show all runs
- `egt kill <run-dir>` — force-end a run

## Shortcode Format

```
<school-abbrev>-<launcher-sig>-<NNN>
```

### Launcher Signature Letters

**Lowercase = CLI launcher (tmux session):**
- `c` = Claude (`claude -p`)
- `x` = Codex (`codex exec`)
- `z` = OpenCode / Z.AI (`opencode run`)
- `k` = Kimi CLI

**Uppercase = builtin harness (egt-harness, in-process):**
- `Z` = ZAI via Anthropic-compatible endpoint (`zai-anthropic`)
- `K` = Kimi Coding (`kimi-coding`)
- `A` = Anthropic direct
- `G` = Groq
- `O` = OpenAI
- `H` = fallback/unknown

Examples: `bay-zzz-001` (all opencode), `bay-ZZZ-001` (all builtin/ZAI), `bay-KKK-001` (all builtin/Kimi)

## Model Shorthands (builtin harness)

| Short  | Provider        | Model              | Notes                    |
|--------|----------------|--------------------|--------------------------|
| `glm5t`| zai-anthropic  | glm-5-turbo        | Fast, cheap              |
| `glm51`| zai-anthropic  | glm-5.1            | Capable                  |
| `glm5` | zai-anthropic  | glm-5              | Base                     |
| `glm47`| zai-anthropic  | glm-4.7            | Sonnet-tier              |
| `glm45`| zai-anthropic  | glm-4.5            | Haiku-tier               |
| `glm45a`| zai-anthropic | glm-4.5-air        | Lightest                 |
| `kimi` | kimi-coding    | kimi-for-coding    | Kimi Coding Plan         |
| `opus` | anthropic      | claude-opus-4-6    | Anthropic Opus           |
| `sonnet`| anthropic     | claude-sonnet-4-6  | Anthropic Sonnet         |
| `haiku`| anthropic      | claude-haiku-4-5   | Anthropic Haiku          |
| `gpt54`| openai         | gpt-5.4            | OpenAI GPT-5.4           |
| `gpt5m`| openai         | gpt-5-mini         | OpenAI GPT-5 Mini        |

## Provider Presets & API Keys

| Preset          | Env Var           | Endpoint                              |
|-----------------|-------------------|---------------------------------------|
| `zai-anthropic` | `ZAI_API_KEY`     | api.z.ai/api/anthropic                |
| `zai-coding`    | `ZAI_API_KEY`     | api.z.ai/api/coding/paas/v4           |
| `kimi-coding`   | `KIMI_API_KEY`    | api.kimi.com/coding/v1                |
| `anthropic`     | `ANTHROPIC_API_KEY`| api.anthropic.com                    |
| `openai`        | `OPENAI_API_KEY`  | api.openai.com                        |
| `groq`          | `GROQ_API_KEY`    | api.groq.com/openai                   |

Keys are read from `.env` at repo root. Only uncommented keys are active.

## Web Monitor

`egt supervise` starts a web monitor by default (random port). URL printed to stderr, port saved to `logs/http.port`.

- `--http-port <N>` — fixed port
- `--no-http` — disable
- `EGT_HTTP_PORT` env var

## Quick Examples

```bash
# Cheap GLM self-play (builtin harness, ZAI)
egt create -S bayesianism -p builtin -m glm5t -n "test run"
egt supervise runs/<shortcode>

# OpenCode CLI run with referee
egt create -S bayesianism -p opencode -m glm-5.1 --rp opencode --rm glm-5.1

# Mixed: Claude defender, Codex challenger
egt create -S bayesianism --dp claude --dm opus --cp codex --cm gpt54
```

## API KEYS

../../.env
