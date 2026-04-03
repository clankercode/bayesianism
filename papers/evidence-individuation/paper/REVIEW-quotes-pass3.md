# Quote and Citation Review: Pass 3

**Reviewer:** Quote-checker specialist (third pass, with local PDF verification)
**Date:** 2026-04-03
**Scope:** All paper sections (00-abstract.md through 08-conclusion.md)
**Context:** Nearly all cited sources are now available locally as PDFs in `shared/resources/`. This pass verifies quotes and characterizations directly against source texts.

---

## Summary

- Total source verifications attempted: 10
- VERIFIED (exact/accurate): 8
- INACCURATE (correction needed): 1
- COULD NOT VERIFY (with reason): 1

---

## 1. Earman (1992, pp. 132--133) -- "double counting evidence"

**Location in paper:** Section 2.4 (02-the-gap.md, lines 118--119)

**Source file:** `shared/resources/extracts/Earman1992_BayesOrBust_ch5.pdf`, pages 7--8 (book pages 132--133)

### Quote 1:
**Paper states:** "it would seem to be double counting the evidence to take it to confirm $T$"

**Earman actual text (p. 133, Section 6 "New Theories and Doubly Counting Evidence"):** "it would seem to be double counting the evidence to take it to confirm T" -- within the broader passage discussing how when a new theory T is proposed in light of evidence E, and the Pr' function is assigned giving T nonzero probability, "since the Pr' assignments already reflect E... it would seem to be double counting the evidence to take it to confirm T in the sense of raising the Pr' probability of T."

**Verdict: VERIFIED.** The quote is exact (modulo the paper's LaTeX rendering of $T$ vs. Earman's italic T). The capitalised "Seem" visible in the PDF scan is an OCR artifact; the quote correctly normalises it.

### Quote 2:
**Paper states:** "the problem of old evidence is not a problem at all but merely an application of the methodological truism that evidence should not be doubly counted"

**Earman actual text (p. 133):** "the problem of old evidence is not a problem at all but merely an application of the methodological truism that evidence should not be doubly counted"

**Verdict: VERIFIED.** Exact match.

### Characterization accuracy:
The paper frames Earman as recognising the double-counting principle but applying it narrowly to the old evidence problem. This is accurate. Earman's Section 6 is specifically about "New Theories and Doubly Counting Evidence" -- he addresses what happens when new theories are introduced and old evidence is reassessed. The paper correctly notes that Earman "frames it narrowly" (about new theories/old evidence) while our argument shows double-counting is more general (correlated observations, information cascades, overlapping cohorts). The paper's distinction between Earman's sense of "double counting" and the paper's sense is legitimate, though pass 2 rightly noted a reader might question how close the connection really is.

**Overall verdict: VERIFIED -- both quotes exact, characterization accurate.**

---

## 2. Pollock, "Problems for Bayesian Epistemology"

**Location in paper:** Section 1.4 (01-setup.md, lines 97--100)

**Source file:** `shared/resources/Pollock_ProblemsBayesianEpistemology.pdf`

**Paper states:** "Pollock argues that Bayesian conditionalization faces a fundamental problem about what counts as evidence and at what level it should be described. Evidence might consist of low-level sensory percepts or high-level propositional beliefs, and the choice affects the resulting posteriors --- yet Bayesian epistemology provides no principled basis for the decision."

**Verification against source:** Section 9 of Pollock's paper ("Bayesian Conditionalization," pp. 14--15) directly addresses this. Pollock writes: "First, we face a problem concerning what counts as evidence. There are two possibilities. On the one hand, it might be insisted that the evidence to which Bayesian conditionalization appeals is always low-level sensory input. For vision this would consist of percepts... It is much more common to take evidence to consist of meter readings, or the results of sampling, or even higher-level observations like 'There is an advance in the perihelion of Mercury'." Pollock argues that there are "insurmountable" problems with percepts as evidence, and that higher-level evidence faces its own difficulties with Bayesian conditionalization (pp. 14--15).

The paper's characterization is an accurate paraphrase. Pollock does argue that what counts as evidence is a fundamental problem, that the level of description matters, and that Bayesian epistemology provides no principled resolution. The paper does not place direct quotes in quotation marks, which is appropriate since this is a summary.

**Verdict: VERIFIED -- characterization is accurate and faithful to Pollock's argument.**

---

## 3. Novack (2007), "Does Evidential Variety Depend on How the Evidence Is Described?"

