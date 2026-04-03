## Proof Check: Branches B and D

### Statement Under Review

- Branch `B`: once refinement gives positive mass to a newly explicit neighboring-domain hypothesis, no nontrivial strong locality bound survives uniformly under standard Bayesian updating if later evidence is sufficiently diagnostic for that new hypothesis.
- Branch `D`: identical local posterior summaries can be compatible with multiple global embeddings when overlapping residual structure is admitted.

### Assumptions

- All relevant prior/posterior masses are positive where required.
- In `B`, $\delta > 0$ and $\alpha \in (0,1]$.
- In `D`, local partitions are coherent summaries of a common global space with overlap through `X` and `R`.

### Step-by-Step Verification

#### Branch `B`
- **Valid:** Yes
- **Rule applied:** direct substitution into Bayes-normalized weights after refinement
- **Issues:** The branch is valid as a toy result. It depends on the explicit likelihood symmetry across the old local hypotheses, which is already acknowledged by the paper when discussing ratio-locality.

#### Branch `D`
- **Valid:** Yes
- **Rule applied:** solving the linear constraints induced by the two local partitions
- **Issues:** The result is underdetermination rather than impossibility; the paper now states this correctly.

### Notation Check

- **Consistent:** Yes
- **Issues:** None significant.

### Computational Alignment

- [check_b_toy_model.py](/home/xertrov/src/bayesian-inconsistencies/papers/scoping-problem/checks/check_b_toy_model.py) matches the branch `B` algebra.
- [check_d_overlapping_residual.py](/home/xertrov/src/bayesian-inconsistencies/papers/scoping-problem/checks/check_d_overlapping_residual.py) matches the branch `D` illustrative comparison.

### Overall Verdict

VALID WITH MINOR ISSUES

The math is sound at the toy-model level claimed by the paper. No contradiction between the scripts and the manuscript claims was found.
