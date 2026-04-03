# Referee Report: "The Evidence Individuation Problem: A Structural Objection to Bayesian Epistemology"

**Journal:** Philosophy of Science
**Date:** 2026-04-03
**Recommendation:** Minor Revisions

---

## 1. Summary

This paper argues that Bayesian epistemology is structurally incomplete because its central operation --- conditionalization --- presupposes that evidence arrives pre-individuated (carved into discrete items with known dependency relations), yet the framework provides no internal procedure for performing this individuation. The paper develops two independent arguments: a "gap" argument that the framework cannot supply what it requires, and a "fragility" argument that misindividuation produces arbitrarily large posterior distortions (exceeding 95 percentage points) that are undetectable by every standard Bayesian self-consistency criterion. The formal results are illustrated through medical, journalistic, and scientific examples, and connected to the author's companion paper on the catch-all collapse, yielding the claim that both inputs to Bayes' theorem are underdetermined in open-world settings. The paper is well-written, clearly structured, and makes a genuine contribution to formal epistemology by unifying scattered observations about evidence description, pseudoreplication, and confirmational independence into a single named problem with formal teeth.

---

## 2. Recommendation: Minor Revisions

The paper identifies a real and underappreciated structural issue. The formal results are correct and clearly presented. The dialectical engagement with Bayesian defenses is thorough and largely fair. However, several issues need to be addressed before publication. None of them threaten the core argument, but they affect the paper's credibility and the precision of its claims.

---

## 3. Major Concerns

### 3.1 The target is underdefined in places

The paper oscillates between targeting "orthodox, precise-credence Bayesianism" (Section 2.3), "the normative core of Bayesian epistemology" (Section 1.1), and "Bayesian epistemology, construed as a self-sufficient account of rational belief revision" (Section 2.6). These are not the same target. The first is a specific technical commitment (credences are point-valued); the second is broader (conditionalization is a norm of rationality); the third is a straw man that virtually no serious Bayesian epistemologist has defended since at least Earman (1992). The paper needs to fix on one target and hold to it throughout.

The strongest version of the argument targets something like: "the claim that coherence + conditionalization are *sufficient* for rational belief revision." This is a real position, it is genuinely held, and the paper's arguments tell against it. But calling this "orthodox Bayesian epistemology" risks misrepresenting the field. Titelbaum (2022), for instance, is careful to distinguish between Bayesianism as a theory of synchronic coherence and Bayesianism as a theory of diachronic updating, and treats model specification as a separate enterprise. Howson and Urbach (2006) explicitly acknowledge the need for background knowledge to specify likelihoods. If the paper acknowledges these nuances more carefully --- and makes clear that the target is specifically the philosophical thesis of *self-sufficiency*, not the broader family of Bayesian approaches --- the argument will be sharper and less vulnerable to the objection that it attacks a position nobody holds.

### 3.2 The Undetectability Theorem is weaker than advertised

The paper presents the Undetectability Theorem as showing that "no standard Bayesian self-consistency check" catches the individuation error. But the checks enumerated are: (i) probability axioms, (ii) conditionalization, (iii) Dutch book immunity, and (iv) self-calibration under the agent's own model. Checks (i)-(iii) are trivially satisfied by *any* application of Bayes' theorem to *any* model, correct or not --- they are properties of the updating rule, not of the model. Check (iv) is acknowledged to be "nearly tautological." The theorem therefore amounts to: "applying Bayes' theorem to a wrong model produces a coherent wrong answer." This is true and worth stating, but it is not surprising, and calling it an "Undetectability Theorem" may overstate its force.

The paper partially addresses this in Section 3.4 by noting that posterior predictive checks against external data *could* detect the problem. But it should go further and engage with the broader Bayesian toolkit for model criticism. Gelman et al.'s (2013) *posterior predictive checks*, Box's (1980) *cross-validation*, and the Bayesian *model comparison* literature (via Bayes factors) are all standard tools that a competent Bayesian statistician would deploy, and all of them can in principle detect the kind of model misspecification at issue. The paper should either (a) argue more carefully that these tools are "outside the Bayesian framework" (which is debatable --- Gelman considers them part of the Bayesian workflow), or (b) concede that the undetectability claim holds only for a narrow battery of coherence checks and not for the full toolkit available to a practicing Bayesian.

### 3.3 The asymmetry with other frameworks (Section 2.3) is asserted more than demonstrated

