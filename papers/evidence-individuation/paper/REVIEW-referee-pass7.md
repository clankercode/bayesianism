# Referee Report: "The Evidence Individuation Problem: A Structural Objection to Bayesian Epistemology"

**Journal:** Philosophy of Science
**Date:** 2026-04-03
**Recommendation:** Revise and resubmit (major revisions)

---

## Summary

This paper argues that Bayesian epistemology is foundationally incomplete because it requires pre-individuated evidence as input but provides no internal procedure for performing this individuation, and that the consequences of incorrect individuation are arbitrarily large (exceeding 95 percentage points of posterior divergence), systematically biased toward confidence inflation, and invisible to all standard Bayesian self-consistency checks. The formal apparatus centres on a common-cause model in which "Alice" marginalises over a latent variable while "Bob" naively multiplies marginal likelihoods, yielding a Divergence Theorem, a Confidence Inflation Conjecture, and an Undetectability Theorem. The paper connects this evidence-side gap to the author's prior work on the catch-all collapse, arguing that both inputs to Bayes' theorem are simultaneously underdetermined in open-world settings.

---

## Major Concerns

**1. The target is underspecified and shifts throughout the paper.** The paper claims to target "the normative core" of Bayesian epistemology, defined as conditionalization, coherence, and Dutch book immunity. But no major Bayesian epistemologist holds that these three norms exhaust rational belief revision. The paper acknowledges this repeatedly (citing Jaynes's "exploratory phase," Gelman and Shalizi on model checking, Bovens and Hartmann's "engineering" stance) yet continues to write as though the self-sufficiency thesis is a live position that needs defeating. The strongest claim the paper can sustain is that the normative core is *incomplete* -- a claim most Bayesians would concede without resistance. The paper needs either to identify specific authors who explicitly defend the self-sufficiency thesis it attacks, or to reframe the contribution as quantifying a gap whose *existence* is already acknowledged. As it stands, the paper oscillates between these two framings, which weakens both.

**2. The Undetectability Theorem is weaker than advertised.** The paper acknowledges that checks (i)--(iii) -- probability axioms, conditionalization, Dutch book immunity -- are trivially satisfied by *any* correct application of Bayes' theorem to *any* model. Check (iv), self-calibration under one's own model, is nearly tautological as the paper itself concedes. The paper then presents this battery as "every standard Bayesian self-consistency check," but posterior predictive checks, cross-validation, residual analysis, and external calibration assessment are all standard tools in Bayesian practice. Excluding them by stipulation (drawing the line at "the normative theory" versus "Bayesian statistical practice") is question-begging when the paper's central claim concerns the self-sufficiency of the framework. If the framework is defined narrowly enough, of course it lacks diagnostic resources. The paper should either defend its boundary explicitly against the objection that it is gerrymandered, or weaken the undetectability claim to something like "undetectable by the foundational axioms alone."

**3. The Confidence Inflation Conjecture remains unproven.** The paper is admirably honest about its status, but the condition $p + q \geq 1$ is restrictive and the paper's own Section 3.5 medical example ($p + q = 0.95$) falls outside the stated condition. Numerical verification across 496,060 configurations is not a proof, and the conjecture as stated may be false outside the verified parameter range. This matters because "misindividuation always inflates confidence" is doing significant rhetorical work throughout the paper (in the conclusion, in the discussion of self-reinforcing errors). If the conjecture fails for some parameter regimes, the narrative of systematic one-directional bias needs qualification.

**4. The historical examples overreach.** The gravitational lensing and electromagnetism cases are presented as evidence that "correct individuation literally requires the very theory that the observation might be used as evidence for" (Section 4.3). But this conflates *practical* inability to individuate correctly (no physicist in 1850 could have written down Maxwell's equations) with *structural* inability of the framework to accommodate the correct individuation once it is known. Bayesianism has always been understood as a theory of how to update *given* a model, not as a theory of how to invent models. The historical cases show that model construction is hard and extra-Bayesian -- a point Kuhn, Lakatos, and many others have made without the Bayesian formalism. The paper needs to explain more precisely what the formal apparatus adds to the familiar observation that revolutionary science requires conceptual innovation.

---

## Minor Concerns

1. **Repetition.** Even after the reported cuts, the paper restates its core results (95pp divergence, O(n) vs O(1), five checks pass) at least eight times across the sections. A single tight statement in Section 3 with forward references would suffice; the current repetition reads as though the paper does not trust the reader to remember the result.

2. **The "two-input" framing in Section 6 relies entirely on the companion paper.** Since the catch-all collapse paper is cited only as "Kaye 2026, manuscript," the referee and reader cannot evaluate the joint argument. If the companion paper is not yet published, the two-input argument should be presented more cautiously, or the catch-all results should be summarised with enough detail to be evaluated independently.

3. **The Solomonoff rebuttal (Section 5.4) is dispensable.** No serious Bayesian epistemologist defends Solomonoff induction as a practical epistemology; it is a limiting ideal. Engaging it at length creates the impression of attacking a straw position. A footnote would suffice.

4. **Section 2.4 on the old evidence problem** is suggestive but underdeveloped. The claim that Earman's double-counting concern is "far more general" than his framing needs more than assertion; the connection deserves either a full subsection or excision.

5. **Notation.** The XOR noise model is introduced without motivation beyond algebraic convenience. Since the paper claims the results are model-independent, the reader would benefit from seeing the continuous (Gaussian) generalisation treated as more than a parenthetical remark in Section 3.2.

6. **The comparison to other frameworks (Section 2.3, Section 8.5) is thin.** The paper claims likelihoodism, imprecise probability, and critical rationalism are "better positioned" but provides no formal analysis of how they handle the individuation problem. Without this, the asymmetry claim is promissory.

---

## Questions for the Authors

1. Can you identify a published Bayesian epistemologist who explicitly endorses the self-sufficiency claim you target -- that conditionalization, coherence, and Dutch book immunity are jointly *sufficient* for rational belief revision, requiring no external inputs about model structure?

2. The Undetectability Theorem's force depends on the boundary between "the normative theory" and "Bayesian statistical practice." Where exactly do you draw this line, and why should the Bayesian accept your drawing of it?

3. The Confidence Inflation Conjecture is verified numerically but not proven. Have you investigated whether counterexamples exist for $p + q < 1$ and large $\delta$? If counterexamples exist, how does this affect the paper's narrative?

4. You acknowledge that iterative model revision often works in practice (Section 1.3). Given that the paper's formal results concern a static comparison (Alice vs. Bob at a fixed model), how do you respond to the objection that in realistic settings, Bob would eventually discover the correlation structure through residual analysis or failed predictions?

---

**Overall assessment.** The paper identifies a genuine structural feature of Bayesian epistemology and provides useful formal apparatus for quantifying it. The Divergence Theorem is a clean result. The main weakness is that the paper frames its contribution as more devastating than the formal results support: the target (self-sufficiency of the normative core) may not have serious defenders, the undetectability claim is sensitive to how "the framework" is bounded, and the historical examples add philosophical colour but not formal force. A revised version that is more precise about its target, more modest about the undetectability claim, and tighter in exposition would be a strong contribution.
