# Comprehensive Review: "The Smuggling Theorem: How Bayesian Encoding of IBE Conceals Explanatory Commitments"

**Reviewer:** Automated philosophy-paper review (Bayesian steelmanning, argument structure, math, citations, prose)
**Date:** 2026-04-03
**Sections reviewed:** 00-abstract.md through 07-conclusion.md, plus demos/

---

## Overall Verdict: **Revise (minor)**

This is a strong paper with a genuinely novel contribution to the IBE-Bayesianism debate. The core argument --- that encoding IBE preferences in the Bayesian prior simultaneously determines evidence individuation, creating a double circularity --- is original, clearly stated, and well-supported by both philosophical argumentation and formal construction. The numerical claims are fully verified. The paper is well-written, appropriately scoped, and commendably careful about what it does and does not establish.

However, several issues need attention before publication. The most important are: (1) a gap in the Smuggling Theorem's Part (iii) proof, (2) missing engagement with the causal modelling / structural equation literature that directly bears on the prior-individuation link, (3) one CITATION_NEEDED marker, and (4) a few places where the prose slightly overstates what the formal result establishes. None of these are fatal; all are fixable with targeted revisions.

---

## 1. Argument Structure

### 1.1 Argument Map

The paper's argument has a clean deductive structure:

```
P1 (Literature): The compatibilist strategy encodes IBE preferences in the prior.
P2 (Paper 2):    Evidence individuation is hypothesis-dependent.
P3 (Novel):      IBE-encoding priors determine individuation (prior-individuation link).
   => C1:        The posterior is doubly determined by the explanatory judgment.
P4 (Novel):      Formal construction: opposite conclusions from same data + same prior.
P5 (Paper 2):    Both agents satisfy all Bayesian self-consistency criteria.
   => C2:        Bayes' theorem is a pass-through (Smuggling Theorem).
P6 (Lipton):     Explicit IBE makes commitments transparent and criticisable.
P7 (From C2):    Bayesian encoding hides commitments in prior + induced individuation.
   => C3:        Bayesian encoding of IBE is strictly worse in transparency,
                 with no compensating independent constraint.
```

**Assessment:** The logical structure is valid. P1 and P2 are well-established. The paper's novel contribution is P3 (the prior-individuation link), which is the load-bearing premise. P4 and P5 provide concrete demonstration. The inference from C1 + P4 + P5 to C2 is sound. The comparative conclusion C3 follows from C2 + P6 + P7.

### 1.2 Proportionality

| Finding | Severity |
|---------|----------|
| The argument is well-proportioned overall. Claims are generally matched to evidence. | -- |
| Section 5.5's "That's the Point" response is handled well --- the paper correctly distinguishes "combining two independent sources" from "recombining two jointly determined sources." | -- |
| The paper's scope limitations (Section 1.4 final paragraph, Section 6.4) are commendably explicit. | -- |

**MODERATE [A1]**: The abstract's phrasing "Bayes' theorem becomes a pass-through for the explanatory commitment rather than an independent engine of inference" is stated as an unconditional conclusion, but the paper's argument only establishes this for cases where the prior encodes explanatory preferences about causal structure (unification, common-cause reasoning). The abstract should include the scope restriction that is carefully stated in the body (e.g., Sections 2.5, 3.7, 5.6). As written, a reader could take the abstract to claim that *all* Bayesian inference is vacuous.

**MINOR [A2]**: Section 2.4's diagram showing the "double circularity" pathway is effective but could be strengthened by noting explicitly that the diagram represents the case where the compatibilist strategy is deployed, not all Bayesian inference. The diagram currently lacks this qualifier.

---

## 2. Bayesian Steelmanning

### 2.1 Known Defenses Addressed

The paper addresses five important Bayesian responses:

1. **"Background knowledge determines both independently"** (Section 2.4, Objection + Response) --- Addressed. The response correctly notes that the objection concedes the essential point.
2. **"The evidence model can be learned empirically"** (Section 3.6, Objection + Response) --- Addressed, with appropriate nuance about regress.
3. **"Conditionalization provides discipline"** (Section 5.3) --- Addressed. The calculator analogy is effective.
4. **"Bayesian priors are transparent too"** (Section 4.4, Objection + Response) --- Addressed, with the correct distinction between permitting and requiring transparency.
5. **"That's the point of Bayesianism"** (Section 5.5) --- Addressed well.

