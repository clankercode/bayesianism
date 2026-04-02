# Remaining Issues: Compiled from All Five Reviews

**Compiled:** 2026-04-02
**Sources:** REVIEW.md (full), REVIEW-bayesian.md (adversarial), REVIEW-math.md (proofs), REVIEW-argument.md (reasoning), REVIEW-quotes.md (citations)

---

## Issues Still Open

### CRITICAL

**C1. Sprenger (2020) attribution is likely inaccurate (02-trilemma.md, line ~51 and references)**
- Sources: REVIEW-quotes.md Quote 7, REVIEW.md C1 (subset)
- The paper characterizes Sprenger (2020) "The Objectivity of Subjective Bayesianism" as treating catch-all likelihood as a sensitivity parameter. This does not match the paper's actual content. The catch-all is not the central concern of Sprenger (2020). Either locate the correct Sprenger paper (possibly Sprenger & Hartmann 2019, *Bayesian Philosophy of Science*) or remove the attribution.

**C2. Fitelson (2007) attribution is likely inaccurate (02-trilemma.md, line ~101 and references)**
- Sources: REVIEW-quotes.md Quote 11
- "Likelihoodism, Bayesianism, and Relational Confirmation" is unlikely to be the right paper for the claim that Fitelson "observes that the catch-all creates fundamental difficulties." The paper's focus is on relational confirmation theory, not specifically the catch-all. Verify or replace with the correct Fitelson paper.

**C3. Yudkowsky "last invention" quote is unfounded (04-failed-defenses.md, Section 4.4)**
- Sources: REVIEW-quotes.md Quote 25
- The phrase "or words to that effect" is an admission this is not a real quotation. The LessWrong community will investigate. Either find the exact source and quote, or convert to a paraphrase with proper citation. The phrase "the last invention that needs to be made" is commonly associated with AGI, not Solomonoff induction specifically.

**C4. Gelman et al. (2013) quotation is misleading (04-failed-defenses.md, Section 4.5)**
- Sources: REVIEW-quotes.md Quote 31
- The quoted material fuses Box's aphorism ("all models are wrong, but some are useful" -- correctly attributed separately to Box 1976) with the paper's own reconstruction of Gelman et al.'s framing. The quotation marks imply a direct quote from Gelman et al. (2013) that likely does not exist. Remove quotation marks or verify a direct passage with page number.

**C5. Yudkowsky "how to actually change your mind" citation is missing (01-setup.md, Section 1.3; 04-failed-defenses.md, Section 4.5)**
- Sources: REVIEW-quotes.md Quotes 3 and 28
- The sequence "How to Actually Change Your Mind" is about rationality broadly, not specifically about Bayesian reasoning as a framework. The paper uses the sequence title as if it were a specific characterization of Bayesian updating. A specific LessWrong post and passage must be cited, or the framing must be adjusted.

