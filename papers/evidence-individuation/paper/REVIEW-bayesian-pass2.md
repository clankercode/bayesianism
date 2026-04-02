# Adversarial Bayesian Review -- Pass 2

**Reviewer role:** Bayesian steelman, second pass. Focus: do the fixes from pass 1 actually work, do they introduce new weaknesses, and what would a sophisticated reader still object to?

**Date:** 2026-04-03

**Context:** Pass 1 identified five CRITICAL issues. The paper has been revised with: (1) Solomonoff induction added as Section 5.7, (2) undetectability claim scoped to "standard Bayesian self-consistency criteria" with posterior predictive checks acknowledged, (3) chicken-and-egg argument restructured to concede bootstrapping for easy cases and target three specific failure modes, (4) Confidence Inflation Lemma restricted to the regime $r_H > 0.5 > r_{\neg H}$.

---

## Assessment of Fixes

### Fix 1: Solomonoff Induction (Section 5.7) -- ADEQUATE WITH RESIDUAL ISSUES

The addition is substantial and well-structured. The three-pronged rebuttal (uncomputability, representation precedes computation, approximations inherit the problem) is effective. LessWrong readers will find this engaging.

**Residual issue [MODERATE]: The representation argument (5.7, second point) is the strongest leg but is underdeveloped.** The claim that "the encoding of observations into binary strings embeds individuation choices" deserves more elaboration. A LessWrong reader familiar with Solomonoff induction will object: "The universal prior is defined over binary strings, yes, but it considers ALL programs that produce the observed string. Two different encodings of the same observations would produce different strings, but a sufficiently simple program can translate between encodings, and the Kolmogorov complexity is invariant up to an additive constant. The encoding overhead washes out in the limit." The paper should address this invariance theorem objection explicitly. The correct response is: the invariance theorem guarantees convergence up to a constant *in the limit*, but the individuation problem is precisely about what happens at finite time with finite data. The additive constant in Kolmogorov complexity can be arbitrarily large relative to the data, and for any finite agent reasoning about any finite body of evidence, the encoding choice matters. Additionally, the invariance theorem concerns the *length* of programs, not their *parsing* of the observation stream -- two programs that assign different individuation structures to the same raw data can have similar lengths but produce radically different posteriors at finite time.

**Residual issue [MINOR]: Missing citation for AIXI.** Section 5.7 references "AIXI (Hutter 2004)" but this does not appear in the section's references. Add: Hutter, M. (2004). *Universal Artificial Intelligence: Sequential Decisions Based on Algorithmic Probability*. Springer.

### Fix 2: Undetectability Claim Scoped -- GOOD

The scoping is now careful and explicit. The abstract says "undetectable by standard Bayesian self-consistency criteria" (line 7 of 00-abstract.md). Section 3.4 includes a full paragraph (lines 136-137) acknowledging that posterior predictive checks could in principle detect the error but arguing this goes beyond self-consistency and requires access to the true dependency structure.

**Residual issue [MODERATE]: The posterior predictive check concession may be TOO generous.** The paper says (Section 3.4, line 136): "If Bob generated synthetic data from his independence model and compared the correlation structure to the real observations, he might notice a mismatch." This is correct but undersells the paper's position. A sophisticated Bayesian will seize on this: "See, the Bayesian framework DOES provide the diagnostic -- posterior predictive checks. The agent doesn't need to 'already know' the true dependency structure; he just needs to check whether his model's predictions match the data." The paper should push back harder here. The key points are:

1. **Posterior predictive checks require the agent to know WHAT to check for.** If Bob checks whether his model predicts the right *marginal* frequencies, it will pass -- his marginals are correct. He must specifically check for *pairwise or higher-order correlations*, which requires him to suspect that his independence assumption might be wrong. The diagnostic is only useful if the agent already suspects the problem.

2. **With small $n$, posterior predictive checks lack power.** In the medical example ($n = 3$), there is not enough data to reliably detect the correlation between three symptoms. The chi-squared test for independence with three binary variables and a single patient has essentially zero statistical power. The diagnostic works in the large-$n$ regime but fails precisely when the individuation problem is most acute (small samples, rare events).

