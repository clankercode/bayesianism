# Paper Plan: The Compounding Problem

## Metadata
- **Working title:** "The Compounding Problem: How Bayesian Structural Gaps Multiply"
- **Target length:** 8,000--12,000 words (substantial formal content + computational demos)
- **Primary audience:** LessWrong rationalists, Critical Fallibilism community, academic epistemologists
- **Paper type:** New formal result (Compounding Theorem) + computational demonstration
- **Status:** Draft plan
- **Created:** 2026-04-03
- **Last updated:** 2026-04-03

## Thesis

When multiple structural gaps in Bayesian epistemology --- catch-all indeterminacy, evidence individuation uncertainty, and prior-redistribution freedom --- are present simultaneously, the resulting posterior indeterminacy is multiplicative, not additive: even if each individual gap is "acceptably small" (~15% indeterminacy), the compound gap can exceed 60%, devastating the "each problem is small in practice" defense.

## Contribution

Papers 1--3 of this project each identify and quantify a single structural gap in Bayesian epistemology. The standard Bayesian response to each is: "yes, this introduces some indeterminacy, but in practice the effect is small." This paper proves that the gaps *compound multiplicatively*, so the "small in practice" defense fails even on its own terms. The formal Compounding Theorem gives tight bounds on total posterior indeterminacy as a function of individual gap sizes, and shows that the gaps are not independent --- catch-all assignment affects evidence individuation, individuation affects effective likelihoods, and redistribution affects the space within which the other two operate. This interaction through cross-terms makes the compounding strictly worse than what independence would predict.

No existing work (to our knowledge) has analyzed how these three specific structural problems interact when present simultaneously, nor proved that the interaction is multiplicative rather than additive.

### Literature Review Confirmation (2026-04-03)

Novelty confirmed via systematic search. The closest related work is:

- **Clarke & Gustafson (1998)**, "On the overall sensitivity of the posterior distribution to its inputs" --- analyzes simultaneous perturbation of prior, likelihood, and data as *parametric* perturbations within a fixed model structure. Their sensitivity is local (derivative-based); ours is global (full range of posteriors under structural indeterminacy). They do not address catch-all, individuation, or redistribution as distinct structural gaps.
- **Walley (1991)**, *Statistical Reasoning with Imprecise Probabilities* --- provides the mathematical framework (credal sets) that could *represent* our compounding (as a product of credal sets), but does not identify or analyze these three specific structural gaps or their interaction.
- **Norton (2010/2021)**, *The Material Theory of Induction* --- proves general incompleteness of inductive calculi but does not identify specific loci of indeterminacy or quantify their interaction.
- **The Bayesian robustness literature** (Berger, Sivaganesan, etc.) studies sensitivity to perturbations but within a fixed structural framework. It does not address *structural* indeterminacy about which model, evidence specification, or hypothesis space to use.

## Scope

### In scope
- Formal statement and proof of the Compounding Theorem (tight bounds on total posterior indeterminacy)
- Analysis of the three pairwise interactions (catch-all x individuation, catch-all x redistribution, individuation x redistribution)
- Analysis of the three-way interaction (cross-terms)
- Computational demonstration with a realistic scientific scenario showing each gap alone ~15%, compound gap >60%
- Steelmanning and rebutting the "each problem is small" defense
- Connection to the electromagnetism unification case (already sketched in Paper 2, Section 6.4)

