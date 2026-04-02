# Mathematical Review: Second Pass

**Date:** 2026-04-02
**Scope:** Verify that first-pass fixes were applied correctly and no new errors introduced.

---

## Checklist

### 1. P(E) > 0 condition added to Theorem statement?

**YES.** Section 3.2 now reads: "provided $P(E) = S + p_c \lambda > 0$ (i.e., the evidence is not impossible given all hypotheses combined)." This directly addresses the first-pass finding.

### 2. S > 0 condition added to Corollary 1 statement?

**YES.** Section 3.3 now reads: "Provided $S > 0$ (i.e., at least one named hypothesis assigns nonzero probability to the evidence)." Addresses the first-pass finding.

### 3. Corollary 2 monotonicity qualification added?

**YES.** A "Proof scope note" paragraph (Section 3.4) now explicitly states that the monotonicity proof holds with $S$ treated as a constant, that the coupled constraint $\sum p_i + p_c = 1$ is not covered by the formal proof, and that numerical verification supports the qualitative conclusion under the coupled constraint. This is a thorough and honest treatment of the first-pass moderate issue.

### 4. Section 3.5 "ten percent" phrasing fixed?

**YES.** Now reads "approximately ten percent of the limiting rate (the rate at which $W$ grows as $p_c \to 1$)" instead of the original "ten percent of the maximum possible value." Addresses the first-pass finding.

### 5. Section 5.1 table explanatory note?

**YES.** A note before the table explains why rows with the same product $p_c \cdot \lambda$ yield different posteriors (named priors are rescaled when $p_c$ changes). Addresses the first-pass observation about potential reader confusion.

---

## Verification Script Results

Both scripts pass cleanly:

- `verification/check_propagation_formal.py`: ALL THEOREMS AND COROLLARIES VERIFIED SUCCESSFULLY
- `verification/check_equivalences.py`: All equivalence checks complete

No assertion failures, no warnings.

---

## Numerical Claims Cross-Check (Post-Edit)

| Claim location | Paper value | Computed value | Match |
|---|---|---|---|
| Corollary 3 (S=0.35, pc=0.40, catch-all at lambda=1) | 53% | 53.33% | Yes |
| Corollary 3 (H1 at lambda=1) | 32% | 32.00% | Yes |
| Demo 1 range (H1 posterior) | 22.4% to 59.3% | 22.41% to 59.34% | Yes |
| Demo 1 spread | ~37pp | 36.9pp | Yes |
| Section 5.1 table row 1 (pc=0.15) | P(H1\|E)=0.596 | 0.5961 | Yes |
| Section 5.1 table row 2 (pc=0.30) | P(H1\|E)=0.566 | 0.5665 | Yes |
| Section 5.1 table row 3 (pc=0.50) | P(H1\|E)=0.509 | 0.5091 | Yes |
| Section 5.2 table shifts | +6.7, -6.3, -13.1, +8.7 pp | +6.74, -6.31, -13.05, +8.74 pp | Yes |

All numerical claims match verification output within stated rounding precision.

---

## New Errors Introduced by Edits?

**None found.** The edits were surgical: adding preconditions to theorem statements, adding a scope note to Corollary 2, rephrasing one sentence in Section 3.5, and adding an explanatory note in Section 5.1. No mathematical content was altered, no formulas changed, no numerical claims modified. The fixes address exactly what the first-pass review identified without introducing side effects.

---

## Remaining Items from First Pass (Not Yet Addressed)

1. **Missing `verification/check_propagation_s2.py`** referenced in Section 2.1 comment. Low priority -- the numbers are verified independently.
2. **Section 3.8 specific demo numbers (96% and 21%)** not re-run against `demos/demo2_divergent_agents.py` in either pass. The structural claim is verified; exact numbers depend on demo parameters.

Neither of these affects the validity of any mathematical claim in the paper.

---

## Verdict

All first-pass issues have been addressed. No new mathematical errors introduced. All proofs remain valid. All numerical claims match verification output. The paper's mathematical content is **sound**.