3. **The check is not self-consistency but external validation.** This point is made but could be sharpened: posterior predictive checks compare predictions to *new data from the world*. This is not a coherence criterion -- it is an empirical test. The Bayesian who appeals to posterior predictive checks has conceded that coherence alone is insufficient and that empirical model criticism (which is not conditionalization) is needed.

### Fix 3: Chicken-and-Egg Restructured -- MOSTLY GOOD, ONE SIGNIFICANT WEAKNESS

The restructuring (Section 1.3, lines 70-78) is a substantial improvement. The explicit concession that "iterative model revision works well" in "favourable cases" followed by three targeted failure modes (a, b, c) is exactly the right argumentative strategy. It preempts the bootstrapping objection for simple cases and focuses the argument where it is strongest.

**Remaining issue [MODERATE]: Failure mode (b) "self-reinforcing" is asserted but not yet proven at this point in the paper.** Section 1.3 says "Bob's confidence grows as $O(n)$, making him progressively less receptive to the possibility that his individuation is wrong." But when the reader encounters this in Section 1, they have not yet seen the formal model of Section 3. The claim that the error is "self-reinforcing" needs qualification: it is self-reinforcing *in the sense that* the naive agent's confidence increases monotonically, not in the sense that the agent actively resists correction. A Bayesian will object: "Bob's growing confidence doesn't prevent him from running a posterior predictive check. His confidence in $H$ is high, but that doesn't affect his ability to check whether his *model* is correct. You are conflating confidence in the hypothesis with resistance to model criticism." The paper should note that the self-reinforcement operates through a psychological-practical channel (high confidence reduces motivation to question the model) rather than a logical one (high confidence logically prevents model checking). This distinction matters because the paper's formal claims are about logic, not psychology.

**Remaining issue [MINOR]: Failure mode (a) "inconceivable" may be dismissed as the general problem of unconceived alternatives.** A Bayesian will say: "Every framework faces the problem of unconceived alternatives. If the correct theory hasn't been conceived, no method of inquiry -- Bayesian, Popperian, or otherwise -- can converge on it. This is not a specific Bayesian failure." The paper addresses this elsewhere (Section 4.6 ff.) but the compact statement in 1.3(a) does not distinguish the Bayesian-specific aspect. The point should be: other frameworks can proceed in a state of acknowledged ignorance about unconceived possibilities, while Bayesianism must assign a definite catch-all likelihood or implicitly assume completeness.

### Fix 4: Confidence Inflation Lemma Restricted -- GOOD, ONE RESIDUAL CONCERN

The restriction to $r_H > 0.5 > r_{\neg H}$ is appropriately stated and the violation regime is honestly documented. The acknowledgment that "a systematic sweep finds violations in approximately 0.2% of parameter configurations, all concentrated in the regime $p + q < 0.10$" is transparent.

**Residual issue [MODERATE]: The proof status is awkward.** The lemma is stated as a theorem-level result ("Lemma (Confidence Inflation)") but the proof is honest about being incomplete: "A complete analytic proof for all $n \geq 2$ in this regime would require showing that the ratio $h(w)/g(w)$ is monotone... which we leave as a conjecture supported by exhaustive numerical verification." This is a respectable approach, but calling it a "Lemma" while conceding it is a "conjecture" is a status mismatch. A careful reader will notice. Options: (a) Call it a "Conjecture" explicitly, with the numerical evidence clearly stated as support. (b) Prove it analytically for the specific parameter configurations used in the paper (which may be feasible case-by-case) and state the general case as a conjecture. (c) Tighten the proof -- the finite-$n$ inequality can likely be proved by induction on $n$ for the restricted regime, using the fact that both sides of the inequality have specific monotonicity properties in $n$ when $r_H > 0.5 > r_{\neg H}$.

---

## New Issues Introduced or Exposed by the Fixes

### N1. [MODERATE] Convergence theorems still not explicitly addressed

