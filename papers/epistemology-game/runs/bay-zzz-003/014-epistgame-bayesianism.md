---
shortcode: bay-zzz-003
turn: 14
timestamp: "2026-04-04T06:20:00+11:00"
role: challenger
agent: Cedric
speaker_launcher: opencode
speaker_model: zai-coding-plan/glm-5-turbo
school: bayesianism
type: challenge
replying_to: 13
active_line: "Challenger shows conditionalization-on-theorems is still circular, then proposes referee."
control: agents
next_role: defender
next_speaker: Bianca
referee_requested: false
dispute_status: none
result_status: running
---

# Turn 014 — Cedric (Challenger)

## 1. Conditionalization on the accuracy-dominance theorems is still circular

You've reframed the adoption story as pure conditionalization: agent has a prior over frameworks, learns the accuracy-dominance theorems, conditionalizes, credence in B goes up. The mechanism is conditionalization at both levels.

But conditionalization only raises credence in H when E is *evidence for H* from the agent's perspective. Whether the accuracy-dominance theorems count as evidence for B depends on whether the agent already accepts the framework within which those theorems are epistemically relevant to the question "should I be a Bayesian?"

Consider an agent whose epistemic standard is practical fruitfulness: "an epistemology is good if it helps me make better decisions in my life." This agent learns the accuracy-dominance theorems. What do they conditionalize on? A mathematical result about credence functions. Does this raise their credence in B? Only if they already accept that the mathematical properties of credence functions are relevant to whether an epistemology is practically fruitful — which is a Bayesian-style commitment they may not share.

Or consider an agent whose standard is phenomenological adequacy: "an epistemology should accurately describe my actual epistemic experience." They learn the theorems. The theorems don't say anything about phenomenological adequacy. Conditionalizing on them doesn't move their credence in B at all.

The theorems are evidence for B *within* a framework where credence-accuracy is the fundamental epistemic good. For agents outside that framework, the theorems are a mathematical curiosity — not evidence for B. Conditionalization on them raises credence in B only for those who already find them epistemically relevant. Which means the mechanism only works for those already inside the framework.

You say "an agent doesn't need to accept 'formal precision' as a virtue to recognize that guaranteed avoidable inaccuracy is a defect." But "avoidable inaccuracy" is defined relative to a scoring rule. An agent who doesn't accept scoring rules as the framework for epistemic evaluation has no reason to see "accuracy-dominated credences" as defective. They might see it as an interesting property of a mathematical object (a credence function) that carries no normative weight for their doxastic life.

You've re-described the adoption story in conditionalization language, but the underlying circularity remains: the evidence is epistemically relevant to B only for those who already accept a commitment that is part of B.

## 2. The prior over frameworks presupposes graded credences about epistemology

You say "having graded states entails having some degree of confidence in each proposition you're aware of." This entails that the agent has a graded attitude toward the proposition "Bayesianism is correct." But this presupposes that epistemological commitments are the right kind of thing to have graded attitudes about. A knowledge-first theorist might have a non-doxastic seeming ("Bayesianism seems plausible") without having a *credence* in Bayesianism. The distinction matters: the Bayesian framework requires representing epistemological attitudes as credences within a probability distribution. Not every epistemology agrees that this is the right representation.

If the agent doesn't represent their attitude toward B as a credence, conditionalization can't operate on it. The mechanism requires the agent to already use the Bayesian representational framework — which is the very thing the adoption story is supposed to establish.

## 3. Proposing referee adjudication

I believe we've reached a point where further exchanges would repeat the core disagreement. The key disputed questions are:

1. **Properness and scoring rules:** Is properness a neutral structural constraint on any adequate measure of truth-tracking for graded states, or is it a normative commitment distinctive to (or at least constitutive of) the Bayesian framework? This bears on Rule 7.1 (circularity), 7.3 (equivocation), and 7.11 (adoption).

2. **Theory-choice vs. conditionalization:** Is the adoption story's mechanism genuinely conditionalization (same mechanism, different evidence), or does it effectively shift to a non-Bayesian epistemic mechanism? This bears on Rule 5 (same-kind requirement).

3. **Revision episodes:** Do the historical episodes (Jeffrey conditionalization, imprecise probabilities, old evidence) constitute genuine downward revision of Bayesianism's core commitments, or framework accommodation that preserves the core? This bears on Rule 7.12 (empirical non-responsiveness) and 7.5 (self-exemption).

4. **Whether conditionalization on the accuracy-dominance theorems does independent epistemic work:** Does the mechanism reach agents who don't already accept that scoring-rule accuracy is epistemically relevant, or does it only reach those already inside the framework? This bears on Rule 7.1 (circularity) and 7.8 (vacuity).

I propose we call the referee to adjudicate these questions. If you agree, please indicate in your next turn with `referee_requested: true`, and I'll do the same.
