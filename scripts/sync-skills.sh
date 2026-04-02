#!/usr/bin/env bash

set -euo pipefail

REPO_ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
CLAUDE_REPO_SKILLS="$REPO_ROOT/.claude/skills"
CODEX_REPO_SKILLS="$REPO_ROOT/.agents/skills"

usage() {
  cat <<'EOF'
Usage: scripts/sync-skills.sh

Refresh the repo-local Codex mirror:
  .agents/skills/<skill> -> ../../.claude/skills/<skill>
EOF
}

if [[ $# -gt 0 ]]; then
  case "$1" in
    -h|--help)
      usage
      exit 0
      ;;
    *)
      echo "Unknown argument: $1" >&2
      usage >&2
      exit 1
      ;;
  esac
fi

if [[ ! -d "$CLAUDE_REPO_SKILLS" ]]; then
  echo "Missing source skills directory: $CLAUDE_REPO_SKILLS" >&2
  exit 1
fi

mkdir -p "$CODEX_REPO_SKILLS"

link_repo_skill() {
  local skill_name="$1"
  local target="../../.claude/skills/$skill_name"
  local dest="$CODEX_REPO_SKILLS/$skill_name"

  rm -rf "$dest"
  ln -s "$target" "$dest"
  echo "repo: $dest -> $target"
}

for skill_dir in "$CLAUDE_REPO_SKILLS"/*; do
  [[ -d "$skill_dir" ]] || continue
  skill_name="$(basename "$skill_dir")"
  link_repo_skill "$skill_name"
done

printf 'Synced repo skills from %s to %s\n' "$CLAUDE_REPO_SKILLS" "$CODEX_REPO_SKILLS"