Pass 1 flagged the missing engagement with classical convergence theorems (Savage, Edwards/Lindman/Savage) as CRITICAL. This does not appear to have been addressed. The paper's key structural point -- that convergence theorems assume a shared likelihood function and therefore do not apply when the disagreement is about the evidence model -- is never stated explicitly. This is important because a Bayesian familiar with the convergence literature will think: "With enough data, priors wash out. Your Alice and Bob will converge." The answer is: no, they won't, because their disagreement is not about priors but about the likelihood model. This point is *implicit* throughout the paper but should be *explicit* in at least one location, ideally in Section 5 or Section 3.

**Suggestion:** Add a brief paragraph, perhaps in Section 5.2 or as a new subsection 5.8, stating: "The classical convergence results (e.g., Savage 1954; Edwards, Lindman, and Savage 1963) guarantee that agents who share a likelihood model but differ in their priors will converge to the same posterior given sufficient data. These results are irrelevant to the individuation problem, because Alice and Bob disagree not on the prior but on the likelihood model itself -- specifically, on whether the joint likelihood factors as a product of marginals. No amount of shared data resolves a disagreement at the level of the likelihood function. The convergence theorems presuppose exactly what the individuation problem puts in question."

### N2. [MODERATE] The "proves too much" worry (gravitational lensing / dark matter) is not fully resolved

Pass 1 flagged that the gravitational lensing and dark matter examples (Sections 4.4, 4.7) "prove too much" -- the circularity that correct individuation requires the correct theory applies to every epistemological framework, not just Bayesianism. The current text does not adequately address this.

The paper's strongest available response is buried in the "Transition" paragraph before Section 4.4 (line 43 of 04-examples.md): "The point is not that Bayesianism fails where other frameworks succeed... The point is that Bayesianism, unlike some alternatives, claims to provide a complete account of rational belief revision through conditionalization alone." This is the right response, but it needs to be reinforced at the examples themselves. Currently, when a reader hits Section 4.4 (gravitational lensing), the text says: "An agent who does not yet accept GR has no basis for collapsing four images into one, and an agent who does accept GR has already presupposed the conclusion." This framing is unfair, as pass 1 noted: the agent who accepts GR adopted it for independent reasons (Mercury's perihelion, Eddington expedition), so the lensing individuation is a *consequence* of independently-supported theory, not a circular presupposition.

**Suggestion:** At the end of Section 4.4, add a paragraph: "We note that in practice, the individuation of lensing images relies on GR, which was adopted on independent grounds (the perihelion of Mercury, the Eddington eclipse observation). The circularity is therefore not vicious in the historical case. The epistemological point is narrower: a Bayesian agent who wants to use lensing observations as evidence *for* GR must individuate those observations using GR, which is question-begging for that specific evidence-hypothesis pair. The agent can legitimately use GR (supported by other evidence) to individuate lensing data for other purposes -- but she cannot count the correct individuation of lensing data as further evidence for GR without circularity. This is the Bayesian-specific difficulty: the framework requires a definite likelihood for the lensing evidence, and that likelihood depends on the theory being tested."

### N3. [MODERATE] The paper still does not engage with Cox's theorem

Pass 1 flagged this as MODERATE. Cox's theorem (Jaynes 2003, Ch. 2) is a standard LessWrong touchstone. The theorem purports to show that any system of plausible reasoning satisfying certain desiderata is isomorphic to probability theory. A LessWrong reader will invoke it: "Cox's theorem shows Bayesianism is the only consistent framework. Your paper is arguing against the only option."

The paper's response is straightforward and should be included: Cox's theorem establishes that rational credences must satisfy the probability axioms. It says nothing about what the inputs to those axioms should be. The individuation problem is not about whether to use probability theory; it is about what to condition on and how to structure the likelihood function. Cox's theorem is fully compatible with the paper's thesis. This can be addressed in a single paragraph, perhaps in Section 5.8 (Summary) or as a footnote.

### N4. [MINOR] The paper still does not address prediction markets / calibration track records

Pass 1 flagged this as MINOR but relevant for the LessWrong audience. The response is quick: prediction markets typically operate on well-defined, pre-individuated questions ("Will X win the election?") in closed-world settings. The individuation problem is most severe in open-world scientific reasoning where the evidence structure is itself a research question. One sentence suffices.

---

## What Would a Sophisticated LessWrong Reader Still Object To?

### L1. [CRITICAL] "This is just the problem of having the wrong model. Every framework has this."