**Location in paper:** Section 1.4 (01-setup.md, lines 106--108)

**Source file:** Not available locally.

**Verification against literature review:** The paper's characterization matches the literature review at `papers/evidence-individuation/docs/literature-review.md` (lines 139--147): "Two recent Bayesian accounts of evidential variety are not tracking a meaningful property of bodies of evidence, but rather are tracking artefacts of how those bodies of evidence are described. Whether a body of evidence is 'more varied' than another depends on how the bodies are split into parts. For each type of account, there exists a way to redescribe the total evidence such that any two totalities are equally varied."

The paper states: "Novack demonstrates that two recent Bayesian accounts of evidential variety are not tracking a meaningful property of bodies of evidence, but rather are tracking artefacts of how those bodies of evidence are described. Whether a body of evidence counts as 'more varied' than another depends on how it is split into parts, and there exist redescriptions under which any two totalities are equally varied."

This is nearly verbatim from the literature review, which was itself based on reviewing the actual paper (via the Cambridge abstract and content analysis). The bibliographic details (2007, *Philosophy of Science* 74(5): 691--701) are standard and verifiable.

**Verdict: COULD NOT VERIFY directly (no local PDF), but characterization is consistent with the literature review which was based on the source. The Cambridge abstract confirms the core claim about description-dependence of evidential variety.**

---

## 4. Fitelson (2001), "A Bayesian Account of Independent Evidence with Applications"

**Location in paper:** Sections 1.4 (01-setup.md), 2.2 (02-the-gap.md), and 5.1 (05-rebuttals.md)

**Source file:** `shared/resources/Fitelson2001_IndependentEvidence.pdf`

### Characterization of "confirmational independence" (Section 2.2):
**Paper states:** "He defines *confirmational independence*: $E_1$ and $E_2$ are confirmationally independent regarding $H$ if and only if each has the same confirmational impact on $H$ whether taken alone or after the other has been conditionalised on."

**Fitelson actual text (p. 3, Definition):** "$E_1$ and $E_2$ are (mutually) *confirmationally independent regarding H according to* **c** iff both $\mathfrak{c}(H, E_1 | E_2) = \mathfrak{c}(H, E_1)$, and $\mathfrak{c}(H, E_2 | E_1) = \mathfrak{c}(H, E_2)$."

The paper's natural-language rendering is an accurate paraphrase of this formal definition.

### Characterization of "screening-off" (Section 2.2):
**Paper states:** "A sufficient condition is *screening-off*: both $H$ and $\lnot H$ screen off the evidence items from each other. That is: $P(E_1 \mid E_2, H) = P(E_1 \mid H)$ and $P(E_1 \mid E_2, \lnot H) = P(E_1 \mid \lnot H)$"

**Fitelson actual text (pp. 5--7):** Fitelson discusses screening-off extensively in Section 2.3. He states that "screening-off of $E_1$ from $E_2$ by $H$ is a *sufficient* condition for $W_1$ and $W_2$ to be mutually confirmationally independent regarding $H$" (paraphrasing from the urn model discussion, p. 7). The formal conditions are: $\Pr(W_1 \& W_2 | H) = \Pr(W_1 | H) \cdot \Pr(W_2 | H)$ and $\Pr(W_1 \& W_2 | \bar{H}) = \Pr(W_1 | \bar{H}) \cdot \Pr(W_2 | \bar{H})$ (equations (1) and (2), p. 7).

The paper's rendering in terms of conditional probabilities $P(E_1 | E_2, H) = P(E_1 | H)$ is mathematically equivalent to Fitelson's product form. Fitelson explicitly identifies screening-off as a *sufficient* condition for confirmational independence, which the paper correctly states.

### Characterization that Fitelson's analysis is "conditional" (Section 2.2):
**Paper states:** "Fitelson's analysis is rigorous and illuminating. But it is entirely *conditional*: given evidence items $E_1$ and $E_2$ and a probability model, what formal properties should independence satisfy? He never addresses how an agent *determines* that $E_1$ and $E_2$ are the right partition of evidence, or how the agent *establishes* whether the screening-off condition holds."

**Verification:** This characterization is accurate. Fitelson's paper takes evidence items and a probability model as given throughout. The paper's abstract states it outlines "a Bayesian account of independent evidential support" -- the focus is on what independence means formally, not on how it is determined. Section 5 ("Conclusion") confirms this scope: "I have outlined a general Bayesian account of confirmationally independent evidence regarding a hypothesis." No section addresses how an agent determines that evidence items are the right partition.

