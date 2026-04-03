# Approach D: The Evidence Individuation Problem

## Status

- State: linked to active paper
- Paper: papers/evidence-individuation/paper

## Summary

Bayesianism specifies *how* to update on evidence but is silent on a logically prior question: *what counts as one piece of evidence?* This silence creates two independent problems. First, it is a foundational incompleteness — the framework lacks the resources to answer a question it presupposes has been answered. Second, it introduces a fragility: agents who misidentify the boundaries of evidence (e.g., double-counting correlated observations) can arrive at arbitrarily wrong posteriors, and nothing *within* the framework alerts them to the error. Both problems are argued independently, making this a two-pronged critique.

## Detailed Description

Bayes' theorem tells you: given prior P(H), evidence E, and likelihoods P(E|H) and P(E|¬H), compute the posterior. But the theorem assumes E is a well-defined, individuated datum. In practice, the world does not come pre-sliced into discrete evidence packets. Deciding what constitutes "one observation" versus "two observations" is itself an epistemic act that requires background knowledge — sometimes the very kind of knowledge the Bayesian update is supposed to help you acquire.

### The Core Mechanism

Suppose two observations X and Y are in fact manifestations of the same underlying event or cause Z. An agent who knows about Z will correctly treat (X, Y) as a single piece of evidence, updating once. An agent ignorant of Z will treat X and Y as independent, updating twice — effectively double-counting. The double-counting agent's posterior will be more extreme (more confident) than is warranted, and the magnitude of the distortion depends on the correlation between X and Y.

Crucially, recognising the dependence between X and Y often requires explanatory knowledge (understanding Z) that is not available *before* the update. This creates a chicken-and-egg problem: correct updating requires individuation, individuation requires explanation, and explanation is precisely what updating was supposed to help you converge on.

### The Two Independent Arguments

**Argument 1 — The Gap:** Bayesianism presupposes that evidence arrives pre-individuated. There is no Bayesian procedure for determining evidence boundaries. This is not a minor implementation detail — it is a foundational question that the framework assumes away. The standard Bayesian answer ("just condition on everything you observe") does not resolve the problem, because "everything you observe" is itself ambiguous when observations have hidden common causes.

**Argument 2 — The Fragility:** Even granting that individuation is "someone else's problem," the framework is fragile to individuation errors. Double-counting correlated evidence produces posteriors that can be arbitrarily more extreme than the correct posterior. Unlike other sources of error (bad priors, misspecified likelihoods), individuation errors are *invisible from within the framework* — the posterior will still be a valid probability distribution, just one derived from a malformed evidence set.

## Examples

### Electromagnetism
Before Maxwell's unification, electric and magnetic phenomena were treated as independent bodies of evidence about the nature of forces. A Bayesian reasoning about "how many fundamental forces exist?" would update separately on electric evidence and magnetic evidence. Post-unification, these were revealed as manifestations of a single electromagnetic force. The pre-Maxwell Bayesian was double-counting — treating correlated evidence as independent — and the framework gave no warning.

### Medical Diagnosis
A patient presents with fever, rash, and joint pain. A doctor unfamiliar with lupus treats these as three independent pieces of evidence, perhaps for three separate conditions. Recognising the common cause (lupus) collapses three updates into one. The individuation error here could lead to overconfidence in a diagnosis of "multiple independent conditions" versus "one systemic disease."

### News Cascades
A claim appears in the Times, the Guardian, and Reuters. Without knowing they all sourced from the same AP wire report, a Bayesian treats these as three independent confirmations, updating three times. In reality, this is one observation with three echoes. The double-counting produces false confidence in proportion to the number of echoes.

### Wave–Particle Duality of Light
Interference patterns (double-slit), diffraction, and polarisation were each taken as evidence for a wave theory of light. Photoelectric effect, Compton scattering, and blackbody radiation were each taken as evidence for a particle theory. Before quantum mechanics, a Bayesian would update separately on each of these six-plus phenomena, treating them as independent evidence for competing hypotheses. Quantum mechanics revealed that they are all manifestations of the same underlying quantum field behaviour. The "independent" lines of evidence were entangled at the explanatory level — the correct individuation is not "six observations for two theories" but "one phenomenon viewed from six angles." The pre-QM Bayesian was simultaneously double-counting evidence *for* each theory and miscounting the number of independent considerations in play.

### Gravitational Lensing and Dark Matter
Galaxy rotation curves, gravitational lensing, and the CMB power spectrum are often cited as three independent lines of evidence for dark matter. But if dark matter is the correct explanation, these are all consequences of the same underlying mass distribution — they are not independent. A Bayesian who updates on each separately is overcounting. Conversely, if a modified-gravity theory (like MOND) is correct, the "independence" of these observations looks very different. The correct individuation of evidence depends on which hypothesis is true — a circularity the framework cannot resolve.

### Correlated Datasets in Science
Multiple medical studies using overlapping patient cohorts or the same underlying dataset produce results that appear to be independent replications. Meta-analyses that treat them as independent evidence systematically overestimate effect sizes and underestimate uncertainty. This is the evidence individuation problem in its most practically damaging form — it has already bitten real science.

