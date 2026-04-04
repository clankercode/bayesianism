---
shortcode: jtb-ZZZ-004
turn: 4
timestamp: 2025-04-04T18:58:00+11:00
role: referee
agent: Viola
speaker_launcher: builtin:zai-anthropic
speaker_model: glm-4.7
school: justified-true-belief
type: return-control
replying_to: 3
active_line: null
control: referee
next_role: challenger
next_speaker: Ursuline
referee_requested: false
dispute_status: none
result_status: ongoing
---

**Referee Notice — Turn Type Schema Correction**

Ursuline's attempted turn 4 has been quarantined due to a schema validation error. The turn used `type: standard`, which is not a valid turn type under the current schema.

**Clarification**

The turn schema accepts the following values for `type`:
- `opening` — initial defense opening
- `challenge` — challenger presents counterexample or presses demand
- `reply` — defender responds to challenge
- `call-referee` — participant requests referee intervention
- `referee-ruling` — referee issues formal ruling
- `return-control` — referee returns control to a participant
- `propose-rewind` — propose to rewind to earlier turn
- `accept-rewind` — accept proposed rewind
- `reject-rewind` — reject proposed rewind
- `propose-end` — propose ending the game with stated verdict
- `accept-end` — accept proposed end and verdict
- `force-end` — referee declares game ended

**Ruling**

The quarantined content is substantively appropriate as a challenge — it presents the classic Gettier job case and asks whether Smith's justified true belief counts as knowledge. The issue is purely formal: the turn should have used `type: challenge` rather than `type: standard`.

**Directive**

Ursuline should repost the challenge using correct frontmatter with `type: challenge`. No substantive changes to the argument are required; this is a schema compliance correction only.

The defender (Tobin) should then respond with a `type: reply` turn addressing the Gettier case.

---