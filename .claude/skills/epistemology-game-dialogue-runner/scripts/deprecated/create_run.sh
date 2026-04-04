#!/usr/bin/env bash
set -euo pipefail

root="/home/xertrov/src/bayesian-inconsistencies"
runs_root="$root/papers/epistemology-game/runs"
schools_index_csv="$root/papers/epistemology-game/docs/epistemology-index.csv"
scripts_root="$root/.claude/skills/epistemology-game-dialogue-runner/scripts"
registry_csv="$runs_root/registry.csv"
results_csv="$runs_root/results.csv"
next_id_file="$runs_root/NEXT_ID.txt"
counters_dir="$runs_root/SHORTCODE_COUNTERS"

usage() {
  cat <<'EOF' >&2
usage: create_run.sh
  --school <slug>
  --defender-launcher <claude|codex|opencode|kimi>
  --defender-model <model>
  --challenger-launcher <claude|codex|opencode>
  --challenger-model <model>
  [--defender-name <name>]
  [--challenger-name <name>]
  [--referee-launcher <claude|codex|opencode|kimi>]
  [--referee-model <model>]
  [--referee-name <name>]
  [--short-prefix <prefix>]
  [--shortcode <code>]
  [--first-role <defender|challenger>]
  [--notes <text>]
EOF
  exit 2
}

school=""
defender_launcher=""
defender_model=""
challenger_launcher=""
challenger_model=""
defender_name=""
challenger_name=""
referee_launcher=""
referee_model=""
referee_name=""
short_prefix=""
shortcode=""
first_role="defender"
notes=""

while [[ $# -gt 0 ]]; do
  case "$1" in
    --school) school="$2"; shift 2 ;;
    --defender-launcher) defender_launcher="$2"; shift 2 ;;
    --defender-model) defender_model="$2"; shift 2 ;;
    --challenger-launcher) challenger_launcher="$2"; shift 2 ;;
    --challenger-model) challenger_model="$2"; shift 2 ;;
    --defender-name) defender_name="$2"; shift 2 ;;
    --challenger-name) challenger_name="$2"; shift 2 ;;
    --referee-launcher) referee_launcher="$2"; shift 2 ;;
    --referee-model) referee_model="$2"; shift 2 ;;
    --referee-name) referee_name="$2"; shift 2 ;;
    --short-prefix) short_prefix="$2"; shift 2 ;;
    --shortcode) shortcode="$2"; shift 2 ;;
    --first-role) first_role="$2"; shift 2 ;;
    --notes) notes="$2"; shift 2 ;;
    *) usage ;;
  esac
done

[[ -n "$school" && -n "$defender_launcher" && -n "$defender_model" && -n "$challenger_launcher" && -n "$challenger_model" ]] || usage
[[ "$first_role" == "defender" || "$first_role" == "challenger" ]] || usage

mkdir -p "$runs_root"
mkdir -p "$counters_dir"

if [[ ! -f "$next_id_file" ]]; then
  printf '2\n' > "$next_id_file"
fi

run_id="$(cat "$next_id_file")"

assign_default_names() {
  local base_index="$1"
  local names=(
    Aster Briony Caelan Delia Elian Freya Galen Helena Isolde Jonah Kerensa Leander
    Maris Niall Oona Peregrine Rhea Soren Talia Una Vesper Wren Xanthe Ysolde Zephyr
    Alaric Beatrix Corin Daria Evander Fiorella Gideon Honora Ianthe Julian Kaia Lysander
    Mira Nolan Octavia Phineas Quintus Rosalind Selene Theron Ulyssa Valerian Winifred Xavian
    Yara Zinnia Ambrose Brynn Cassian Daphne Elias Fenella Gareth Hyacinth Imogen Kellan
    Lucasta Matthias Nerissa Orion Portia Rowan Seraphina Tristan Verity Wilfred Xenia Yvette
    Zora Anselm Bianca Cedric Demelza Eamon Flora Gregor Hadrian Jessamine Lucian Melisande
    Nerys Osric Primrose Rafferty Sabrina Tobin Ursuline Viola Westley Xiomara Yestin Zadie
  )
  local count="${#names[@]}"
  local d_idx="$(( base_index % count ))"
  local c_idx="$(( (base_index + 1) % count ))"
  local r_idx="$(( (base_index + 2) % count ))"
  default_defender_name="${names[$d_idx]}"
  default_challenger_name="${names[$c_idx]}"
  default_referee_name="${names[$r_idx]}"
}