The paper claims that the individuation problem is "specifically acute for Bayesianism" because the framework demands a definite posterior. The comparison with critical rationalism and likelihoodism is sketched but not rigorously developed. The claim that a critical rationalist can "remain agnostic" about individuation needs more work: a critical rationalist who designs an experiment to test a hypothesis still needs to decide what counts as a replication and what counts as a novel test. The claim that a likelihoodist can "report a range" is correct, but a Bayesian running a sensitivity analysis can do the same thing. The paper needs either to develop the asymmetry argument more carefully or to soften the claim that this is a *specifically* Bayesian problem rather than a general epistemological problem that Bayesianism handles poorly.

---

## 4. Minor Concerns

### 4.1 The Confidence Inflation Conjecture (Section 3.3)

The paper presents this as a "conjecture" verified over 496,060 parameter configurations but not proven for finite n. This is honest, but the condition $p + q \geq 1$ is doing real work and the paper should explain its intuitive meaning more clearly. The condition effectively says that the latent cause is more diagnostic than anti-diagnostic. What happens when the condition is violated? The paper mentions that "violations can occur for sufficiently large delta" but does not characterize when or why. Since the conjecture is used to support the claim that misindividuation "always inflates confidence" in the natural regime, the boundaries of that regime deserve more attention.

### 4.2 The Pollock citation

Pollock's "Problems for Bayesian Epistemology" is cited as "Unpublished manuscript / forthcoming in Philosophical Studies." Pollock died in 2009. This citation needs to be resolved: either it was published posthumously (in which case give the publication details) or it remains unpublished (in which case the "forthcoming" should be removed and the manuscript status clarified). The paper relies on Pollock for the initial framing of the problem, so the citation should be clean.

### 4.3 Repetitiveness

The paper makes the same core point --- that two agents observing the same data can reach different posteriors because of different individuation --- approximately a dozen times across Sections 1, 2, 3, 4, and 7. The medical diagnosis example appears in Sections 1.2, 3.5, 4.1, and 7.2 with slightly different parameter values each time. This repetition is pedagogically effective up to a point but the paper would benefit from consolidation. A single canonical version of the medical example, with parameters fixed once and referenced throughout, would be cleaner.

### 4.4 The companion paper dependency

The paper leans heavily on Kaye (2026), "The Catch-All Collapse," which is cited as a manuscript. Sections 6 and 8.4, and parts of Sections 4.6 and 4.8, depend on claims from that companion paper. If the companion paper has not been peer-reviewed, the present paper should either (a) develop the relevant claims independently (at least in summary), or (b) clearly flag that the compound results (the "triple failure" of Section 6.4) are conditional on the companion paper's conclusions being accepted. As it stands, the reader is asked to accept claims about the catch-all problem on trust.

### 4.5 The critical rationalism advocacy in the conclusion

Section 8.5 transitions from a critique of Bayesianism to advocacy for critical rationalism (citing Popper and Deutsch). While this is briefly done and appropriately hedged, it will strike many readers as revealing an agenda rather than following from the argument. The paper would be stronger if the conclusion maintained the tone of the rest of the paper --- identifying a structural problem --- without appearing to advocate for a specific alternative. The alternatives section is fine as a survey of possible responses; the issue is the specific mention of Deutsch (2011) and the framing of critical rationalism as taking "a more radical approach," which reads as endorsement.

### 4.6 Notation and terminology

- "Observations," "evidence items," "data points," and "evidence" are used somewhat interchangeably. A glossary or a paragraph early on fixing the terminology would help.
- The XOR noise model in Section 3.1 is clean but unusual. Most readers in philosophy of science will be more comfortable with additive noise. A brief justification of why XOR was chosen (it preserves binary outcomes, makes the algebra clean) would be helpful.

### 4.7 Demo 4's relevance

Demo 4 (correlation sensitivity) shows that errors within the correct model class are modest (max 4.7pp). The paper acknowledges this is a different kind of comparison than Demos 1-3, but the placement and emphasis may leave readers confused about whether this undermines or supports the main argument. Consider either foregrounding the distinction more emphatically or moving Demo 4 to an appendix.

### 4.8 Missing engagement with Titelbaum (2022)

