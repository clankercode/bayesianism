# Shared Agent Skills

This repo stores project-local skills under `.claude/skills/`.

Codex supports both repo-local and user-level skills. The practical layout in this repo is:

- `.claude/skills/` as the source of truth
- `.agents/skills/` as a symlink mirror for Codex repo-local discovery
- `~/.codex/skills/` as the optional user-level install target
- `~/.claude/skills/` as the optional Claude global install target

## Practical Conclusion

The simplest shared setup is:

1. Keep `.claude/skills/` as the source of truth in the repo.
2. Refresh `.agents/skills/` as a symlink mirror of `.claude/skills/`.
3. Optionally symlink each repo skill directory into `~/.codex/skills/`.
4. Optionally symlink the same repo skills into `~/.claude/skills/` if you want them available to Claude outside this repo as well.

Inside this repo, Claude already has access to `.claude/skills/`, so no extra Claude setup is required for project-local use. Codex can use the mirrored `.agents/skills/` path in-repo, and the global install path outside the repo.

## Why This Should Work

- Claude clearly exposes skills as a first-class concept in its CLI, including a `--disable-slash-commands` flag described as disabling skills.
- This machine already has a global Claude skills directory at `~/.claude/skills`.
- This repo already uses `.claude/skills/` successfully as a project-local convention.
- Codex documents repo-local skills under `.agents/skills` and supports symlinked skill folders: <https://developers.openai.com/codex/skills/>
- Codex ships with system skills under `~/.codex/skills/.system` and its installer skill says normal installs go to `~/.codex/skills`.

The main unknown is not whether the directories exist, but precedence and conflict handling. The sync script below avoids that by:

- not moving existing repo files
- keeping one canonical source of truth in `.claude/skills`
- using `.agents/skills` only as a mirror, not as an independently edited tree
- linking each skill directory individually
- failing on non-symlink destination conflicts
- treating the repo as the source of truth

## Script

Use:

```bash
scripts/sync-skills.sh
tools/sync-agent-skills.sh status
tools/sync-agent-skills.sh install
tools/sync-agent-skills.sh install --claude-global
tools/sync-agent-skills.sh remove
```

What each mode does:

- `scripts/sync-skills.sh`: refreshes `.agents/skills` so Codex can discover repo-local skills.
- `status`: shows which repo skills are linked into Codex and whether there are conflicts.
- `install`: links repo skills into `~/.codex/skills`.
- `install --claude-global`: also links them into `~/.claude/skills`.
- `remove`: removes only repo-managed symlinks.

## Notes

- The script treats `.claude/skills/*` as canonical.
- `.agents/skills/*` should be treated as generated symlinks, not edited directly.
- It creates one symlink per skill directory, not one symlink for the whole skills folder.
- It only removes links that resolve back into this repo.
- If a destination already exists as a real directory or file, the script stops with a conflict instead of overwriting it.

## Evidence Used

Local evidence:

- `claude --help` exposes skills as slash commands and includes `--disable-slash-commands`.
- `~/.claude/skills` exists on this machine.
- `~/.codex/skills` exists on this machine and contains built-in system skills.
- `/home/xertrov/.codex/skills/.system/skill-installer/SKILL.md` says Codex installs user skills into `$CODEX_HOME/skills`, defaulting to `~/.codex/skills`.

Repo evidence:

- This repo already keeps project-local skills in `.claude/skills/`.