This is the single most likely LessWrong dismissal, and the paper does not yet have a sufficiently sharp response. The model-misspecification defense (Section 5.2) is addressed, but the rebuttal -- while correct -- does not land with enough force. Here is how a LessWrong reader will reason:

> "OK, so if you have the wrong model, you get the wrong answer. Obviously. The Bayesian framework tells you to have the right model. If your model says observations are independent when they're not, that's a modelling error, not a framework error. Bayesian statistics has tools for detecting model misspecification (posterior predictive checks, Bayes factors, cross-validation, information criteria). The fact that the specific error of treating correlated data as independent is hard to detect with coherence checks alone is interesting but not devastating -- lots of modelling errors are hard to detect with coherence checks alone. That's why we have model checking."

The paper needs a crisper answer to this. The answer has three parts, each of which is present in the paper but not assembled in one place:

**(i)** This is not garden-variety model misspecification. It is a *specific* kind that is systematically biased (always inflates confidence, per the Confidence Inflation Lemma), self-reinforcing (more data makes it worse, not better), and undetectable by the standard criteria that are used to *philosophically justify* the framework (coherence, Dutch books). Most forms of model misspecification are detectable with enough data; individuation errors are not, because the marginals are correct -- only the joint structure is wrong, and the joint structure is what produces the posteriors.

**(ii)** The "use the right model" response is precisely the paper's point. The paper is not claiming Bayesianism gives wrong answers with right inputs. It is claiming that determining the right inputs (the evidence structure) requires resources outside the framework. "Use the right model" is not a Bayesian answer -- it is an appeal to domain expertise, causal knowledge, and theoretical understanding that the framework does not provide.

**(iii)** Posterior predictive checks, the strongest practical tool, require the agent to (a) suspect the model is wrong, (b) know what to check for, and (c) have enough data to detect the discrepancy. In the cases that matter most (small samples, unconceived dependency structures, frontier science), one or more of these conditions fails.

**Suggestion:** Add a short "steel-manned rebuttal to the model-misspecification objection" somewhere prominent -- perhaps as a boxed summary in Section 5.2 or in Section 8.3. Assemble the three points above into a compact argument that a LessWrong reader can engage with directly.

### L2. [MODERATE] "Your examples are all fixable. A good Bayesian would model the common cause."

This is the "Bob is a bad Bayesian" objection. The paper addresses it, but the fix for the medical example (tying Bob to Naive Bayes classifiers) does not appear to have been implemented. The first review suggested adding a note that "treating symptoms as independent is the default assumption when the causal structure is unknown, and many clinical decision support tools make exactly this assumption (see Naive Bayes classifiers in the medical AI literature)." This point grounds Bob in actual practice and prevents the "strawman" dismissal.

**Suggestion:** If not already added, include a parenthetical in Section 1.2 or 4.1 noting that conditional independence (Naive Bayes) is the standard default in medical informatics when the causal structure is unknown, and that many deployed clinical systems use this assumption.

### L3. [MODERATE] "You compare Bayesianism to Critical Rationalism, but CR can't do anything quantitative."

The paper's treatment of CR (Sections 2.3 and 8.5) will face resistance from the LessWrong audience. The pass 1 suggestion to reframe the conclusion around the structural insight rather than CR as an alternative has not been fully implemented. Section 8.5 still leads with Popper and Deutsch.

The issue is not that the CR comparison is wrong -- it is that it will cost the paper its audience at the moment of maximum impact. A LessWrong reader who has been persuaded by the formal results will hit Section 8.5, see "Critical Rationalism" and "Popper," and feel the paper is trying to sell them a philosophy they have already evaluated and rejected. The formal contribution (individuation is a structural gap) stands independently of the alternative-framework question.

**Suggestion:** Restructure Section 8.5 to lead with the structural insight ("Bayesian epistemology is not self-sufficient: it requires inputs that lie outside conditionalization") and then present CR as *one possible* alternative framework, alongside imprecise probabilities, likelihoodism, and model-based machine learning. The conclusion should not read as an advertisement for CR.

---

## Is the Paper's Treatment of Hierarchical Models and Posterior Predictive Checks Fair?

