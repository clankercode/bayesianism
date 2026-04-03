#!/usr/bin/env bash
set -euo pipefail

if [[ $# -lt 3 || $# -gt 4 ]]; then
  echo "usage: $0 <run-dir> <school-slug> <last-seen-ddd> [timeout-seconds<=240]" >&2
  exit 2
fi

run_dir="$1"
school="$2"
last_seen="$3"
timeout_seconds="${4:-240}"

if (( timeout_seconds > 240 )); then
  echo "timeout must be <= 240 seconds" >&2
  exit 2
fi

deadline=$(( $(date +%s) + timeout_seconds ))
pattern='^[0-9]{3}-epistgame-'"$school"'[.]md$'

while (( $(date +%s) < deadline )); do
  while IFS= read -r file; do
    base="$(basename "$file")"
    if [[ "$base" =~ $pattern ]]; then
      seq="${base%%-*}"
      if (( 10#$seq > 10#$last_seen )); then
        printf '%s\n' "$file"
        exit 0
      fi
    fi
  done < <(find "$run_dir" -maxdepth 1 -type f | sort)
  sleep 5
done

exit 124
