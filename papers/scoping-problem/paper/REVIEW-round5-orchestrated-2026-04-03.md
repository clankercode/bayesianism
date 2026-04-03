## Paper Review: Hypothesis Space for What? Bayesianism and the Scoping Problem

### Summary

The paper argues that the thin update-centered Bayesian core is not self-applying in open-world inquiry because it presupposes a scoping structure that determines what evidence is evidence for, when neighboring domains become live, and when local models must be widened or coupled. It develops that diagnosis philosophically in Sections 1-3, then gives two toy-formal payoffs: a locality-failure result under honest expansion in Section 4 and a modular/global underdetermination result in Section 5. Section 6 pressure-tests the main Bayesian repairs and argues that the best response is a substantive retreat to modesty rather than a full rescue of Bayesian self-sufficiency. The current draft is strong, well calibrated, and now mostly publication-disciplined, with only minor cleanup remaining.

### Major Issues

No major structural, mathematical, or citation issues found in this pass.

### Minor Issues

#### 1. Section 1 roadmap now undersells the real-world motivating case
- **Phase:** Prose and Presentation
- **Location:** [09-full-draft.md](/home/xertrov/src/bayesian-inconsistencies/papers/scoping-problem/paper/09-full-draft.md#L29), [09-full-draft.md](/home/xertrov/src/bayesian-inconsistencies/papers/scoping-problem/paper/09-full-draft.md#L104)
- **Problem:** The roadmap sentence in the introduction says Section 3 focuses on the persistent-cough example and a pair of `House, M.D.` cases. But the section itself now also contains the Kramer et al. building-related illness case, which is important because it reduces dependence on fictional illustration.
- **Impact:** Minor presentational mismatch. It makes the motivating section sound more fiction-heavy than it now is.
- **Suggestion:** Revise the roadmap sentence so it explicitly mentions the documented building-related illness case alongside the cough and `House` examples.

#### 2. The `D` computational check is illustrative rather than a full check of the stated setup
- **Phase:** Computational-Formal Alignment
- **Location:** [09-full-draft.md](/home/xertrov/src/bayesian-inconsistencies/papers/scoping-problem/paper/09-full-draft.md#L352), [check_d_overlapping_residual.py](/home/xertrov/src/bayesian-inconsistencies/papers/scoping-problem/checks/check_d_overlapping_residual.py#L8)
- **Problem:** Section 5 says the numerical illustrations were checked in `check_d_overlapping_residual.py`, but the script only computes the posterior of `X` for two assumed prior masses. It does not itself reconstruct the two embeddings from a common global setup or verify that they yield identical local posteriors before the update.
- **Impact:** This does not hurt the philosophical argument, because the algebra in the section already does the real work. But it slightly overstates the strength of the script as a "check" of the full formal setup.
- **Suggestion:** Either weaken the prose to say the script illustrates the posterior divergence once two admissible embeddings are fixed, or expand the script so it explicitly constructs the embeddings, recomputes the local summaries, and then updates on `h`.

### Strengths

- The target is now unusually well scoped. The draft no longer equivocates casually between Bayesian statistics, Bayesian decision theory, and the thin epistemic update core.
- The paper handles the "proves too much" objection responsibly. Sections 2 and 7 make clear that the argument is architectural and comparative, not a universal refutation of all epistemologies.
- Section 4 is the strongest part of the paper. The lemma is clear, the surviving ratio-locality escape is acknowledged rather than buried, and the paper explains exactly why that escape is weaker than the motivating locality intuition.
- Section 6 is well judged rhetorically. It neither caricatures Bayesian repair programs nor lets them dissolve the paper into the banal point that "models matter."
- The motivating materials are now properly balanced. The ordinary cough case does the conceptual work, the Kramer et al. case provides real-world grounding, and the `House` cases are used as diagnostic theatre rather than as evidential anchors.
- Quote discipline and citation discipline are both strong in the current draft. The live quotations are few, well chosen, and tied to the paper's actual targeting strategy.

### Specialist Checks Recommended

- `bayesian-reviewer` on [06-pressure-test-on-repairs.md](/home/xertrov/src/bayesian-inconsistencies/papers/scoping-problem/paper/06-pressure-test-on-repairs.md) if preparing for a more hostile external audience.
- `paper-formatting-checker` on [scoping-problem.typ](/home/xertrov/src/bayesian-inconsistencies/papers/scoping-problem/paper/scoping-problem.typ) if a venue-facing PDF polish pass is planned.
- No further quote-focused specialist pass appears necessary unless new quotations are added.

### Recommendation

**Accept**

The core argument is sound, the scope is now honestly calibrated, and the main failure modes for this project are under control. The remaining issues are presentational and computational-polish issues rather than argumentative blockers, so the paper is acceptable as a polished project draft in its current form.