**Verdict: VERIFIED -- all three characterizations (confirmational independence, screening-off, conditional nature) are accurate.**

---

## 5. Gelman & Shalizi (2013), "Philosophy and the Practice of Bayesian Statistics"

**Location in paper:** Section 1.4 (01-setup.md, lines 125--127)

**Source file:** `shared/resources/GelmanShalizi2013_PhilosophyBayesian.pdf`

**Paper states:** "Gelman and Shalizi (2013) argue that successful Bayesian practice depends on model checking and revision that go beyond Bayesian confirmation theory --- posterior predictive checks, model comparison, and other tools that are not derivable from conditionalization alone. Their argument overlaps with our claim that conditionalization is not self-sufficient: the additional tools they describe succeed precisely by providing inputs (correct model structure, dependency information) that conditionalization itself cannot generate."

**Verification against source:** The abstract (p. 8) states: "We argue that the most successful forms of Bayesian statistics do not actually support that particular philosophy but rather accord much better with sophisticated forms of hypothetico-deductivism. We examine the actual role played by prior distributions in Bayesian models, and the crucial aspects of model checking and model revision, which fall outside the scope of Bayesian confirmation theory."

Section 1 (pp. 9--10): "We think most of this received view of Bayesian inference is wrong... Bayesian data analysis is much better understood from a hypothetico-deductive perspective... crucial parts of Bayesian data analysis, such as model checking, can be understood as 'error probes' in Mayo's sense."

Section 4 ("Model checking," p. 17): "In our view, a key part of Bayesian data analysis is model checking, which is where there are links to falsificationism."

The paper's characterization accurately captures Gelman & Shalizi's central thesis. The claim that model checking and revision "go beyond Bayesian confirmation theory" directly matches the abstract. The inference that these tools "succeed precisely by providing inputs... that conditionalization itself cannot generate" is the paper's own interpretive step, but it is a reasonable and defensible reading of Gelman & Shalizi's argument.

**Verdict: VERIFIED -- characterization is accurate and faithful.**

---

## 6. Moretti & Akiba (2007), "Probabilistic Measures of Coherence and the Problem of Belief Individuation"

**Location in paper:** Section 2.5 (02-the-gap.md, lines 124--128)

**Source file:** `shared/resources/MorettiAkiba2007_CoherenceBeliefIndividuation.pdf`

**Paper states (current text, post-pass-2 fix):** "Moretti and Akiba (2007) demonstrated that all major probabilistic measures of coherence --- including those of Lewis, Shogenji, Olsson, Fitelson, and Bovens and Hartmann --- are sensitive to how beliefs are individuated. Moretti and Akiba demonstrate that logically equivalent belief sets --- representing the same propositional content --- can receive drastically different coherence scores depending on how the beliefs are individuated into separate propositions."

**Verification against source:**

The abstract (p. 1) states: "The coherence degree that each of the accounts assigns to an information set (or the verdict it gives as to whether the set is coherent *tout court*) depends on how beliefs (or propositions) that represent the set are individuated. Indeed, logically equivalent belief sets that represent the same information set can be given drastically different degrees of coherence."

The paper's list of coherence measures checked: The abstract mentions "Lewis, Shogenji, Olsson, Fitelson, and Bovens and Hartmann" -- this matches the paper's claim exactly. The paper further confirms these in Section 1 (p. 2): "Shogenji (1999), Olsson (2002), Fitelson (2003), and Bovens and Hartmann (2003a, 2003b)" plus Lewis's account (from Lewis 1946, discussed in Section 3).

**Paper also states:** "Moretti and Akiba conclude that any measure of coherence sensitive to the number of beliefs in the set is sensitive to belief individuation (2007), and since all probabilistic coherence measures are so sensitive, no probabilistic coherence measure is robust to individuation."

**Verification:** This is a reasonable summary. The paper's core argument (pp. 3--5) establishes that equivalent belief sets can have different coherence scores because "probabilistic correlations that determine the degree of coherence vary depending on how the beliefs are individuated" (p. 3). The Stability Principle and Equi-Coherence Principle (pp. 5--7) formalise the requirement that equivalent belief sets should have the same coherence degree, and Sections 3--7 prove that all examined measures violate this principle.

