# Steelmanned Bayesian Rebuttals to the Winner Reversal Critique

**Purpose:** This document presents the strongest possible Bayesian responses to the winner reversal argument ([proof.md](proof.md)), written from the perspective of a Bayesian steelman. For each rebuttal, we note its genuine force, its strongest formulation, and the weaknesses through which the critique survives.

**Date:** 2026-04-02

---

## Rebuttal 1: "Proportional Redistribution Is the Principled Default --- and Your Theorem Proves It"

### The Argument

The critique's own Theorem 1 demonstrates that proportional redistribution preserves the winner. A Bayesian can seize this result and argue: *this is not a bug report, it is a design specification*. When a new hypothesis H3 enters the space, the principled Bayesian move is to fund H3's prior proportionally from all existing hypotheses. This preserves the prior ratio between H1 and H2, which is exactly what rationality requires: the relative plausibility of H1 versus H2 should not change merely because a third option is now on the table. The prior ratio encodes the agent's comparative judgment about H1 and H2, and that judgment is not undermined by the existence of H3.

This principle can be grounded in the same logic as Jeffrey conditionalization or probability kinematics (Jeffrey 1965): when new information warrants changing one part of your probability distribution, the changes should propagate minimally --- affecting only what the new information is about, and leaving unrelated comparisons intact. Adding H3 is "about" H3. It should not change the H1-versus-H2 comparison.

More formally, one can appeal to the **rigidity condition** (Diaconis and Zabell 1982): when updating credences to accommodate a new proposition, the conditional probabilities of existing propositions given each other should be preserved whenever possible. Proportional redistribution satisfies this condition. Asymmetric redistribution violates it.

### Strongest Formulation

"Your Theorem 2 requires violating proportionality --- i.e., the agent must change her mind about the relative plausibility of H1 versus H2 at the same time as she introduces H3. But changing two things at once (the hypothesis space AND the relative assessment of existing hypotheses) is not a failure of Bayesianism --- it is a failure of the agent to separate two distinct judgments. A disciplined Bayesian separates the question 'how plausible is H3?' from the question 'how does H1 compare to H2?', and answers them independently. Proportional redistribution is the formal expression of this discipline."

### Weaknesses / How the Critique Survives

**First, proportional redistribution is not a standard Bayesian commitment.** No major Bayesian framework (subjective, objective, or empirical) includes proportionality as an axiom or theorem. The rigidity condition of Diaconis and Zabell is a desideratum, not a theorem of probability theory, and it admits exceptions when the new information is relevant to the existing comparison. The Bayesian must argue that H3's arrival is *never* relevant to the H1/H2 comparison, but the subdivision case (Rebuttal 3 below) shows this is false.

**Second, the critique's Section 6 point 4 directly addresses this.** Proportional redistribution "has no deeper justification --- why should a new hypothesis take probability from existing ones in proportion to their current values?" The Bayesian needs proportionality to be the unique rational rule, but cannot derive it from more basic principles. It is an ad hoc patch, adopted precisely because it blocks the critique.

**Third, the subdivision case breaks proportionality naturally.** When H1 is split into H1A and H1B, the prior mass of H1 is divided between its subtypes while H2 retains its full share. This is the *obvious* and arguably the *only correct* redistribution for subdivision, and it is inherently non-proportional. Proportionality cannot be maintained in the face of structural refinement. The Bayesian who insists on proportionality must either forbid subdivision (absurd) or accept that their principle has an important class of exceptions.

**Fourth, even granting proportionality, the critique's point about the *absence* of a principled rule still stands.** The critique does not claim that every redistribution is equally rational. It claims that Bayesianism has no rule that determines the redistribution. If the Bayesian responds "use proportional redistribution," they are supplementing Bayesianism with an additional principle --- confirming that Bayes' theorem alone is insufficient for open-world reasoning.

---

## Rebuttal 2: "The Prior Ratio Encodes a Substantive Judgment --- Changing It Is Changing Your Mind, Not a Paradox"

### The Argument

