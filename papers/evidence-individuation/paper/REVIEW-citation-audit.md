# Citation Audit: Point-of-Use Citations

**Date:** 2026-04-03
**Scope:** Sections 00-abstract through 08-conclusion
**Standard:** Every substantive claim attributed to or building on someone else's work must be cited at the point of use, not merely in the Related Work section (1.4) or end-of-section reference lists.

---

## 1. Pollock's "what counts as evidence" concern

**Related Work citation (Section 1.4):** Yes, adequately cited. Pollock is described as arguing that "Bayesian conditionalization faces a fundamental problem about what counts as evidence and at what level it should be described."

**Point-of-use in the body:** MISSING.

Section 2 ("The Foundational Incompleteness") develops at length the argument that the Bayesian framework cannot determine what counts as evidence or at what level to describe it. This is Pollock's exact concern, extended with formal machinery. Pollock is never cited anywhere in Section 2 (or anywhere else outside Section 1.4).

Specific locations where a Pollock citation should appear:

- **Section 2.1, paragraph 4** (the paragraph beginning "The problem generalises. Whenever observations share common causes..."): This paragraph articulates the core insight that "what counts as evidence" is ambiguous. A parenthetical like "(cf. Pollock, who raises the prior question of what counts as evidence and at what level it should be described)" would anchor the claim to its antecedent.

- **Section 2, opening paragraph** (line 1-3 of 02-the-gap.md): The thesis statement that "Bayesian epistemology... requires an input --- the individuation of evidence --- that it cannot supply from its own resources" is the paper's version of Pollock's concern. A citation here would signal that the paper is formalising an existing insight, not claiming novelty for the basic observation. Something like: "The core observation has antecedents in Pollock's critique of what counts as evidence in Bayesian epistemology, but has not been formalised or given quantitative teeth."

**Verdict:** MISSING. Add citation in at least one of the two locations above, preferably the Section 2 opening paragraph.

---

## 2. Novack's description-dependence

**Related Work citation (Section 1.4):** Yes. Novack is described as demonstrating that "two recent Bayesian accounts of evidential variety are not tracking a meaningful property of bodies of evidence, but rather are tracking artefacts of how those bodies of evidence are described."

**Point-of-use in the body:** MISSING.

Novack's result --- that evidential variety is an artefact of description rather than a real property of evidence --- is directly relevant in several places:

- **Section 2.1, paragraph 4** (the paragraph about "total evidence" being ambiguous depending on how it is carved): The claim that "the total evidence can be carved at different joints" is a close paraphrase of Novack's insight applied to Bayesian updating rather than evidential variety. A citation here would be natural: "This ambiguity has a close analogue in Novack's (2007) demonstration that evidential variety itself depends on how the evidence is described."

- **Section 2.5, the Moretti & Akiba discussion** (lines ~126-144 of 02-the-gap.md): The parallel between belief individuation sensitivity and evidence individuation sensitivity is exactly the structural point Novack makes for evidential variety. Mentioning Novack alongside Moretti & Akiba would strengthen the argument: "Novack (2007) demonstrated the analogous result for evidential variety: whether a body of evidence counts as 'varied' depends on how it is described, not on any intrinsic property of the evidence."

- **Section 4** (any of the worked examples where redescription changes the posterior): The examples all demonstrate that a different description of the same observations changes the posterior, which is Novack's thesis instantiated in the updating context.

**Verdict:** MISSING. Add citation in Section 2.1 (paragraph 4) or Section 2.5 (alongside Moretti & Akiba). At least one point-of-use citation is needed.

---

## 3. Stegenga & Menon on robustness and independence

**Related Work citation (Section 1.4):** Yes. Stegenga and Menon (2017) are cited for distinguishing ontic from probabilistic independence and showing that "ontic independence is not sufficient for robustness."

**Point-of-use in the body:** MISSING.

Section 5 discusses independence extensively. The most natural insertion points:

- **Section 5.1** ("Just Use the Correct Joint Likelihood"): The discussion of Fitelson's confirmational independence would benefit from contrasting it with Stegenga and Menon's distinction between ontic and probabilistic independence. The paper already discusses Fitelson here (lines 9-10 of 05-rebuttals.md) but does not mention Stegenga and Menon. A sentence like: "Stegenga and Menon (2017) further complicate the picture by showing that even when evidence sources are ontically independent (physically separate apparatuses), this does not guarantee the probabilistic independence that the factored likelihood requires."

