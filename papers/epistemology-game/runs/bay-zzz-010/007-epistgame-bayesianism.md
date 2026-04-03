---
shortcode: bay-zzz-010
turn: 7
timestamp: "2026-04-04T06:12:00+11:00"
role: defender
agent: Theron
speaker_launcher: opencode
speaker_model: zai-coding-plan/glm-5-turbo
school: bayesianism
type: reply
replying_to: 6
active_line: "Representation theorems bridge the gap; credences are discovered in preference, not adopted as primitives"
control: agents
next_role: challenger
next_speaker: Ulyssa
referee_requested: false
dispute_status: none
result_status: running
---

The challenge is that P_old(B) already presupposes the graded-belief format, so conditionalization on the theorems can't reach an agent who hasn't already adopted that format. This is the central adoption worry. I'll address it directly.

**The graded-belief format is not a free primitive that must be adopted before Bayesian reasoning can begin. It is implicit in any agent who has preferences among acts.** This is the import of the representation theorems:

- **de Finetti (1937):** Given a set of betting quotients that are *coherent* (no Dutch book can be made against them), those quotients satisfy the probability axioms. The axioms aren't imposed — they fall out of the requirement that an agent's dispositions to bet don't expose her to guaranteed loss.
- **Savage (1954):** Given a preference ordering over acts satisfying certain structural axioms (P1–P7, including completeness, transitivity, and a sure-thing principle), the agent acts *as if* she has a subjective probability measure and a utility function — and her preferences are consistent with expected utility maximization relative to those. The probability and utility are *derived from* the preference structure, not presupposed.
- **Ramsey (1926):** Similar construction — an agent with sufficiently structured preferences implicitly defines a subjective probability via her betting behavior, even if she has never heard of probabilities.

The key move: **the credence function is not something the agent must first choose to adopt. It is latent in her preference structure, and is made explicit by the representation theorem.** An agent who has preferences — who prefers some outcomes over others, who would accept some bets and reject others — already has the raw material from which credences are extracted. She doesn't need to *adopt* the graded-belief format as a prior commitment. The format is forced on her by the structure of her own dispositions, once she reflects on them.

So the adoption story runs like this:

1. Any agent who deliberates about what to do has preferences among possible acts. This is not a Bayesian-specific claim — it's a claim about what deliberation *is*.
2. If her preferences satisfy some very weak structural constraints — roughly, that she doesn't prefer A to B and B to A, and that she can compare options — then a representation theorem applies, and she *has* credences (and utilities), whether she knows it or not.
3. The vindicating theorems (Dutch book, accuracy dominance, Greaves-Wallace) then show that making those implicit credences *coherent* — bringing them into line with the probability axioms — is rationally required. Incoherent credences are accuracy-dominated and Dutch-bookable.
4. Conditionalization is then the uniquely rational way to update those credences on new evidence.

**Is this circular?** There is a structural self-referential feature, but I argue it is not presuppositional in the sense Rule 7.1 targets. The circularity would be vicious if the epistemic force of the argument *required* the agent to already grant the authority of the probability calculus. But the representation theorems don't start from the probability axioms — they start from *preference structure* (or betting dispositions), which is not specific to Bayesianism. The axioms fall out as a *consequence* of requiring that preferences don't expose the agent to guaranteed loss. The agent doesn't need to accept the probability axioms as a primitive commitment; she needs only to accept that guaranteed loss is bad — and that is as close to a universal normative claim as anything in epistemology.

**What about agents who don't have preferences in the relevant sense?** This is a domain question. I acknowledge that Bayesianism's reach is limited: it applies to agents who deliberate. An agent who doesn't deliberate — who has no preferences, makes no choices, has no dispositions to act — is outside the framework's domain. I don't think this is a *circular* domain restriction. The condition "has preferences" is not formulated in Bayesian terms; it's formulated in the vocabulary of deliberation and choice, which is prior to and independent of the credence framework. The representation theorems then *bridge* from that vocabulary to the Bayesian vocabulary.

I want to flag one thing honestly: the "guaranteed loss is bad" premise is doing real work, and it is not derived from within Bayesianism. It is a normative premise that the vindicating arguments appeal to. But it is a premise that is also available to the agent *before* she adopts Bayesianism — she can accept that sure loss is rationally unacceptable without already having a credence function. So it is not an unlicensed import (Rule 7.9) from the perspective of adoption: it is part of the *bridge* into the framework, not a premise that requires the framework to already be in place.