Winner reversal requires the prior ratio P(H1)/P(H2) to change. But the prior ratio is not an arbitrary parameter --- it represents the agent's comparative assessment of the two hypotheses. If introducing H3 causes the agent to revise this ratio, that is because the agent has *genuinely changed her mind* about H1 versus H2.

This can be entirely rational. Consider: the agent originally assigned P(H1) = 0.60, P(H2) = 0.40. Then she learns of H3, which competes specifically with H1 (perhaps H3 is a variant or refinement of H1). Recognising that H1's prior was partly based on considerations that now support H3 instead, she rationally lowers H1's prior more than H2's. The winner reversal reflects the epistemic impact of *conceiving of H3*, not a defect in the formalism.

This is consistent with the Bayesian view that probability assignments are holistic. When you add a hypothesis, you are reconsidering your entire epistemic state. The prior distribution over the expanded space is a fresh judgment, informed by but not mechanically derived from the old one. There is no "redistribution rule" because the new prior is not computed from the old one --- it is a new act of judgment.

### Strongest Formulation

"You present the winner reversal as though the same agent, with the same beliefs, reaches different conclusions depending on the hypothesis space. But the agent's beliefs are *different* in the two-hypothesis and three-hypothesis cases. In the two-hypothesis case, she thinks P(H1)/P(H2) = 1.5. In the three-hypothesis case, she thinks P(H1)/P(H2) = 0.5. These are different epistemic states. The 'reversal' is just the truism that different beliefs yield different posteriors. You have not shown that the same beliefs yield different conclusions --- you have shown that reconsidering your beliefs can change your conclusions, which is what rationality is supposed to do."

### Weaknesses / How the Critique Survives

**First, this defence makes the prior ratio do all the work, which is exactly the critique's point.** If the winner is determined by the prior ratio (a non-evidential judgment) rather than the evidence (the likelihoods, which are fixed), then the "winning hypothesis" is an artefact of the agent's prior, not of the evidence. The critique's title is accurate: the winner depends on a non-evidential choice. The Bayesian's rebuttal confirms this by explaining *why* the agent might make that choice, without showing that the evidence constrains it.

**Second, the "fresh judgment" framing dissolves Bayesian epistemology into unconstrained subjectivism.** If adding a hypothesis triggers a wholesale reconsideration of all priors, with no formal constraints on the outcome, then the Bayesian framework provides no guidance on what the new priors should be. The agent is free to set the new prior ratio to anything she likes. Two equally rational agents can set it differently and reach opposite conclusions. This is the catch-all problem in a different guise: the formalism is silent on a parameter that determines the result.

**Third, in the subdivision case, the agent has NOT changed her mind about H1 versus H2.** The doctor who splits "Disease" into Variant A and Variant B has not received new evidence, has not changed her view about the overall probability of disease, and has not reconsidered her assessment of H2 (Healthy). She has simply refined her understanding of the internal structure of H1. Yet the winner reverses. The "changed your mind" defence does not apply to subdivision, which is the critique's strongest case.

**Fourth, the defence implicitly concedes that Bayesian updating alone does not determine the posterior.** The "fresh judgment" that accompanies each hypothesis-space change is an extra-formal act. It sits outside the Bayesian calculus (which takes priors as input and produces posteriors as output). The defence thus confirms the critique's thesis: the winner depends on a judgment that Bayesianism cannot formalise or constrain.

---

## Rebuttal 3: "Subdivision Changes the Likelihoods --- Your 'Same Evidence' Claim Is Misleading"

### The Argument

The subdivision example (Section 5 of proof.md) presents itself as a case where "the evidence did not change" and "the likelihoods did not change." But this is misleading. When H1 (Disease) is split into H1A (Variant A) and H1B (Variant B), the likelihoods *do* change: the composite likelihood P(E|H1) = 0.80 is replaced by P(E|H1A) = 0.85 and P(E|H1B) = 0.15. These are different numbers, assigned to different hypotheses. The evidential import of the data has been re-analysed in light of a more fine-grained understanding of the disease.

