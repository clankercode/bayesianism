#!/usr/bin/env bash
set -euo pipefail

runs_root="/home/xertrov/src/bayesian-inconsistencies/papers/epistemology-game/runs"
registry_csv="$runs_root/registry.csv"
results_csv="$runs_root/results.csv"
index_md="$runs_root/INDEX.md"

mkdir -p "$runs_root"

if [[ ! -f "$registry_csv" ]]; then
  cat > "$registry_csv" <<EOF
shortcode,school,started_at,run_dir,defender_name,defender_launcher,defender_model,challenger_name,challenger_launcher,challenger_model,referee_enabled,referee_name,referee_launcher,referee_model,status,notes
EOF
fi
if [[ ! -f "$results_csv" ]]; then
  cat > "$results_csv" <<EOF
shortcode,school,recorded_at,status,winner_role,winner_name,loser_role,loser_name,termination_reason,final_turn,referee_involved,referee_name,result_path
EOF
fi

{
  echo "# Runs Index"
  echo
  echo "| Shortcode | School | Defender | Challenger | Referee | Started | Status | Result | Directory |"
  echo "|---|---|---|---|---|---|---|---|---|"
  awk -F, '
    NR==FNR {
      if (NR > 1) {
        result[$1] = $4;
        winner[$1] = $6;
      }
      next
    }
    FNR > 1 {
      ref = ($11 == "true" ? $12 " (" $14 ")" : "none");
      res = ($1 in result ? result[$1] : "pending");
      if (($1 in winner) && winner[$1] != "" && winner[$1] != "none") {
        res = res " / winner: " winner[$1];
      }
      printf "| %s | %s | %s (%s) | %s (%s) | %s | %s | %s | %s | `%s` |\n", $1, $2, $5, $7, $8, $10, ref, $3, $15, res, $4;
    }
  ' "$results_csv" "$registry_csv"
} > "$index_md"
