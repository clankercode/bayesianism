#!/usr/bin/env bash
set -euo pipefail

if [[ $# -lt 2 || $# -gt 4 ]]; then
  echo "usage: launch_glm_selfplay_batch.sh <school> <count> [with-referee|no-referee] [notes]" >&2
  exit 2
fi

root="/home/xertrov/src/bayesian-inconsistencies"
create_script="$root/.claude/skills/epistemology-game-dialogue-runner/scripts/create_run.sh"
launch_script="$root/.claude/skills/epistemology-game-dialogue-runner/scripts/launch_run.sh"

school="$1"
count="$2"
ref_mode="${3:-with-referee}"
notes="${4:-glm self-play batch}"

for ((i = 1; i <= count; i++)); do
  cmd=(
    "$create_script"
    --school "$school"
    --defender-launcher opencode
    --defender-model zai-coding-plan/glm-5.1
    --challenger-launcher opencode
    --challenger-model zai-coding-plan/glm-5.1
    --notes "$notes #$i"
  )

  if [[ "$ref_mode" == "with-referee" ]]; then
    cmd+=(
      --referee-launcher opencode
      --referee-model zai-coding-plan/glm-5.1
    )
  fi

  run_dir="$("${cmd[@]}")"
  "$launch_script" "$run_dir"
  printf '%s\n' "$run_dir"
done