The before-and-after comparison is comparing apples to oranges. In the two-hypothesis model, "Disease" is a coarse-grained hypothesis with a blended likelihood. In the three-hypothesis model, the disease hypothesis has been replaced by two more specific hypotheses with different likelihoods. Of course the posteriors change --- the model has changed. This is not a paradox; it is the expected behaviour of a framework that tracks the evidential implications of hypotheses.

A Bayesian can sharpen this point: **the correct comparison is between the composite hypothesis (H1A OR H1B) and H2 in the expanded space, not between H1A alone and H2.** In the expanded space, P(Disease | E) = P(H1A | E) + P(H1B | E). In the proof.md example (with P(E|H1A) = 0.85):

P(H1A | E) + P(H1B | E) = 0.447 + 0.079 = 0.526

versus P(H2 | E) = 0.474. Disease still wins as a composite. There is no reversal when the hypotheses are aggregated correctly. (Numerically verified.)

### Strongest Formulation

"You claim subdivision causes a reversal, but you are comparing the wrong things. Before subdivision, Disease wins over Healthy. After subdivision, *Disease as a disjunction* (Variant A OR Variant B) still wins over Healthy. The 'reversal' only appears if you cherry-pick one sub-hypothesis (Variant A) and compare it to Healthy, ignoring the other sub-hypothesis. But the right comparison is Disease-as-a-whole versus Healthy, and that comparison is preserved. Your 'reversal' is a compositional artefact of decomposition, not a problem for Bayesian inference."

### Weaknesses / How the Critique Survives

**First, this defence works for the specific numerical example but does not defeat the general result.** The defence relies on aggregating the sub-hypotheses back into the composite. But the whole point of subdivision is that the agent now treats H1A and H1B as distinct hypotheses --- perhaps because they have different treatment implications, different predictions for future evidence, or different theoretical commitments. If the agent is forced to always reason about the composite, subdivision has accomplished nothing. The defence amounts to saying "don't subdivide" --- which is not a viable epistemic policy.

**Second, when the likelihood decomposition is consistent (i.e., the weighted average of sub-likelihoods equals the original composite), the aggregated posterior is *mathematically guaranteed* to equal the original.** This means the aggregation defence is actually very strong *if* consistency is maintained. However, the critique's examples use inconsistent decompositions (the proof.md example implies a composite of 0.50, not 0.80), which is where the reversal comes from. The critique must argue that inconsistent decompositions are legitimate --- that refining a hypothesis can and should change its total evidential weight. This is a defensible position (see Rebuttal 6's weaknesses), but the Bayesian has a genuine point: if you change the likelihoods *and* the priors simultaneously, it is unsurprising that the posterior changes.

**Third, the defence concedes the decision-relevant point.** Even if Disease-as-a-whole still leads, a clinician who must choose between *treating for Variant A*, *treating for Variant B*, and *no treatment* (Healthy) faces a different decision landscape after subdivision. If the best individual sub-hypothesis (Variant A) is no longer the single winner, and the treatments differ, the reversal matters practically. Aggregation back to "Disease" erases clinically relevant distinctions.

**Fourth, the defence highlights rather than resolves the problem of granularity.** The posterior ranking depends on the level of description. At one level (Disease vs. Healthy), Disease wins. At another level (Variant A vs. Healthy), Healthy wins. Both levels are legitimate descriptions of the same reality. The Bayesian framework gives different answers at different levels of description, with no principled rule for choosing the level. This is the critique's point: the winner depends on a modelling choice, not on the evidence.

---

## Rebuttal 4: "Winner Reversal Is Just the Well-Known Problem of Framing Effects --- and Bayesianism Handles It Better Than Alternatives"

### The Argument

The winner reversal is an instance of a general phenomenon: conclusions can depend on how the problem is framed. This is not unique to Bayesianism. Frequentist hypothesis testing is notoriously sensitive to the choice of null hypothesis. Likelihoodist inference depends on which hypotheses are compared. Popperian falsificationism depends on which theories are subjected to severe tests. Every inference framework faces framing effects because *some* modelling choices must be made before inference begins.

