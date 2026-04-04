#!/usr/bin/env bash
set -euo pipefail

if [[ $# -ne 6 ]]; then
  echo "usage: $0 <school-slug> <run-label> <defender-name> <challenger-name> <first-role> <paper-root>" >&2
  exit 2
fi

school="$1"
run_label="$2"
defender_name="$3"
challenger_name="$4"
first_role="$5"
paper_root="$6"

run_dir="$paper_root/papers/epistemology-game/runs/$school/$run_label"
mkdir -p "$run_dir/defender/research" "$run_dir/defender/notes" "$run_dir/challenger/research" "$run_dir/challenger/notes"

cat > "$run_dir/RUN-CONFIG.md" <<EOF
# Run Config

- School: $school
- Run label: $run_label
- Defender: $defender_name
- Challenger: $challenger_name
- First role: $first_role
- Transcript pattern: <DDD>-epistgame-$school.md
- Transcript is append-only: yes
- Rewind requires acceptance: yes
- End requires mutual agreement: yes
EOF

cp "$paper_root/papers/epistemology-game/docs/game-rules-sketch.md" "$run_dir/RULES-SNAPSHOT.md"

cat > "$run_dir/defender/kb.md" <<EOF
# Defender KB

EOF

cat > "$run_dir/defender/sources.md" <<EOF
# Defender Sources

EOF

cat > "$run_dir/challenger/kb.md" <<EOF
# Challenger KB

EOF

cat > "$run_dir/challenger/sources.md" <<EOF
# Challenger Sources

EOF

echo "$run_dir"