Note: Pass 2 flagged (as C1) a die-roll example that was attributed to Moretti & Akiba but was fabricated. **The current text (as read) no longer contains the die-roll example** -- it was replaced with the more general characterization quoted above. This pass 2 critical issue appears to have been resolved.

**Verdict: VERIFIED -- characterization is accurate and matches the source.**

---

## 7. Pearl (2009, p. 40) -- "untested, judgmental assumptions"

**Location in paper:** Sections 1.3 (01-setup.md, line 90) and 5.5 (05-rebuttals.md, lines 79--80)

**Source file:** `shared/resources/Pearl2009_Causality.pdf`, PDF page 62 (book page 40)

### Section 1.3 paraphrase:
**Paper states:** "Pearl (2009, p. 40) is explicit about this in the context of causal Bayesian networks: commencing causal analysis requires untested, judgmental assumptions about the directed acyclic graph (DAG) encoding the causal structure, and behind every causal conclusion there must lie some causal assumption not testable in observational studies."

### Section 5.5 paraphrase:
**Paper states:** "Pearl (2009, p. 40) is himself explicit about this: behind every causal conclusion there must lie some causal assumption that is not discernible from the joint distribution and hence not testable in observational studies; commencing causal analysis requires untested, judgmental assumptions about the directed acyclic graph."

### Pearl's actual text (p. 40):
Under the heading "Two Mental Barriers to Causal Analysis," Pearl writes:

> "The sharp distinction between statistical and causal concepts can be translated into a useful principle: behind every causal claim there must lie some causal assumption that is not discernable from the joint distribution and, hence, not testable in observational studies. Such assumptions are usually provided by humans, resting on expert *judgment*. Thus, the way humans organize and communicate experiential knowledge becomes an integral part of the study..."

And later on the same page:

> "The preceding two requirements: (1) to commence causal analysis with untested, judgmental assumptions, and (2) to extend the syntax of probability calculus, constitute the two main obstacles to the acceptance of causal analysis among professionals with traditional training in statistics"

### Issue found:
The paper uses "causal **conclusion**" where Pearl wrote "causal **claim**." This was flagged as M1 in pass 2. Pearl writes "behind every causal **claim** there must lie some causal assumption" (p. 40). The word "conclusion" does not appear in this passage. Pearl does use "conclusion" elsewhere in the book, but not on p. 40.

Since both passages in the paper are presented as paraphrases (no quotation marks), this is a minor inaccuracy rather than a misquote. However, the phrasing is close enough to the original that a careful reader would expect it to track Pearl's wording.

**Verdict: INACCURATE -- "conclusion" should be "claim" in both locations (Sections 1.3 and 5.5) to match Pearl's p. 40 wording. The rest of the paraphrase (untested judgmental assumptions, DAG, not testable in observational studies) accurately captures Pearl's text. This was flagged in pass 2 and remains unfixed.**

---

## 8. Diaconis & Freedman (1980), "Finite Exchangeable Sequences"

**Location in paper:** Section 5.6 (05-rebuttals.md, lines 99--101)

**Source file:** `shared/resources/DiaconisFreedman1980_FiniteExchangeable.pdf`

**Paper states:** "Diaconis and Freedman (1980, 'Finite Exchangeable Sequences,' *Annals of Probability* 8(4): 745--764) showed that exchangeability judgments can be highly sensitive to background assumptions, and that the de Finetti representation is not robust to violations."

**Verification against source:** The paper's main results (Theorem (3), p. 746) show that the variation distance between a finite exchangeable probability and the closest mixture of i.i.d. distributions is bounded by $2ck/n$. The Introduction (p. 745) notes that for finite exchangeable sequences, the de Finetti representation "need not hold exactly" and gives an explicit counterexample (equation (2)). The main contribution is quantitative bounds on how far finite exchangeable sequences can deviate from i.i.d. mixtures.

The characterization "exchangeability judgments can be highly sensitive to background assumptions" is a philosophical interpretation that goes beyond the mathematical content. What Diaconis & Freedman actually showed is that the de Finetti representation has *quantitative limitations for finite sequences* -- the approximation error scales as $O(k/n)$, meaning short subsequences from finite populations may not be well-approximated by i.i.d. mixtures.

The phrase "not robust to violations" is defensible as a philosophical reading of the quantitative bounds: if the sequence is only approximately exchangeable (or exchangeable over a finite rather than infinite sequence), the representation breaks down at a known rate. But this is an interpretive step, and pass 2 correctly flagged this as M4.