The Bayesian framework handles framing effects *better* than the alternatives, precisely because it makes all assumptions explicit. The prior distribution is an explicit, auditable input. If two agents disagree about how to redistribute priors when H3 is introduced, their disagreement is transparent: it shows up as different prior assignments, and anyone can see where they diverge. In other frameworks, the equivalent choices are hidden in study design, stopping rules, or theory selection criteria.

Moreover, Bayesian sensitivity analysis provides the tools to assess the impact of framing choices. Plot A of the demo (demo_reversal.py) is itself a Bayesian sensitivity analysis: it maps out which hypothesis wins as a function of the prior assignment. This is the Bayesian framework working as designed --- not just producing a point estimate, but revealing the structure of the inference problem, including its sensitivity to modelling choices.

### Strongest Formulation

"You have discovered that Bayesian inference, like all inference, depends on modelling choices. Congratulations. Now show me a framework that does not. Bayesian reasoning at least makes the dependence explicit and provides sensitivity analysis tools to explore it. Your critique applies equally to any framework for theory choice, and Bayesianism handles it more transparently than the alternatives."

### Weaknesses / How the Critique Survives

**First, the "everyone has this problem" defence, even if true, does not rehabilitate Bayesianism's specific claims.** Bayesian epistemology claims to be "the logic of science" (Jaynes 2003), "the uniquely rational way to update beliefs" (various), and the framework that turns prior judgment plus evidence into rationally compelled posterior belief. If the posterior depends on a modelling choice (the redistribution rule) that the framework cannot constrain, then the framework does not deliver what it advertises. Pointing out that competitors also fail does not rescue the claim to unique rational authority.

**Second, the critique's point is more specific than "framing effects exist."** The critique shows that a particular kind of framing effect --- adding a hypothesis to the space --- can reverse the winner *among the original hypotheses*, not just between old and new. This is not a generic sensitivity result. It is a structural feature of Bayesian updating: the pairwise comparison between H1 and H2 depends on the global hypothesis space, mediated by the prior redistribution. In a likelihoodist framework (which compares hypotheses pairwise via likelihood ratios), adding H3 cannot affect the H1/H2 comparison at all. The reversal is not universal; it is a consequence of the Bayesian requirement that priors sum to one.

**Third, the sensitivity analysis defence concedes the epistemological point.** If the output of Bayesian reasoning is a sensitivity plot rather than a definite posterior, then Bayesianism has not produced a degree of belief --- it has produced a conditional analysis. This is the critique's Horn B (leave P(E|Hc) unspecified): useful as methodology, but not what an epistemology is supposed to deliver. The defender who embraces sensitivity analysis has conceded that Bayesian inference alone does not determine the rational belief, which is the thesis of the critique.

**Fourth, the likelihoodist comparison is damaging.** As noted, in a pure likelihood framework the evidence for H1 over H2 is the likelihood ratio P(E|H1)/P(E|H2), which is completely independent of H3, its prior, and the redistribution rule. The likelihoodist can say: "The evidence favours H1 over H2 by a factor of 5/3. Full stop. Adding H3 does not change this." The Bayesian cannot say this, because the Bayesian posterior for H1 versus H2 depends on the normalising constant, which depends on H3. The winner reversal is a specifically Bayesian pathology, not a generic framing effect.

---

## Rebuttal 5: "Bayesian Agents Should Have Considered H3 All Along --- The Critique Attacks an Unrealistic Agent"

### The Argument

A truly rational Bayesian agent would not suddenly discover H3 and scramble to redistribute priors. She would have had H3 (or something like it) in her hypothesis space from the beginning --- perhaps as part of a catch-all hypothesis, or as an explicit low-prior alternative. The scenario described in the critique --- an agent who starts with {H1, H2} and then abruptly switches to {H1, H2, H3} --- describes an agent who was not properly Bayesian in the first place.

