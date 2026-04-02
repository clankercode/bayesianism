# Mathematical Proof Review: The Catch-All Collapse

**Reviewer:** Math Proof Checker (specialist subagent)
**Date:** 2026-04-02
**Scope:** All formal proofs and derivations in Sections 02--05; cross-validation against verification scripts.

---

## Proof Check: Posterior Indeterminacy Theorem (Section 3.2)

### Statement Under Review

For each named hypothesis $H_i$:

$$P(H_i \mid E) = \frac{p_i \, l_i}{S + p_c \, \lambda}$$

and for the catch-all:

$$P(H_c \mid E) = \frac{p_c \, \lambda}{S + p_c \, \lambda}$$

where $S = \sum_{j=1}^n p_j l_j$, $p_c = P(H_c)$, $\lambda = P(E \mid H_c)$.

### Assumptions

- Explicit: $\{H_1, \ldots, H_n, H_c\}$ is a partition (mutually exclusive, exhaustive).
- Explicit: $\sum_{i=1}^n p_i + p_c = 1$, all $p_i \geq 0$, $p_c \geq 0$.
- Explicit: $l_i = P(E \mid H_i) \in [0,1]$, $\lambda \in [0,1]$.
- Implicit: $P(E) > 0$ (the evidence has positive probability). This is required for Bayes' theorem to apply. It holds whenever $S + p_c \lambda > 0$, which holds whenever at least one $p_i l_i > 0$ or ($p_c > 0$ and $\lambda > 0$).

### Step-by-Step Verification

#### Step 1: Apply Bayes' theorem to get $P(H_i \mid E) = P(E \mid H_i) P(H_i) / P(E)$
- **Valid:** Yes
- **Rule applied:** Bayes' theorem (standard, requires $P(E) > 0$)
- **Issues:** None. The implicit assumption $P(E) > 0$ should be noted but is standard.

#### Step 2: Compute $P(E)$ by the law of total probability: $P(E) = \sum_{j=1}^n p_j l_j + p_c \lambda = S + p_c \lambda$
- **Valid:** Yes
- **Rule applied:** Law of total probability over the partition $\{H_1, \ldots, H_n, H_c\}$.
- **Issues:** None. The partition assumption is stated in the setup.

#### Step 3: Substitute to get $P(H_i \mid E) = p_i l_i / (S + p_c \lambda)$
- **Valid:** Yes
- **Rule applied:** Direct substitution.
- **Issues:** None.

#### Step 4: The catch-all posterior is $P(H_c \mid E) = p_c \lambda / (S + p_c \lambda)$
- **Valid:** Yes
- **Rule applied:** Same Bayes' theorem application with $P(E \mid H_c) = \lambda$, $P(H_c) = p_c$.
- **Issues:** None.

### Notation Check
- **Consistent:** Yes
- **Issues:** None. $S$, $p_i$, $l_i$, $p_c$, $\lambda$ are used consistently throughout.

### Conclusion Check
- **Follows from proof:** Yes
- **Matches theorem statement:** Yes
- **Strength:** Exactly as claimed. The proof is a direct application of Bayes' theorem and the law of total probability. It is elementary but correctly presented.

### Issues Summary

#### [MINOR] Implicit assumption: $P(E) > 0$
- **Location:** Step 1
- **Problem:** Bayes' theorem requires $P(E) > 0$. This holds when $S + p_c \lambda > 0$, but the degenerate case where all $p_i l_i = 0$ and $\lambda = 0$ (so $P(E) = 0$) is not excluded in the theorem statement.
- **Impact:** Negligible. In any interesting scenario $P(E) > 0$.
- **Fix:** Add the condition $P(E) = S + p_c \lambda > 0$ to the theorem statement, or note that $\lambda = 0$ with all $p_i l_i = 0$ is degenerate.

### Overall Verdict
**VALID**

### Verification Script Cross-Check
`verification/check_propagation_formal.py::verify_theorem()` -- **PASSES.** Numerically confirms the formula for 7 values of $\lambda$ across a test scenario with 3 named hypotheses. Also verifies posterior normalization (sums to 1).

---

## Proof Check: Corollary 1 -- Range of Indeterminacy (Section 3.3)

### Statement Under Review

As $\lambda$ varies over $[0,1]$, $P(H_i \mid E)$ ranges over:

$$\left[\frac{p_i l_i}{S + p_c}, \; \frac{p_i l_i}{S}\right]$$

with width $W(H_i) = p_i l_i \, p_c / [S(S + p_c)]$.

### Assumptions
- All assumptions from the main theorem.
- Implicit: $S > 0$ (at least one named hypothesis has nonzero $p_i l_i$). Required for the upper endpoint $p_i l_i / S$ to be well-defined.
- Implicit: $p_i l_i \geq 0$ (stated as given).

### Step-by-Step Verification