### Hierarchical Models (Section 5.3): Mostly fair, one gap

The rebuttal is fair in its core claim: hierarchical models push the individuation problem up one level. The three sub-arguments (catch-all reappears at meta-level, prior over structures is an individuation decision, hardest cases involve unconceived structures) are all sound.

**Gap:** The paper does not acknowledge that hierarchical models can *partially* solve the problem. A hierarchical model with a prior over (say) 5 candidate dependency structures and a flat prior will, given enough data, converge on whichever of those 5 is closest to the truth. This is genuine learning, and the paper should concede it -- then argue that the limitation is precisely that the true structure must be among the candidates. The "catch-all at the meta-level" argument is correct but abstract; a worked micro-example would be more persuasive. For instance: "A hierarchical Bayesian who considers {independence, pairwise correlation, full common-cause} as candidate structures and assigns equal priors will, given 100 correlated observations, correctly identify the common-cause structure with high posterior probability. The individuation problem arises when the true structure is not among her candidates -- for instance, if the common cause operates through a mechanism she has not conceived."

### Posterior Predictive Checks (Section 3.4, Section 5.2, Section 5.4): Fair but could be sharper

The paper correctly notes that posterior predictive checks could in principle detect the error (Section 3.4, line 136) and correctly argues that this goes beyond self-consistency (line 136-137). The treatment is fair.

**The sharpness issue** is that the paper sometimes sounds as though it is dismissing posterior predictive checks when it should be *embracing them as evidence for its thesis*. The correct framing is: "The fact that detecting individuation errors requires posterior predictive checks -- which involve generating predictions, comparing them to new data, and revising the model -- shows that conditionalization alone is insufficient. The Bayesian who appeals to the 'Bayesian workflow' (Gelman et al. 2020) has conceded the paper's central claim: that rational belief revision requires more than updating on evidence. It requires model criticism, which is an activity outside the scope of Bayes' theorem."
<!-- CITATION_NEEDED: Gelman, A., Vehtari, A., Simpson, D., et al. (2020). "Bayesian Workflow." arXiv:2011.01808. Verify this exists and is the correct reference. -->

---

## Does the Paper Prove Too Much? Would the Critique Defeat Critical Rationalism?

This is the most important meta-question for the paper's credibility. The answer is: **the paper is vulnerable here, but the vulnerability is manageable.**

### The worry

The paper argues that correct evidence individuation requires knowledge of the causal structure, which is what inquiry is supposed to produce. If this is a fatal problem for Bayesianism, why isn't it a fatal problem for every framework?

A Critical Rationalist also needs to know the dependency structure to evaluate whether a test is "independent." If a CR agent subjects her hypothesis to what she thinks are three independent tests, but the tests all share a common cause, she will falsely conclude the hypothesis is "well-corroborated" when it has really survived only one test. The individuation problem affects the assessment of corroboration just as it affects the computation of posteriors.

### The paper's actual position (implicit but needs to be explicit)

The paper's thesis is not "Bayesianism cannot handle individuation and other frameworks can." The thesis is "Bayesian epistemology claims to be a complete, self-sufficient account of rational belief revision, and this claim fails because the framework requires an input it cannot produce." The asymmetry is:

- **Bayesianism** claims self-sufficiency: all rational belief revision reduces to conditionalization. The individuation problem shows this claim is false.
- **Critical Rationalism** does not claim a mechanical procedure for belief revision. It explicitly acknowledges that inquiry requires creative conjecture, theoretical insight, and non-algorithmic reasoning. The individuation problem is consistent with CR's self-understanding; it is inconsistent with Bayesianism's self-understanding.

The paper makes this point in several places (e.g., Section 2.3: "Bayesianism does not have this luxury") but never assembles it into a crisp, quotable statement. It should.

### The vulnerability

If the paper is read as claiming "individuation is a problem for Bayesianism and not for other frameworks," it proves too much and will be dismissed. If it is read as claiming "individuation is a problem for the specific philosophical thesis that rational belief revision = conditionalization," it is precise and defensible. The paper needs to ensure readers get the second reading, not the first.