Titelbaum's *Fundamentals of Bayesian Epistemology* is cited once (Section 2.1) in connection with the total evidence requirement. But Titelbaum devotes substantial discussion to the relationship between idealization and real reasoning, to the role of background knowledge in specifying likelihoods, and to the distinction between Bayesianism as a coherence constraint and Bayesianism as a theory of rational inquiry. Engaging with Titelbaum's more nuanced position would strengthen the paper by showing that the individuation problem persists even under a sophisticated reading of Bayesian epistemology, not just under the maximalist reading.

---

## 5. Questions for the Authors

1. **On the scope of the claim.** You argue that the individuation problem undermines Bayesian epistemology's claim to self-sufficiency. But which Bayesian epistemologist has explicitly claimed that conditionalization alone, without model specification, constitutes a complete epistemology? Can you identify specific passages in the literature making this strong claim, rather than treating it as the default reading? If no one holds the strong view, is the paper's contribution better framed as "here is a formal result about model sensitivity that the Bayesian literature has underappreciated" rather than "here is a structural objection to Bayesian epistemology"?

2. **On posterior predictive checks.** You acknowledge (Section 3.4) that posterior predictive checks could detect the individuation error but argue this "goes beyond self-consistency." Gelman and Shalizi (2013) would say posterior predictive checking is *part of* the Bayesian framework, not external to it. How do you draw the boundary of "the Bayesian framework"? If you define it narrowly enough to exclude model checking, the incompleteness claim is trivially true; if you define it broadly enough to include model checking, the claim may be false. Can you articulate a principled boundary?

3. **On convergence.** You note correctly that Savage's convergence theorems do not apply across agents with different likelihoods. But consider a single agent who starts with an independence assumption and then, after accumulating data, runs a Bayesian model comparison between the independence model and a correlated model. Under regularity conditions, the correlated model will eventually win on Bayes factors if the data are truly correlated. Does this iterative process not constitute a *Bayesian* solution to the individuation problem? If your response is that the correlated model must be in the agent's model space, can you quantify how often, in practice, the relevant model is genuinely "unconceived"?

4. **On the examples.** The historical examples (Sections 4.4-4.8) are vivid but involve a logical structure different from the formal model. In the formal model, the "correct" individuation is well-defined because the data-generating process is specified. In the historical cases, the claim is that the *pre-theoretical* agent could not have known the correct individuation. But this seems to prove too much: no epistemological framework could have told the pre-Maxwell physicist to unify electricity and magnetism. Is the failure specific to Bayesianism, or is it a failure of *any* framework applied by a human with limited theoretical imagination?

5. **On the Confidence Inflation Conjecture.** The claim that misindividuation "always inflates confidence" (in the natural parameter regime) is important because it means the error is systematically biased rather than merely noisy. But the conjecture is unproven. Have you explored whether a proof is achievable for the binary case, perhaps via an inequality between the product of marginals and the marginalised joint? If the conjecture turns out to be false for some parameter regime satisfying $p + q \geq 1$, how would that affect the paper's argument?

6. **On the paper's length.** The manuscript is very long (approximately 25,000 words across eight sections). Much of the length comes from the repetition noted in 4.3 and from the seven-defense structure of Section 5, which covers Solomonoff induction and exchangeability in addition to the more obviously relevant defenses. Would the paper be stronger if Sections 5.6 and 5.7 were condensed or moved to an appendix?

---

## 6. Overall Assessment

This is a serious paper making a genuine contribution. The formal results (Divergence Theorem, Undetectability Theorem) are correct, clearly stated, and well-illustrated. The connection to pseudoreplication, information cascades, and Moretti-Akiba's belief individuation work is valuable and novel. The engagement with seven Bayesian defenses is thorough and mostly fair.

The main weakness is that the paper's framing sometimes overstates the novelty and force of the argument. The observation that Bayesian inference requires correct model specification is not new; what the paper adds is the formal quantification of how bad things can get (the divergence results) and the systematic unification of scattered literature. If the paper were reframed slightly --- less "structural objection to Bayesian epistemology" and more "a formal analysis of individuation sensitivity with implications for normative Bayesianism" --- it would be more accurate and, paradoxically, more persuasive. The results are strong enough to carry the weight; they do not need inflammatory framing.

With the revisions suggested above --- principally, sharpening the target, calibrating the Undetectability Theorem's significance, and addressing the boundary question about what counts as "the Bayesian framework" --- the paper would be a valuable addition to the literature on Bayesian epistemology and its limits.