### Out of scope
- Re-proving the individual gap results (these are cited from Papers 1--3, not re-derived)
- The Bayesian Regress (Idea 1 from brainstorm --- separate paper)
- Computational intractability arguments (separate paper idea)
- Constructive alternatives (CR, likelihoodism, etc.) --- this paper is purely diagnostic
- Sequential/dynamic compounding over time (mention as future work but don't prove)

## Argument Structure

```
P1: Catch-all indeterminacy produces posterior indeterminacy of magnitude Delta_c
    (established in Paper 1: 37-point spread, up to 75 under sequential updating)

P2: Evidence individuation uncertainty produces posterior indeterminacy of magnitude Delta_e
    (established in Paper 2: >95-point divergence in extreme cases, ~15-45 in moderate cases)

P3: Prior-redistribution freedom produces posterior indeterminacy of magnitude Delta_r
    (established in Paper 3: can reverse the winner entirely)

P4: The three gaps are not independent --- they share common structural inputs:
    (a) Catch-all assignment constrains the space within which individuation operates
    (b) Individuation choice affects effective likelihoods, which feed into catch-all sensitivity
    (c) Redistribution changes the prior landscape, which modulates the impact of both other gaps

---
C1: The total posterior indeterminacy Delta_total >= Delta_c + Delta_e + Delta_r + cross-terms
    (from P1--P4 by formal derivation; the cross-terms are non-negative)

P5: Even under the most charitable "small in practice" assumptions for each individual gap
    (~15% indeterminacy each), the multiplicative compounding produces Delta_total > 60%

---
C2: The "each problem is small in practice" defense of Bayesian epistemology fails even
    on its own terms, because it implicitly assumes the problems are independent and additive.
    (from C1, P5 by modus ponens)
```

### Premises to defend

| Premise | Defense strategy | Strongest objection |
|---------|-----------------|---------------------|
| P1 | Citation of Paper 1 results; brief summary | "The 37-point spread uses extreme lambda values" --- addressed in Paper 1 |
| P2 | Citation of Paper 2 results; brief summary | "95-point divergence requires pathological correlation" --- use moderate cases |
| P3 | Citation of Paper 3 results; brief summary | "Winner reversal requires extreme redistribution" --- addressed in Paper 3 |
| P4 | Formal analysis of interaction structure; this is the core novel contribution | "The gaps operate on different inputs and don't interact" --- this is the claim we refute |
| P5 | Computational demonstration with realistic scenario | "15% per gap is not realistic / too generous" --- sensitivity analysis shows robustness |

## Section Outline

### Section 0: Abstract
**Goal:** State the thesis, contribution, and main result in <300 words.
**Argument type:** Summary
**Key claim:** Bayesian structural gaps compound multiplicatively; even ~15% individual indeterminacy yields >60% compound indeterminacy.
**Depends on:** All subsequent sections (written last)
**Feeds into:** Reader's decision to continue reading
**Estimated length:** Short (0.5 pages)
**Difficulty:** Easy (written last from completed paper)
**Steelman required:** No
**Computational demo:** No
**Key sources:** Papers 1--3

### Section 1: Introduction and Motivation
**Goal:** Frame the problem: Papers 1--3 each found a structural gap; the natural Bayesian response is "each is small in practice"; this paper shows the response fails because the gaps compound.
**Argument type:** Philosophical argument + framing
**Key claim:** The "each problem is small" defense implicitly assumes independence and additivity, which are false.
**Depends on:** None
**Feeds into:** Sections 2--5
**Estimated length:** Medium (2--3 pages)
**Difficulty:** Medium (needs to summarize three papers concisely without re-arguing them)
**Steelman required:** Yes --- must state the "small in practice" defense in its strongest form
**Computational demo:** No
**Key sources:** Papers 1--3, the "small in practice" defense from Bayesian literature (Howson & Urbach, Earman, Jaynes)

### Section 2: The Three Gaps (Review)
**Goal:** Briefly state the three gap results from Papers 1--3 with enough detail for the compounding analysis, without re-deriving them.
**Argument type:** Literature review / summary
**Key claim:** Each gap, in isolation, produces a quantifiable range of posterior indeterminacy.
**Depends on:** Section 1
**Feeds into:** Sections 3, 4
**Estimated length:** Medium (3--4 pages)
**Difficulty:** Easy (summarizing existing results)
**Steelman required:** No
**Computational demo:** No (reuse existing figures/numbers)
**Key sources:** Papers 1--3

#### Subsection 2.1: Catch-All Indeterminacy (Paper 1)
- The trilemma; lambda as free parameter; 37-point spread; sequential divergence to 75 points
- Key formula: P(H_i | E) = p_i * l_i / (S + p_c * lambda)

#### Subsection 2.2: Evidence Individuation Uncertainty (Paper 2)
- Foundational gap (E is underdetermined); fragility result (misindividuation undetectable)
- Key formula: different individuations -> different likelihood vectors -> different posteriors
- Moderate-case numbers: 15--45 point divergence

#### Subsection 2.3: Prior-Redistribution Freedom (Paper 3)
- Winner reversal under hypothesis-space expansion; no principled redistribution rule
- Key formula: posterior ratio depends on prior ratio, which redistribution changes freely

### Section 3: The Interaction Structure (Core Contribution)
**Goal:** Prove that the three gaps are not independent --- they share structural inputs and interact through cross-terms.
**Argument type:** Formal analysis
**Key claim:** The gaps interact pairwise and three-way; the interactions produce additional indeterminacy beyond the sum of individual gaps.
**Depends on:** Section 2
**Feeds into:** Section 4
**Estimated length:** Long (5--6 pages)
**Difficulty:** Hard (this is the core formal contribution; requires careful derivation)
**Steelman required:** Yes --- must address "the gaps operate on different inputs"
**Computational demo:** Yes --- numerical verification of interaction terms
**Key sources:** Papers 1--3, interval arithmetic literature

#### Subsection 3.1: Unified Posterior Formula
- Write the posterior as a function of all three sources of indeterminacy simultaneously
- P(H_i | E_j) where E_j is one of multiple possible evidence individuations, with catch-all lambda and redistribution parameter rho
- The posterior is P(H_i | E_j; lambda, rho) --- a function of three free parameters

#### Subsection 3.2: Pairwise Interactions

##### 3.2.1: Catch-All x Individuation
- Different evidence individuations produce different effective likelihoods l_i(E_j)
- The catch-all sensitivity dP/dlambda depends on the individuation through S(E_j)
- When individuation changes S, it changes the *slope* of the posterior's dependence on lambda
- Result: the catch-all indeterminacy range is wider under some individuations than others

##### 3.2.2: Catch-All x Redistribution
- Redistribution changes p_c (catch-all prior) and the named priors simultaneously
- When p_c changes, the catch-all indeterminacy range scales with it (since the term is p_c * lambda)
- Redistribution that gives more mass to the catch-all amplifies lambda's effect
- Already partly analyzed in Paper 1 Section 5.1 (prior-likelihood coupling)

##### 3.2.3: Individuation x Redistribution
- Different individuations may suggest different hypothesis-space expansions
- When evidence is re-individuated, the "natural" subdivisions of hypotheses may change
- Redistribution that is "reasonable" under one individuation may be extreme under another

#### Subsection 3.3: The Three-Way Interaction (Cross-Terms)
- The three-way interaction: redistribution changes p_c, which changes lambda's impact, which interacts with individuation's effect on S
- Formal bound: Delta_total >= Delta_c + Delta_e + Delta_r + (Delta_c * Delta_e + Delta_c * Delta_r + Delta_e * Delta_r) + Delta_c * Delta_e * Delta_r
- This is exactly the expansion of (1 + Delta_c)(1 + Delta_e)(1 + Delta_r) - 1
- The multiplicative structure is not an approximation; it is the exact form

#### Subsection 3.4: The Compounding Theorem (Main Result)
- **Theorem (Compounding).** Let R_c = [a_c, b_c], R_e = [a_e, b_e], R_r = [a_r, b_r] be the posterior ranges produced by each gap alone. Then the compound posterior range R_total contains the interval product [a_c * a_e * a_r, b_c * b_e * b_r] (suitably normalized), and the width of R_total satisfies: width(R_total) >= width(R_c) + width(R_e) + width(R_r) + cross-terms.
- Proof strategy: interval arithmetic on the unified posterior formula
- Tightness: show the bound is achievable (construct a scenario hitting it)

### Section 4: Computational Demonstration
**Goal:** Show the compounding in a realistic scientific scenario where each gap alone is ~15% but the compound gap exceeds 60%.
**Argument type:** Computational demonstration
**Key claim:** The multiplicative compounding is not a theoretical curiosity --- it occurs in realistic parameter ranges.
**Depends on:** Section 3
**Feeds into:** Section 5
**Estimated length:** Medium (3--4 pages)
**Difficulty:** Medium (requires careful scenario design and verified computations)
**Steelman required:** No
**Computational demo:** Yes (primary computational demo of the paper)
**Key sources:** Scientific scenarios from Papers 1--3 (dark matter, medical diagnosis, ecological mechanism)

#### Subsection 4.1: Scenario Design
- Choose a scenario where all three gaps are plausible and moderate
- Candidate: dark matter (already used in Paper 2, Section 6.3)
  - Catch-all: unconceived alternatives to dark matter/MOND
  - Individuation: rotation curves + lensing + CMB as one dataset or three
  - Redistribution: what happens when MOND subdivides into MOND variants
- Set each gap to produce ~15% individual indeterminacy (generous to the Bayesian)

#### Subsection 4.2: Individual Gap Analysis
- Compute posterior range under each gap alone, holding the other two fixed
- Confirm ~15% indeterminacy from each

#### Subsection 4.3: Compound Analysis
- Release all three gaps simultaneously
- Compute full posterior range
- Show >60% compound indeterminacy
- Decompose into individual + pairwise + three-way contributions
- Visualize with a stacked bar chart or interaction plot

#### Subsection 4.4: Sensitivity Analysis
- Vary individual gap sizes from 5% to 25%
- Show the compounding ratio (compound / sum-of-individuals) as a function of individual gap size
- Show that the compounding is strictly worse than additive for all non-zero gap sizes

### Section 5: Steelmanning and Rebutting the Bayesian Response
**Goal:** Address the strongest Bayesian defenses against the compounding result.
**Argument type:** Philosophical argument (steelman + rebuttal)
**Key claim:** None of the standard defenses neutralize the compounding; several make it worse.
**Depends on:** Sections 3, 4
**Feeds into:** Section 6
**Estimated length:** Medium (3--4 pages)
**Difficulty:** Medium (requires careful engagement with Bayesian defenses)
**Steelman required:** Yes (central purpose of this section)
**Computational demo:** Possibly (if a defense claims compounding is small under some condition, verify computationally)
**Key sources:** Bayesian epistemology literature; defenses from Papers 1--3

#### Anticipated defenses and rebuttals:

##### D1: "The gaps are correlated, so they don't compound independently"
- Rebuttal: Correlation makes it *worse*, not better. If catch-all assignment constrains individuation, the "free" choices are coupled, and the compound range is wider than independent combination would predict.

##### D2: "Reasonable agents would constrain all three gaps simultaneously via domain expertise"
- Rebuttal: This concedes the point --- the constraining is done by non-Bayesian domain expertise, not by the framework. The compound gap shows how much work the external input must do.

##### D3: "Imprecise probabilities / robust Bayesianism handles this"
- Rebuttal: Imprecise probabilities make the compounding explicit (the credal set is the product of the individual credal sets). This is a restatement of our result, not a solution to it.

##### D4: "Convergence theorems guarantee the gaps wash out with enough evidence"
- Rebuttal: Convergence requires correct individuation and a fixed hypothesis space --- exactly what gaps 2 and 3 deny. And Paper 1 showed sequential updating *widens* the catch-all gap.

##### D5: "Each gap is much smaller than 15% in realistic applications"
- Rebuttal: Even at 5% each, the compound gap is 15.8% (vs. 15% additive). At 10% each, it's 33.1% (vs. 30% additive). The ratio compound/additive increases with individual gap size. Sensitivity analysis (Section 4.4) shows robustness.

##### D6: "The paper double-counts --- the three gaps are really one gap"
- Rebuttal: They operate on different inputs to Bayes' theorem (lambda, E, and the prior vector). They can be varied independently. The compounding theorem's proof treats them as separate dimensions of a parameter space precisely because they are.

### Section 6: Discussion and Implications
**Goal:** Draw out the implications for Bayesian epistemology and connect to the broader project.
**Argument type:** Philosophical argument
**Key claim:** The compounding result transforms the structural critique from "there are some problems" to "the problems are collectively devastating."
**Depends on:** Sections 3--5
**Feeds into:** Conclusion
**Estimated length:** Short (1--2 pages)
**Difficulty:** Easy
**Steelman required:** No
**Computational demo:** No
**Key sources:** Papers 1--3, Norton 2010 (material theory of induction)

#### Topics:
- The "death by a thousand cuts" vs. "death by multiplication" framing
- Connection to Norton's incompleteness result (the external content required is multiplicatively larger than any single gap suggests)
- Implications for Bayesian epistemology's claim to be a complete framework
- Future work: dynamic compounding over sequential updates; the Bayesian Regress as compounding across hierarchical levels

### Section 7: Conclusion
**Goal:** Summarize the result and its significance in 1--2 paragraphs.
**Argument type:** Summary
**Key claim:** Bayesian structural gaps multiply; the framework's indeterminacy is worse than the sum of its parts.
**Depends on:** All previous sections
**Feeds into:** Reader's takeaway
**Estimated length:** Short (0.5 pages)
**Difficulty:** Easy
**Steelman required:** No
**Computational demo:** No
**Key sources:** None (self-contained summary)

## Critical Path

1. **Section 3 (Interaction Structure + Compounding Theorem)** --- This is the core formal contribution. If the theorem doesn't hold or the interactions are trivially zero, the paper has no thesis. Must be written and verified first.
2. **Section 4 (Computational Demonstration)** --- Validates the theorem with concrete numbers. If the compound gap doesn't exceed 60% under realistic assumptions, the "devastating" claim needs to be weakened.
3. **Section 5 (Steelmanning)** --- Must survive the strongest Bayesian defenses. If any defense neutralizes the compounding, the paper needs restructuring.

## Independent Sections (can be written in parallel)

- Section 0 (Abstract) --- written last
- Section 1 (Introduction) --- can be drafted early with placeholders for numbers
- Section 2 (Review) --- summarizes existing papers, independent of new results
- Section 6 (Discussion) --- can be drafted after critical path is complete
- Section 7 (Conclusion) --- written last

## Optional Sections (can be cut if too long)

- Subsection 3.2.3 (Individuation x Redistribution) --- the weakest of the three pairwise interactions
- Section 6 (Discussion) --- can be shortened significantly if the paper is too long
- Sensitivity analysis in Section 4.4 --- can be moved to an appendix

## Research Gaps

- Need to verify that the multiplicative compounding bound is *tight* (achievable), not just a loose upper bound
- Need to confirm that no one has already analyzed the interaction of these specific gaps (literature review in Phase 2)
- Need to identify the best scientific scenario for the computational demo (dark matter is the current candidate but may not be optimal)

## Decision Gates

| Gate | Proceed if | Stop/restructure if |
|------|-----------|---------------------|
| Post-lit-review | No existing work on multiplicative compounding of these specific Bayesian gaps | Someone has already proved the compounding theorem or a result that subsumes it |
| Post-steelman | The "each problem is small" defense genuinely fails under compounding; no Bayesian defense neutralizes the interaction terms | A Bayesian defense shows the cross-terms are zero or negligible in practice |
| Post-critical-path | Section 3 proof is valid and Section 4 demo shows >60% compound gap from ~15% individual gaps | The proof has a gap, or the compound gap is only marginally larger than the sum |
| Post-review-round-1 | Reviews identify fixable issues (missing citations, unclear exposition, etc.) | Reviews reveal a structural flaw in the compounding argument |

## Resource Needs

### Sources to obtain
- Walley (1991), *Statistical Reasoning with Imprecise Probabilities* --- for the imprecise-probabilities defense (D3)
- Norton (2010/2021), *The Material Theory of Induction* --- for Discussion section (incompleteness result)
- Earman (1992), *Bayes or Bust?* --- for the "small in practice" defense framing
- Jaynes (2003), *Probability Theory: The Logic of Science* --- for the "domain expertise constrains gaps" defense
- Clarke & Gustafson (1998), "On the overall sensitivity of the posterior distribution to its inputs" --- closest prior work; must engage with and distinguish from

### Computational infrastructure
- Python script: `papers/compounding-theorem/checks/compounding_demo.py` --- the main computational demonstration
- Python script: `papers/compounding-theorem/checks/sensitivity_analysis.py` --- sensitivity analysis for Section 4.4
- Python script: `papers/compounding-theorem/checks/interaction_verification.py` --- numerical verification of cross-terms
- Plotting: publication-quality figures for the compound vs. additive comparison

### Existing project material to reuse
- `papers/evidence-individuation/docs/note-unification-catchall-interaction.md` --- detailed sketch of catch-all x individuation interaction
- `papers/evidence-individuation/paper/06-connections.md` --- Section 6.3 (two-input problem) directly relevant
- `papers/catch-all-collapse/paper/05-connections.md` --- Section 5.1 (prior-likelihood coupling)
- `papers/catch-all-collapse/paper/03-propagation.md` --- Posterior Indeterminacy Theorem (base formula)
- `future-ideas/brainstorm-novel-ideas-2026-04-03.md` --- Idea 8 (Compounding Theorem) original sketch
- `papers/winner-reversal/paper/winner-reversal.md` --- Theorems 1 and 2 on redistribution freedom

### Phase 3--4 outputs (produced during planning)
- `papers/compounding-theorem/BRAINSTORM.md` --- formal structure options, framing alternatives, scenario selection, visualization ideas
- `papers/compounding-theorem/STEELMAN.md` --- six steelmanned Bayesian defenses with analysis and verdicts

## Risk Assessment

| Risk | Likelihood | Impact | Mitigation |
|------|-----------|--------|------------|
| The compounding is real but the bound is loose (actual compound gap much smaller than the bound) | Medium | Paper's quantitative claims are weakened | Prove tightness by constructing a scenario achieving the bound |
| A Bayesian defense (e.g., imprecise probabilities) reframes compounding as a feature, not a bug | Medium | The "devastating" framing is undercut | Address this explicitly --- imprecise probabilities making the compounding explicit is a concession, not a solution |
| The three gaps are argued to be "really one gap" (double-counting objection) | Medium | Core argument is challenged | Show they operate on different inputs (lambda, E, prior vector) and can be varied independently |
| The computational demo uses unrealistic parameters | Low | Credibility is damaged | Use parameters from real scientific cases; include sensitivity analysis showing robustness |
| The paper is too similar to Paper 2 Section 6 (which already discusses two-input compounding) | Medium | Novelty is questioned | Paper 2 Section 6 is qualitative; this paper is quantitative (formal theorem + tight bounds). Clearly delineate the contribution. |
| Contribution is not novel --- someone has already done this | Low | Paper is unpublishable | Literature review (Phase 2) checks this before writing begins |

## Notes

### Relationship to Other Papers in the Project
This is Paper 4 in the bayesian-inconsistencies project. It builds on all three previous papers:
- Paper 1 (Catch-All Collapse) provides the catch-all indeterminacy result
- Paper 2 (Evidence Individuation) provides the individuation indeterminacy result and already sketches the two-input problem
- Paper 3 (Winner Reversal) provides the redistribution indeterminacy result

The compounding paper transforms the project from "here are three independent problems" to "here is one devastating compound problem." It is the synthesis paper.

### Tone and Framing
- The paper should not be triumphalist. The result is formal and quantitative, not rhetorical.
- The "devastating" framing should be earned by the numbers, not asserted.
- Acknowledge honestly that the compounding bound depends on all three gaps being present simultaneously, and that in some restricted domains (closed hypothesis spaces, pre-individuated evidence, fixed hypothesis spaces) fewer gaps are present.

### Connection to Future Papers
- The Bayesian Regress paper (Idea 1) can build on this: the regress is compounding across *hierarchical levels*, not just across *gap types*.
- The Goedelian Incompleteness paper (Idea 3) can cite this: the number of underdetermined inputs grows multiplicatively.
