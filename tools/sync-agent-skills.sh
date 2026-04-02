#!/usr/bin/env bash

set -euo pipefail

ACTION="${1:-status}"
CLAUDE_GLOBAL=0

for arg in "$@"; do
  case "$arg" in
    --claude-global)
      CLAUDE_GLOBAL=1
      ;;
  esac
done

ROOT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
PROJECT_SKILLS_DIR="$ROOT_DIR/.claude/skills"
CODEX_HOME_DIR="${CODEX_HOME:-$HOME/.codex}"
CODEX_SKILLS_DIR="$CODEX_HOME_DIR/skills"
CLAUDE_HOME_SKILLS_DIR="$HOME/.claude/skills"

usage() {
  cat <<'EOF'
Usage:
  tools/sync-agent-skills.sh status
  tools/sync-agent-skills.sh install [--claude-global]
  tools/sync-agent-skills.sh remove [--claude-global]

Behavior:
  - Project Claude skills in .claude/skills are treated as the source of truth.
  - install creates symlinks into ~/.codex/skills.
  - install --claude-global also creates matching symlinks into ~/.claude/skills
    for use outside this repo.
  - remove removes only symlinks that point back into this repo.
EOF
}

skill_dirs() {
  find "$PROJECT_SKILLS_DIR" -mindepth 1 -maxdepth 1 -type d | sort
}

link_target() {
  local src="$1"
  local dest_root="$2"
  local name
  name="$(basename "$src")"
  printf '%s/%s\n' "$dest_root" "$name"
}

is_repo_managed_link() {
  local path="$1"
  if [[ ! -L "$path" ]]; then
    return 1
  fi
  local resolved
  resolved="$(readlink -f "$path")"
  [[ "$resolved" == "$ROOT_DIR/"* ]]
}

ensure_link() {
  local src="$1"
  local dest="$2"
  mkdir -p "$(dirname "$dest")"

  if [[ -L "$dest" ]]; then
    rm -f "$dest"
    ln -s "$src" "$dest"
    return 0
  fi

  if [[ -e "$dest" ]]; then
    printf 'conflict: %s already exists and is not a symlink\n' "$dest" >&2
    return 1
  fi

  ln -s "$src" "$dest"
}

remove_link_if_repo_managed() {
  local dest="$1"
  if is_repo_managed_link "$dest"; then
    rm -f "$dest"
  fi
}

print_status_for_root() {
  local label="$1"
  local dest_root="$2"
  printf '%s\n' "$label"
  while IFS= read -r src; do
    local dest
    dest="$(link_target "$src" "$dest_root")"
    local name
    name="$(basename "$src")"
    if [[ -L "$dest" ]]; then
      printf '  %-32s linked -> %s\n' "$name" "$(readlink -f "$dest")"
    elif [[ -e "$dest" ]]; then
      printf '  %-32s conflict (%s exists)\n' "$name" "$dest"
    else
      printf '  %-32s missing\n' "$name"
    fi
  done < <(skill_dirs)
}

case "$ACTION" in
  status)
    printf 'Project skill source: %s\n' "$PROJECT_SKILLS_DIR"
    printf 'Claude project-local skills are already available when working in this repo.\n'
    print_status_for_root "Codex links:" "$CODEX_SKILLS_DIR"
    if [[ "$CLAUDE_GLOBAL" -eq 1 ]]; then
      print_status_for_root "Claude global links:" "$CLAUDE_HOME_SKILLS_DIR"
    fi
    ;;
  install)
    while IFS= read -r src; do
      ensure_link "$src" "$(link_target "$src" "$CODEX_SKILLS_DIR")"
      if [[ "$CLAUDE_GLOBAL" -eq 1 ]]; then
        ensure_link "$src" "$(link_target "$src" "$CLAUDE_HOME_SKILLS_DIR")"
      fi
    done < <(skill_dirs)
    printf 'Linked repo skills into %s\n' "$CODEX_SKILLS_DIR"
    if [[ "$CLAUDE_GLOBAL" -eq 1 ]]; then
      printf 'Linked repo skills into %s\n' "$CLAUDE_HOME_SKILLS_DIR"
    fi
    ;;
  remove)
    while IFS= read -r src; do
      remove_link_if_repo_managed "$(link_target "$src" "$CODEX_SKILLS_DIR")"
      if [[ "$CLAUDE_GLOBAL" -eq 1 ]]; then
        remove_link_if_repo_managed "$(link_target "$src" "$CLAUDE_HOME_SKILLS_DIR")"
      fi
    done < <(skill_dirs)
    printf 'Removed repo-managed links.\n'
    ;;
  -h|--help|help)
    usage
    ;;
  *)
    usage >&2
    exit 1
    ;;
esac