**C6. 65+ CITATION_NEEDED markers remain across all paper files**
- Sources: REVIEW.md C1, REVIEW-quotes.md throughout
- Count as of current state: ~65 CITATION_NEEDED markers in paper files (excluding review files). Many are for direct attributions that could be wrong (Earman chapter numbers, Shimony's exact term, etc.). Every marker must be resolved before publication.

### IMPORTANT

**I1. Earman (1992) Ch. 7 attribution is suspect (01-setup.md, Section 1.1)**
- Sources: REVIEW-quotes.md Quote 1
- The phrase "not an innocuous assumption" about the partition requirement is attributed to Earman 1992, Ch. 7. But Ch. 7 covers old evidence and dynamic coherence. The partition discussion is more likely in Ch. 1 or Ch. 3-4. The paper itself has a CITATION_NEEDED note acknowledging this uncertainty. Must verify correct chapter.

**I2. Section 2.4 trilemma exhaustiveness argument is too brief (02-trilemma.md)**
- Sources: REVIEW.md I1, REVIEW-argument.md (trilemma section), REVIEW-bayesian.md (Section 2 review)
- The trilemma is asserted exhaustive in one paragraph. A critic could propose options that blur boundaries (assign a *distribution* over P(E|H_c); use a decision-theoretic approach; assign fuzzy/vague values). These are arguably subsumed by existing horns, but this should be made explicit. The text does say "There is no fourth option" but doesn't engage the most plausible "fourth options" to show why they reduce to existing horns. (The new Section 4.7 on imprecise probabilities and 4.8 on hierarchical Bayes partially address this elsewhere, but Section 2.4 itself should cross-reference them.)

**I3. Inconsistency between Section 2 and Section 4 convergence scenarios (02-trilemma.md vs 04-failed-defenses.md)**
- Sources: REVIEW.md I2
- Section 2 uses likelihoods (0.7, 0.4, 0.6) while Section 4 uses (0.7, 0.4, 0.3). The current text has a parenthetical noting this is "a distinct scenario" -- which is an improvement. But the scenarios are close enough to seem like they should be the same. Either unify them or make the difference more prominent (not just a parenthetical).

**I4. "Proves too much" response needs strengthening (multiple locations)**
- Sources: REVIEW.md I3, REVIEW-argument.md (Section 4 review), REVIEW-bayesian.md (Section 7 review)
- Addressed in three places (Sections 2.4, 4.7-area, and 5.3) with slightly different responses. The core rebuttal is correct but the paper doesn't address the rejoinder: a critical rationalist who must *decide* (fund research? deploy technology?) faces an analogous quantitative problem at the decision stage. Should consolidate into one thorough treatment and acknowledge that alternatives have decision-stage challenges.

**I5. Demo 3 interpretation is slightly unfair (06-computational-demos.md, Section 6.3)**
- Sources: REVIEW.md I4, REVIEW-bayesian.md (Section 6 review), REVIEW-argument.md (Section 6 review)
- The text says "The Bayesian machinery, applied in good faith with reasonable parameters, leads every agent to the wrong conclusion" and labels outcomes "(WRONG)." A Bayesian would respond that endorsing Newton was rational given available theories. The point should be reframed: the problem is not that agents endorse Newton, but that the posterior purports to be an absolute credence (76% chance Newton is *true*) rather than a relative ranking, and the degree of misplaced confidence depends on an unassignable parameter.

**I6. Section 5.1 table is initially confusing (05-connections.md)**
- Sources: REVIEW.md I5, REVIEW-bayesian.md (Section 5 review), REVIEW-argument.md (Section 5 review)
- The table shows three rows with the same product p_c * lambda_c = 0.150 but different posteriors. The text explains this correctly, but the initial framing ("both unknowns enter the same calculation") might lead readers to expect identical posteriors. Add a preamble note that named priors must sum to 1 - p_c, so changing p_c while holding the product constant requires rescaling.

**I7. "Three problems are one" thesis overstates the mathematical result (05-connections.md)**
- Sources: REVIEW-argument.md (Section 5 review), REVIEW-bayesian.md (Section 5 review)
- The priors problem exists in closed-world settings where the catch-all is absent. The analysis shows structural entanglement and a common root, not strict identity. Should qualify: "In open-world settings, the three problems share a common structural root" or "three manifestations of a single structural deficit."

**I8. Self-undermining argument is sketched but not developed (05-connections.md, Section 5.3)**
- Sources: REVIEW.md (via REVIEW-bayesian.md), REVIEW-argument.md (Section 5 review)
- Section 5.3 defers "full development" to future work. Either develop sufficiently to be evaluable or reduce the prominence of the sketch.

**I9. CR alternative is undersold and under-challenged (07-conclusion.md, Section 7.4)**
- Sources: REVIEW.md I3 (partial), REVIEW-bayesian.md (Section 7 review), REVIEW-argument.md (Section 7 review)
- LessWrong readers will ask: "How does CR handle quantitative decision-making under uncertainty?" The paper should add a brief acknowledgment that CR does not directly deliver quantitative decision guidance, and that this is a genuine open problem for the CR program. The current comparison to CR is gestural throughout.

**I10. Horn A's "no value to estimate" claim may overstate (02-trilemma.md, Section 2.1)**
- Sources: REVIEW-bayesian.md (Section 2 review)
- The text says P(E|H_c) "is not the kind of quantity that *has* a value to be estimated." A Bayesian could argue the value exists in principle (it's a well-defined weighted average). The paper's actual argument supports the weaker and more defensible claim: "P(E|H_c) may have a value in principle, but it is structurally inaccessible." Consider softening.

**I11. "Humility-precision dilemma" framing (03-propagation.md, Section 3.4)**
- Sources: REVIEW-bayesian.md (Section 3 review)
- A Bayesian would say this is the formalism correctly propagating uncertainty, not a defect. The paper should more explicitly distinguish between "uncertainty propagation is bad" (weak, easily parried) and "the uncertainty being propagated is manufactured by an arbitrary forced choice, not a genuine reflection of the agent's epistemic state" (strong, paper's actual argument). This distinction should be sharpened.

**I12. Sequential updating divergence needs better framing (03-propagation.md, Section 3.8)**
- Sources: REVIEW-bayesian.md (Section 3 review)
- A Bayesian will note that agents with different likelihood functions trivially diverge (coin analogy). The paper makes the right point (lambda cannot be resolved by evidence, unlike coins) but should press harder on *why* this case is different.

**I13. Section 4.1 should specify which convergence theorem (04-failed-defenses.md)**
- Sources: REVIEW-bayesian.md (Section 4 review)
- The text says "convergence theorems" generically. Should specify: the merging of opinions theorem (Blackwell and Dubins 1962) and its precondition of shared likelihood functions. Doob's theorem assumes the true hypothesis is in the agent's space, begging the question.

**I14. Section 4.2 subjective Bayes rebuttal needs stronger engagement (04-failed-defenses.md)**
- Sources: REVIEW-bayesian.md (Section 4 review)
- A sophisticated subjective Bayesian would say coherence + calibration IS all epistemology can be, and that the paper compares Bayesianism to an unattainable ideal. The rebuttal should more explicitly note: (a) comparison is to Bayesianism's own claims (Jaynes, Yudkowsky), not an external ideal; (b) a coherence constraint that imposes no constraints on the most consequential parameter is a very weak constraint.

**I15. Section 4.6 mischaracterizes weather forecasting (04-failed-defenses.md)**
- Sources: REVIEW-bayesian.md (Section 4 review)
- The paper says weather forecasting operates within well-specified physics (closed-world). A Bayesian would push back: weather models involve model uncertainty, approximate physics, unresolved scales. Better characterized as *near-closed-world* where the true process is likely within the model class.

**I16. Demo 6 shift range reporting inconsistency (05-connections.md vs 06-computational-demos.md)**
- Sources: REVIEW.md M6
- Section 5.2 reports 13.1pp shift. Section 6.4 reports "up to 10 percentage points." These are different scenarios (Section 6.4 has a current summary saying "up to 10 percentage points" and also "a swing of up to 17 percentage points"). The numbers across the text need reconciliation or explicit clarification.

**I17. Hypothesis birth impossibility result is claimed but not proven (07-conclusion.md, Section 7.5)**
- Sources: REVIEW.md M5 (via REVIEW-bayesian.md)
- The paper mentions an impossibility result "in the spirit of Arrow's theorem" for hypothesis birth. If not proved, either include a formal sketch in an appendix or weaken to "we conjecture that..."

### MINOR

**m1. Abstract rounding: "22% to 59%" vs precise "22.4% to 59.3%" (00-abstract.md)**
- Sources: REVIEW.md M1
- The abstract uses "22% to 59%" while Section 3 uses "22.4% to 59.3%." Not wrong, but should be standardized for publication.

**m2. Section 1.2 coin-flip example assumes equal priors without stating them (01-setup.md)**
- Sources: REVIEW.md M3
- The text says "P(fair|E) ~ 0.37" but doesn't state P(fair) = P(biased) = 0.5. Add "with equal priors" or "assuming P(fair) = P(biased) = 0.5."

**m3. "Bayesianism is broken" tone in Section 7.3 (07-conclusion.md)**
- Sources: REVIEW.md M4
- The phrase "Bayesianism is broken for the cases that matter most" is the strongest language in the paper. Consider "indeterminate" or "fails to deliver determinate guidance" for consistency with the paper's otherwise careful tone.

**m4. Deutsch (2011) mention lacks context (07-conclusion.md, Section 7.4)**
- Sources: REVIEW.md M5
- Deutsch is mentioned for extending CR but his specific contribution is not described. Add a brief phrase like "who argues that good explanations are hard to vary without losing their explanatory power."

**m5. Notation inconsistency: lambda vs lambda_c (Sections 3 and 5)**
- Sources: REVIEW.md I6, REVIEW-math.md notation check
- Section 3 uses plain lambda; Section 5 uses lambda_c. The math review notes this is natural in context (Section 5 has multiple catch-alls) but the full review flags it as inconsistent. At minimum, note the convention change where it occurs.

**m6. "Fatal" may overstate the case for Horn B (02-trilemma.md, Section 2.4)**
- Sources: REVIEW-argument.md (Section 2 review)
- Horn B (sensitivity analysis) does not destroy Bayesian reasoning; it limits its aspirations. Consider "each horn is independently incompatible with Bayesian epistemology's strongest claims" instead of "fatal."

**m7. "Ten percent of the maximum possible value" phrasing is imprecise (03-propagation.md, Section 3.5)**
- Sources: REVIEW-math.md (Section 3.5 check)
- The exact ratio W(p_c=0.10)/W(p_c=1.0) is ~0.30, not 0.10. The 10% figure is correct only within the linear approximation. Rephrase to "ten percent of the limiting rate."

**m8. Implicit P(E) > 0 assumption not stated in theorem (03-propagation.md, Section 3.2)**
- Sources: REVIEW-math.md (Theorem check)
- Bayes' theorem requires P(E) > 0. This holds in all interesting cases but should be noted in the theorem statement or as a footnote.

**m9. Implicit S > 0 assumption not stated in Corollary 1 (03-propagation.md, Section 3.3)**
- Sources: REVIEW-math.md (Corollary 1 check)
- The upper bound p_i*l_i/S requires S > 0. State as a condition.

**m10. The Gelman quote about model conditioning (04-failed-defenses.md, Section 4.5)**
- Sources: REVIEW-bayesian.md (Section 4 review)
- May need verification -- the "all models are wrong" portion is Box's aphorism, not Gelman's. See C4 above. Even after fixing C4, verify that the remaining attribution to Gelman is accurate.

**m11. Savage (1954) publisher name inconsistency across sections**
- Sources: REVIEW-quotes.md Quote 30
- References in Section 3 say "Wiley" while Section 4 references say "John Wiley & Sons." Standardize.

**m12. Solomonoff (1964) citation format is unconventional**
- Sources: REVIEW-quotes.md Quote 23
- The combined citation "7(1-2), 1-22, 224-254" for a two-part paper is unusual. Consider separating Part I and Part II.

**m13. "Jaynes calls probability theory 'the logic of science'" used as if a prose claim when it's a subtitle**
- Sources: REVIEW-quotes.md Unmarked Issue 2
- The phrase is the book's subtitle, not a claim Jaynes makes in prose (though he does argue for it). Most precise phrasing: "as Jaynes announces in his title (Jaynes 2003)."

**m14. Demos 1-2 could benefit from showing less dramatic scenarios**
- Sources: REVIEW-argument.md (Section 6 review)
- The paper leads with maximum-spread figures (37pp at p_c=0.50, lambda gap of 0.7). Adding the spread at moderate parameters (e.g., p_c=0.10) would improve balance.

**m15. Model-class conditioning as iterative methodology not fully addressed in Section 2**
- Sources: REVIEW-bayesian.md (Section 2 review), REVIEW-argument.md (Section 2 review)
- The paper treats conditioning on the model class as a permanent commitment. Section 4.10 (iterative model expansion) now addresses this, but Section 2's Horn C3 should cross-reference it.

---

## Citation Verification Needed

All items below have CITATION_NEEDED markers or were flagged by the quote-checker as requiring source verification.

| # | Citation | File | Issue |
|---|----------|------|-------|
| 1 | Earman 1992, Ch. 7 -- "not an innocuous assumption" -- likely wrong chapter (Ch. 1 or 3?) | 01-setup.md, Section 1.1 | WRONG_CHAPTER likely |
| 2 | Jaynes 2003 subtitle confirmation (verified by quote-checker as correct) | 01-setup.md, Section 1.3 | Minor format issue only |
| 3 | Yudkowsky "how to actually change your mind" -- missing specific URL/post | 01-setup.md, Section 1.3 | MISSING_CITATION |
| 4 | Stanford 2006 -- "problem of unconceived alternatives" -- needs chapter/page | 01-setup.md, Section 1.4 | VAGUE_CITATION |
| 5 | Shimony 1970 -- "tempering condition" -- needs page number, verify term is his | 01-setup.md, Section 1.4; 02-trilemma.md, Section 2.1; 03-propagation.md | UNVERIFIED term |
| 6 | Sprenger 2020 -- LIKELY WRONG PAPER for catch-all sensitivity claim | 02-trilemma.md, Section 2.2 | LIKELY_INACCURATE (CRITICAL) |
| 7 | Stanford 2006, Ch. 1 -- specific claim about historical record | 02-trilemma.md, Section 2.3 C2 | VAGUE_CITATION |
| 8 | Sober 2008, *Evidence and Evolution* -- needs chapter/page | 02-trilemma.md, Section 2.3 C3 | VAGUE_CITATION |
| 9 | Fitelson 2007 -- LIKELY WRONG PAPER for catch-all difficulties claim | 02-trilemma.md, Section 2.3 C3 | LIKELY_INACCURATE (CRITICAL) |
| 10 | Earman 1992, Ch. 6 -- "one of the most important results" -- verify exact wording | 04-failed-defenses.md, Section 4.1 | UNVERIFIED wording |
| 11 | Howson and Urbach 2006 -- convergence discussion -- needs chapter | 04-failed-defenses.md, Section 4.1 | VAGUE_CITATION |
| 12 | de Finetti 1937 / Savage 1954 -- standard references, need links/DOIs | 04-failed-defenses.md, Section 4.2 | NO_LINK |
| 13 | Ramsey 1926 -- pages 156-198 need verification for specific edition | 04-failed-defenses.md, references | VAGUE_CITATION |
| 14 | Howson and Urbach 2006, Ch. 3 -- defense of subjective priors | 04-failed-defenses.md, Section 4.2 | VAGUE_CITATION |
| 15 | Jaynes 2003, Ch. 11-12 on MaxEnt | 04-failed-defenses.md, Section 4.3 | VAGUE_CITATION |
| 16 | Shore and Johnson 1980 -- verify volume/pages (likely correct) | 04-failed-defenses.md, Section 4.3 | Needs DOI |
| 17 | Williamson 2010, *In Defence of Objective Bayesianism* -- no chapter/page | 04-failed-defenses.md, Section 4.3 | VAGUE_CITATION |
| 18 | van Fraassen 1989, Ch. 12 -- cube factory -- verify chapter | 04-failed-defenses.md, Section 4.3 | VAGUE_CITATION |
| 19 | Jaynes 2003 on transformation groups -- no chapter/page | 04-failed-defenses.md, Section 4.3 | VAGUE_CITATION |
| 20 | Solomonoff 1964 -- split page ranges -- verify and consider reformatting | 04-failed-defenses.md, Section 4.4 | MINOR format |
| 21 | Hutter 2005, *Universal Artificial Intelligence* | 04-failed-defenses.md, Section 4.4 | NO_LINK |
| 22 | Yudkowsky "last invention" quote on Solomonoff -- CANNOT VERIFY | 04-failed-defenses.md, Section 4.4 | MISSING_CITATION (CRITICAL) |
| 23 | Li and Vitanyi 2008 -- invariance theorem -- needs chapter/page | 04-failed-defenses.md, Section 4.4 | VAGUE_CITATION |
| 24 | Solomonoff convergence theorem -- needs specific reference | 04-failed-defenses.md, Section 4.4 | VAGUE_CITATION |
| 25 | Yudkowsky "how to actually change your mind" -- 2nd occurrence | 04-failed-defenses.md, Section 4.5 | MISSING_CITATION |
| 26 | Edwards, Lindman, and Savage 1963 -- verified but needs DOI | 03-propagation.md / 04-failed-defenses.md | NO_LINK |
| 27 | Gelman et al. 2013 -- misleading quotation -- see C4 | 04-failed-defenses.md, Section 4.5 | LIKELY_INACCURATE (CRITICAL) |
| 28 | Tetlock and Gardner 2015 -- needs chapter/page | 04-failed-defenses.md, Section 4.6 | VAGUE_CITATION |
| 29 | Bayesian networks outperforming clinical judgment -- NO SOURCE given | 04-failed-defenses.md, Section 4.6 | MISSING_CITATION |
| 30 | Walley 1991 -- verify publisher | 04-failed-defenses.md, Section 4.7 | VAGUE_CITATION |
| 31 | Colombo and Series 2012 -- critique of free energy principle | 04-failed-defenses.md, Section 4.11 | CITATION_NEEDED |
| 32 | Popper 1963, *Conjectures and Refutations* -- needs chapter/page | 05-connections.md / 07-conclusion.md | VAGUE_CITATION |
| 33 | van Fraassen 1989 -- partitioning and language dependence -- verify correct source | 05-connections.md, Section 5.2 | UNVERIFIED source |
| 34 | Howson and Urbach 2006, Ch. 12 -- problem of the priors debate | 05-connections.md, Section 5.1 | VAGUE_CITATION |
| 35 | Deutsch 2011, *The Beginning of Infinity* -- verify publisher/year (verified as correct) | 07-conclusion.md, Section 7.4 | Minor -- needs chapter ref |
| 36+ | All remaining CITATION_NEEDED markers in 04-failed-defenses.md (38 total in that file) | 04-failed-defenses.md throughout | Various |

---

## Issues Already Fixed

The following issues from the reviews have been addressed in the current paper state:

1. **Imprecise probabilities defense -- ADDED** (was CRITICAL in REVIEW.md C3 and REVIEW-bayesian.md). Section 4.7 now addresses imprecise probabilities / robust Bayesianism with Walley, Levi, and Joyce engagement.

2. **Hierarchical Bayes / hyperpriors defense -- ADDED** (was CRITICAL in REVIEW-bayesian.md). Section 4.8 now addresses hierarchical Bayesian modeling and the regress argument.

3. **Missing verification script check_propagation_s2.py -- CREATED** (was CRITICAL in REVIEW.md C2 and REVIEW-math.md). The file now exists at `verification/check_propagation_s2.py`.

4. **Phlogiston/heat conflation in Section 1.4 -- FIXED** (was MODERATE in REVIEW.md M7, REVIEW-quotes.md Unmarked Issue 1). The text now correctly distinguishes phlogiston (combustion) from caloric (heat) and uses the caloric vs. kinetic theory contrast.

5. **Corollary 2 monotonicity qualification -- ADDED** (was MODERATE in REVIEW-math.md). Section 3.4 now includes a "Proof scope note" explicitly stating the proof holds with S fixed, and that the stronger claim under the sum-to-one constraint is numerically supported but not formally proved.

6. **Section 4 expanded from 6 to 14 defenses** (addressing multiple missing defense concerns). Added: imprecise probabilities (4.7), hierarchical Bayes (4.8), Bayesian nonparametrics (4.9), iterative model expansion (4.10), Bayesian brain / free energy (4.11), PAC-Bayes learning theory (4.12), pragmatic/decision-theoretic defense (4.13), falsificationist Bayesianism (4.14).

7. **Iterative model expansion addressed** (was MODERATE in REVIEW-bayesian.md and REVIEW-argument.md). Section 4.10 now addresses the iterative Gelman-style workflow.

8. **Bayesian brain / predictive processing addressed** (was MODERATE in REVIEW-argument.md). Section 4.11 now addresses the cognitive/descriptive Bayesian program.

9. **Section 4 convergence scenario explicitly noted as distinct from Section 2** (was IMPORTANT in REVIEW.md I2). Line 21 of Section 4.1 now has a parenthetical clarifying the different scenario parameters.

10. **Abstract updated to mention fourteen defenses** (was "six" in original reviews). The abstract now lists all fourteen defenses by name.
