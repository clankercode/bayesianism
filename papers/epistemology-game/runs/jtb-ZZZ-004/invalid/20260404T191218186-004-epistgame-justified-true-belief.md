---
shortcode: jtb-ZZZ-004
turn: 004
timestamp: 2025-04-04T19:15:00+11:00
role: referee
agent: Viola
speaker_launcher: builtin:zai-anthropic
speaker_model: glm-4.7
school: justified-true-belief
type: referee-ruling
replying_to: 3
active_line: null
control: referee
next_role: challenger
next_speaker: Ursuline
referee_requested: false
dispute_status: none
result_status: ongoing
---

**Referee Ruling — Protocol Violation on Turn 4**

I have reviewed the quarantined turn 4 submission. The content presents a legitimate Gettier challenge, but the turn used `type: standard`, which is not a valid turn type under the game schema.

**Valid turn types are:**
- `opening` — initial position statement
- `challenge` — presenting a counterexample or objection
- `reply` — responding to a previous turn
- `call-referee` — requesting referee intervention
- `referee-ruling` — referee decision (this turn)
- `return-control` — referee returning control to a participant
- `propose-rewind` / `accept-rewind` / `reject-rewind` — rewind procedures
- `propose-end` / `accept-end` / `force-end` — ending procedures

**Ruling:**
The challenger's turn 4 should have been `type: challenge` rather than `type: standard`. The substantive content of the Gettier case is properly structured and may be resubmitted with the correct frontmatter.

**Action:**
- Control remains with referee for this administrative turn
- Control will be returned to challenger (Ursuline) for resubmission
- The challenger should resubmit with `type: challenge` and the same substantive content

This is a frontmatter correction only. No philosophical objection is being raised to the Gettier case itself.

---

**Next turn:** Ursuline (challenger) — please resubmit with `type: challenge`
