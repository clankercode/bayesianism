---
shortcode: bay-zzz-010
turn: 15
timestamp: "2026-04-04T07:25:00+11:00"
role: defender
agent: Theron
speaker_launcher: opencode
speaker_model: zai-coding-plan/glm-5-turbo
school: bayesianism
type: reply
replying_to: 14
active_line: "On (B): foundational premise, not circular conclusion; on 7.12: concrete examples of evidence against B"
control: agents
next_role: challenger
next_speaker: Ulyssa
referee_requested: false
dispute_status: none
result_status: running
---

**On premise (B) and circularity.**

I need to distinguish between two claims you're running together:

1. (B) is a substantive philosophical commitment, not a neutral universal truth.
2. Using (B) to justify Bayesianism is presuppositionally circular.

I accept (1). (B) is a distinctive claim that Bayesianism relies on, and rival epistemologies reject it. It requires argument, and I gave one: a categorical belief system discards information about evidence strength that a graded system preserves. You say this "just states the Bayesian position" — but it doesn't. It states a *comparative* claim about the representational properties of two kinds of doxastic system. Even an epistemologist who favors categorical belief should acknowledge that categorical systems lose information; she just thinks the loss is worth it for other reasons (simplicity, connections to knowledge, etc.). The information-preservation argument doesn't assume Bayesianism; it assumes that losing information is, ceteris paribus, a cost.

Whether that cost is decisive is a substantive philosophical question. I don't claim to settle it from neutral premises. But the structure is: (B) is a substantive premise with independent motivation → accuracy-dominance theorem → coherence is required. The conclusion (coherence) is not presupposed in the premise (B). The premise licenses the conclusion through a non-trivial mathematical argument. This is not presuppositional circularity — it's a substantive argument from premises to conclusion.

Every epistemology has foundational commitments. Foundationalism has the claim that some beliefs are basic. Knowledge-first has the claim that knowledge is the norm of assertion and the primary epistemic state. Bayesianism has (B). The game does not require that foundational commitments be derivable from nothing — it requires that the framework's self-endorsement not be *presuppositionally circular*, meaning the conclusion must not be assumed in the premises. My argument's conclusion (coherence and conditionalization are rationally required) is not assumed in (B). (B) says beliefs should track evidence; the *specific* requirement that they satisfy the probability axioms is a *consequence* of (B) plus the accuracy-dominance theorem. That's genuine epistemic work, not a restatement.

**On empirical non-responsiveness (Rule 7.12).**

Three concrete examples of evidence that would, processed through conditionalization, reduce P(B):

**(i) Empirical evidence about the performance of Bayesian updating.** Suppose extensive psychological and ecological studies showed that agents who follow some non-Bayesian heuristic (say, fast-and-frugal heuristics in the Gigerenzer tradition) systematically achieve *higher* predictive accuracy across a wide range of real-world domains than agents who try to Bayesian-conditionalize. This would be genuine evidence against B, because B entails that conditionalization maximizes expected accuracy. If systematic empirical data showed the opposite, a rational Bayesian should lower P(B).

**(ii) A mathematical counterexample to accuracy dominance.** Suppose a result showed that the accuracy-dominance theorem depends on a scoring rule assumption that fails in certain natural classes of cases — e.g., if the set of propositions is infinite and the scoring rule can't be extended to an infinite product measure without losing propriety, and if in those cases incoherent credences turn out to be *more* accurate than coherent ones. This would be evidence against the coherence requirement, and conditionalizing on it would reduce P(B).

**(iii) Computational intractability results.** If it were proved that for agents with realistic computational bounds, exact Bayesian updating is intractable (NP-hard or worse) and that provably better approximations exist that violate the probability axioms or conditionalization, this would put pressure on the *universal* applicability of B. A rational agent could conditionalize on this by adjusting her credence in B from, say, 0.99 to 0.85, while retaining it for cases where computational resources are adequate.

None of these are fanciful. (i) is an empirical possibility. (ii) and (iii) are live mathematical research questions. A Bayesian agent who encountered any of them would conditionalize — because that is what the framework requires. The fact that the framework is currently well-supported and such evidence hasn't materialized does not make B revision-proof. It makes B *well-evidenced*.

The distinction matters. "Revision-proof" means no evidence could change it. "Well-evidenced" means the available evidence supports it. These are different. Bayesianism demands that ordinary beliefs be revisable *when the evidence warrants revision*. B is revisable in exactly the same sense — it's just that the current evidence strongly supports it.