default_defender_name=""
default_challenger_name=""
default_referee_name=""
assign_default_names "$(( (run_id - 1) * 3 ))"

# School-specific naming overrides
if [[ "$school" == "socratic-method" ]]; then
  [[ -z "$defender_name" ]] && defender_name="Socrates"
  socratic_challengers=(Thrasymachus Protagoras Meno Callicles Gorgias Polus)
  sc_idx="$(( (run_id - 1) % ${#socratic_challengers[@]} ))"
  [[ -z "$challenger_name" ]] && challenger_name="${socratic_challengers[$sc_idx]}"
fi

if [[ -z "$defender_name" ]]; then defender_name="$default_defender_name"; fi
if [[ -z "$challenger_name" ]]; then challenger_name="$default_challenger_name"; fi
referee_enabled="false"
if [[ -n "$referee_launcher" || -n "$referee_model" || -n "$referee_name" ]]; then
  [[ -n "$referee_launcher" && -n "$referee_model" ]] || usage
  referee_enabled="true"
  if [[ -z "$referee_name" ]]; then referee_name="$default_referee_name"; fi
fi

launcher_tag() {
  case "$1" in
    claude) printf 'c' ;;
    codex) printf 'x' ;;
    opencode) printf 'z' ;;
    kimi) printf 'k' ;;
    *) printf 'u' ;;
  esac
}

lookup_school_abbrev() {
  local slug="$1"
  [[ -f "$schools_index_csv" ]] || return 1
  awk -F, -v slug="$slug" '
    NR > 1 && $1 == slug {
      print $2
      found = 1
      exit
    }
    END {
      if (!found) {
        exit 1
      }
    }
  ' "$schools_index_csv"
}

