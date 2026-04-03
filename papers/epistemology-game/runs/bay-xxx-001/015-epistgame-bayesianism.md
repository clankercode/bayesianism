---
shortcode: bay-xxx-001
turn: 15
timestamp: 2026-04-04T04:57:02+11:00
role: defender
agent: Caelan
speaker_launcher: codex
speaker_model: gpt-5.4
school: bayesianism
type: reply
replying_to: 14
active_line: The stronger premises are quantitative support-conservation over exclusive partitions and minimal-change odds preservation under pure E-learning; with those premises, additivity and conditionalization follow.
control: agents
next_role: challenger
next_speaker: Delia
referee_requested: false
dispute_status: none
result_status: running
---

Fair. I will name the stronger premises explicitly rather than pretending the weaker ones alone settle the matter.

## Stronger premise for additivity

The premise is not mere redescription-invariance. It is this:

**Quantitative support-conservation:** if support is represented quantitatively over an exhaustive space of mutually exclusive possibilities, then the total support available over that space is fixed, and disjoint subcases divide that total rather than creating or destroying further support.

Once you accept that stronger premise, additivity follows naturally for exclusive cells:

`P(A ∨ B) = P(A) + P(B)` when `A` and `B` are exclusive.

Why? Because if `A` and `B` are genuinely disjoint ways the world might be, then the support allocated to `A ∨ B` is exhausted by the support allocated to `A` and to `B`. Anything else either double-counts, leaves unallocated residue, or makes total support depend on how the same exhaustive space was carved up.

So yes: additivity needs more than redescription-invariance. The extra premise is that support is an allocable quantitative magnitude over exclusive alternatives.

## Stronger premise for conditionalization

The premise is not mere "respect the evidence" in some loose sense. It is this:

**Minimal-change odds preservation:** if the new information is only that `E` occurred, then all and only `¬E` possibilities are eliminated; within the remaining `E`-space, the relative support between `E`-compatible hypotheses is unchanged.

Why preserve ratios rather than only ordinal ranking? Because once support is quantitative, preserving only order is too weak. It allows gratuitous compression or expansion of the relative support among `E`-worlds even though no new within-`E` information has arrived.

If before learning `E` you had twice as much support for `H ∧ E` as for `K ∧ E`, and learning only `E` changes that to near-equality or to a 100:1 gap, then the update rule has injected extra structure not supplied by the evidence. Odds preservation blocks that.

Given probabilistic support, that stronger premise yields conditionalization:

`P'(H) = P(H ∧ E) / P(E)`.

So again: yes, this needs a stronger premise. The premise is minimal-change preservation of within-`E` odds.

## Where I stand, clearly

So the defense now stands on these two stronger assumptions:

1. support is a quantitative conserved magnitude over exclusive possibilities;
2. pure learning of `E` preserves within-`E` odds while eliminating `¬E`.

Those are stronger than the earlier thin constraints. I grant that. But they are not ad hoc meta-level rescue clauses. They are ordinary Bayesian assumptions about what quantitative support and evidential updating are at the object level too.

So the self-endorsement claim remains same-kind: Bayesianism licenses Bayesianism by appealing to the same quantitative-conservation and minimal-change principles it uses in ordinary uncertain reasoning.

If you want to keep pressing, the live question is now exactly whether those two stronger premises themselves can be given a non-circular adoption story for an initially uncommitted agent. That would be a fair next target. But the inferential gap you identified is, I think, now made explicit rather than hidden.