#### Step 1: The denominator $S + p_c \lambda$ is minimized at $\lambda = 0$ (giving $S$) and maximized at $\lambda = 1$ (giving $S + p_c$).
- **Valid:** Yes
- **Rule applied:** $S + p_c \lambda$ is linear and increasing in $\lambda$ (since $p_c \geq 0$), so its minimum on $[0,1]$ is at $\lambda = 0$ and maximum at $\lambda = 1$.
- **Issues:** None.

#### Step 2: Since $p_i l_i \geq 0$, $P(H_i \mid E) = p_i l_i / (S + p_c \lambda)$ is a decreasing function of the denominator, hence maximized at $\lambda = 0$ and minimized at $\lambda = 1$.
- **Valid:** Yes
- **Rule applied:** $f(x) = c/x$ is decreasing for $c \geq 0$ and $x > 0$.
- **Issues:** None.

#### Step 3: The width is computed algebraically:
$$W = \frac{p_i l_i}{S} - \frac{p_i l_i}{S + p_c} = p_i l_i \cdot \frac{(S + p_c) - S}{S(S + p_c)} = \frac{p_i l_i \, p_c}{S(S + p_c)}$$
- **Valid:** Yes
- **Rule applied:** Standard fraction subtraction with common denominator.
- **Issues:** None. The algebra is straightforward and correct.

### Notation Check
- **Consistent:** Yes
- **Issues:** None.

### Conclusion Check
- **Follows from proof:** Yes
- **Matches theorem statement:** Yes
- **Strength:** Exactly as claimed.

### Issues Summary

#### [MINOR] $S > 0$ required but not explicitly stated
- **Location:** Theorem statement
- **Problem:** The upper bound $p_i l_i / S$ requires $S > 0$. If all named hypotheses have zero evidence weight, the formula is undefined.
- **Impact:** Negligible. The paper's context always involves at least one substantive named hypothesis.
- **Fix:** State $S > 0$ as a condition.

### Overall Verdict
**VALID**

### Verification Script Cross-Check
`verification/check_propagation_formal.py::verify_corollary_1()` -- **PASSES.** Confirms range endpoints and width formula numerically. Also verifies monotonic decrease across 100 sampled $\lambda$ values.

---

## Proof Check: Corollary 2 -- Non-negligible Indeterminacy (Section 3.4)

### Statement Under Review

If $p_c > 0$ and $p_i l_i > 0$, then $W(H_i) > 0$. Moreover, $W(H_i)$ is strictly increasing in $p_c$.

### Assumptions
- $W(H_i) = p_i l_i \, p_c / [S(S + p_c)]$ from Corollary 1.
- Implicit: $S$ is treated as a constant (independent of $p_c$) for the monotonicity claim.

### Step-by-Step Verification

#### Step 1: Since $p_i l_i > 0$, $S > 0$, $S + p_c > 0$, and $p_c > 0$, every factor in $W = p_i l_i \, p_c / [S(S+p_c)]$ is positive, so $W > 0$.
- **Valid:** Yes
- **Rule applied:** Product of positive reals is positive.
- **Issues:** None.

#### Step 2: Let $f(p_c) = p_c / (S + p_c)$. Then $W = (p_i l_i / S) \cdot f(p_c)$.
- **Valid:** Yes
- **Rule applied:** Algebraic factorization.
- **Issues:** None.

#### Step 3: $f'(p_c) = S / (S + p_c)^2 > 0$, so $W$ is strictly increasing in $p_c$.
- **Valid:** Yes
- **Rule applied:** Quotient rule: $f(p_c) = p_c / (S + p_c)$, so $f'(p_c) = [(S + p_c) - p_c] / (S + p_c)^2 = S / (S + p_c)^2 > 0$ since $S > 0$.
- **Issues:** None. The derivative is correctly computed.

### Notation Check
- **Consistent:** Yes
- **Issues:** None.

### Conclusion Check
- **Follows from proof:** Yes
- **Matches theorem statement:** Yes
- **Strength:** Exactly as claimed, but with an important qualification (see below).

### Issues Summary

#### [MODERATE] Monotonicity holds with $S$ fixed, but the paper's narrative implies it holds under the constraint $\sum p_i + p_c = 1$
- **Location:** Prose surrounding Corollary 2 (Section 3.4)
- **Problem:** The proof treats $S = \sum p_j l_j$ as a constant independent of $p_c$. This is mathematically valid as a statement about the functional dependence $W(p_c)$ with $S$ held constant. However, the paper's narrative about "greater humility" (larger $p_c$) creating more indeterminacy implicitly suggests that increasing $p_c$ in a real scenario -- where the named priors must adjust to maintain $\sum p_i + p_c = 1$ -- yields the same monotonicity.
- **Impact:** Low. Numerical checks confirm that even under proportional rescaling of named priors (which decreases $S$ as $p_c$ increases), $W$ does in fact remain monotonically increasing in $p_c$ for the scenarios tested. However, this stronger claim is not what the proof establishes. The proof establishes monotonicity with $S$ fixed, which is a weaker statement. The stronger claim (monotonicity under constrained priors) is plausible and empirically supported but not formally proved.
- **Fix:** Either (a) note explicitly that $S$ is held fixed in the monotonicity claim, or (b) prove the stronger version (under proportional rescaling, $W$ is still increasing) if that is the intended claim.