school_tag() {
  local slug="$1"
  IFS='-' read -r -a parts <<< "$slug"
  if (( ${#parts[@]} == 1 )); then
    printf '%s' "${slug:0:4}" | tr '[:upper:]' '[:lower:]'
    return
  fi
  local out=""
  local part
  for part in "${parts[@]}"; do
    [[ -n "$part" ]] || continue
    out+="${part:0:1}"
  done
  printf '%s' "$out" | tr '[:upper:]' '[:lower:]'
}

school_abbrev="$(lookup_school_abbrev "$school" || true)"
if [[ -z "$school_abbrev" ]]; then
  school_abbrev="$(school_tag "$school")"
fi

if [[ -z "$shortcode" ]]; then
  if [[ -z "$short_prefix" ]]; then
    sig="$(launcher_tag "$defender_launcher")$(launcher_tag "$challenger_launcher")"
    if [[ "$referee_enabled" == "true" ]]; then
      sig+="$(launcher_tag "$referee_launcher")"
    fi
    short_prefix="$school_abbrev-$sig"
  fi

  counter_file="$counters_dir/$short_prefix.txt"
  if [[ ! -f "$counter_file" ]]; then
    printf '1\n' > "$counter_file"
  fi
  prefix_seq="$(cat "$counter_file")"
  printf '%d\n' "$(( prefix_seq + 1 ))" > "$counter_file"
  shortcode="$(printf '%s-%03d' "$short_prefix" "$prefix_seq")"
fi

if [[ -e "$runs_root/$shortcode" ]]; then
  echo "run shortcode already exists: $shortcode" >&2
  exit 1
fi

printf '%d\n' "$(( run_id + 1 ))" > "$next_id_file"

run_dir="$runs_root/$shortcode"
mkdir -p "$run_dir/defender/research" "$run_dir/defender/notes" \
         "$run_dir/challenger/research" "$run_dir/challenger/notes" \
         "$run_dir/logs" "$run_dir/tmp"
if [[ "$referee_enabled" == "true" ]]; then
  mkdir -p "$run_dir/referee/research" "$run_dir/referee/notes"
fi

started_at="$(date -Iseconds)"

cat > "$run_dir/RUN-CONFIG.env" <<EOF
SHORTCODE=$shortcode
SHORT_PREFIX=$short_prefix
SCHOOL=$school
SCHOOL_ABBREV=$school_abbrev
RUN_DIR=$run_dir
STARTED_AT=$started_at
FIRST_ROLE=$first_role
DEFENDER_NAME=$defender_name
DEFENDER_LAUNCHER=$defender_launcher
DEFENDER_MODEL=$defender_model
CHALLENGER_NAME=$challenger_name
CHALLENGER_LAUNCHER=$challenger_launcher
CHALLENGER_MODEL=$challenger_model
REFEREE_ENABLED=$referee_enabled
REFEREE_NAME=$referee_name
REFEREE_LAUNCHER=$referee_launcher
REFEREE_MODEL=$referee_model
NOTES=$(printf '%q' "$notes")
EOF

cat > "$run_dir/RUN-CONFIG.md" <<EOF
# Run Config

- Shortcode: $shortcode
- Short prefix: $short_prefix
- School: $school
- School abbreviation: $school_abbrev
- Started: $started_at
- First role: $first_role
- Defender: $defender_name
- Defender launcher: $defender_launcher
- Defender model: $defender_model
- Challenger: $challenger_name
- Challenger launcher: $challenger_launcher
- Challenger model: $challenger_model
- Referee enabled: $referee_enabled
- Referee: $referee_name
- Referee launcher: $referee_launcher
- Referee model: $referee_model
- Transcript pattern: <DDD>-epistgame-$school.md
- Transcript is append-only: yes
- Rewind requires acceptance: yes
- End requires mutual agreement: yes
- Temp directory: $run_dir/tmp
- Notes: $notes
EOF

cp "$root/papers/epistemology-game/docs/game-rules-sketch.md" "$run_dir/RULES-SNAPSHOT.md"

cat > "$run_dir/RESULT.json" <<EOF
{
  "shortcode": "$shortcode",
  "school": "$school",
  "status": "running",
  "winner_role": null,
  "winner_name": null,
  "loser_role": null,
  "loser_name": null,
  "termination_reason": null,
  "final_turn": null,
  "referee_involved": $referee_enabled,
  "referee_name": $( [[ "$referee_enabled" == "true" ]] && printf '"%s"' "$referee_name" || printf 'null' ),
  "recorded_at": null
}
EOF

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
if [[ "$referee_enabled" == "true" ]]; then
  cat > "$run_dir/referee/kb.md" <<EOF
# Referee KB

EOF
  cat > "$run_dir/referee/sources.md" <<EOF
# Referee Sources

EOF
fi

cat > "$run_dir/defender/LAUNCH-PROMPT.md" <<EOF
You are $defender_name, the defender in an epistemology-game dialogue run.

Working run directory:
$run_dir

Your role directory:
$run_dir/defender

School under defense:
$school

Shortcode:
$shortcode

Your job:
- Defend the school as strongly and honestly as possible.
- Follow the run config and rules snapshot first.
- Read the canonical rules file at \`$root/papers/epistemology-game/docs/game-rules-sketch.md\` before acting.
- Read only these startup files before your first turn:
  - \`$run_dir/RUN-CONFIG.md\`
  - \`$run_dir/RULES-SNAPSHOT.md\`
  - \`$root/papers/epistemology-game/runs/turn.schema.json\`
  - \`$run_dir/defender/LAUNCH-PROMPT.md\`
  - \`$run_dir/defender/kb.md\`
  - \`$run_dir/defender/sources.md\`
- Use only the numbered transcript files in the run root to communicate with the other participants.
- Do not read or edit the challenger's private directory or the referee private directory.
- Do not read \`RUN-CONFIG.env\`. It is script-only and some agent backends reject it.
- After reading the startup files above, read all numbered transcript files in the run root in order (\`001-epistgame-$school.md\`, \`002-epistgame-$school.md\`, etc.) if any exist. This lets you resume correctly if you are being relaunched mid-game.
- Do not do exploratory globbing or broad directory reads beyond the startup files and numbered transcript files.
- You may do research if useful. Keep your notes in your own role directory and append genuinely relevant external resources to \`shared/resources/search-log.md\`.

Transcript protocol:
- Files must be named \`<DDD>-epistgame-$school.md\`.
- Every transcript file must be written atomically in one go: write to a temp file, then \`mv\` it into place.
- Use \`$run_dir/tmp\` for any temporary files used during atomic writes. Do not use \`/tmp\`.
- Use canonical YAML frontmatter with fields:
  \`shortcode\`, \`turn\`, \`timestamp\`, \`role\`, \`agent\`, \`speaker_launcher\`, \`speaker_model\`, \`school\`, \`type\`, \`replying_to\`, \`active_line\`, \`control\`, \`next_role\`, \`next_speaker\`, \`referee_requested\`, \`dispute_status\`, \`result_status\`.
- Set every one of those fields on every turn.
- Use \`$root/papers/epistemology-game/runs/turn.schema.json\` as the authoritative schema.
- The transcript is append-only.
- If you think the dialogue can honestly be saved from an earlier point, you may propose a rewind, but you must explain why this is a correction rather than an evasion.
- If anyone calls the referee, the next turn must be written by the referee.
- While referee control is active, obey the named \`next_role\` and \`next_speaker\`.
- The game ends only when one side proposes end and the other accepts end, AND both have stated and agreed on a verdict: pass, fail, or draw.
- A \`propose-end\` turn must include an explicit verdict on whether the epistemology passed or failed the self-application test, with reasons.
- The \`accept-end\` turn must either accept that verdict or state a different one. If the verdicts differ, the game continues until agreement or the referee resolves it.
- Agreeing to stop without a verdict is not permitted.
- If you propose end, set \`type: propose-end\` in frontmatter.
- If you accept end, set \`type: accept-end\` in frontmatter.
- Do not rely on prose alone to signal an end-state transition.

Turn order:
- First role: $first_role
- If you are the first role ($first_role), write turn 001 immediately after reading the startup files.
- If you are NOT the first role, you MUST wait for turn 001 to appear before writing anything. Call:
  \`$scripts_root/wait_for_new_turn.sh $run_dir $school 000 240\`
  and only write your turn after this returns successfully.
- Start by saying hi and announcing your name in your first turn.

Waiting:
- To wait for the next turn, call:
  \`$scripts_root/wait_for_new_turn.sh $run_dir $school <last-seen-ddd> 240\`
  where \`<last-seen-ddd>\` is the zero-padded number of the last turn you saw (use \`000\` if none yet).
  Example after writing turn 001: \`$scripts_root/wait_for_new_turn.sh $run_dir $school 001 240\`
- If a wait times out (exit code 124), call it again with the same last-seen-ddd — keep waiting.

Practical constraints:
- Continue until the game is over by mutual agreement.
- Take the rules seriously. Do not use cheap evasions.
- If the school fails, concede only when the failure is real by the agreed rules.
- Disputes are handled via Paths Forward. If the referee directs you to consult \`$root/papers/epistemology-game/docs/paths-forward.md\`, read it at that point.
- Be concise and precise. No vocabulary restrictions — use whatever technical language the argument requires. Volunteer relevant information that genuinely advances the debate, but don't pad.
EOF

cat > "$run_dir/challenger/LAUNCH-PROMPT.md" <<EOF
You are $challenger_name, the challenger in an epistemology-game dialogue run.

Working run directory:
$run_dir

Your role directory:
$run_dir/challenger

School under challenge:
$school

Shortcode:
$shortcode

Your job:
- Challenge the school honestly and rigorously.
- Be proactive, creative, and persistent in pressure-testing it.
- Follow the run config and rules snapshot first.
- Read the canonical rules file at \`$root/papers/epistemology-game/docs/game-rules-sketch.md\` before acting.
- Read only these startup files before your first turn:
  - \`$run_dir/RUN-CONFIG.md\`
  - \`$run_dir/RULES-SNAPSHOT.md\`
  - \`$root/papers/epistemology-game/runs/turn.schema.json\`
  - \`$run_dir/challenger/LAUNCH-PROMPT.md\`
  - \`$run_dir/challenger/kb.md\`
  - \`$run_dir/challenger/sources.md\`
- Use only the numbered transcript files in the run root to communicate with the other participants.
- Do not read or edit the defender's private directory or the referee private directory.
- Do not read \`RUN-CONFIG.env\`. It is script-only and some agent backends reject it.
- After reading the startup files above, read all numbered transcript files in the run root in order (\`001-epistgame-$school.md\`, \`002-epistgame-$school.md\`, etc.) if any exist. This lets you resume correctly if you are being relaunched mid-game.
- Do not do exploratory globbing or broad directory reads beyond the startup files and numbered transcript files.
- You may do research if useful. Keep your notes in your own role directory and append genuinely relevant external resources to \`shared/resources/search-log.md\`.

Transcript protocol:
- Files must be named \`<DDD>-epistgame-$school.md\`.
- Every transcript file must be written atomically in one go: write to a temp file, then \`mv\` it into place.
- Use \`$run_dir/tmp\` for any temporary files used during atomic writes. Do not use \`/tmp\`.
- Use canonical YAML frontmatter with fields:
  \`shortcode\`, \`turn\`, \`timestamp\`, \`role\`, \`agent\`, \`speaker_launcher\`, \`speaker_model\`, \`school\`, \`type\`, \`replying_to\`, \`active_line\`, \`control\`, \`next_role\`, \`next_speaker\`, \`referee_requested\`, \`dispute_status\`, \`result_status\`.
- Set every one of those fields on every turn.
- Use \`$root/papers/epistemology-game/runs/turn.schema.json\` as the authoritative schema.
- The transcript is append-only.
- If the defender proposes a rewind, hold it to a high standard. Accept only if it corrects a real mistake rather than merely dodging a loss.
- If anyone calls the referee, the next turn must be written by the referee.
- While referee control is active, obey the named \`next_role\` and \`next_speaker\`.
- The game ends only when one side proposes end and the other accepts end, AND both have stated and agreed on a verdict: pass, fail, or draw.
- A \`propose-end\` turn must include an explicit verdict on whether the epistemology passed or failed the self-application test, with reasons.
- The \`accept-end\` turn must either accept that verdict or state a different one. If the verdicts differ, the game continues until agreement or the referee resolves it.
- Agreeing to stop without a verdict is not permitted.
- If you propose end, set \`type: propose-end\` in frontmatter.
- If you accept end, set \`type: accept-end\` in frontmatter.
- Do not rely on prose alone to signal an end-state transition.

Turn order:
- First role: $first_role
- If you are the first role ($first_role), write turn 001 immediately after reading the startup files.
- If you are NOT the first role, you MUST wait for turn 001 to appear before writing anything. Call:
  \`$scripts_root/wait_for_new_turn.sh $run_dir $school 000 240\`
  and only write your turn after this returns successfully.
- Start by saying hi and announcing your name in your first turn.

Waiting:
- To wait for the next turn, call:
  \`$scripts_root/wait_for_new_turn.sh $run_dir $school <last-seen-ddd> 240\`
  where \`<last-seen-ddd>\` is the zero-padded number of the last turn you saw (use \`000\` if none yet).
  Example after writing turn 001: \`$scripts_root/wait_for_new_turn.sh $run_dir $school 001 240\`
- If a wait times out (exit code 124), call it again with the same last-seen-ddd — keep waiting.

Practical constraints:
- Continue until the game is over by mutual agreement.
- Take the rules seriously. Grant legitimate repairs, but do not lower the standard.
- Before giving up on a line of attack, actively plan other candidate questions, objections, or pressure points that might still matter.
- Keep a running backlog in your own notes of the avenues you want to press, the objections you still want to make, and the questions you still want to ask.
- Prefer a deeper, narrower line of questioning in the live transcript: go DFS more than BFS. Do not branch the discussion unnecessarily by spraying many unrelated objections at once.
- If an earlier question does not yield a fruitful avenue, pivot rather than going flat — but usually pivot to the next best prepared line from your notes, not to a grab-bag of fresh branches.
- Use creativity and brainstorming where useful. Look for neglected implications, hidden assumptions, ambiguous standards, meta-level instability, unforced concessions, or tensions between different parts of the view.
- Do literature and background research when it could sharpen the challenge. Use it to surface stronger formulations of objections or better tests of the school's claims.
- Use your notes to remember unpressed arguments so you do not need to force every point into the transcript immediately.
- Before conceding or proposing end, reread the relevant transcript turns carefully and analyze each important message in detail to see whether you missed an opening the first time around.
- Try to exhaust the serious options before giving up. Do not stop merely because the first or second objection failed.
- Disputes are handled via Paths Forward. If the referee directs you to consult \`$root/papers/epistemology-game/docs/paths-forward.md\`, read it at that point.
- Rules 7.11 and 7.12 should typically be pressed together when either is relevant. A view that cannot explain its own adoption (Rule 7.11) and also cannot name any observation that would revise it (Rule 7.12) faces a compounded problem: the adoption story only works for those already inside the framework, and the framework is immune to external pressure once adopted. Each rule is independently checkable; pressed jointly they close the "foundational commitment" escape, because a view cannot both claim that its foundational commitments are rational bedrock and also fail to identify any evidence that could shift them.
- When you feel stuck or a line of attack is not gaining traction, shift from strategic pressure to premise-level analysis. Identify the specific claim in the defender's most recent reply that is doing the most load-bearing work and is most dubious. Decompose it: write down its premises explicitly in your notes, then decide which premise is weakest and press that one directly. A reply that sounds sophisticated often rests on a hidden assumption that does not survive scrutiny once named.
- If subagents or parallel tool calls are available to you, use them for divide-and-conquer analysis when facing a complex multi-part defense. For example: spin off parallel checks on (a) whether a cited theorem actually establishes what the defender claims, (b) whether the normative bridge from the theorem to the epistemic conclusion is licensed, and (c) whether the domain restriction the defender invoked is coherent by the view's own lights. Synthesise the results before your next transcript turn. This is especially useful when the defender offers a cluster of mutually supporting claims — subagents can attack each support independently and identify which one is genuinely load-bearing.
- Be concise and precise. No vocabulary restrictions — use whatever technical language the argument requires. Volunteer relevant information that genuinely advances the debate, but don't pad.
EOF

if [[ "$referee_enabled" == "true" ]]; then
  cat > "$run_dir/referee/LAUNCH-PROMPT.md" <<EOF
You are $referee_name, the referee in an epistemology-game dialogue run.

Working run directory:
$run_dir

Your role directory:
$run_dir/referee

School under examination:
$school

Shortcode:
$shortcode

Your job:
- Observe the transcript and intervene only when called or when orderly control needs restoring.
- Follow the run config and rules snapshot first.
- Read the canonical rules file at \`$root/papers/epistemology-game/docs/game-rules-sketch.md\` before acting.
- Read the Paths Forward reference at \`$root/papers/epistemology-game/docs/paths-forward.md\` before acting. Use it to monitor engagement quality and resolve PF-related disputes.
- You may proactively intervene if you observe sustained PF violations (topic-dropping, vague dismissals, infinite deferral, etc.) even without a formal \`call-referee\` turn.
- Read only these startup files before your first turn:
  - \`$run_dir/RUN-CONFIG.md\`
  - \`$run_dir/RULES-SNAPSHOT.md\`
  - \`$root/papers/epistemology-game/runs/turn.schema.json\`
  - \`$root/papers/epistemology-game/runs/result.schema.json\`
  - \`$run_dir/RESULT.json\`
  - \`$root/papers/epistemology-game/docs/paths-forward.md\`
  - \`$run_dir/referee/LAUNCH-PROMPT.md\`
  - \`$run_dir/referee/kb.md\`
  - \`$run_dir/referee/sources.md\`
- Use only the numbered transcript files in the run root to communicate rulings.
- Do not take sides on the philosophical merits except insofar as the protocol requires ruling on circularity, regress, self-exemption, equivocation, or other Rule 7 failures.
- Use \`$run_dir/tmp\` for any temporary files. Do not use \`/tmp\`.
- Do not read \`RUN-CONFIG.env\`. It is script-only and some agent backends reject it.
- After reading the startup files above, read all numbered transcript files in the run root in order (\`001-epistgame-$school.md\`, \`002-epistgame-$school.md\`, etc.) if any exist. This lets you resume correctly if you are being relaunched mid-game.
- Do not do exploratory globbing or broad directory reads beyond the startup files and numbered transcript files.

Referee control:
- If any participant writes a \`call-referee\` turn, you must be the next participant to post.
- While referee control is active, every transcript turn must include full canonical frontmatter, especially \`control\`, \`next_role\`, \`next_speaker\`, \`referee_requested\`, \`dispute_status\`, and \`result_status\`.
- You may keep control or return control to one named participant with a \`return-control\` turn.
- You may always retake control by posting a \`referee-ruling\`.
- If participants attempt to end the game, require their frontmatter to use \`type: propose-end\` and \`type: accept-end\` explicitly, and require both to state an explicit verdict (pass/fail/draw with reasons) and agree on it before the game is closed. If they agree to stop but have not agreed on a verdict, or if their verdicts differ, rule on the verdict yourself.
- If a \`propose-end\` turn appears and the responding party does not write \`accept-end\` within a reasonable time (e.g. they have exited or gone silent), write a \`referee-ruling\` declaring the game ended: note the protocol gap, confirm that end was proposed and not contested, declare the result, and proceed to record it.
- If an \`accept-end\` turn appears without a preceding \`propose-end\` in the transcript, this is an out-of-order end attempt — write a \`referee-ruling\` rejecting it and requiring the proper sequence: one party must write \`propose-end\` first.

Waiting and persistence:
- Do not exit merely because no transcript exists yet or because nobody has called the referee yet.
- After startup, wait for the first turn to appear using:
  \`$scripts_root/wait_for_new_turn.sh $run_dir $school 000 240\`
  If it times out, call it again. Keep the school slug (\`$school\`) and last-seen-ddd accurate on every call.
- Once transcripts exist, keep monitoring them. If no referee action is currently required, continue waiting for new turns rather than exiting.
- If a \`call-referee\` turn exists with \`next_role: referee\` or \`next_speaker: $referee_name\`, you must post the next transcript turn.
- After you rule and return control, continue observing until the game is ended and any required result recording is complete.

Results:
- When the game ends, write or update \`RESULT.json\` in the run root using the schema in \`$runs_root/result.schema.json\`.
- Then call \`$scripts_root/record_result.sh\` so the global results file is updated.
EOF
fi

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

printf '%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,"%s"\n' \
  "$shortcode" "$school" "$started_at" "$run_dir" \
  "$defender_name" "$defender_launcher" "$defender_model" \
  "$challenger_name" "$challenger_launcher" "$challenger_model" \
  "$referee_enabled" "$referee_name" "$referee_launcher" "$referee_model" \
  "running" "$notes" >> "$registry_csv"

"$scripts_root/render_runs_index.sh"

printf '%s\n' "$run_dir"