**Suggestion:** Add a clear statement, perhaps in Section 8.3 (What This Paper Establishes -- And What It Does Not): "We do not claim that non-Bayesian frameworks escape the individuation problem entirely. Determining the causal structure of one's evidence is a hard problem for any framework. What we claim is that Bayesian epistemology's specific commitment -- that rational belief revision consists in conditionalization on evidence -- makes the individuation problem a *foundational* rather than *practical* difficulty. A framework that does not reduce all belief revision to a mechanical procedure applied to pre-individuated evidence is not defeated by the observation that pre-individuation is hard. A framework that does is."

---

## Summary of Pass 2 Issues by Severity

### CRITICAL (must address)

1. **The "just model misspecification" dismissal needs a crisper assembled rebuttal** (L1). This is the single most likely path to paper dismissal by the target audience. The three-part answer exists in the paper but is scattered across Sections 3, 5.2, and 5.4. Assemble it.

### MODERATE (should address)

2. **Convergence theorems still not explicitly addressed** (N1). A Bayesian will invoke "priors wash out." The paper must note that convergence requires shared likelihoods, which is exactly what is in dispute.

3. **"Proves too much" worry not fully resolved for gravitational lensing / dark matter** (N2). Need to distinguish "GR is needed to individuate lensing data *as evidence for GR*" from "GR is needed to individuate lensing data for any purpose."

4. **Cox's theorem not addressed** (N3). One paragraph suffices. The LessWrong audience treats this as foundational.

5. **Solomonoff section's representation argument needs the invariance theorem response** (Fix 1 residual). The "additive constant" objection is predictable and should be preempted.

6. **Posterior predictive check concession could be sharpened into an offensive weapon** (Fix 2 residual). The appeal to posterior predictive checks *concedes the paper's thesis*, and the paper should say so more forcefully.

7. **Confidence Inflation Lemma's "lemma" vs. "conjecture" status** (Fix 4 residual). Either prove it or call it a conjecture.

8. **Self-reinforcement claim (failure mode b) conflates logical and psychological channels** (Fix 3 residual). High confidence in $H$ does not logically prevent model checking.

9. **Section 8.5 conclusion leads with CR in a way that will alienate the target audience** (L3). Restructure to lead with structural insight.

10. **Hierarchical models rebuttal should concede partial success, then show the limitation with a micro-example** (fairness to hierarchical Bayes).

11. **Bob as strawman -- Naive Bayes classifiers point** (L2). If not yet added, include the reference to actual deployed systems that assume conditional independence.

### MINOR (nice to fix)

12. **Missing Hutter (2004) citation** in Section 5.7.
13. **Prediction markets / calibration track records** -- one sentence suffices.
14. **Section 1.4 roadmap still does not match actual section numbers** (from pass 1, apparently unfixed).

---

## Overall Assessment

The paper has improved substantially from pass 1. The four targeted fixes address the most acute vulnerabilities:

- The Solomonoff section (5.7) closes the biggest gap for the LessWrong audience.
- The undetectability scoping is now honest and precise.
- The chicken-and-egg restructuring converts a vulnerable circularity argument into a focused three-failure-mode argument that concedes what it should and attacks where it is strongest.
- The Confidence Inflation Lemma restriction is transparent and well-documented.

The remaining issues fall into two categories. First, there are **assembling problems**: the paper has the right ingredients for answering the model-misspecification objection and the "proves too much" worry, but they are scattered across sections rather than concentrated where a skeptical reader will look for them. Second, there are **missing engagements**: convergence theorems and Cox's theorem are standard Bayesian touchstones that the paper still does not address, and their absence will look like oversight to informed readers.

The single highest-priority fix for pass 3 is the model-misspecification rebuttal assembly (issue L1/CRITICAL above). If a LessWrong reader finishes Section 5 thinking "this is just model misspecification, and the author doesn't understand that," the formal results will not save the paper's reception. The rebuttal ingredients are all present -- they just need to be assembled in one place with force and clarity.

If the moderate issues are addressed, this paper will be highly resistant to dismissal by sophisticated Bayesians. The formal machinery is solid, the examples are well-chosen, and the philosophical argument -- once properly insulated -- identifies a genuine structural limitation that no existing Bayesian defense fully resolves.