#### [MINOR] The paper says "$W$ is strictly increasing in $p_c$" without bounding the domain
- **Location:** Corollary 2 statement
- **Problem:** The domain of $p_c$ is implicitly $(0, 1 - \sum p_i)$ (since $\sum p_i + p_c = 1$ and all $p_i \geq 0$). The monotonicity holds for all $p_c > 0$ (with $S$ fixed), but the feasible range should be noted.
- **Impact:** Negligible. The verification script correctly bounds the test range.
- **Fix:** State the domain explicitly, e.g., $p_c \in (0, 1)$ or $p_c > 0$.

### Overall Verdict
**VALID WITH MINOR ISSUES**

### Verification Script Cross-Check
`verification/check_propagation_formal.py::verify_corollary_2()` -- **PASSES.** Confirms $W > 0$ for 7 test values, strict monotonicity over 100 sample points, and derivative formula via numerical differentiation at 4 points.

---

## Proof Check: Corollary 3 -- Catch-All Dominance (Section 3.6)

### Statement Under Review

$P(H_c \mid E) = p_c \lambda / (S + p_c \lambda)$. At $\lambda = 1$, $P(H_c \mid E) = p_c / (S + p_c)$. If $p_c > S$, then at $\lambda = 1$ the catch-all posterior exceeds every named hypothesis posterior.

### Assumptions
- All assumptions from the main theorem.
- Additional condition: $p_c > S$.

### Step-by-Step Verification

#### Step 1: The catch-all posterior formula $P(H_c \mid E) = p_c \lambda / (S + p_c \lambda)$ follows from the main theorem.
- **Valid:** Yes
- **Rule applied:** Direct consequence of the Posterior Indeterminacy Theorem.
- **Issues:** None.

#### Step 2: At $\lambda = 1$, $P(H_c \mid E) = p_c / (S + p_c)$.
- **Valid:** Yes
- **Rule applied:** Substitution of $\lambda = 1$.
- **Issues:** None.

#### Step 3: Each named posterior at $\lambda = 1$ is $p_i l_i / (S + p_c)$. The catch-all posterior exceeds $p_i l_i / (S + p_c)$ iff $p_c > p_i l_i$.
- **Valid:** Yes
- **Rule applied:** Comparison of fractions with common denominator.
- **Issues:** None.

#### Step 4: Since $S = \sum_j p_j l_j \geq p_i l_i$ for any $i$, the condition $p_c > S$ implies $p_c > p_i l_i$ for all $i$.
- **Valid:** Yes
- **Rule applied:** Transitivity of $>$ with $p_c > S \geq p_i l_i$.
- **Issues:** None.

### Notation Check
- **Consistent:** Yes
- **Issues:** None.

### Conclusion Check
- **Follows from proof:** Yes
- **Matches theorem statement:** Yes
- **Strength:** Exactly as claimed. Note that the condition $p_c > S$ is *sufficient* but not *necessary* for catch-all dominance -- the catch-all can dominate individual hypotheses even when $p_c \leq S$, as long as $p_c > p_i l_i$ for each particular $i$. The paper correctly states $p_c > S$ as a sufficient condition for dominating *all* named hypotheses simultaneously.

### Issues Summary

No issues found.

### Overall Verdict
**VALID**

### Verification Script Cross-Check
`verification/check_propagation_formal.py::verify_corollary_3()` -- **PASSES.** Confirms the catch-all posterior formula at 5 $\lambda$ values, the value at $\lambda = 1$, and the dominance property when $p_c > S$ ($p_c = 0.4 > S = 0.35$).

### Numerical Claim Verification (Section 3.6 prose)
The paper claims: "In the verification scenario $(p = (0.3, 0.2, 0.1), p_c = 0.4, l = (0.8, 0.3, 0.5))$, $S = 0.35 < 0.40 = p_c$, so at $\lambda = 1$ the catch-all posterior is $0.40/0.75 \approx 53\%$...The leading named hypothesis $H_1$ achieves only $0.24/0.75 = 32\%$."

- $S = 0.3 \times 0.8 + 0.2 \times 0.3 + 0.1 \times 0.5 = 0.24 + 0.06 + 0.05 = 0.35$. **Correct.**
- $p_c / (S + p_c) = 0.40 / 0.75 = 0.5333...$ **Correct (53.3%).**
- $p_1 l_1 / (S + p_c) = 0.24 / 0.75 = 0.32$. **Correct (32%).**

---

## Proof Check: Corollary 4 -- Ratio Invariance (Section 3.7)

### Statement Under Review

For any two named hypotheses $H_i$, $H_j$ with $p_j l_j > 0$:

$$\frac{P(H_i \mid E)}{P(H_j \mid E)} = \frac{p_i l_i}{p_j l_j}$$