- **Section 5.6** ("Exchangeability and de Finetti"): The discussion of heterogeneous evidence (lines 107-109 of 05-rebuttals.md) --- where galaxy rotation curves, lensing, and CMB observations are not exchangeable --- is precisely the domain where Stegenga and Menon's analysis applies: different "modes" of evidence that may or may not be independent.

Note: Stegenga (2011, the PhD dissertation on multimodal evidence) is also cited in 1.4 for the criteria to individuate evidence modes. This could also be cited in Section 5.6 where heterogeneous evidence modes are discussed.

**Verdict:** MISSING. Add a citation to Stegenga and Menon (2017) in Section 5.1 or 5.6, where independence of evidence is being discussed in the rebuttal context.

---

## 4. Gelman & Shalizi on model checking

**Related Work citation (Section 1.4):** Yes. They are described as arguing that "successful Bayesian practice depends on model checking and revision that go beyond Bayesian confirmation theory."

**Point-of-use in Section 5.4:** PARTIALLY PRESENT but could be stronger.

Section 5.4 ("The Problem Is Merely Practical") discusses the "Bayesian workflow" defense at lines 69-71 of 05-rebuttals.md: "The strongest version of this defense appeals to the Bayesian workflow: posterior predictive checks, cross-validation, and model comparison." This is clearly describing the Gelman-Shalizi position, but **Gelman and Shalizi are not cited by name**. The reader is left to guess whose position this is.

The paper then argues that if this defense succeeds, it "concedes the paper's central point: that Bayesian conditionalization alone is insufficient." This is essentially restating Gelman and Shalizi's own conclusion --- they argue the same thing from within the Bayesian tradition.

**Location for citation:**

- **Section 5.4, the paragraph beginning "The strongest version of this defense..."** (line 69 of 05-rebuttals.md): Should read something like: "The strongest version of this defense appeals to the Bayesian workflow --- posterior predictive checks, cross-validation, and model comparison (Gelman and Shalizi 2013) --- arguing that..."

- Optionally also in the Undetectability Theorem discussion (Section 3.4, line 139 of 03-the-fragility.md), where posterior predictive checks are mentioned as a potential diagnostic: "In particular, *posterior predictive checks* that compare the model's predictions against external data..." --- this would benefit from a Gelman and Shalizi citation since they are the principal advocates of this approach.

**Verdict:** MISSING at point of use. The Bayesian workflow defense in Section 5.4 clearly describes Gelman and Shalizi's position but does not name them. Add an explicit citation.

---

## 5. Jones on individuation-sensitivity in ACH

**Related Work citation (Section 1.4):** Yes. Jones (2018) is cited for showing that "canonical procedures for Analysis of Competing Hypotheses are poorly designed for yielding the same outputs from the same inputs, precisely because they require ad hoc individuation of items of evidence."

**Point-of-use in the body:** MISSING.

Jones's result --- that ACH outputs change with evidence individuation --- is a direct parallel to the paper's central formal result (the Divergence Theorem, Section 3.2). The paper never mentions Jones outside Section 1.4.

Possible insertion points:

- **Section 2, opening or closing paragraph** (02-the-gap.md): Jones provides evidence from a *different* inferential framework (ACH, used in intelligence analysis) that the same structural problem arises. Citing him here would strengthen the claim that evidence individuation is a general problem, not specific to Bayesianism: "Jones (2018) demonstrates the same sensitivity in the non-Bayesian context of Analysis of Competing Hypotheses: different individuations of the same evidence yield different ACH outputs."

- **Section 2.3** ("Asymmetry with Other Frameworks"): This section argues that the individuation problem is specifically acute for Bayesianism compared to alternatives. But Jones's work shows it affects ACH too. Citing Jones here would add nuance: the problem is general, but Bayesianism handles it worse because it demands a definite posterior.

- **Section 3, after the Divergence Theorem** (Section 3.2): A brief note that "Jones (2018) independently demonstrated individuation-sensitivity in ACH, a structured analytic technique; our Divergence Theorem provides the formal counterpart for Bayesian updating."

**Verdict:** MISSING. Add citation in at least one body section (Section 2.3 is the most natural fit, since it discusses cross-framework comparisons).

---

## 6. Earman on double-counting

**Section 2.4 citation:** PRESENT and good. Earman (1992, pp. 132--133) is cited in the discussion of the old evidence problem and double-counting. The exact passage about "double counting the evidence" and the "methodological truism" is quoted with page numbers.

**Point-of-use in Sections 3 and 4:** PARTIALLY MISSING.

