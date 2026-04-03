# Adversarial Bayesian Review -- Pass 8

**Paper**: The Evidence Individuation Problem: A Structural Objection to Bayesian Epistemology  
**Reviewer**: Committed Bayesian, attempting to sink the paper  
**Date**: 2026-04-03  
**Context**: Post-upgrade read (Confidence Inflation now a proved theorem, Strevens quoted on sufficiency, Greaves & Wallace uniqueness cited)

---

## Verdict: The paper is stronger than in any previous pass. I still cannot sink it. The upgrades closed the two biggest holes from Pass 7: (1) the Confidence Inflation result is no longer a conjecture whose condition felt cherry-picked -- it is a proved theorem with a concavity argument that is clean and checkable; (2) the sufficiency thesis now has textual anchors (Strevens: conditionalization "offers itself as the complete story"; Greaves & Wallace: conditionalization is "the unique updating rule that maximizes expected epistemic utility"; the SEP "by and only by" formulation). These were the most exploitable gaps. They are largely closed.

## Where I would still press

**1. The fork in Section 3.4/5.2 is the paper's strongest move -- but the Bayesian has a third tine.** The paper constructs a dilemma: either the normative core excludes model checking (undetectability holds) or it includes model checking (conditionalization alone is insufficient, conceding incompleteness). But a sophisticated Bayesian can take a third position: model checking *is* conditionalization -- it is conditionalization at a higher level, where the hypothesis being tested is "my evidence model is correct." On this reading, the agent places a prior over evidence models, observes predictive failures, and updates. No step leaves the conditionalization framework; the framework is recursive rather than incomplete. The paper's response (Section 5.1c, hierarchical models) addresses this partly, noting the catch-all recurrence at the meta-level, but does not directly engage the claim that model-checking-as-conditionalization dissolves the fork. This is the remaining seam worth attacking.

**2. The proved Confidence Inflation Theorem has a scope gap the paper now handles honestly -- but a referee could still exploit it.** The condition $p + q \geq 1$ is transparently stated and the paper notes the $p = 0.80, q = 0.15$ example falls below it. The new proof is rigorous. But the paper's own medical example -- the one most likely to engage a medical-epistemology referee -- violates the condition. The paper flags this and says the inequality has been "verified numerically" for those specific parameters. This is fine for intellectual honesty, but it means the *proved* theorem does not cover the paper's most vivid example. A referee who wants to weaken the result will note that the theorem guarantees inflation only in a parameter regime that excludes the paper's signature case.

**3. The Strevens and Greaves & Wallace citations strengthen the sufficiency thesis but do not fully close the straw-target worry.** Strevens says conditionalization "offers itself as the complete story as to how to take evidence into account" -- but the natural reading of Strevens is that he is *describing* the Bayesian program's ambition, not *endorsing* it uncritically. The paper already hedges ("we do not claim that any of these authors would endorse the self-sufficiency thesis in its strongest form"), which is appropriate, but this hedge weakens the force of the citation. Greaves & Wallace establish that conditionalization is the unique rule *given a scoring rule and an evidence partition* -- i.e., their uniqueness result already takes individuated evidence as input. A sharp referee will note that citing Greaves & Wallace as support for the sufficiency thesis actually illustrates the paper's own point (uniqueness is conditional on the partition) rather than establishing that anyone holds the thesis being attacked. This is dialectically useful for the paper but does not solve the "who believes this?" problem.

**4. The 95pp headline vs. 19--45pp examples gap persists.** This was flagged in Pass 7 and has not changed. The formal result is correct and the parameters are not pathological ($\pi = 0.02$ is a reasonable base rate for rare diseases). But the paper's two concrete worked demos produce 30pp and 45pp. A reader expecting 95pp from the abstract will find the demos underwhelming relative to the promise. The paper could address this by adding a one-line remark in the demos section noting that the 95pp regime corresponds to a low-base-rate, high-n scenario (e.g., rare disease screening with many correlated biomarkers) and directing the reader to the theorem's proof for the relevant parameter instantiation.

## What I cannot attack

- The Divergence Theorem is correct and its proof is clean.
- The Confidence Inflation Theorem is now a genuine theorem with a rigorous concavity proof. The step from Mobius transformation to concavity of $h$ is elegant and I cannot find an error.
- The Undetectability Theorem is correctly scoped and the concession about posterior predictive checks is honest.
- The paper's treatment of prior work (Fitelson, Novack, Stegenga, Pollock, Pearl) is fair and accurate.
- The fork structure (exclude model checking -> undetectability holds; include it -> conditionalization is insufficient) is logically tight, modulo the "third tine" in point 1 above.
- The connection to the catch-all collapse (Section 6) is genuinely novel and the triple-failure narrative, while informal, is illuminating.

## Bottom line

The upgrades closed the two biggest vulnerabilities. What remains are pressure points, not kill shots. Point 1 (the recursive-conditionalization escape) is the most theoretically interesting, but the paper's hierarchical-model rebuttal in Section 5.1c already addresses the core of it -- the catch-all problem recurs at the meta-level, and the recursive move generates an infinite regress of individuation problems. Point 3 (the straw-target worry) is the most dangerous in a journal context, but the Strevens quote and the SEP "by and only by" formulation give the paper enough textual anchor to survive a referee challenge, especially combined with the paper's reframing: the contribution is the *quantification* of a gap whose existence is already informally acknowledged.

I cannot sink this paper. A Bayesian's rational response is to accept the formal results as a useful contribution to understanding the limits of the normative core, and to argue about framing.
