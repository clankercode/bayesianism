#!/usr/bin/env bash
# Sync .agents/skills/ symlinks from .claude/skills/ (source of truth).
# Referenced by .agents/skills/README.md.

set -euo pipefail

ROOT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
SRC="$ROOT_DIR/.claude/skills"
DST="$ROOT_DIR/.agents/skills"

mkdir -p "$DST"

added=0
for skill_dir in "$SRC"/*/; do
  name="$(basename "$skill_dir")"
  target="../../.claude/skills/$name"
  link="$DST/$name"
  if [ -L "$link" ]; then
    continue  # symlink already exists
  elif [ -e "$link" ]; then
    echo "SKIP $name — real file/dir exists at $link (not a symlink)" >&2
    continue
  else
    ln -s "$target" "$link"
    echo "ADDED $name"
    ((added++)) || true
  fi
done

echo "Done. $added new symlink(s) created. $(find "$DST" -maxdepth 1 -type l | wc -l) total symlinks in .agents/skills/."