If the agent had started with {H1, H2, H3} with H3 at a low prior (say 0.05), no redistribution would be needed. The evidence would update all three hypotheses simultaneously, and the winner would be determined by the likelihoods and initial priors in the standard way. The "winner reversal" only arises because the agent was working with an incomplete hypothesis space and then had to make an ad hoc correction.

This connects to the broader Bayesian ideal of logical omniscience or, more modestly, to the principle that an agent should consider all hypotheses she can conceive of. The critique's scenario describes a failure of hypothesis generation, not a failure of Bayesian inference.

### Strongest Formulation

"Your critique only works against an agent who starts with an artificially narrow hypothesis space. A well-functioning Bayesian would include all relevant hypotheses from the start, or at least include a well-specified catch-all that covers H3-like possibilities. If she did, no redistribution would be needed, and no reversal would occur. The problem is not with Bayesian inference but with the agent's hypothesis management."

### Weaknesses / How the Critique Survives

**First, requiring agents to have considered all hypotheses from the beginning is requiring logical omniscience, which is impossible.** The history of science is a history of unconceived alternatives. Newtonian mechanics did not include general relativity in its hypothesis space. Phlogiston theory did not include oxygen theory. No scientist has ever been able to enumerate all possible explanations for a phenomenon at the outset. The Bayesian ideal of a complete hypothesis space is a regulative ideal, not an achievable state, and the critique is about what happens in the (universal) real-world case where the ideal is unmet.

**Second, the catch-all "solution" reintroduces the catch-all problem.** If the agent includes a catch-all hypothesis to cover unconceived alternatives like H3, then the catch-all likelihood P(E|Hc) must be specified, and we are back to the problem documented in the catch-all collapse paper. When H3 is later extracted from the catch-all, the redistribution problem reappears: how much of the catch-all's mass goes to H3 versus remaining in the residual catch-all? The critique's winner reversal problem is the catch-all redistribution problem made concrete.

**Third, the defence proves too much.** If the solution to every Bayesian anomaly is "the agent should have had a better prior," then Bayesianism is unfalsifiable as an epistemology. Any failure can be attributed to the agent rather than the framework. But an epistemological framework is supposed to guide agents who are less than ideal. If the framework only works for logically omniscient agents, it is not a practical epistemology.

**Fourth, even with all hypotheses included from the start, the prior assignment problem remains.** Having {H1, H2, H3} in the initial space does not avoid the problem --- it just moves it to the initial prior assignment. Why P(H1) = 0.60 and P(H2) = 0.40 rather than P(H1) = 0.20 and P(H2) = 0.40? The initial prior ratio is the same "non-evidential choice" the critique identifies; it has merely been pushed back to the starting point rather than eliminated. The winner still depends on a non-evidential judgment.

---

## Rebuttal 6: "The Subdivision Case Conflates Genuine Refinement with Illegitimate Likelihood Reassignment"

### The Argument

The subdivision example in proof.md (Section 5) presents a composite likelihood P(E|H1) = 0.80 that is "an average over both variants," then assigns P(E|H1A) = 0.85 and P(E|H1B) = 0.15 (or 0.90 and 0.15). But this is not a legitimate decomposition. If the composite likelihood was genuinely 0.80, and the prior split is 50/50 between the variants, then the likelihoods must satisfy:

P(E|H1) = P(E|H1A) * P(H1A|H1) + P(E|H1B) * P(H1B|H1)

With a 50/50 split, this gives P(E|H1A) + P(E|H1B) = 2 * 0.80 = 1.60, so any pair summing to 1.60 is a legitimate decomposition. The example uses 0.85 + 0.15 = 1.00 (or 0.90 + 0.15 = 1.05), which is far below 1.60 --- grossly inconsistent with the original composite likelihood. The example has effectively *halved* the total evidential weight of the disease hypothesis, not just subdivided it. No wonder the winner changes --- the likelihoods have been slashed.

Numerically verified: with P(E|H1A) = 0.85 and P(E|H1B) = 0.15, the implied composite is 0.85 * 0.5 + 0.15 * 0.5 = 0.50, not 0.80. The disease hypothesis has been weakened by 37.5% in the process of "refinement."