### Gravitational Waves and Detector Correlation
LIGO's twin detectors (Hanford and Livingston) are designed so that a genuine gravitational wave should appear in both with a specific time delay. A signal in one detector is not independent of a signal in the other — they are the same event observed twice. But environmental noise *can* correlate between detectors too (e.g., seismic events). Determining whether two signals are "the same evidence" or "independent evidence" requires precisely the kind of physical knowledge the observation is supposed to help establish.

## Methodology

### Layer 1: Philosophical Argument
Articulate the foundational gap: Bayesianism requires evidence to be individuated but provides no procedure for individuation. Show that standard responses ("just condition on all observations," "use the correct joint likelihood") either beg the question or shift the burden to a non-Bayesian process. Argue this constitutes a genuine incompleteness, not merely a practical difficulty.

### Layer 2: Formal/Mathematical Demonstration
Construct a formal model with:
- A true data-generating process where observations X₁, ..., Xₙ have hidden common causes
- Two agents: one who correctly identifies the dependency structure, one who treats all observations as independent
- Show that the naive agent's posterior diverges from the correct posterior, and that the divergence can be made arbitrarily large by increasing the number of correlated observations
- Optionally: show that no internal Bayesian diagnostic can detect the error (the naive agent's beliefs remain internally coherent)

### Layer 3: Computational Demo
Build a Python simulation illustrating the problem:
- Generate correlated evidence from a known causal structure
- Compare the posteriors of a "correct" agent (who knows the dependency) vs. a "naive" agent (who treats everything as independent)
- Plot how posterior divergence grows with the number of correlated observations
- Show concrete numerical examples (e.g., the naive agent is 99% confident while the correct agent is only 60% confident)

## Success Criteria

- **Strong result:** Both arguments are convincing independently. The formal model shows unbounded posterior divergence. The philosophical argument establishes that individuation is genuinely outside the Bayesian framework (not merely a practical difficulty). The computational demo makes the divergence viscerally clear.
- **Partial result:** One argument is strong but the other is debatable. Still a useful contribution, especially if the fragility result is crisp.
- **Failure condition:** If it turns out there is a well-known, satisfying Bayesian answer to the individuation problem that we've overlooked (e.g., a principled procedure for determining evidence boundaries from within the framework). This should be investigated via literature review before investing in the formal model.

## Key Challenges and Open Questions

- **Is this already well-known?** The problem of correlated evidence is discussed in statistics (non-independent data), but is it recognised as a *foundational* problem for Bayesian epistemology specifically? Literature review needed — check Earman, Howson & Urbach, Joyce, Titelbaum, and the formal epistemology literature.
- **The "just use the correct joint likelihood" response:** The standard Bayesian move is to say: "model the dependency structure correctly and compute P(X,Y|H) instead of P(X|H)·P(Y|H)." But this presupposes you *know* the dependency structure — which is itself an epistemic question. How forcefully can we argue that this is circular or question-begging?
- **Relationship to the problem of old evidence:** Glymour's old-evidence problem also involves questions about when evidence "counts." Is the individuation problem a generalisation of old evidence, or a distinct issue?
- **Quantifying the fragility:** The formal model needs to show not just that double-counting *can* cause errors, but that the errors can be *arbitrarily large* and *undetectable from within the framework*.
- **Causal vs. evidential framing:** Should the argument be framed in terms of causal structure (common causes) or purely in terms of evidential correlation? The causal framing is more intuitive but might invite the response "just use causal Bayesianism."

## Connections to Existing Work

- **Hypothesis-Space Winner Reversal (existing idea):** Both ideas share the theme that decisions *outside* the Bayesian machinery — how you carve up hypothesis space, how you individuate evidence — determine the output. They could be presented as a pair: "Bayesianism doesn't tell you how to define your hypotheses, and it doesn't tell you how to define your evidence."
- **Approach A (Death by a Thousand Cuts):** The individuation problem could serve as one of the "cuts" if Approach A is pursued. However, it is strong enough to stand alone.
- **Approach C (Self-Undermining):** If a Bayesian agent cannot determine evidence boundaries from within the framework, this connects to the broader self-undermining theme — the framework cannot justify its own application conditions.
- **Catch-All Collapse (current paper):** The catch-all problem is about what happens when you can't enumerate hypotheses; the individuation problem is about what happens when you can't enumerate evidence. They are structural analogues.
- **External literature:** Likely touchpoints include Glymour on old evidence, the statistics literature on pseudo-replication and correlated data, and the epistemology literature on "total evidence" requirements.

## Publication Plan

This is intended as a **separate paper**, distinct from the Catch-All Collapse paper. It can build on and reference existing work in the project (especially the catch-all collapse results, which are a structural analogue on the hypothesis side), but should stand alone as its own contribution. The "hypotheses are ill-defined" argument (catch-all collapse, winner reversal) and the "evidence is ill-defined" argument (this paper) are complementary — together they show that *both inputs* to Bayes' theorem are underdetermined by the framework.

## Estimated Complexity

**Medium effort — a few weeks.** The philosophical argument is relatively straightforward to articulate. The formal model is not technically difficult (it's essentially showing that treating correlated data as independent inflates confidence — well-understood in statistics) but framing it as a *foundational* critique of Bayesian epistemology requires careful argumentation. The computational demo is a weekend project. The main risk is literature review: if this turns out to be a well-trodden path with known Bayesian responses, the project shifts from "making the argument" to "rebutting the responses."