### 2.2 Defenses Not Addressed

**CRITICAL [B1]**: The paper does not engage with the **causal/structural Bayesian** response. Sophisticated Bayesians working in the tradition of Pearl, Spirtes/Glymour/Scheines, and Woodward would argue that the causal structure (and hence the individuation) is not hidden in the prior but represented explicitly in a **causal model** (DAG, structural equation model) that is a separate, inspectable input to the inference. On this view, the prior over hypotheses is distinct from the structural model that determines the likelihood, and both are transparent and criticisable. The paper's claim that individuation is "hidden" applies to the subjective Bayesian who represents everything through degrees of belief, but not to the causal/structural Bayesian who represents causal structure explicitly.

This is a significant gap because:
- The causal modelling tradition is precisely about making dependency structures explicit and inspectable.
- Henderson (2014) herself draws on causal structure in her Copernicus/Ptolemy example.
- The paper's own Section 2.2 uses causal DAG-like reasoning (common cause Z producing correlated observations) --- this is exactly the kind of structure that a causal Bayesian would represent explicitly.
- A causal Bayesian could argue that Alice's and Bob's disagreement is not hidden but is explicitly represented in their competing causal models, which *are* available for criticism.

**Recommended fix:** Add a subsection (perhaps 4.4.1 or a new objection block in Section 4) engaging with causal/structural Bayesianism. The response should argue that: (a) representing causal structure in a DAG is itself a form of explanatory reasoning --- the DAG *is* the IBE judgment made explicit, which supports the paper's transparency point; (b) the question of which DAG is correct is an explanatory question that Bayesian norms cannot answer; (c) the causal Bayesian's practice is closer to explicit IBE than to the subjective Bayesianism that the compatibilist literature discusses.

**MODERATE [B2]**: The paper does not engage with **Bayesian model comparison** as a systematic response. A Bayesian could argue that the disagreement between Alice and Bob is precisely a model comparison problem: put a prior over the two evidence models (correlated vs. independent), compute the marginal likelihood of the data under each model, and update. The paper addresses a version of this in Section 3.6 (Objection: "the correct evidence model can be determined empirically") but does not engage with the formal apparatus of Bayesian model comparison (Bayes factors, marginal likelihoods across model classes). The response in Section 3.6 is correct (it introduces a regress), but a sophisticated Bayesian would point out that Bayesian model comparison is the standard tool for resolving exactly this kind of structural uncertainty, and the regress objection applies to all forms of inference, not just Bayesian.

**Recommended fix:** Expand the Section 3.6 objection/response to explicitly name Bayesian model comparison and address the strongest version: "The Bayesian can put a prior over causal models (Alice's and Bob's), compute the evidence for each model, and update --- this is standard Bayesian practice." The response should note: (i) the prior over causal models is itself an explanatory commitment subject to the same smuggling problem; (ii) in many cases of scientific interest, the data needed to discriminate models is the very data whose individuation is at issue; (iii) this strategy concedes that Bayes' theorem alone does not determine the individuation --- causal/structural reasoning (a form of IBE) is needed first.

**MODERATE [B3]**: The paper does not engage with **Sprenger's or Schupbach's** probabilistic accounts of explanatory power. Schupbach (2011) and Sprenger (2018) have developed Bayesian measures of explanatory power that could be relevant to the transparency discussion. If explanatory considerations can be formalised probabilistically in a way that makes them inspectable, this partially addresses the opacity concern. The PLAN.md notes Schupbach as a source to check but the paper does not engage with this work.

**Recommended fix:** At minimum, add a footnote in Section 4 acknowledging this literature and explaining why it does not resolve the smuggling problem (because the measures of explanatory power still operate on pre-individuated evidence and pre-specified likelihoods).