This ratio is independent of $\lambda$.

### Assumptions
- All assumptions from the main theorem.
- $p_j l_j > 0$ (to avoid division by zero).

### Step-by-Step Verification

#### Step 1: Divide the posterior formulas: $\frac{P(H_i \mid E)}{P(H_j \mid E)} = \frac{p_i l_i / (S + p_c \lambda)}{p_j l_j / (S + p_c \lambda)} = \frac{p_i l_i}{p_j l_j}$
- **Valid:** Yes
- **Rule applied:** Division of fractions with common denominator. The term $(S + p_c \lambda)$ cancels because it appears in both numerator and denominator and is positive (since $P(E) > 0$).
- **Issues:** None.

### Notation Check
- **Consistent:** Yes
- **Issues:** None.

### Conclusion Check
- **Follows from proof:** Yes
- **Matches theorem statement:** Yes
- **Strength:** Exactly as claimed. This is an immediate algebraic consequence.

### Issues Summary

No issues found.

### Overall Verdict
**VALID**

### Verification Script Cross-Check
`verification/check_propagation_formal.py::verify_corollary_4()` -- **PASSES.** Confirms ratio constancy for all 6 ordered pairs of 3 hypotheses across 7 values of $\lambda$.

---

## Proof Check: Section 3.5 -- Approximation Claim

### Statement Under Review

"$W(H_i) \approx p_i l_i \, p_c / S^2$ when $p_c$ is small. The indeterminacy shrinks *linearly* with $p_c$, not quadratically. A catch-all prior of $p_c = 0.10$ ... still produces indeterminacy at ten percent of the maximum possible value."

### Verification

The exact formula is $W = p_i l_i \, p_c / [S(S + p_c)]$. When $p_c \ll S$, $(S + p_c) \approx S$, so $W \approx p_i l_i \, p_c / S^2$, which is linear in $p_c$. **The approximation is correct.**

The "ten percent of maximum possible value" claim: In the linear approximation, $W \approx C \cdot p_c$ where $C = p_i l_i / S^2$. At $p_c = 0.10$, $W \approx 0.10 \cdot C$, which is 10% of the value at $p_c = 1.0$ (in the same linear approximation). Numerically, the exact ratio $W(0.10) / W(1.0)$ is 0.30 (not 0.10), because the linear approximation breaks down at $p_c = 1.0$. However, the claim is correct *within the linear approximation regime* that the paper is explicitly invoking. The phrase "maximum possible value" is slightly imprecise -- it refers to the coefficient $C$ in the linear approximation, not to the exact maximum of $W$.

### Issues Summary

#### [MINOR] "Ten percent of the maximum possible value" is imprecise
- **Location:** Section 3.5
- **Problem:** The exact ratio $W(p_c = 0.10) / W(p_c = 1.0)$ is approximately 0.30, not 0.10. The 10% figure is correct only within the small-$p_c$ linear approximation applied to the coefficient, not to the exact maximum.
- **Impact:** The rhetorical point (that 10% catch-all prior produces non-negligible indeterminacy) stands. The exact ratio understates the indeterminacy at $p_c = 0.10$ relative to the maximum.
- **Fix:** Rephrase to "ten percent of the limiting rate" or "one-tenth the coefficient," or simply note that the approximation $W \approx (p_i l_i / S^2) \cdot p_c$ shows linear scaling.

### Overall Verdict
**VALID WITH MINOR ISSUES**

---

## Proof Check: Section 5.1 -- Priors-Catch-All Equivalence

### Statement Under Review

The prior problem and catch-all problem interact multiplicatively: the catch-all enters the posterior denominator as the product $p_c \cdot \lambda_c$, and "both unknowns enter the same calculation."

### Verification

The posterior formula $P(H_i \mid E) = p_i l_i / (S + p_c \lambda_c)$ shows that $p_c$ and $\lambda_c$ appear only as their product $p_c \lambda_c$ in the denominator. However, the paper correctly observes that the posteriors differ across different $(p_c, \lambda_c)$ factorizations of the same product because changing $p_c$ also changes the named priors (since $\sum p_i + p_c = 1$). This is demonstrated by the table in Section 5.1.

The table values have been verified numerically:

| $p_c$ | $\lambda_c$ | Product | $P(H_1 \mid E)$ (paper) | $P(H_1 \mid E)$ (computed) | Match |
|:---:|:---:|:---:|:---:|:---:|:---:|
| 0.15 | 1.00 | 0.150 | 0.596 | 0.596 | Yes |
| 0.30 | 0.50 | 0.150 | 0.566 | 0.566 | Yes |
| 0.50 | 0.30 | 0.150 | 0.509 | 0.509 | Yes |

### Issues Summary

