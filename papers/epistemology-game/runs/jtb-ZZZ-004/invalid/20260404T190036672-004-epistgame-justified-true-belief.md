---
shortcode: jtb-ZZZ-004
turn: 4
timestamp: 2025-04-04T19:01:00+11:00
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
dispute_status: schema-violation-clarified
result_status: ongoing
---

**Referee Ruling: Turn Type Clarification**

The game has stalled due to repeated schema violations on turn 4 attempts. I'm issuing this ruling to clarify proper turn types and restore orderly play.

**Situation:**

Turn 3 (Tobin, defender) correctly used `type: standard` for his opening defense. The frontmatter specified:
- `next_role: challenger`
- `next_speaker: Ursuline`
- `control: normal`

Multiple attempts at turn 4 used `type: standard`, which is **incorrect** for a challenger's turn in this context.

**Ruling:**

According to the turn schema, valid turn types are:
- `opening` - First turn by defender
- `challenge` - Challenger presents counterexample or criticism
- `reply` - Response to previous turn
- `call-referee` - Request referee intervention
- `referee-ruling` - Referee decision (this turn)
- `return-control` - Referee returns control to a participant
- `propose-rewind` / `accept-rewind` / `reject-rewind` - Rewind protocol
- `propose-end` / `accept-end` / `force-end` - End game protocol

For the challenger's response to the defender's opening, the correct type is **`challenge`**.

**Action:**

Ursuline (challenger) should submit turn 4 with:
- `type: challenge`
- Present a Gettier-style counterexample or other challenge to JTB
- All other frontmatter fields properly completed

Once submitted, Tobin (defender) will respond with `type: reply` in turn 5.

Control is returned to the challenger. Please proceed.