**MINOR [B4]**: The paper does not mention **Howson and Urbach** or **Earman** --- standard references in the Bayesian epistemology literature. While these authors may not have directly addressed the IBE-individuation connection, their absence is notable. A referee familiar with the Bayesian epistemology literature might expect at least a passing reference.

---

## 3. Mathematical Validity

### 3.1 The Smuggling Theorem (Section 3.5)

**Statement:** The theorem is clearly stated in three parts: (i) Divergence, (ii) Opposite conclusions, (iii) Free parameter.

**Part (i) Proof:** Valid. Alice's LLR converges to a finite constant; Bob's grows without bound. The conclusion follows from monotonicity of the posterior in the LLR plus log prior odds. One minor note: the proof says "for all sufficiently large $n$" but the universal quantifier "for all $\pi \in (0,1)$" is slightly imprecise --- the $N$ threshold depends on $\pi$ (for $\pi$ very close to 1, Alice's posterior is already higher than Bob's for small $n$ because the prior dominates). This is a minor issue because the conclusion is correct for any fixed $\pi < 1$.

**MINOR [M1]**: In Part (i), clarify that $N$ may depend on $\pi$, or restrict the universal quantifier. As stated, the claim asserts that there is a single $N$ such that for all $n > N$ and all $\pi$, the inequality holds. This is false: for $\pi$ sufficiently close to 1, both posteriors are close to 1 and the inequality may not hold (both agents agree strongly). The correct statement is either (a) for each $\pi \in (0,1)$, there exists $N(\pi)$, or (b) for all $\pi$ in any compact subset of $(0,1)$, there exists a uniform $N$.

**Part (ii) Proof:** Valid. The threshold priors $\pi^* = 1/(1 + LR)$ are correctly computed. The convergence claims ($\pi^*_{\text{joint}} \to p_{\neg D}/(p_D + p_{\neg D})$ and $\pi^*_{\text{fact}} \to 0$) are correct. The opposite-conclusion interval is non-empty for sufficiently large $n$.

**Part (iii) Proof:** This is the weakest part of the theorem.

**MODERATE [M2]**: Part (iii)'s proof sketch is incomplete. The theorem claims that for any target $T \in (0,1)$ and any $\varepsilon > 0$, there exist a prior and individuation achieving $T \pm \varepsilon$. The proof invokes the intermediate value theorem (IVT) for each individuation separately, which establishes that each individuation can achieve a range of posteriors by varying the prior. But the claim that "the union of achievable posteriors across both individuations and all priors covers $(0,1)$ up to boundary effects that vanish as $n$ grows" is asserted rather than proved.

Specifically, the issue is with Bob's achievable range. For large $n$, Bob's likelihood ratio is very large, so Bob's posterior is close to 1 for almost all priors. Bob's achievable range is approximately $[f(0.001), f(0.999)]$ where $f$ is nearly a step function. So Bob cannot achieve posteriors in the middle range (say 0.3 to 0.7) for large $n$. The paper partially acknowledges this ("Bob range: [0.98, 1.00]" at $n=10$), but the theorem as stated claims coverage of all of $(0,1)$. The coverage comes from the *union* of Alice's range and Bob's range, which does cover most of $(0,1)$, but the proof should make this explicit.

**Recommended fix:** Rewrite the proof of Part (iii) to be more explicit: Alice's range covers approximately $[\varepsilon_1, 1-\varepsilon_2]$ by IVT (since Alice's LR is finite, her posterior ranges from near 0 to near 1 as $\pi$ ranges from near 0 to near 1). Bob's range covers approximately $[1-\varepsilon_3, 1]$ for large $n$. The union covers $[\varepsilon_1, 1]$. For targets near 0, use Alice with small $\pi$. This is sufficient for the philosophical point but the current proof sketch is too hand-wavy for a formal theorem.

### 3.2 Numerical Claims

All numerical claims in the paper have been independently verified:

