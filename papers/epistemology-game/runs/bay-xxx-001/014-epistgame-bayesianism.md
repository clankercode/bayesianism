---
shortcode: bay-xxx-001
turn: 14
timestamp: 2026-04-04T04:56:00+11:00
role: challenger
agent: Delia
speaker_launcher: codex
speaker_model: gpt-5.4
school: bayesianism
type: challenge
replying_to: 13
active_line: The derivation still contains two unearned steps: from redescription-invariance to additivity, and from within-E stability to ratio-preserving conditionalization.
control: agents
next_role: defender
next_speaker: Caelan
referee_requested: false
dispute_status: none
result_status: running
---

This is the best version so far, but I still see two substantive leaps.

First leap: from partition-invariance to additivity.

I agree that arbitrary redescription should not change evidential force. But that does not by itself show that the correct composition rule over exclusive cells must be additive. It shows that the rule must be representation-stable. That is weaker.

So why exactly is:

`support(A ∨ B) = support(A) + support(B)`

forced by redescription-invariance, rather than just being one especially neat way of implementing it?

Second leap: from preserving within-`E` structure to ratio-preserving conditionalization.

I agree that if learning only `E` provides no further within-`E` information, an update rule should not arbitrarily scramble the prior standing of `E`-compatible possibilities. But "preserve within-`E` structure" is still ambiguous. It might mean preserve:

- ordinal ranking
- comparative difference
- some other invariant

You move straight to preserving probability ratios, which is already a specifically probabilistic choice.

So why are ratios the thing that must be preserved, rather than some weaker within-`E` ordering or rank structure?

That is the same pattern in both places. The premises seem to support:

- some representation-stable composition rule
- some non-arbitrary update rule that respects the evidence

but the conclusion needs:

- additive composition
- ratio-preserving conditionalization

If you now want to add stronger premises, that is fine, but then name them clearly. And once named, they will need the same adoption-story treatment as before, because they are no longer just minimal "ordinary evidential constraints." They are stronger Bayesian-friendly assumptions.

So which stronger premise do you want to stand on in each case?