- **Section 3** (The Fragility): Section 3 is where the paper develops its formal model of double-counting (Bob treats correlated observations as independent, effectively double-counting the information from the common cause). Earman is not cited anywhere in Section 3. The connection between Earman's "methodological truism" that evidence should not be doubly counted (Section 2.4) and the formal model of double-counting (Section 3) is left implicit.

  Suggested location: **Section 3.1, the final paragraph** (lines 41-42 of 03-the-fragility.md): "Both agents apply Bayes' theorem identically... The divergence arises entirely from *what they take to be one piece of evidence*." A parenthetical here would connect the formal model to the earlier philosophical discussion: "This is the formal counterpart of Earman's (1992, pp. 132--133) observation that evidence should not be doubly counted --- Bob's error is precisely double-counting, formalised as a false independence assumption."

- **Section 4.3** (Correlated Datasets in Science): The meta-analysis discussion mentions Senn (2009) on double-counting but does not cross-reference Earman. Since Earman articulated the principle at the philosophical level and Senn at the statistical level, both should appear. Earman is not strictly required here since Senn is more directly relevant, but a brief cross-reference would strengthen the connection between the philosophical and statistical literatures.

**Verdict:** Partially present. The Section 2.4 citation is excellent. However, Section 3 develops the formal machinery for double-counting without citing Earman, creating a disconnect. Add a brief citation in Section 3.1 or the Section 3.6 information-theoretic discussion.

---

## 7. Senn on meta-analysis double-counting

**Section 4.3 citation:** PRESENT and adequate. Senn (2009) is cited in Section 4.3 (lines 39-41 of 04-examples.md) with a substantive description of his catalogue of double-counting mechanisms in meta-analysis: "overlapping cohorts, multi-arm trials reported as multiple two-arm comparisons, interim analyses treated as independent studies, and pooled control groups shared across treatment comparisons."

**Section 3.5 citation:** PRESENT. Senn is also cited in Section 3.5 (line 177 of 03-the-fragility.md) in the meta-analysis quantitative example.

**Verdict:** ADEQUATE. Senn is cited at both points of use where meta-analysis double-counting is discussed.

---

## 8. Hurlbert / Scariano & Davenport on pseudoreplication

**Section 3.6 citation:** PRESENT and adequate. Hurlbert (1984) is cited by name with the specific finding that "27% of experimental studies in ecology committed this error" (line 208 of 03-the-fragility.md). Scariano and Davenport (1987) are cited via Lazic (2010) with the specific finding that "even modest correlations ($\rho = 0.30$) among nominally independent observations inflated Type I error rates from 5% to 37%."

**Section 8.3 citation:** Hurlbert (1984) is cited again in the conclusion (line 19 of 08-conclusion.md) when noting that "pseudoreplication in ecology and overlapping cohorts in meta-analysis suggest they sometimes do."

**Verdict:** ADEQUATE. Both are cited at point of use with specific empirical findings.

---

## Summary of Findings

| # | Source | Related Work (1.4) | Point-of-use | Verdict |
|:--|:-------|:---:|:---:|:--------|
| 1 | Pollock (what counts as evidence) | Yes | **No** | **ADD to Section 2 opening or Section 2.1** |
| 2 | Novack (description-dependence) | Yes | **No** | **ADD to Section 2.1 or 2.5** |
| 3 | Stegenga & Menon (robustness/independence) | Yes | **No** | **ADD to Section 5.1 or 5.6** |
| 4 | Gelman & Shalizi (model checking) | Yes | **No** (unnamed reference to their position) | **ADD explicit citation to Section 5.4** |
| 5 | Jones (individuation-sensitivity in ACH) | Yes | **No** | **ADD to Section 2.3 or Section 3** |
| 6 | Earman (double-counting) | Yes (Section 2.4) | **Partial** (missing from Section 3) | **ADD brief citation in Section 3.1 or 3.6** |
| 7 | Senn (meta-analysis) | N/A | Yes (Sections 3.5, 4.3) | Adequate |
| 8 | Hurlbert / Scariano & Davenport | N/A | Yes (Section 3.6, 8.3) | Adequate |

---

## Recommended Fixes (in order of priority)

### Fix 1: Gelman & Shalizi in Section 5.4 (HIGH PRIORITY)

The Bayesian workflow defense in Section 5.4 is clearly describing Gelman and Shalizi's position but never names them. This is the most straightforward fix and the most consequential omission, since the paper is engaging with their specific argument.