| Claim | Location | Verified? |
|-------|----------|-----------|
| $r_D = 0.700$, $r_{\neg D} = 0.300$ | Section 3.3 | Yes |
| Alice LR = 3.00, Bob LR = 69.2 (n=5) | Section 3.3 | Yes |
| Alice posterior = 42.9%, Bob = 94.5% | Section 3.3 | Yes |
| Gap = 51.7 pp | Section 3.3 | Yes |
| Opposite-conclusion interval $(0.014, 0.250)$ | Section 3.3 | Yes (0.0143, 0.2500) |
| Table 1: all values | Section 3.3 | Yes (one rounding note below) |
| Decomposition: 61.2pp full, 51.7pp indiv, 15.4pp prior | Section 3.4 | Yes |
| Ratios 3.4x and 15.2x | Section 3.4 | Yes (15.1x by exact computation; 15.2 from rounding) |
| Bob/Alice LR ratios: 23x, 1595x, 7.6M | Section 3.4 | Yes |
| Alice ESS converges to 1.297 | Section 3.2 | Yes |
| LLR ratios: 3.9, 7.7, 38.6 at n=5,10,50 | Section 3.2 | Yes |
| Alice range [0.03, 0.997], Bob [0.98, 1.00] at n=10 | Section 3.5 | Yes (rounded) |
| Combined range [0.003, 1.000] | Section 3.5 | Yes |
| Sequential = batch for Bob | Section 3.6 | Yes (diff = 0) |

**MINOR [M3]**: Table 1 entry for Bob's posterior at n=8: the paper states "99.6%" but the exact value is 99.55%, which under strict rounding to one decimal place is 99.5% or 99.6% depending on convention. This is negligible but worth noting for precision.

**MINOR [M4]**: In Section 3.4, the paper claims the LR ratio at n=20 "exceeds 7.6 million times." The exact value is 7,628,066x, so "7.6 million" is correct. However, this is stated as a comparison with the *Smuggling Theorem claim* that individuation dominates by a factor of 3.4x. The 7.6 million figure is the *likelihood ratio* comparison, not the *posterior gap* comparison. The paper is clear about this distinction but a casual reader might conflate them.

### 3.3 Proof Architecture

The proof is structured as a sequence of constructive arguments rather than a general impossibility result. This is appropriate for the paper's claims. The key insight --- that Alice's evidence saturates while Bob's grows without bound --- is mathematically sound and follows directly from the common-cause model structure.

**MINOR [M5]**: The paper could note that the saturation phenomenon is a well-known property of latent variable models (related to the concept of "effective degrees of freedom" or "effective sample size" in statistics). This would connect the formal result to established statistical theory and strengthen the argument.

---

## 4. Quote/Citation Accuracy

### 4.1 CITATION_NEEDED Markers

**MODERATE [C1]**: One CITATION_NEEDED marker remains in Section 4 (04-transparency.md, line 51):
```
<!-- CITATION_NEEDED: O'Hagan et al. (2006) or similar prior elicitation reference -->
```
The reference is likely: O'Hagan, A., Buck, C. E., Daneshkhah, A., Eiser, J. R., Garthwaite, P. H., Jenkinson, D. J., Oakley, J. E., & Rakow, T. (2006). *Uncertain Judgements: Eliciting Experts' Probabilities*. Chichester: Wiley. This should be verified and resolved.

### 4.2 Citation Completeness

Citations are generally well-formatted with page numbers, DOIs where available, and full bibliographic details. Specific assessment:

| Citation | Complete? | Notes |
|----------|-----------|-------|
| Henderson (2014) | Yes | DOI provided, page numbers throughout |
| Lipton (2004) | Mostly | Edition specified; page numbers provided for most references. Missing publisher location in some section reference lists (inconsistent: Introduction has "London: Routledge" but Section 2 references omit location) |
| van Fraassen (1989) | Yes | Publisher, page numbers provided |
| Weisberg (2009) | Yes | Journal, volume, pages provided |
| Okasha (2000) | Yes | Journal, volume, pages provided |
| Carnap (1950) | Yes | Publisher, page number |
| Kaye (2026a, 2026b, 2026c) | Acceptable | Manuscript; acceptable for companion papers in a series |
| Myrvold (2003) | Yes | Journal, volume, pages |
| de Finetti (1937) | Yes | Full details with translation note |
| Ramsey (1926) | Yes | Full posthumous publication details |
| Popper (1963) | Yes | Publisher, page number |
| Jaynes (2003) | **Missing** | Referenced in PLAN.md but not in paper body; if the "logic of science" phrase in Section 6.4 alludes to Jaynes, cite explicitly |

