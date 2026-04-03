#!/usr/bin/env bash
set -euo pipefail

if [[ $# -ne 8 ]]; then
  echo "usage: record_result.sh <run-dir> <status> <winner-role> <winner-name> <loser-role> <loser-name> <termination-reason> <final-turn>" >&2
  exit 2
fi

run_dir="$1"
status="$2"
winner_role="$3"
winner_name="$4"
loser_role="$5"
loser_name="$6"
termination_reason="$7"
final_turn="$8"

config="$run_dir/RUN-CONFIG.env"
[[ -f "$config" ]] || { echo "missing $config" >&2; exit 1; }
source "$config"

recorded_at="$(date -Iseconds)"
result_path="$run_dir/RESULT.json"
results_csv="/home/xertrov/src/bayesian-inconsistencies/papers/epistemology-game/runs/results.csv"
registry_csv="/home/xertrov/src/bayesian-inconsistencies/papers/epistemology-game/runs/registry.csv"
render_script="/home/xertrov/src/bayesian-inconsistencies/.claude/skills/epistemology-game-dialogue-runner/scripts/render_runs_index.sh"

cat > "$result_path" <<EOF
{
  "shortcode": "$SHORTCODE",
  "school": "$SCHOOL",
  "status": "$status",
  "winner_role": $( [[ "$winner_role" == "none" ]] && printf 'null' || printf '"%s"' "$winner_role" ),
  "winner_name": $( [[ "$winner_name" == "none" ]] && printf 'null' || printf '"%s"' "$winner_name" ),
  "loser_role": $( [[ "$loser_role" == "none" ]] && printf 'null' || printf '"%s"' "$loser_role" ),
  "loser_name": $( [[ "$loser_name" == "none" ]] && printf 'null' || printf '"%s"' "$loser_name" ),
  "termination_reason": "$termination_reason",
  "final_turn": $final_turn,
  "referee_involved": ${REFEREE_ENABLED:-false},
  "referee_name": $( [[ "${REFEREE_ENABLED:-false}" == "true" ]] && printf '"%s"' "$REFEREE_NAME" || printf 'null' ),
  "recorded_at": "$recorded_at"
}
EOF

tmp_results="$(mktemp)"
{
  head -n 1 "$results_csv"
  awk -F, -v sc="$SHORTCODE" 'NR > 1 && $1 != sc { print }' "$results_csv"
  printf '%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s\n' \
    "$SHORTCODE" "$SCHOOL" "$recorded_at" "$status" \
    "$winner_role" "$winner_name" "$loser_role" "$loser_name" \
    "$termination_reason" "$final_turn" "${REFEREE_ENABLED:-false}" "$REFEREE_NAME" "$result_path"
} > "$tmp_results"
mv "$tmp_results" "$results_csv"

tmp_registry="$(mktemp)"
awk -F, -v OFS=, -v sc="$SHORTCODE" -v st="$status" '
NR == 1 { print; next }
$1 == sc { $15 = st }
{ print }
' "$registry_csv" > "$tmp_registry"
mv "$tmp_registry" "$registry_csv"

"$render_script"