**Location:** `05-rebuttals.md`, line 69, the sentence beginning "The strongest version of this defense appeals to the Bayesian workflow..."

**Suggested text:** Change to: "The strongest version of this defense appeals to the Bayesian workflow described by Gelman and Shalizi (2013): posterior predictive checks, cross-validation, and model comparison."

### Fix 2: Pollock in Section 2 opening (HIGH PRIORITY)

The entire Gap argument (Section 2) is an extended formalisation of Pollock's concern. Acknowledging this at the start of Section 2 both gives proper credit and strengthens the paper by showing it builds on an existing observation.

**Location:** `02-the-gap.md`, line 3 (the opening paragraph of Section 2).

**Suggested text:** After "...that it cannot supply from its own resources." add: "The core observation has antecedents --- most directly in Pollock's argument that Bayesian conditionalization faces a fundamental problem about what counts as evidence (Pollock, unpublished) --- but has not previously been formalised or given quantitative force."

### Fix 3: Novack in Section 2.1 or 2.5 (MEDIUM PRIORITY)

Novack's result that evidential variety is description-dependent is a direct precursor to the paper's demonstration that posteriors are individuation-dependent.

**Location:** `02-the-gap.md`, Section 2.1, paragraph 4 (around line 25, after "...is precisely the evidence individuation problem.").

**Suggested text:** Add at end of that paragraph: "Novack (2007) demonstrated an analogous result for evidential variety: whether a body of evidence counts as 'varied' depends on how it is described, not on any intrinsic property of the evidence. Our argument extends this from variety assessments to posterior probabilities."

### Fix 4: Earman in Section 3.1 (MEDIUM PRIORITY)

The formal model of double-counting in Section 3 should connect back to Earman's philosophical articulation of the double-counting principle from Section 2.4.

**Location:** `03-the-fragility.md`, end of Section 3.1 (around line 42, after "...what they take to be one piece of evidence.").

**Suggested text:** Add: "This is the formal counterpart of Earman's (1992, pp. 132--133) observation that evidence should not be doubly counted: Bob's error is precisely that he counts the evidential force of the common cause $Z$ once for each observation, rather than once in total."

### Fix 5: Jones in Section 2.3 (MEDIUM PRIORITY)

Jones's demonstration that ACH is individuation-sensitive strengthens the paper's claim that the problem is structurally general. Section 2.3, which discusses cross-framework comparisons, is the natural home.

**Location:** `02-the-gap.md`, Section 2.3 (around line 78, perhaps at the start of the section or after the opening paragraph).

**Suggested text:** Add a paragraph or sentence: "The individuation problem is not unique to Bayesianism. Jones (2018) demonstrates that Analysis of Competing Hypotheses (ACH), a structured analytic technique used in intelligence analysis, yields different outputs depending on how evidence is individuated. The question for this section is not whether other frameworks face the problem --- they do --- but whether Bayesianism handles it worse."

### Fix 6: Stegenga & Menon in Section 5.1 or 5.6 (MEDIUM PRIORITY)

The discussion of independence in the rebuttals section should cite Stegenga and Menon's distinction between ontic and probabilistic independence.

**Location:** `05-rebuttals.md`, Section 5.1 (around line 9-10, after the discussion of Fitelson's confirmational independence).

**Suggested text:** After the Fitelson discussion, add: "Stegenga and Menon (2017) further complicate the picture: they distinguish ontic independence (physically separate evidence sources) from probabilistic independence (the screening-off condition), and show that the former does not guarantee the latter. Even evidence from separate instruments or experiments may fail to be probabilistically independent if they share a common cause."

---

## Additional Observations

1. **Stegenga (2011, dissertation)** is cited in 1.4 for criteria to individuate evidence modes. This is never referenced in Section 5.6 where heterogeneous evidence modes (galaxy rotation vs lensing vs CMB) are discussed. A brief citation there would be appropriate but is lower priority than the items above.

2. **Wheeler and Scheines (2013)** are cited at point of use in Section 5.5 (Causal Bayesian Networks). This is adequate.

3. **Moretti and Akiba (2007)** are cited at point of use in Section 2.5. This is adequate and well-handled.

4. **Fitelson (2001)** is cited at point of use in both Section 2.2 and Section 5.1. This is adequate.

5. **Pearl (2009)** is cited at point of use in Sections 1.3, 2.2, and 5.5. This is adequate and well-handled.

6. The **abstract** (Section 0) mentions Pollock, Novack, and pseudoreplication by name. This is appropriate for an abstract but does not substitute for point-of-use citations in the body.