**MINOR [C2]**: Lipton (2004) page references are generally good but the reference list entry varies across sections --- some include "London: Routledge" and some do not. Standardise.

**MINOR [C3]**: Section 6.4 alludes to Jaynes's phrase "the logic of science" but does not cite Jaynes (2003), *Probability Theory: The Logic of Science*, Cambridge University Press. If keeping the allusion, add the citation.

### 4.3 Paraphrase Fairness

The paper's characterisations of existing positions are fair and well-sourced:

- **Henderson (2014):** The characterisation of emergent compatibilism is accurate and supported by specific page references. Henderson's marginal likelihood argument is correctly reproduced. The paper correctly identifies Henderson's distinction between constraint-based and emergent compatibilism.
- **Lipton (2004):** The characterisation of Lipton's view (IBE provides "essential assistance" to Bayesianism, fills the gap in setting priors and likelihoods) is accurate. The quotes ("not very good at," "recipe we can readily follow") are sourced with page numbers.
- **Weisberg (2009):** The characterisation (IBE should constrain priors, normative primacy) is accurate and sourced.
- **van Fraassen (1989):** The characterisation (boosting interpretation, Peter/Preacher dialogue) is accurate.
- **Okasha (2000):** Characterised briefly but accurately (van Fraassen's interpretation is "idiosyncratic").

**No paraphrase concerns identified.**

---

## 5. Prose and Tone

### 5.1 Overall Quality

The prose is clear, well-structured, and appropriately academic. The paper reads as a careful contribution to an ongoing debate rather than a polemic. Sections build on each other logically, and the reader is guided through the argument with clear signposting (section summaries, previews, "What This Section Establishes" closings).

### 5.2 Overclaiming

**MODERATE [P1]**: The abstract states: "Bayes' theorem becomes a pass-through for the explanatory commitment rather than an independent engine of inference." This is the paper's strongest claim, and it is stated without qualification. The body of the paper carefully restricts this to cases where the compatibilist strategy is deployed (Sections 2.5, 3.7, 5.6). The abstract should include this restriction. As it stands, a hostile reader could accuse the paper of arguing that all Bayesian inference is vacuous, which is explicitly disclaimed in Section 6.4.

**(Same as A1 above --- listed here for completeness.)**

**MINOR [P2]**: Section 5.2 states: "Every input to step 4 was determined by $\mathcal{E}$." This is slightly too strong: the raw observations are also an input (the specific data realisation), and these are not determined by the explanatory framework. The paper acknowledges this elsewhere ("the posterior is a function of $\mathcal{E}$ and the raw observations alone") but the phrasing "every input" in the earlier sentence is strictly false.

**MINOR [P3]**: The phrase "explanatorily vacuous" (abstract, line 11) is rhetorically strong. The body uses more measured language ("pass-through," "adds no independent constraint"). Consider whether "vacuous" is the right word for the abstract, or whether "does not provide independent constraint" better matches the paper's actual argument.

### 5.3 Tone

The tone is generally appropriate --- respectful of the positions being critiqued, careful to distinguish what is established from what is conjectured. The paper correctly frames itself as extending the debate rather than attacking specific authors. A few observations:

**MINOR [P4]**: The calculator analogy in Section 5.3 ("a calculator performs arithmetic correctly while allowing the user to choose which numbers to enter") is vivid and effective but could be seen as dismissive. It implies that the Bayesian's inference is trivially manipulable, which is somewhat stronger than what the formal result establishes. Consider adding a qualifier: "This analogy overstates the point slightly --- the agent does not consciously choose her individuation --- but it captures the structural concern."

### 5.4 Length and Structure

The paper is well-structured and the section lengths are appropriate. No section feels padded or rushed. The Objection/Response format used in Sections 2, 3, and 4 is effective for engaging with anticipated criticisms.

**MINOR [P5]**: Section 6.2 (Connection to Winner Reversal) is somewhat speculative --- it describes a "new mechanism for winner reversal" but does not construct it formally. This is acknowledged implicitly ("can occur"), but the section could be strengthened by either (a) providing a brief formal illustration or (b) marking it more explicitly as a conjecture for future work.

---

## 6. Computational Demos

### 6.1 smuggling_paper_numbers.py

This is the primary verification script for Section 3. It is well-structured, clearly commented, and covers all major claims:

- Alice and Bob likelihoods, LRs, and posteriors at various n
- Decomposition into individuation-only and prior-only components
- Achievable posterior ranges (Smuggling Theorem Part iii)
- Log-likelihood ratio analysis
- Self-consistency verification (all five checks)
- Effective sample size computation

**All outputs match the paper's claims.** The script is a reliable verification tool.

### 6.2 smuggling_construction.py and smuggling_construction_v2.py

These are earlier exploration scripts that led to the final construction. They use different parameter values (p_unify=0.80/p_sep=0.20 vs. the paper's p_D=0.75/p_nd=0.25) and a different framing (H_unify vs. H_separate rather than Disease vs. No Disease). The final paper uses the v2 framework (diagnostic question with same prior). These scripts are useful development artifacts but are not directly referenced in the paper.

**MINOR [D1]**: Consider cleaning up the demos directory. The earlier scripts (smuggling_construction.py, smuggling_construction_v2.py) are not referenced in the paper and use different parameter values. They could be moved to a `demos/archive/` subdirectory or annotated to clarify their relationship to the final paper.

### 6.3 Missing Demo

**MINOR [D2]**: The PLAN.md mentions a Copernicus/Ptolemy demo (`demos/copernicus_ptolemy_revisited.py`) that has not been created. This is not strictly necessary for the paper --- the Copernicus/Ptolemy discussion in Section 2.3 is qualitative rather than quantitative --- but if the PLAN calls for it, either create it or update the PLAN to mark it as deferred.

---

## 7. Additional Observations

### 7.1 Dependency on Paper 2

The paper depends heavily on Kaye (2026b) for two results: the foundational gap (evidence individuation is hypothesis-dependent) and the Undetectability Theorem (wrong individuation is invisible to Bayesian diagnostics). The recap in Section 1.3 is appropriately brief and well-targeted. However:

**MINOR [O1]**: If Paper 2 has not been published or circulated, readers will have no access to these foundational results. The paper should either (a) include a brief appendix reproducing the key definitions and theorem statements from Paper 2, or (b) note that Paper 2 is available as a companion manuscript with a specific URL or repository reference.

### 7.2 The "Double Circularity" Framing

**MINOR [O2]**: The paper uses "double circularity" (Section 2.4) and "circularity" throughout, but then says "The circularity is also not vicious in the logical sense" (Section 2.4, line 80). The word "circularity" has strong negative connotations in philosophy, and using it while immediately disclaiming viciousness may confuse readers. Consider using "double determination" or "overdetermination" as the primary framing, reserving "circularity" for the specific structural claim.

### 7.3 Missing Literature

**MODERATE [O3]**: The paper does not engage with **Douven's** recent work on IBE. Igor Douven has published extensively on IBE and Bayesianism, including:
- Douven (2013), "Inference to the Best Explanation, Dutch Books, and Inaccuracy Minimisation," *Philosophical Quarterly* 63: 428--444
- Douven (2017), "Abduction," *Stanford Encyclopedia of Philosophy*
- Douven (2022), *The Art of Abduction*, MIT Press (if published)

Douven has argued that IBE can outperform strict Bayesian updating in certain settings. His work is directly relevant to the paper's comparative claims about IBE and Bayesianism. The PLAN.md identifies Douven as a source to check, but the paper does not engage with his work. At minimum, a footnote acknowledging this literature is warranted.

### 7.4 Formal vs. Philosophical Argument

The paper's strength is that it combines a formal construction (Section 3) with a philosophical argument (Sections 2, 4, 5). The philosophical argument (prior-individuation link, transparency asymmetry, defense inversion) is the more important contribution; the formal construction illustrates but does not fully prove the philosophical claims. The paper is mostly clear about this relationship (Section 7.2 acknowledges that "the philosophical argument stands independently"), which is commendable.

---

## Summary of Findings

### CRITICAL (1)

| ID | Section | Finding |
|----|---------|---------|
| B1 | Sections 2, 4 | No engagement with causal/structural Bayesianism (Pearl, Spirtes/Glymour/Scheines). This tradition explicitly represents dependency structures in inspectable DAGs, partially addressing the opacity concern. The paper must engage with this response. |

### MODERATE (6)

| ID | Section | Finding |
|----|---------|---------|
| A1/P1 | Abstract | Abstract states the "pass-through" conclusion without the scope restriction (IBE-encoding priors about causal structure) that the body carefully maintains. |
| B2 | Section 3.6 | Bayesian model comparison not explicitly engaged as the standard tool for resolving structural uncertainty. |
| B3 | Section 4 | No engagement with Sprenger/Schupbach probabilistic measures of explanatory power. |
| M2 | Section 3.5 | Smuggling Theorem Part (iii) proof is incomplete --- the "covers $(0,1)$" claim is asserted rather than demonstrated. |
| C1 | Section 4 | One unresolved CITATION_NEEDED marker (O'Hagan et al. 2006). |
| O3 | General | No engagement with Douven's recent IBE-Bayesianism work. |

### MINOR (14)

| ID | Section | Finding |
|----|---------|---------|
| A2 | Section 2.4 | Double-circularity diagram lacks scope qualifier. |
| B4 | General | No mention of Howson/Urbach or Earman (standard Bayesian epistemology references). |
| M1 | Section 3.5 | Part (i): $N$ may depend on $\pi$; universal quantifier needs tightening. |
| M3 | Table 1 | Bob n=8 posterior: 99.55% rendered as 99.6% (borderline rounding). |
| M4 | Section 3.4 | LR ratio (7.6 million) vs. posterior gap ratio (3.4x) could be confused by casual readers. |
| M5 | Section 3 | Could connect saturation to established statistical concepts (effective degrees of freedom). |
| C2 | References | Lipton (2004) reference formatting inconsistent across sections. |
| C3 | Section 6.4 | Jaynes "logic of science" allusion without citation. |
| P2 | Section 5.2 | "Every input" slightly overstates; raw observations are not determined by E. |
| P3 | Abstract | "Explanatorily vacuous" is rhetorically stronger than the body's language. |
| P4 | Section 5.3 | Calculator analogy could be seen as dismissive; consider qualifier. |
| P5 | Section 6.2 | Winner-reversal connection is speculative; mark as conjecture or illustrate. |
| D1 | Demos | Earlier demo scripts not referenced; consider archiving or annotating. |
| D2 | Demos | Copernicus/Ptolemy demo from PLAN.md not created. |
| O1 | General | Dependency on unpublished Paper 2; consider appendix or URL for access. |
| O2 | Section 2.4 | "Double circularity" framing immediately disclaimed as non-vicious; consider "double determination" instead. |

---

## Recommended Revision Plan

### Priority 1 (address before circulation)

1. **[B1]** Add engagement with causal/structural Bayesianism. This is the strongest Bayesian response the paper currently misses. A subsection in Section 4 or a new objection/response block would suffice.
2. **[A1/P1]** Add scope restriction to the abstract.
3. **[M2]** Tighten the proof of Part (iii) of the Smuggling Theorem.
4. **[C1]** Resolve the CITATION_NEEDED marker.

### Priority 2 (address before submission)

5. **[B2]** Expand the Section 3.6 objection to explicitly name Bayesian model comparison.
6. **[B3]** Add footnote acknowledging Sprenger/Schupbach.
7. **[O3]** Add engagement with Douven or footnote explaining the omission.
8. **[M1]** Tighten the universal quantifier in Part (i).

### Priority 3 (polish)

9. Standardise reference formatting across sections [C2].
10. Address minor prose issues [P2, P3, P4].
11. Clean up demos directory [D1, D2].
12. Consider "double determination" vs. "double circularity" [O2].
13. Add Jaynes citation if keeping allusion [C3].
14. Add Paper 2 availability note [O1].
