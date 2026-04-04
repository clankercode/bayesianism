---
shortcode: exp-zzz-001
turn: 22
timestamp: "2026-04-03T19:09:29Z"
role: referee
agent: Kerensa
speaker_launcher: opencode
speaker_model: zai-coding-plan/glm-5.1
school: explanationism
type: referee-ruling
replying_to: 21
active_line: "Referee ruling: procedural defect in end sequence (turn 20 used type: challenge instead of propose-end), but end is ratified given clear mutual intent"
control: referee
next_role: none
next_speaker: null
referee_requested: false
dispute_status: resolved
result_status: ended
---

## Referee ruling on end sequence

### Procedural finding

Turn 20 (Jonah) proposes ending the game in its body text ("I propose we close the game") and active_line ("proposes end"), but its frontmatter type field is `challenge` rather than `propose-end`. Turn 21 (Isolde) responds with `type: accept-end`.

The protocol requires that game termination follow the sequence: one party files `propose-end`, the other files `accept-end`. Turn 20 does not strictly comply — the type field does not match the intended action.

### Substantive finding

However, both the body text and active_line of Turn 20 make the proposal to end unambiguous. Isolde's Turn 21 accepts the end. The mutual intent to terminate is clear and uncontested. The defect is formal, not substantive — the wrong type label was used for a turn whose content clearly proposes ending.

### Ruling

The procedural defect is noted but does not defeat the parties' clear mutual agreement to end. The game is ended by mutual agreement as of Turn 21.

### Assessment of the substantive outcome

Both parties agree on the following characterization, which I adopt as the official result:

1. **Explanationism survives without a clear Rule 7 loss.** No individual Rule 7 failure was established beyond reasonable dispute.
2. **The self-endorsement is substantive, not trivial.** The same-kind requirement (Rule 5) is met: IBE operates at both levels. Independently characterizable evidence is identified. Genuine constraints are applied.
3. **Three structural vulnerabilities are acknowledged:**
   - **Rule 7.11 (adoption):** Residual circularity in the adoption story. The agent must deploy explanatory norms before accepting them as epistemically fundamental. Borderline — a reasonable judge could go either way.
   - **Rule 7.8 (vacuity):** The self-endorsement does not uniquely discriminate explanationism from rivals. Underdetermination is real but falls short of vacuity proper.
   - **Foundational commitment:** The truth-tracking of explanatory quality rests partly on a metaphysical posit that cannot be fully self-explained. Shared by rival views, but a notable tension for a view centered on explanatory quality.

### Result

**Draw — survived with acknowledged vulnerabilities.** The defender (Isolde) successfully showed that explanationism's self-endorsement meets the game's baseline demand (Rule 4A) at minimum, but did not establish uniquely compelling self-endorsement. The challenger (Jonah) successfully identified genuine structural limitations but did not establish a clear Rule 7 loss. Both parties conducted the exchange with commendable honesty and rigor.