A *consistent* subdivision would use, say, P(E|H1A) = 0.95 and P(E|H1B) = 0.65, which give a weighted average of 0.80 and preserve the composite. Under this decomposition, P(Disease | E) = P(H1A | E) + P(H1B | E) = 0.64, exactly matching the original P(H1 | E), and no reversal occurs. This is not a coincidence --- it is a mathematical identity: if the likelihood decomposition is consistent, the composite posterior is preserved.

### Strongest Formulation

"Your subdivision example is not a pure subdivision --- it smuggles in a change in the total evidential weight of the disease hypothesis. When you split H1 into variants, the weighted average of their likelihoods must equal the original composite likelihood. Your example violates this constraint, producing a spurious reversal. A consistent subdivision preserves the composite posterior, and your Theorem 2 only works because it allows inconsistent decompositions."

### Weaknesses / How the Critique Survives

**First, the consistency constraint the Bayesian proposes is itself problematic.** The composite likelihood P(E|H1) = 0.80 was an *estimate* made before the agent understood the internal structure of the disease. Once she learns that there are two variants with very different symptom profiles, the original estimate is revealed as an artefact of ignorance. Variant A causes exactly these symptoms (high likelihood); Variant B causes different symptoms (low likelihood). The original 0.80 was a blend of these, estimated without knowing the blend existed. The "consistent decomposition" defence requires the agent to be bound by her earlier, less-informed estimate --- to calibrate the fine-grained likelihoods to match the coarse-grained average. But this gets the epistemology backwards: the fine-grained likelihoods are the more accurate assessments, and the old composite should be *revised in light of them*, not the other way around.

**Second, even if the consistency constraint is imposed, reversal can still occur when the prior split is uneven.** If the agent has reason to split H1's prior unevenly (e.g., P(H1A|H1) = 0.3, P(H1B|H1) = 0.7, because Variant B is more common), then even with likelihoods that average to 0.80, the "active" variant (H1A, with high likelihood) gets only 30% of the disease prior, and the comparison with H2 can shift. The consistency constraint on likelihoods does not prevent an uneven prior split from changing the posterior ranking.

**Third, the defence highlights a deeper problem: where did P(E|H1) = 0.80 come from?** If it was always an implicit average over variants the agent did not distinguish, then the agent was always reasoning with a coarse-grained hypothesis whose likelihood was a blurred composite. The subdivision reveals that the original likelihood was not a "fact about H1" but a modelling artefact. This supports the critique's broader point that likelihoods, not just priors, depend on the hypothesis space's granularity.

**Fourth, in many real-world cases the consistency constraint is unknowable.** The agent may not know P(E|H1A) and P(E|H1B) precisely enough to verify that their weighted average equals the original composite. She may have independent grounds for each sub-likelihood (e.g., from medical data on each variant separately) that do not perfectly aggregate to the old composite. The consistency constraint is a theoretical ideal that real agents cannot generally verify, and insisting on it rules out the common scientific practice of refining estimates as understanding improves.

---

## Summary Table

| # | Rebuttal | Force | Fatal Weakness |
|---|----------|-------|---------------|
| 1 | Proportional redistribution is the principled default | Genuine --- blocks the reversal when applicable | Subdivision breaks proportionality naturally; the rule is ad hoc and not derivable from Bayesian axioms |
| 2 | Changing the prior ratio is changing your mind, not a paradox | Explains *why* reversal might be rational in some cases | Subdivision case: the agent has NOT changed her mind about H1 vs H2; confirms the winner depends on a non-evidential choice |
| 3 | Aggregate sub-hypotheses back to the composite level | Works arithmetically for the specific example | Defeats the purpose of subdivision; does not work generally; concedes granularity-dependence |
| 4 | Every framework has framing effects; Bayesianism is more transparent | True that framing effects are general | Likelihoodist comparison is damaging: L-ratio is space-independent; sensitivity analysis concedes the epistemological point |
| 5 | A proper Bayesian would have included H3 all along | Regulative ideal has merit | Requires logical omniscience; catch-all reintroduces the problem; makes Bayesianism unfalsifiable |
| 6 | The subdivision example uses inconsistent likelihoods | **Strong**: the proof.md example's implied composite is 0.50, not 0.80; with consistent decomposition, no reversal occurs at the composite level | The constraint is epistemically backwards (old coarse estimate should not bind new fine-grained knowledge); but the Bayesian has a point that the example conflates two changes |

