#!/usr/bin/env bash

set -euo pipefail

REPO_ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
DEFAULT_TREE="$(find "$REPO_ROOT/debate-trees" -maxdepth 1 -type f -name '[0-9][0-9][0-9][0-9]-*.md' | sort | tail -n 1)"
OUTPUT_DIR="/tmp/bayesian-inconsistencies/debate-tree-previews"
OPEN_VIEWER=1
INPUT_PATH="${DEFAULT_TREE:-}"
OUTPUT_PATH=""
BROWSER_CMD="${BROWSER:-}"

usage() {
  cat <<'EOF'
Usage: scripts/show-debate-tree.sh [tree.md] [--output FILE] [--browser CMD] [--no-open]

Renders a debate tree markdown file to standalone HTML.

Defaults:
  tree.md      latest dated markdown file under debate-trees/
  output file  /tmp/bayesian-inconsistencies/debate-tree-previews/<tree>.html

Flags:
  --browser CMD  use a specific browser/opener command
  --no-open    render only; do not launch a viewer
EOF
}

while [[ $# -gt 0 ]]; do
  case "$1" in
    --no-open)
      OPEN_VIEWER=0
      shift
      ;;
    --output)
      OUTPUT_PATH="$2"
      shift 2
      ;;
    --browser)
      BROWSER_CMD="$2"
      shift 2
      ;;
    -h|--help)
      usage
      exit 0
      ;;
    *)
      INPUT_PATH="$1"
      shift
      ;;
  esac
done

if [[ -z "$INPUT_PATH" ]]; then
  echo "No debate tree markdown file found under debate-trees/." >&2
  exit 1
fi

if [[ -z "$OUTPUT_PATH" ]]; then
  mkdir -p "$OUTPUT_DIR"
  tree_name="$(basename "${INPUT_PATH%.md}")"
  OUTPUT_PATH="$OUTPUT_DIR/$tree_name.html"
fi

rendered_path="$(
  python3 "$REPO_ROOT/tools/render_debate_tree.py" \
    "$INPUT_PATH" \
    --output "$OUTPUT_PATH"
)"

file_uri="$(
  python3 -c 'import pathlib, sys; print(pathlib.Path(sys.argv[1]).resolve().as_uri())' "$rendered_path"
)"

open_with_browser() {
  local cmd="$1"

  case "$cmd" in
    brave|chromium)
      "$cmd" --new-window "$file_uri" >/dev/null 2>&1 &
      ;;
    xdg-open|gio)
      "$cmd" open "$rendered_path" >/dev/null 2>&1
      ;;
    open)
      open "$rendered_path" >/dev/null 2>&1
      ;;
    *)
      "$cmd" "$file_uri" >/dev/null 2>&1 &
      ;;
  esac
}

if [[ "$OPEN_VIEWER" -eq 1 ]]; then
  if [[ -n "$BROWSER_CMD" ]]; then
    open_with_browser "$BROWSER_CMD"
  elif command -v brave >/dev/null 2>&1; then
    open_with_browser brave
  elif command -v gio >/dev/null 2>&1; then
    open_with_browser gio
  elif command -v xdg-open >/dev/null 2>&1; then
    xdg-open "$rendered_path" >/dev/null 2>&1 &
  elif command -v open >/dev/null 2>&1; then
    open_with_browser open
  else
    echo "No desktop opener found; rendered file is at $rendered_path" >&2
  fi
fi

printf '%s\n' "$rendered_path"
