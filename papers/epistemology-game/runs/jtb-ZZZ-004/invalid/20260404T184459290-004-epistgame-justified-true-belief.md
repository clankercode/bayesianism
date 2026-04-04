---
shortcode: jtb-ZZZ-004
turn: 4
timestamp: 2026-04-04T18:45:00+11:00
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

**Referee Ruling on Turn Format**

Ursuline's attempted turn 4 was quarantined due to a frontmatter error: `type: standard` is not a valid turn type.

**Correct turn type sequence:**
- Turn 001: `type: opening` (defender Tobin)
- Turn 002: `type: challenge` (challenger Ursuline)
- Turn 003: `type: reply` (defender Tobin)
- Turn 004: `type: challenge` (challenger Ursuline)

Permissible turn types are: `opening`, `challenge`, `reply`, `call-referee`, `referee-ruling`, `return-control`, `propose-rewind`, `accept-rewind`, `reject-rewind`, `propose-end`, `accept-end`, `force-end`.

**No substantive issue** - the quarantined turn presented a classic Gettier case (Smith and Jones job interview). The challenge is valid and should be resubmitted with correct frontmatter (`type: challenge`).

**Control restored** to Ursuline (challenger). Please resubmit turn 4 with corrected frontmatter.

--- Viola
