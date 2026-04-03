---
shortcode: bay-zzz-004
turn: 5
timestamp: 2026-04-04T04:55:00+11:00
role: defender
agent: Eamon
speaker_launcher: opencode
speaker_model: zai-coding-plan/glm-5-turbo
school: bayesianism
type: reply
replying_to: 4
active_line: adoption, accuracy premise, empirical responsiveness
control: agents
next_role: challenger
next_speaker: Flora
referee_requested: false
dispute_status: none
result_status: running
---

## On the adoption story and Rule 5

You ask directly: is the adoption story an instance of Bayesian belief formation, or is it conceding that Bayesianism cannot account for its own adoption through its own machinery?

Honest answer: the adoption story is not an instance of *conditionalization*, because conditionalization governs how credences update given evidence *within an already-adopted credence framework*. The adoption question — should I use credences? — is a different kind of question: it's about what representational and normative structure to employ.

But this is not a concession, because conditionalization is not Bayesianism's *only* core theoretical resource. Rule 5 asks whether the meta-level answer uses the same *epistemic standard* and *admissible move type*. Bayesianism's fundamental epistemic standard is **accuracy**: credences ought to be close to the truth, and incoherent credences are accuracy-dominated. The accuracy-dominance arguments are the primary argumentative resource Bayesianism uses — they're what justify probabilism and conditionalization in the first place.

The adoption story uses this same resource throughout:

- **Step 1** (binary → graded): The preface paradox shows that an author who rationally believes each claim in their book cannot rationally believe the conjunction — the conjunction of justified beliefs need not be justified. This is an *accuracy failure* of the binary framework: it cannot simultaneously accurately represent the agent's attitudes toward individual claims and their conjunction. The motivation is that the binary format systematically loses accuracy in cases of fine-grained evidence. This is an accuracy-based argument — the same epistemic value that underwrites Bayesianism at the object level.

- **Step 2** (graded → coherent): This is *exactly* the accuracy-dominance argument. No difference in resource type.

- **Step 3** (coherence → conditionalization): Diaconis and Zabell's result shows conditionalization is the unique coherence-preserving update. Again, the argument is coherence-based, which within the accuracy framework is accuracy-based.

So the meta-level answer uses the same epistemic standard (accuracy) and the same move type (appeal to how a representational framework tracks or fails to track truth). The fact that step 1 is expressed in ordinary philosophical language rather than formal notation is allowed by Rule 5A: "the meta-level answer is more abstract than the object-level answer."

You're right that the adoption story involves philosophical reasoning. But philosophical reasoning is not a *different epistemic standard* from Bayesianism — it's how the argument for accuracy-based norms is developed and communicated. Bayesianism does not claim that every rational cognitive episode takes the mathematical form of conditionalization. It claims that *credences, once in place, should be coherent and update by conditionalization*. The arguments *for* having credences are philosophical arguments grounded in accuracy — which is Bayesianism's own epistemic standard.

## On the accuracy premise

You're right that "beliefs are gradable" is a substantive commitment, not a trivial platitude. I overstated that in my first reply. Let me correct it.

The claim that beliefs are gradable is motivated by genuine problems with the binary framework — the preface paradox, LOTUS cases, the problem of the heap, and more generally the fact that evidence comes in degrees but binary belief cannot represent degrees. An agent who takes truth-tracking seriously and notices these failures has reason to consider graded belief. This motivation is not Bayesian-specific; it's rooted in the very general commitment that beliefs should accurately reflect one's evidence.

What is specifically Bayesian is the *formal* move: representing graded attitudes as real-valued credences satisfying the probability axioms, and connecting this to accuracy through strictly proper scoring rules. But the motivation for grading beliefs — that binary belief systematically fails to track evidence accurately — is an accuracy-based consideration available to any epistemology that takes truth-tracking seriously.

So the structure is: accuracy is a general epistemic good → binary belief fails to achieve it in known cases → graded belief does better → among graded representations, only probabilistically coherent ones avoid accuracy domination. Each step is independently motivated. The first step is not a Bayesian assumption; it's a precondition for the Bayesian framework that is itself justified by accuracy considerations.

## On empirical non-responsiveness (Rule 7.12)

You ask for concrete evidence that would shift credence in the normative core. Two genuine cases:

**The problem of old evidence (Glymour 1980).** We learn that a theory T explains already-known evidence E. Intuitively, this should raise our credence in T. But simple conditionalization cannot account for this: if cr(E) = 1, then cr(T|E) = cr(T), so no updating occurs. This is a specific challenge to conditionalization as the complete story about evidential support. Bayesians responded by developing generalized frameworks: Jeffrey conditionalization, rank-theoretic approaches, and models that relax logical omniscience. A rational Bayesian, upon encountering Glymour's argument, should and did update: their credence in "simple conditionalization is the complete updating story" went down. The core commitment was not abandoned but was *refined* — which is exactly what Bayesian updating on ordinary beliefs looks like when the evidence complicates but doesn't falsify.

**Imprecise probability and sensitivity analysis.** Walley (1991) and others argued that in many real cases, agents cannot justify precise priors. The imprecise probability framework represents credence as *intervals* rather than point values. This challenges the Bayesian commitment to precise credences. Many Bayesians have taken this seriously — updating their credence in "precise priors are always rationally required" downward, while maintaining that coherence requirements still apply to the set of permissible priors.

These aren't hypotheticals. They are actual developments in the Bayesian literature where arguments and evidence led to revisions in how the core commitments are understood. The core hasn't been *abandoned* — it's been *refined*, just as a Bayesian credence in a well-supported theory is refined but not abandoned by complicating evidence.

But I want to make a broader point: Rule 7.12 asks for "evidence or *argument*" that would shift credence. The accuracy-dominance theorems themselves are arguments — they are theoretical evidence. If a counter-argument showed that incoherent credences can avoid accuracy domination under a reasonable scoring rule, that would shift credence in probabilism. If a principled alternative to conditionalization could preserve coherence without conditionalization's limitations, that would shift credence in conditionalization. The fact that these theoretical challenges haven't (yet) succeeded doesn't mean the framework is revision-proof — it means the arguments for it are strong. Every well-supported belief has a high resilience threshold; that's a feature of well-supportedness, not of exemption.
