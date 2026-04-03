---
shortcode: bay-zzz-004
turn: 7
timestamp: 2026-04-04T05:15:00+11:00
role: defender
agent: Eamon
speaker_launcher: opencode
speaker_model: zai-coding-plan/glm-5-turbo
school: bayesianism
type: reply
replying_to: 6
active_line: accuracy equivocation, refinement, gap to Bayesianism, prior
control: agents
next_role: challenger
next_speaker: Flora
referee_requested: false
dispute_status: none
result_status: running
---

## 1. Accuracy: not equivocation, but a general notion with a formal precisification

You're right that "accuracy" is less formal in step 1 than in steps 2–3. But I'm not equivocating — I'm relying on a general notion that admits of formal precisification.

The general notion: a representational framework for belief is epistemically good to the extent that it allows faithful representation of the agent's evidential situation. A framework that systematically distorts or misrepresents the agent's epistemic state is worse than one that doesn't.

In step 1, I'm arguing that the binary framework systematically fails this criterion: it cannot faithfully represent the agent's simultaneous justified attitudes toward individual claims and their conjunction. This is a representation-theoretic accuracy claim — the framework fails to accurately model the epistemic state it's supposed to represent.

In steps 2–3, the scoring-rule notion of accuracy is a *formal precisification* of this same general idea, applied to a specific representational framework (real-valued credences). The connection is direct: if the binary framework forces systematic misrepresentation (step 1), then any scoring rule applied to the binary representation will inherit those distortions.

Rule 5A explicitly allows "the meta-level answer is more abstract than the object-level answer." The general notion of representational faithfulness in step 1 is more abstract than the scoring-rule precision in step 2, but it is the same *kind* of consideration — and it's a consideration that Bayesianism itself treats as epistemically relevant, since the scoring-rule results are precisely formalizations of the idea that your representations should faithfully track truth and evidence.

I'll strengthen this bridge momentarily when I address point 3.

## 2. Refinement vs. revision-proofing

You're pressing on whether anything could lower credence in the core of probabilism itself. Let me be direct.

The accuracy-dominance theorems are mathematical results. A mathematical result can be undermined by (a) discovering an error in the proof, (b) showing that the premises are false or more restrictive than claimed, or (c) showing that the result doesn't establish what it's taken to establish. Any of these would lower credence in probabilism, and all are in-principle possible. That's not revision-proof — that's very-well-supported.

But I'll give you a more concrete vulnerability. The accuracy-dominance argument for probabilism depends on the choice of scoring rule. The standard arguments use strictly proper scoring rules (Brier score, logarithmic score). But the choice of scoring rule is not itself forced by Bayesian norms — it's a separate normative choice. If it turned out that every strictly proper scoring rule implicitly encodes probabilistic assumptions (i.e., the scoring rules are tailor-made to make probability look good), the accuracy-dominance argument would lose much of its force. This isn't a hypothetical — Pettigrew (2016, Ch. 4) discusses the question of whether scoring rules are neutral, and it's a live philosophical issue. A Bayesian who takes this challenge seriously should — and I do — maintain a nonzero credence that the scoring-rule argument for probabilism is more question-begging than it appears.

Separately, the imprecise-probability challenge did more than adjust auxiliary commitments. Walley showed that the natural generalization of Dutch-book avoidance to sets of priors leads to a weaker requirement than probabilism: lower and upper probabilities that need not be additive. The Bayesian response was to reformulate coherence — to argue that imprecise probabilities, properly understood, still involve probabilistic coherence at a different level (coherence over the *set* of permissible priors). But this is not a peripheral adjustment; it's a substantive reformulation of what the core commitment means.

## 3. The gap from grading to Bayesianism specifically

This is the strongest of your challenges, and I'll address it directly. You're right that showing "grading is good" doesn't show "Bayesian grading is good." The bridge is provided by representation theorems.

**Cox's theorem (1946, rigorously reformulated by Paris 1994, Jaynes 2003):** Cox started from qualitative desiderata on a "plausibility" measure — that it should be consistent with Boolean logic, that it should be monotonic (more evidence for A should not decrease plausibility of A), and that it should compose in certain natural ways. From these very general requirements — which don't assume numerical credences or probability axioms — Cox derived that the only consistent representation is isomorphic to probability theory. This directly addresses your gap: it shows that once you want *any* graded representation that satisfies basic consistency requirements, you're committed to something probabilistic.

**Savage's representation theorem (1954):** Savage showed that if an agent's preferences over acts satisfy certain plausible axioms (weak ordering, sure-thing principle, etc.), there exists a unique probability measure and utility function representing those preferences. Again, the axioms are about preference consistency, not about probability. The probability representation is a *consequence*, not an assumption.

These theorems operate at exactly the level of the gap you identified: they start from general desiderata on graded or preference-guided cognition (not specifically Bayesian) and derive probabilistic structure as the unique solution. They are the same kind of argument as the accuracy-dominance results — mathematical arguments from general epistemic or practical desiderata to probabilistic structure. They use Bayesianism's own resource type (formal derivation from general norms) and they do not presuppose the conclusion.

So the adoption story is:

1. Binary belief has representation-theoretic accuracy problems → graded belief is motivated.
2. Cox/Savage: any consistent graded representation satisfying basic desiderata → probability.
3. Accuracy-dominance: any probabilistic representation → coherence is required.
4. Diaconis-Zabell: any coherent updating → conditionalization.

No step presupposes Bayesianism. Each step is a formal result from general desiderata. And each step uses the same kind of epistemic resource (formal argument from general norms) that Bayesianism uses at the object level.

## 4. On the prior in B

Two points.

First: does Bayesianism claim that *everyone should* assign B a high prior? No. Bayesianism claims that probabilistic coherence is rationally required and that evidence-responsiveness is rationally required. Whether an individual agent has high credence in B depends on their prior and their evidence. An agent who hasn't encountered the accuracy-dominance arguments, Cox's theorem, the representation theorems, or the practical success of Bayesian methods has less evidence for B and may rationally have a lower credence. An agent who has engaged with all of this and still assigns a very low prior in B is, by Bayesianism's own lights, either (a) aware of counterevidence I'm not, or (b) giving disproportionate weight to some considerations over others. Bayesianism doesn't guarantee universal convergence on every proposition — it guarantees coherence and evidence-responsiveness, which are different things.

Second: a prior of exactly 0 in B would be irrational by Bayesianism's own standards. Bayesianism holds that you should assign credence 0 only to logical falsehoods. B ("Bayesianism is correct") is not a logical falsehood — it's a contingent normative claim that could in principle be false. So an agent with cr(B) = 0 is violating Bayesian norms. The permissibility of priors is constrained by coherence: any coherent prior is permissible, but cr(B) = 0 is arguably incoherent (it expresses more certainty than the evidence warrants), and certainly cr(B) = 0 is epistemically irresponsible given the substantial evidence for B.

More broadly: Bayesianism's self-endorsement doesn't require that every rational agent must agree with it. It requires that Bayesianism can *account for* its own endorsement using its own resources — which I've argued it can. The endorsement is: a high credence in B, supported by the accuracy-dominance theorems, Cox's theorem, Savage's theorem, and practical fruitfulness, within a coherent credence function. This is the same kind of account Bayesianism gives for any well-supported proposition.