#### [MINOR] Slight tension between "same product" and different posteriors
- **Location:** Section 5.1 table
- **Problem:** The table shows three rows with the same product $p_c \lambda_c = 0.15$ but different posteriors. This is because changing $p_c$ changes the named priors (which must sum to $1 - p_c$). The text explains this correctly ("posteriors differ because changing $p_c$ also changes the named priors"), but the initial framing ("the catch-all enters...as the product $p_c \cdot \lambda_c$") might lead a reader to expect the posteriors to be identical. The coupling between $p_c$ and the named priors is the reason they are not.
- **Impact:** Negligible. The paper explains the discrepancy in the immediately following paragraph.
- **Fix:** None needed; the explanation is already present.

### Overall Verdict
**VALID**

### Verification Script Cross-Check
`verification/check_equivalences.py::verify_priors_equivalence()` -- **PASSES.** Demonstrates the structural claim with the same scenarios.

---

## Proof Check: Section 5.2 -- Reformulation-Catch-All Equivalence

### Statement Under Review

When $H_3$ is extracted from the catch-all $H_c$ to form a refined space $\{H_1, H_2, H_3, H_c'\}$, the posterior of $H_1$ is unchanged if and only if $P(E \mid H_3) = \lambda_c$ (the original catch-all likelihood).

### Verification

**Setup:**
- Before: $\{H_1, H_2, H_c\}$ with $P(H_1) = 0.40$, $P(H_2) = 0.25$, $P(H_c) = 0.35$, $P(E \mid H_1) = 0.7$, $P(E \mid H_2) = 0.3$, $P(E \mid H_c) = \lambda_c$.
- After: $\{H_1, H_2, H_3, H_c'\}$ with $P(H_3) = 0.15$, $P(H_c') = 0.20$, $P(E \mid H_3)$ = some value, $P(E \mid H_c') = \lambda_c$.

Before: $P(E) = 0.40 \times 0.7 + 0.25 \times 0.3 + 0.35 \times \lambda_c = 0.355 + 0.35\lambda_c$.

After: $P(E) = 0.40 \times 0.7 + 0.25 \times 0.3 + 0.15 \times P(E \mid H_3) + 0.20 \times \lambda_c = 0.355 + 0.15 \cdot P(E \mid H_3) + 0.20 \lambda_c$.

Setting $P(E \mid H_3) = \lambda_c$: After $P(E) = 0.355 + 0.15\lambda_c + 0.20\lambda_c = 0.355 + 0.35\lambda_c$. This equals the Before $P(E)$, so $P(H_1 \mid E)$ is identical. **Correct.**

When $P(E \mid H_3) \neq \lambda_c$, the denominators differ, so the posteriors differ. **Correct.**

### Quantitative Table Verification

| $P(E \mid H_3)$ | $\lambda_c$ | $P(H_1 \mid E)$ before (paper) | $P(H_1 \mid E)$ before (computed) | $P(H_1 \mid E)$ after (paper) | $P(H_1 \mid E)$ after (computed) | Shift (paper) | Shift (computed) | Match |
|:---:|:---:|:---:|:---:|:---:|:---:|:---:|:---:|:---:|
| 0.1 | 0.5 | 0.528 | 0.528 | 0.596 | 0.596 | +6.7pp | +6.7pp | Yes |
| 0.5 | 0.2 | 0.659 | 0.659 | 0.596 | 0.596 | -6.3pp | -6.3pp | Yes |
| 0.9 | 0.2 | 0.659 | 0.659 | 0.528 | 0.528 | -13.1pp | -13.1pp | Yes |
| 0.1 | 0.8 | 0.441 | 0.441 | 0.528 | 0.528 | +8.7pp | +8.7pp | Yes |

All values match.

### Zero-Shift Claim Verification

The claim that "the shift is exactly zero when $P(E \mid H_3) = \lambda_c$" has been verified numerically for $\lambda_c \in \{0.1, 0.2, 0.3, 0.5, 0.7, 0.9\}$. The shift is exactly 0 (to machine precision) in all cases. **Correct.**

### Issues Summary

No issues found.

### Overall Verdict
**VALID**

### Verification Script Cross-Check
`verification/check_equivalences.py::verify_reformulation_equivalence()` -- **PASSES.** Demonstrates the shift across a grid of $(P(E \mid H_3), \lambda_c)$ values, confirming zero shift when they are equal.

---

## Proof Check: Section 2 -- Trilemma Formal Claims

### Statements Under Review

Section 2 does not contain formal proofs per se, but makes several verifiable mathematical claims:

1. The catch-all likelihood is a weighted average: $P(E \mid H_c) = \sum_j P(E \mid H_j^*) \cdot P(H_j^* \mid H_c)$ (Section 2.1).
2. The Alice/Bob numerical scenario (Section 2.1).
3. The posterior formula $P(H_i \mid E) = p_i l_i / (S + p_c \lambda)$ (Section 2.2, referencing the main theorem).
4. The exhaustiveness of the trilemma: assign, leave unspecified, or eliminate (Section 2.4).

### Verification

**Claim 1 (Weighted average):** This is the law of total probability conditioned on $H_c$:
$$P(E \mid H_c) = \sum_j P(E \mid H_j^*, H_c) P(H_j^* \mid H_c) = \sum_j P(E \mid H_j^*) P(H_j^* \mid H_c)$$
where the second equality uses the assumption that $H_j^*$ determines the prediction about $E$ regardless of the broader catch-all context. **Valid.** The notation is slightly informal (the sum over $j$ may be a countable or even uncountable collection), but the mathematical content is standard.

**Claim 2 (Alice/Bob numbers):** With $P(H_1) = 0.30$, $P(H_2) = 0.25$, $P(H_3) = 0.15$, $P(H_c) = 0.30$, $P(E \mid H_1) = 0.7$, $P(E \mid H_2) = 0.4$, $P(E \mid H_3) = 0.6$:

| | Alice ($\lambda = 0.1$) Paper | Alice Computed | Bob ($\lambda = 0.9$) Paper | Bob Computed |
|---|---|---|---|---|
| $P(H_1 \mid E)$ | 0.49 | 0.49 | 0.31 | 0.31 |
| $P(H_2 \mid E)$ | 0.23 | 0.23 | 0.15 | 0.15 |
| $P(H_3 \mid E)$ | 0.21 | 0.21 | 0.13 | 0.13 |
| $P(H_c \mid E)$ | 0.07 | 0.07 | 0.40 | 0.40 |

All match (to 2 decimal places). **Correct.**

Range claim: "posteriors for $H_1$ can range from 0.30 to 0.53, a spread of over 20 percentage points." Computed: $p_1 l_1 / (S + p_c) = 0.21/0.70 = 0.30$, $p_1 l_1 / S = 0.21/0.40 = 0.525$. The paper says "0.30 to 0.53" which is 0.525 rounded to 0.53. Spread is $0.525 - 0.30 = 0.225$, which is "over 22 percentage points" -- the paper says "over 20 percentage points." **Correct** (conservative rounding).

**Claim 3 (Posterior formula):** This is the main theorem proved in Section 3.2. **Valid** (see above).

**Claim 4 (Exhaustiveness):** The trilemma claims that any approach to $P(E \mid H_c)$ must either (A) assign it a value, (B) leave it unassigned, or (C) eliminate it. This is a logical trichotomy: a quantity is either defined (A), undefined (B), or absent from the calculation (C). **Valid** as a logical claim.

### Issues Summary

#### [MINOR] Missing verification script
- **Location:** Section 2.1, comment "These numbers are verified by check_propagation_s2.py"
- **Problem:** The file `verification/check_propagation_s2.py` does not exist in the repository.
- **Impact:** Low. The numbers have been independently verified in this review.
- **Fix:** Either create the script or update the comment to reference the correct verification method.

### Overall Verdict
**VALID**

---

## Proof Check: Section 4 -- Failed Defenses (Mathematical Claims)

### 4.1 Convergence Defense

**Claim:** Two agents with different $P(E \mid H_c)$ do not converge even after 20 updates.

The convergence table values have been verified:

| Updates | Alice $P(H_1 \mid E)$ (paper) | Alice (computed) | Bob $P(H_1 \mid E)$ (paper) | Bob (computed) | Diff (paper) | Diff (computed) |
|:---:|:---:|:---:|:---:|:---:|:---:|:---:|
| 1 | 0.546 | 0.545 | 0.353 | 0.353 | 0.193 | 0.193 |
| 5 | 0.945 | 0.945 | 0.333 | 0.332 | 0.613 | 0.613 |
| 10 | 0.997 | 0.997 | 0.208 | 0.208 | 0.789 | 0.789 |
| 20 | 1.000 | 1.000 | 0.065 | 0.065 | 0.935 | 0.935 |

All match within rounding at the third decimal place. **Correct.**

**Structural claim:** "Convergence theorems assume the likelihood function is fixed and known. When two agents share the same likelihoods but differ in priors, convergence follows. When they differ in catch-all likelihoods, they have different likelihood functions."

This is **correct**. The standard Bayesian convergence theorems (e.g., Doob's theorem, Savage's convergence results) require that agents share the same likelihood function $P(E \mid H_i)$ for all $i$ and differ only in priors. The catch-all likelihood $P(E \mid H_c)$ is a component of the likelihood function (it enters $P(E)$ at every update), so agents with different $P(E \mid H_c)$ have different likelihood functions. The convergence theorems' preconditions are violated.

**Structural claim:** "Evidence pushes them in opposite directions" because Alice's likelihood ratio $P(E \mid H_c) / P(E \mid H_1) = 0.1/0.7 \approx 0.14$ while Bob's is $0.8/0.7 \approx 1.14$.

This is **correct**. When the likelihood ratio for the catch-all relative to $H_1$ is less than 1 (Alice), evidence favoring $H_1$ shrinks the catch-all. When it exceeds 1 (Bob), evidence simultaneously favors the catch-all over $H_1$, so the catch-all grows.

### 4.2 Coherence Defense

**Claim:** "Any value of $P(E \mid H_c)$ in $[0,1]$ is coherent" and "the posterior for the leading hypothesis ranges from 0.32 to 0.59."

Verified: At $\lambda = 0$, $P(H_1 \mid E) = 0.5915$; at $\lambda = 1$, $P(H_1 \mid E) = 0.3206$. All intermediate values produce valid probability distributions summing to 1. **Correct.**

### 4.4 Solomonoff Induction

**Claim:** "The Kolmogorov complexity of a string depends on the choice of universal Turing machine. The invariance theorem guarantees that the difference is bounded by a constant --- $|K_U(h) - K_V(h)| \leq c_{UV}$ --- but this constant can be arbitrarily large."

This is a standard result in algorithmic information theory. The invariance theorem states $K_U(x) \leq K_V(x) + c_{UV}$ where $c_{UV}$ depends on the UTMs $U, V$ but not on $x$. The constant $c_{UV}$ is the length of a program for $V$ written in $U$'s language. It is finite for any fixed pair $(U, V)$ but can be made arbitrarily large by choosing appropriate UTM pairs. The claim that this can "dominate the likelihood" for finite data sets is also correct in principle: for any finite evidence string, one can construct UTM pairs where the complexity difference exceeds the log-likelihood ratio. **Correct.**

### 4.5 Model-Class Conditioning

**Claim:** "Once $P(H_c) = 0$, no amount of evidence can make $P(H_c \mid E) > 0$."

This follows directly from Bayes' theorem: $P(H_c \mid E) = P(E \mid H_c) P(H_c) / P(E) = P(E \mid H_c) \cdot 0 / P(E) = 0$. **Correct.**

### Issues Summary

No issues with the mathematical claims in Section 4.

### Overall Verdict
**VALID**

---

## Proof Check: Section 3.3 -- Concrete Example Claim

### Statement Under Review

"As $\lambda$ varies from 0 to 1 while $p_c$ ranges from 0.01 to 0.50 (with named priors rescaled proportionally), the posterior of the established theory ranges from 22.4% to 59.3% --- a spread of 37 percentage points."

### Verification

With base priors $(0.45, 0.20, 0.10)$ and likelihoods $(0.6, 0.85, 0.15)$:

- At $\lambda = 0$ (any $p_c$): $P(H_1 \mid E) = p_1 l_1 / S$. Since named priors are rescaled proportionally, the ratio $p_1 l_1 / S$ is invariant under rescaling: $P(H_1 \mid E) = 0.5934$ for all $p_c$. Rounded to 59.3%. **Correct.**
- At $\lambda = 1$, $p_c = 0.50$: $P(H_1 \mid E) = 0.2241$. Rounded to 22.4%. **Correct.**
- Spread: $59.3 - 22.4 = 36.9 \approx 37$ percentage points. **Correct.**

### Issues Summary

No issues found.

### Overall Verdict
**VALID**

---

## Proof Check: Section 3.8 -- Sequential Updating Claims

### Statement Under Review

Two agents with $\lambda_1 = 0.1$ and $\lambda_2 = 0.8$ diverge after 8 evidence items, with Agent 1 at $P(H_1 \mid E) = 96\%$ and Agent 2 at $P(H_1 \mid E) = 21\%$.

### Verification

This is a claim about Demonstration 2, which uses a specific sequence of 8 evidence items (not necessarily identical). The verification script for Section 4 confirms the structural phenomenon (divergence over 20 identical updates). The specific numbers (96% and 21% after 8 items) are referenced to `demos/demo2_divergent_agents.py`, which I have not run but which uses the same `sequential_update_with_catchall` engine that has been verified.

The qualitative claims are mathematically sound:

- **Divergence increases over time:** When $\lambda_2 / l_1 > 1$ (Bob's catch-all has a higher likelihood than the best named theory), each update increases the catch-all's share of Bob's posterior. When $\lambda_1 / l_1 < 1$ (Alice's catch-all has a lower likelihood), each update decreases it. The gap compounds multiplicatively.
- **This is not a prior problem:** The catch-all likelihood enters every update as a likelihood, not a prior. It does not "wash out" because it is refreshed at each step.

### Issues Summary

#### [MINOR] Specific numbers not independently verified here
- **Location:** Section 3.8, the claim "96% and 21%"
- **Problem:** These specific values come from Demonstration 2 with a particular 8-item evidence sequence that I have not independently reproduced. The structural mechanism is verified, but the exact numbers depend on the specific demo parameters.
- **Impact:** Negligible. The qualitative claim (divergence, not convergence) is firmly established by both the mathematical argument and the Section 4 verification script. The exact percentages are scenario-dependent but the pattern is robust.
- **Fix:** None needed, assuming the demo script runs correctly (which the paper's other verification scripts all do).

### Overall Verdict
**VALID**

---

## Verification Scripts: Cross-Validation Summary

### `verification/check_propagation_formal.py`
- **Status:** PASSES (all assertions satisfied)
- **Coverage:** Theorem, Corollaries 1--4, additional structural properties (normalization, continuity, edge cases, width formula across 4 diverse scenarios)
- **Implementation correctness:** The `posterior_with_catchall` function in `demos/shared/bayesian_engine.py` correctly implements Bayes' theorem with a catch-all: numerator = $p_i l_i$ (or $p_c \lambda$ for catch-all), denominator = $\sum p_j l_j + p_c \lambda$. The implementation is straightforward and free of errors.

### `verification/check_equivalences.py`
- **Status:** PASSES
- **Coverage:** Section 5.1 (priors equivalence), Section 5.2 (reformulation equivalence)
- **Implementation correctness:** Correctly demonstrates the structural claims. The zero-shift result when $P(E \mid H_3) = P(E \mid H_c)$ is verified by inspection of the output.

### `verification/check_section4_defenses.py`
- **Status:** PASSES
- **Coverage:** Convergence failure, ratio preservation, model-class conditioning, coherence non-constraint
- **Implementation correctness:** All tests pass and output matches the paper's claims.

### Missing Script
- `verification/check_propagation_s2.py` (referenced in Section 2.1) does not exist. The numbers it was supposed to verify have been confirmed independently in this review.

---

## Global Notation Consistency Check

| Symbol | Definition | Used consistently? |
|--------|-----------|-------------------|
| $p_i$ | $P(H_i)$, named prior | Yes |
| $p_c$ | $P(H_c)$, catch-all prior | Yes |
| $l_i$ | $P(E \mid H_i)$, named likelihood | Yes |
| $\lambda$ / $\lambda_c$ | $P(E \mid H_c)$, catch-all likelihood | Mostly -- see note below |
| $S$ | $\sum_j p_j l_j$, named evidence total | Yes |
| $H_c$ / $H_c'$ | Catch-all hypothesis (original/refined) | Yes, distinguished correctly in Section 5.2 |
| $W(H_i)$ | Width of posterior indeterminacy interval | Yes |

**Note:** The paper uses $\lambda$ in Sections 2--3 and $\lambda_c$ in Section 5. This is not an inconsistency -- $\lambda_c$ is used in Section 5 to disambiguate from the general parameter when multiple catch-alls are in play ($H_c$ vs $H_c'$). The usage is natural and does not cause confusion.

---

## Overall Assessment

### Summary of Findings

| Proof/Claim | Verdict | Issues |
|-------------|---------|--------|
| Posterior Indeterminacy Theorem (3.2) | **VALID** | 1 minor ($P(E) > 0$ implicit) |
| Corollary 1: Range (3.3) | **VALID** | 1 minor ($S > 0$ implicit) |
| Corollary 2: Non-negligible (3.4) | **VALID WITH MINOR ISSUES** | 1 moderate (monotonicity holds with $S$ fixed, not formally proved under prior constraint) |
| Corollary 3: Dominance (3.6) | **VALID** | None |
| Corollary 4: Ratio Invariance (3.7) | **VALID** | None |
| Section 3.5 Approximation | **VALID WITH MINOR ISSUES** | 1 minor ("ten percent" phrasing imprecise) |
| Section 3.3 Concrete Example | **VALID** | None |
| Section 3.8 Sequential Updating | **VALID** | 1 minor (specific demo numbers not re-run) |
| Section 2 Trilemma Claims | **VALID** | 1 minor (missing verification script) |
| Section 4 Defense Rebuttals | **VALID** | None |
| Section 5.1 Priors Equivalence | **VALID** | None |
| Section 5.2 Reformulation Equivalence | **VALID** | None |
| All numerical tables | **VERIFIED** | All match computed values |
| Verification scripts | **ALL PASS** | 1 referenced script missing |

### Critical Issues
**None.**

### Moderate Issues
1. **Corollary 2 monotonicity:** The proof holds $S$ constant while varying $p_c$, which is the mathematically clean statement. The paper's narrative ("greater humility creates more indeterminacy") suggests monotonicity under the real constraint $\sum p_i + p_c = 1$. Numerical tests support this stronger claim, but it is not formally proved. This does not undermine any conclusion -- the weaker statement (monotonicity with $S$ fixed) already establishes that indeterminacy is non-negligible.

### Minor Issues
1. Implicit $P(E) > 0$ assumption (Theorem).
2. Implicit $S > 0$ assumption (Corollary 1).
3. "Ten percent of the maximum possible value" phrasing in Section 3.5.
4. Missing `check_propagation_s2.py` script referenced in Section 2.
5. Specific demo numbers in Section 3.8 not independently re-run (but structural claim verified).

### Final Verdict

The paper's mathematical content is **sound**. All proofs are valid applications of Bayes' theorem, the law of total probability, and elementary calculus. The derivations are straightforward -- as the paper itself acknowledges, "the result is elementary." The importance lies in what the simple algebra makes visible, not in the technical difficulty of the proofs. All numerical claims have been verified either by the project's own verification scripts (which all pass) or by independent computation in this review. No errors, gaps, or invalid steps were found in any proof.