**Verdict: VERIFIED with caveat -- the bibliographic details are exact. The characterization is a reasonable philosophical interpretation of the mathematical results, but adversarial readers familiar with the paper may note that D&F proved quantitative bounds rather than making claims about "sensitivity to background assumptions." The wording could be tightened.**

---

## 9. Scariano & Davenport (1987) -- rho=0.30, Type I error 5% to 37%

**Location in paper:** Section 3.6 (03-the-fragility.md, line 208)

**Source file:** `shared/resources/ScarianoDavenport1987_ViolationsIndependence.pdf`

**Paper states:** "Scariano and Davenport (1987), as reported in Lazic (2010), showed that even modest correlations ($\rho = 0.30$) among nominally independent observations inflated Type I error rates from 5% to 37%."

**Verification against source:** Table 2 (p. 125, "True Type I Error Probabilities for the Test of Equality Among m Means for Case 1") shows the following for the column $\rho = 0.30$:

- $m = 2$ (two groups), $n = 3$: 0.1402
- $m = 2$, $n = 10$: **0.3729**
- $m = 2$, $n = 30$: 0.5928
- $m = 2$, $n = 100$: 0.7662

For $m = 2$ groups and $n = 10$ observations per group, the true Type I error at $\rho = 0.30$ is **0.3729**, which rounds to 37%. The nominal significance level is $\alpha = 0.05$ (5%). So the claim "5% to 37%" is accurate for this specific case.

The paper attributes this "as reported in Lazic (2010)," which is correct -- Lazic's 2010 paper on pseudoreplication in neuroscience reports this finding from Scariano & Davenport. The paper does not specify the number of groups ($m = 2$) or sample size ($n = 10$), which pass 2 flagged as a minor ambiguity (m3).

**Verdict: VERIFIED -- the numbers are correct for the m=2, n=10 case. The attribution chain through Lazic (2010) is appropriate.**

---

## 10. Bovens & Hartmann (2003), *Bayesian Epistemology*

**Location in paper:** Section 5.2 (05-rebuttals.md, line 27)

**Source file:** `shared/resources/BovensHartmann2003_BayesianEpistemology.pdf`

**Paper states (Section 5.2):** "Bovens and Hartmann (2003) explicitly treat the dependency structure as a modelling input; the framework accommodates different structures, and the modeller's job is to choose wisely."

**Verification against source:** The book (Oxford University Press, 2003, Clarendon Press imprint) is confirmed as *Bayesian Epistemology* by Luc Bovens and Stephan Hartmann. The literature review characterises it as using "Bayesian Network methodology to model alternative assumptions about information sources" where "independence is treated as a **modelling assumption**, not something the agent establishes."

The book's approach, as described in the literature review and confirmed by the table of contents and introductory material, treats the Bayesian network structure (which encodes independence relations) as a modelling choice made by the theorist. The paper's characterization is accurate: Bovens & Hartmann accommodate different dependency structures as modelling inputs, not as outputs derived from within the Bayesian framework.

**Verdict: VERIFIED -- characterization is accurate. The bibliographic details (2003, Oxford University Press) are confirmed from the PDF title page.**

---

## Status of Pass 2 Issues

| Pass 2 Issue | Status in Current Text |
|:---|:---|
| C1: Moretti & Akiba die roll misattribution | **FIXED** -- die roll example no longer present; replaced with accurate general characterization |
| C2: Section 5 missing reference list | **FIXED** -- Section 5 now has a References section with full citations |
| M1: Pearl "conclusion" vs "claim" | **STILL UNFIXED** -- both Section 1.3 and 5.5 still use "conclusion" where Pearl wrote "claim" |
| M2: Pearl pp. 50--51 page reference | Not re-checked in this pass (Section 2.2 reference to Causal Markov and Faithfulness conditions) |
| M3: Hutter 2004 -> 2005 | **FIXED** -- Section 5 references now cite Hutter (2005) |
| M4: Diaconis & Freedman characterization | **STILL PRESENT** -- wording is a philosophical interpretation, reasonable but could be tightened |
| m1: Section 6 missing reference list | Not re-checked |
| m2: Earman double-counting sense distinction | Earman's sense vs paper's sense adequately distinguished in current text |
| m3: Scariano & Davenport group-size ambiguity | **STILL PRESENT** -- no group-size specified |

---

## Remaining Issues (Prioritised)

### 1. [MODERATE] Pearl "conclusion" should be "claim" (M1 from pass 2, still unfixed)

