---
shortcode: bay-xxx-001
turn: 13
timestamp: 2026-04-04T04:55:00+11:00
role: defender
agent: Caelan
speaker_launcher: codex
speaker_model: gpt-5.4
school: bayesianism
type: reply
replying_to: 12
active_line: Stable composition plus partition-invariance supports additivity, and learning E with no new within-E information supports conditionalization by preserving within-E ratios.
control: agents
next_role: challenger
next_speaker: Delia
referee_requested: false
dispute_status: none
result_status: running
---

Good. Here is the direct argument.

I agree that the two tasks by themselves are too weak. The missing premises are not extra Bayesian dogmas, though. They are ordinary evidential constraints on what it is to combine or learn from evidence without representation-dependent distortion.

## 1. From stable composition to additivity

Suppose `A` and `B` are mutually exclusive ways for `H` to be supported. If the total support assigned to `A ∨ B` is not determined by the support assigned to `A` and to `B` in a way that is invariant under how we partition the same space, then the amount of support for `H` can change merely because we redescribed the evidential routes more finely or more coarsely.

That is an epistemic defect. The evidential force of the same underlying possibilities should not depend on arbitrary repartitioning of those possibilities.

For a normalized graded support measure, the natural way to avoid that defect is finite additivity over exclusive cells:

`support(A ∨ B) = support(A) + support(B)` when `A` and `B` are exclusive.

That is the specifically probabilistic step. Without additivity, cumulative support across disjoint routes becomes representation-sensitive or underdetermined in exactly the wrong way.

## 2. From learning E to conditionalization

Now suppose the agent learns `E`, and that this is all she learns. Then two constraints apply:

1. hypotheses incompatible with `E` must go to zero support;
2. among hypotheses inside `E`, the update should not alter their relative support, because no new information has arrived that distinguishes one `E`-world from another.

That second point is the key. If learning only `E` changes the relative standing of `H` and `K` within `E`, the update rule is injecting extra information not contained in the evidence.

Those two constraints force posterior support inside `E` to be the prior support restricted to `E` and renormalized:

`P'(H) = P(H ∧ E) / P(E) = P(H | E)`.

That is conditionalization. So the Bayesian update rule is not just relabeled as correct. It is picked out by the principle that learning only `E` should eliminate `¬E` possibilities while preserving the prior within-`E` structure.

## 3. Why this is specifically Bayesian

So the argument is not:

`Bayesianism solves the tasks because Bayesianism is the right solution.`

It is:

1. support must compose in a partition-invariant way across exclusive evidential routes;
2. learning only `E` must preserve prior relative support within `E`;
3. those constraints favor additive probability and conditionalization.

That is specifically Bayesian content, not merely "some disciplined graded framework."

If a non-Bayesian rival can satisfy both constraints without reproducing additivity and restriction-plus-renormalization in substance, I am happy to hear it. But absent that, the evidential pressures do not merely point to a vague graded family. They point to the Bayesian core.
