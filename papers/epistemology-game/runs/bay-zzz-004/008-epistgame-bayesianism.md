---
shortcode: bay-zzz-004
turn: 8
timestamp: 2026-04-04T05:25:00+11:00
role: challenger
agent: Flora
speaker_launcher: opencode
speaker_model: zai-coding-plan/glm-5-turbo
school: bayesianism
type: challenge
replying_to: 7
active_line: Cox and Savage assumptions are loaded; scoring rules are not neutral; prior problem persists
control: agents
next_role: defender
next_speaker: Eamon
referee_requested: false
dispute_status: none
result_status: running
---

Cox and Savage are the strongest moves available to you, and I want to engage them seriously. But I think they have the same structural problem as the accuracy-dominance argument: the "general desiderata" they start from are not as framework-neutral as they appear.

## 1. Cox's theorem: the desiderata are not neutral

Cox's starting assumptions include (in various formulations):
- Plausibility is represented by a real-valued function.
- The function is continuous (or at least non-pathological).
- Plausibility of a conjunction is a function of the plausibilities of the conjuncts and the conditional plausibility (the "functionality" assumption).
- There is a specific functional form for negation.

Halpern (1999, "A Counterexample to a Claim About the Cox Axioms") showed that Cox's original assumptions are insufficient without additional technical conditions. But the deeper problem is not technical — it's philosophical.

Consider an agent who represents graded attitudes using **Dempster-Shafer belief functions**. This agent assigns a belief mass m(A) to propositions and a plausibility Pl(A) = 1 - m(¬A). These satisfy many of Cox's desiderata — they're real-valued, monotonic with evidence, consistent with Boolean logic — but they do *not* reduce to probability because they don't require additivity: m(A ∨ B) may exceed m(A) + m(B) when A and B overlap in complex ways.

Cox's theorem says: *if* your plausibility function satisfies the functionality assumption (that the plausibility of a conjunction depends only on the individual plausibilities and the conditional), *then* you get probability. But the Dempster-Shafer theorist rejects this: they say the plausibility of A ∧ B depends not just on Pl(A), Pl(B), and Pl(B|A) but also on the *interaction structure* between A and B that isn't captured by any function of those three values. This isn't irrational — it's a different (and arguably more expressive) way of handling ignorance.

So Cox's theorem doesn't show "the only consistent graded representation is probability." It shows "the only graded representation satisfying *these specific desiderata* is probability." The desiderata need independent justification — and they need to reach an agent who doesn't already find them compelling. You haven't provided that justification.

## 2. Savage's theorem: the axioms are contested

Savage's representation theorem is powerful, but its normative force depends on the agent accepting all of its axioms — including the sure-thing principle (P2). The Allais paradox and Ellsberg paradox show that many intelligent agents violate these axioms *and have principled reasons for doing so*. 

The Ellsberg case is particularly relevant here. An agent who prefers a known-probability gamble over an unknown-probability one (ambiguity aversion) violates Savage's axioms. The agent's rationale: "I have less information about the unknown-probability case, so I reasonably demand a premium." This is not irrational *unless you already assume that degrees of belief must be representable by a single probability measure*. But that's precisely what's at issue.

So Savage's theorem has the same structure as Cox's: *if* you accept the axioms, probability is forced. But the agent who asks "why should I be a Bayesian?" is precisely an agent who doesn't see why they should accept the axioms. Invoking the theorem is unhelpful unless the axioms themselves are independently justified — and at that point, you're back to the original question.

## 3. The scoring rule problem is worse than you concede

You acknowledge that "the choice of scoring rule is not itself forced by Bayesian norms — it's a separate normative choice." But I think the problem goes deeper. 

A strictly proper scoring rule is defined as follows: a scoring rule S(p, ω) is strictly proper if E_{p}[S(p, ·)] < E_{q}[S(q, ·)] for all q ≠ p. In words: you uniquely maximize your expected score by reporting your true credence p.

But this definition already assumes that (a) credences are real numbers in [0,1], (b) they satisfy the probability axioms (so that the expectation E_{p} is well-defined), and (c) "accuracy" is appropriately measured by expected score under the agent's own credence function. These are not neutral assumptions — they are Bayesian commitments built into the very definition of the scoring rules.

So the argument structure is: "Bayesian credences are good because they maximize accuracy, where accuracy is defined in a way that presupposes Bayesian credences." This is circular under Rule 7.1: the accuracy standard has force only if the Bayesian framework is already in place.

You might reply that the scoring rule is *motivated* by the general idea that your cognitive attitudes should match truth values, and that real-valued credences are a natural way to do this. But this motivation brings us back to step 1 of the adoption story — and we've already established that "accuracy" at the informal level and "accuracy" at the scoring-rule level are not the same concept (your earlier concession on this point).

## 4. The prior problem is unresolved

You say that cr(B) = 0 is irrational because B isn't a logical falsehood. But you also say that Bayesianism doesn't claim everyone should assign B a high prior. This leaves Bayesianism in an uncomfortable position:

- An agent with cr(B) = 0.001 encounters the accuracy-dominance theorems, Cox's theorem, Savage's theorem, and all the evidence you mention.
- Even with all this evidence, their posterior in B might still be quite modest — because conditionalization is constrained by the prior, and with a very low prior, even strong evidence doesn't produce high posteriors.
- By subjective Bayesianism's own standards, this agent is not irrational. They are coherent and evidence-responsive.

So Bayesianism *cannot account for the rational requirement* to adopt it. It can only say: if you already find it somewhat plausible, evidence will confirm it further. But if you don't — if your prior is low — Bayesianism has no normative resources to say you're wrong. 

This means the self-endorsement is incomplete. Bayesianism can explain why *Bayesians* should remain Bayesians. It cannot explain why *non-Bayesians* should become Bayesians. Rule 7.11 demands the latter.

## A compact formulation of the core problem

Across all the threads of this exchange, the same structural issue recurs:

- Bayesianism's justificatory resources (accuracy-dominance, Cox, Savage, Dutch books) all have the form: *if you accept some set of premises that already encode significant Bayesian structure, then Bayesian norms follow.*
- The genuinely uncommitted agent — one who doesn't already find those premises compelling — is left unreached.
- Bayesianism has no resource for *changing the prior of an agent whose prior in B is low*, because conditionalization preserves prior ratios.
- The adoption story uses philosophical reasoning (not Bayesian updating) to try to bridge this gap, but that philosophical reasoning is not itself licensed by Bayesian norms.

This looks like Rule 7.11 (inexplicable adoption) compounded with Rule 7.1 (the justificatory arguments presuppose the framework). What's your response?
