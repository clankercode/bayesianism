# Shared Skills Mirror

This directory exists so Codex can discover the repo's local skills using its documented repo-scoped path:

- `.agents/skills`

The source of truth in this repository remains:

- `.claude/skills`

Each directory under `.agents/skills/` should be a symlink to the matching directory under `.claude/skills/`.

Why:

- Claude Code in this repo already uses `.claude/skills`.
- Codex officially scans `.agents/skills` in the current working directory and up to the repo root.
- Codex officially supports symlinked skill folders.

Refresh the mirror with:

```bash
scripts/sync-skills.sh
```

Optional user-level install:

```bash
tools/sync-agent-skills.sh install
tools/sync-agent-skills.sh install --claude-global
```

That will symlink the same repo skills into:

- `~/.codex/skills/<skill>`
- `~/.claude/skills/<skill>` when `--claude-global` is used

This is optional and is mainly for using the skills outside this repository. The installer refuses to overwrite real files or directories and only removes repo-managed symlinks.