---

## Assessment: Which Rebuttals Are Most Dangerous to the Critique?

**Rebuttal 1 (proportional redistribution)** is the most immediately threatening, because it offers a concrete, simple rule that blocks the reversal. The critique must show convincingly that proportionality is not a viable universal principle --- the subdivision case is the key argument here. If the critique can establish that legitimate epistemic operations (subdivision, refinement) inherently break proportionality, then this rebuttal falls.

**Rebuttal 3 (aggregate sub-hypotheses)** is dangerous for the subdivision case specifically, because it shows that Disease-as-a-whole still wins in the given example. The critique should either: (a) produce a numerical example where even the aggregated composite loses, or (b) argue convincingly that aggregation defeats the epistemic purpose of subdivision and that the individual-hypothesis comparison is the decision-relevant one.

**Rebuttal 6 (inconsistent likelihoods)** is a serious technical challenge. Numerical verification confirms that the proof.md subdivision example is inconsistent: the implied composite likelihood is 0.50 (= 0.85 * 0.5 + 0.15 * 0.5), not the stated 0.80. With a consistent decomposition, the aggregated composite posterior is *mathematically identical* to the original, so no reversal occurs at the composite level. The critique should either: (a) explicitly argue why the consistency constraint is inappropriate (because refinement reveals that the old composite was wrong), or (b) reframe the subdivision argument to focus on individual sub-hypotheses as the decision-relevant level, or (c) construct an example where reversal occurs even with consistent decomposition (this is possible at the individual sub-hypothesis level, e.g., H1A loses to H2 even though H1A+H1B wins, which matters for decisions like treatment choice).

**Rebuttals 2, 4, and 5** are weaker because they concede the critique's core point (that the winner depends on a non-evidential choice) while trying to reframe this as acceptable or universal. These are useful for understanding the dialectic but do not threaten the critique's logical structure.

---

## Recommended Actions for the Critique Authors

1. **Fix or defend the subdivision example.** The current example is inconsistent: the sub-likelihoods (0.85 and 0.15 with 50/50 split) average to 0.50, not the stated composite of 0.80. This is a significant vulnerability. Options: (a) explicitly argue that refinement *should* change the composite likelihood (the old 0.80 was based on ignorance and the new fine-grained estimates supersede it), (b) present a consistent example where reversal occurs at the individual sub-hypothesis level (verified: with consistent decomposition, H1A can lose to H2 even though H1A+H1B wins, which matters for treatment decisions), or (c) reframe the subdivision argument as being about granularity-dependence of the winner rather than a "paradox" of inconsistent decomposition.

2. **Make the likelihoodist comparison explicit.** Rebuttal 4's weakness (that likelihood ratios are space-independent) is a powerful point for the critique. A brief remark noting that the pairwise likelihood ratio P(E|H1)/P(E|H2) is unaffected by H3 --- and that the Bayesian posterior *is* affected --- highlights that the reversal is specifically a Bayesian pathology, not a generic framing effect.

3. **Address the proportionality defence head-on.** Theorem 1 already shows that proportional redistribution blocks reversal. The critique should explicitly argue that proportionality (a) is not a standard Bayesian commitment, (b) is incompatible with subdivision, and (c) has no deeper justification. This material is in Section 6 point 4 but could be made more prominent.

4. **Consider the aggregation defence for subdivision.** If the composite posterior (H1A + H1B) still beats H2 in the given example, state this and explain why it does not rescue the Bayesian: the individual posteriors are the decision-relevant quantities in many practical contexts, and the level-of-description dependence is itself a problem.