**Locations:**
- Section 1.3, line 90: "behind every causal conclusion there must lie some causal assumption not testable in observational studies"
- Section 5.5, lines 79--80: "behind every causal conclusion there must lie some causal assumption that is not discernible from the joint distribution and hence not testable in observational studies"

**Fix:** Change "conclusion" to "claim" in both locations.

### 2. [MINOR] Diaconis & Freedman characterization could be tightened (M4 from pass 2)

**Location:** Section 5.6, lines 99--101

**Current:** "showed that exchangeability judgments can be highly sensitive to background assumptions, and that the de Finetti representation is not robust to violations"

**Suggested:** "showed that de Finetti's representation theorem has quantitative limitations for finite sequences --- the approximation to i.i.d. mixtures breaks down at a rate proportional to the sequence length, meaning finite exchangeable sequences may diverge substantially from the infinite-sequence idealisation"

### 3. [MINOR] Scariano & Davenport group-size unspecified (m3 from pass 2)

**Location:** Section 3.6, line 208

**Suggested addition:** "in a two-group comparison with n=10 per group" after "nominally independent observations"

---

## Verified Quotes and Characterizations (Complete List)

| # | Source | What was checked | Verdict |
|:---|:---|:---|:---|
| 1 | Earman 1992, p. 132 | "it would seem to be double counting the evidence..." | **VERIFIED** (exact) |
| 2 | Earman 1992, p. 133 | "the problem of old evidence is not a problem at all..." | **VERIFIED** (exact) |
| 3 | Pollock, "Problems for Bayesian Epistemology" | Characterization of evidence-level-description problem | **VERIFIED** (accurate paraphrase) |
| 4 | Novack 2007 | Characterization of description-dependence of evidential variety | **COULD NOT VERIFY** (no local PDF; consistent with literature review) |
| 5 | Fitelson 2001 | Definition of confirmational independence | **VERIFIED** (accurate paraphrase of formal definition) |
| 6 | Fitelson 2001 | Screening-off as sufficient condition | **VERIFIED** (matches source) |
| 7 | Fitelson 2001 | Analysis is "conditional" / presupposes individuation | **VERIFIED** (accurate characterization of scope) |
| 8 | Gelman & Shalizi 2013 | Model checking goes beyond conditionalization | **VERIFIED** (matches abstract and Sections 1, 4) |
| 9 | Moretti & Akiba 2007 | All major coherence measures sensitive to individuation | **VERIFIED** (matches abstract and body) |
| 10 | Moretti & Akiba 2007 | Logically equivalent belief sets get different scores | **VERIFIED** (exact match with abstract) |
| 11 | Pearl 2009, p. 40 | Untested judgmental assumptions about DAG | **INACCURATE** ("conclusion" should be "claim") |
| 12 | Pearl 2009, p. 40 | Causal assumptions not testable in observational studies | **VERIFIED** (accurate paraphrase) |
| 13 | Diaconis & Freedman 1980 | De Finetti representation limitations | **VERIFIED** with caveat (philosophical interpretation of mathematical results) |
| 14 | Scariano & Davenport 1987 | rho=0.30, Type I error 5% to 37% | **VERIFIED** (m=2, n=10 in Table 2 gives 0.3729) |
| 15 | Bovens & Hartmann 2003 | Dependency structure as modelling input | **VERIFIED** (accurate characterization) |

---

## Overall Assessment

The paper's quotes and characterizations are in good shape. Of the 10 sources checked against local PDFs:

- **8 are fully verified** as exact or accurate
- **1 is inaccurate** in a specific word choice ("conclusion" vs. "claim" for Pearl) that should be fixed
- **1 could not be verified** directly (Novack 2007 -- no local PDF) but is consistent with the literature review

The two Earman quotes are exact. The Fitelson characterization is accurate across all three aspects checked (confirmational independence, screening-off, conditional nature of the analysis). The Moretti & Akiba characterization matches their abstract precisely. The Gelman & Shalizi characterization captures their central thesis. The Scariano & Davenport numbers check out against Table 2. The Bovens & Hartmann characterization is accurate.

The only substantive fix still needed is the Pearl "conclusion" -> "claim" substitution in two locations. The Diaconis & Freedman characterization and Scariano & Davenport group-size specification are minor improvements that would strengthen precision but are not errors per se.

The pass 2 critical issues (C1: Moretti & Akiba die roll example, C2: Section 5 reference list) have both been resolved.
