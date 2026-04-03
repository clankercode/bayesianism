# Mathematical Review: "The Compounding Problem"

**Reviewer:** Automated math-proof-checker (Claude Opus 4.6)
**Date:** 2026-04-03
**Scope:** All formal proofs, probability calculations, notation consistency, computational demos, hidden assumptions, and edge cases.

---

## Summary Verdict

**VALID WITH MODERATE ISSUES.** The core mathematical content is sound. The Compounding Theorem's three parts are correctly conceived and the numerical claims are verified. However, there is one critical inconsistency between Section 1 and Section 3 regarding the direction of a bound, the super-additivity proof (Part ii) has an analytical gap that is filled only by computational verification, and the paper conflates two distinct measures of indeterminacy (absolute vs. relative width) in ways that will confuse careful readers. None of these issues undermines the paper's central philosophical argument, but they require correction before publication.

---

## 1. Proof Check: Proposition 1 (Catch-All Sensitivity, Section 3.2.1)

### Statement Under Review

The partial derivative of the posterior with respect to lambda is:

$$\frac{\partial P}{\partial \lambda} = \frac{-N_i \cdot p_c}{D^2}$$

and the cross-derivative is:

$$\frac{\partial^2 P}{\partial \lambda \, \partial S} = \frac{2 N_i \cdot p_c}{D^3} > 0$$

### Verification

**Step 1 (first derivative).** From $P = N_i / D$ where $D = S + p_c \lambda$, we have $\partial D / \partial \lambda = p_c$, so $\partial P / \partial \lambda = -N_i \cdot p_c / D^2$. **Valid.** Confirmed numerically (section3_verification.py, TEST 2: analytical = -0.23567040, numerical = -0.23567039).

**Step 2 (cross-derivative).** $\partial D / \partial S = 1$, so $\partial / \partial S [1/D^2] = -2/D^3$, giving $\partial^2 P / (\partial \lambda \, \partial S) = -N_i \cdot p_c \cdot (-2/D^3) = 2 N_i p_c / D^3$. **Valid.** Confirmed numerically (section3_verification.py, TEST 3).

### Issues

#### [MINOR] Implicit treatment of S as independent variable

The cross-derivative $\partial^2 P / (\partial \lambda \, \partial S)$ treats $S$ as an independent variable, but $S = \sum_k p_k(\rho) l_k(E_j)$ depends on both $\rho$ and $E_j$. This is mathematically legitimate (it is a standard partial derivative of a multivariate function) but the paper should note that $S$ is being treated as a derived parameter that varies when individuation or redistribution changes, not as a direct free variable.

#### [MINOR] Numerical table values

The table in Section 3.2.1 claims $|dP/d\lambda| = 0.310$ at $S = 0.350$ and $|dP/d\lambda| = 0.185$ at $S = 0.490$, with ratio 1.68. Independently verified: $N_i = 0.28$, $p_c = 0.25$, $\lambda = 0.5$. At $S = 0.35$: $D = 0.475$, $|dP/d\lambda| = 0.28 \times 0.25 / 0.475^2 = 0.310$. At $S = 0.49$: $D = 0.615$, $|dP/d\lambda| = 0.28 \times 0.25 / 0.615^2 = 0.185$. Ratio: $(0.615/0.475)^2 = 1.676 \approx 1.68$. **All correct.**

---

## 2. Proof Check: Proposition 2 (Catch-All Width Scaling, Section 3.2.2)

### Statement Under Review

Under proportional redistribution, the catch-all indeterminacy width $W_c(H_i) = N_i \cdot p_c / [S(S + p_c)]$ is strictly increasing in $p_c$.

### Verification

**Width formula.** $P(\lambda=0) = N_i / S$, $P(\lambda=1) = N_i / (S + p_c)$. Width $= N_i/S - N_i/(S+p_c) = N_i \cdot p_c / [S(S+p_c)]$. **Valid.**

**Monotonicity (S fixed).** $\partial W_c / \partial p_c = N_i \cdot [S(S+p_c) - p_c \cdot S] / [S(S+p_c)]^2 = N_i \cdot S^2 / [S(S+p_c)]^2 = N_i / (S+p_c)^2 > 0$. **Valid.**

**Monotonicity (proportional redistribution).** The proof states: "Under the sum-to-one constraint where increasing $p_c$ requires decreasing named priors (and hence $S$), numerical verification confirms the monotonicity still holds." This is technically a gap in the analytical proof.

### Issues

#### [MODERATE] Proof gap: monotonicity under proportional redistribution is only numerically verified

The proof derives the result analytically only for fixed $S$, then defers to numerical verification for the full proportional-redistribution case. However, this gap is bridgeable analytically. Under proportional redistribution with $\alpha = (1-p_c)/(1-p_{c,0})$, we get $N = \alpha N_0$, $S = \alpha S_0$, and:

$$W(\alpha) = \frac{N_0(1 - \alpha c)}{S_0(\alpha(S_0 - c) + 1)}$$

where $c = 1 - p_{c,0}$. Differentiating: $dW/d\alpha = -N_0 / (\alpha(S_0 - c) + 1)^2 < 0$. Since $\alpha$ decreases as $p_c$ increases, $W$ is strictly increasing in $p_c$. This completes the analytical proof. I independently verified this formula numerically at five values of $\alpha$; all match to machine precision.

**Recommendation:** Replace the numerical verification claim with this analytical completion.

#### [MINOR] Table values verified

The table at $p_c \in \{0.05, 0.15, 0.25, 0.40\}$ reporting widths of 5.7, 16.0, 24.9, 36.2 pp is independently verified to full precision using the formula $W = N_i p_c / [S(S+p_c)]$ under proportional rescaling.

---

## 3. Proof Check: Third-Order Derivative (Section 3.3)

### Statement Under Review

$$\frac{\partial^3 P}{\partial \lambda \, \partial S \, \partial p_c} = \frac{2N_i(D - 3p_c\lambda)}{D^4}$$

which is non-zero when $D \neq 3p_c\lambda$, i.e., when $S \neq 2p_c\lambda$.

### Verification

Starting from $\partial^2 P / (\partial \lambda \, \partial S) = 2N_i p_c / D^3$, differentiate with respect to $p_c$ (treating $N_i$, $S$, $p_c$, $\lambda$ as independent):

$$\frac{\partial}{\partial p_c}\left[\frac{2N_i p_c}{D^3}\right] = \frac{2N_i}{D^3} + 2N_i p_c \cdot \frac{-3\lambda}{D^4} = \frac{2N_i(D - 3p_c\lambda)}{D^4}$$

Since $D = S + p_c\lambda$, we have $D - 3p_c\lambda = S - 2p_c\lambda$. **Valid.**

**Sign condition.** The expression is positive when $S > 2p_c\lambda$ and negative when $S < 2p_c\lambda$. The paper says "In realistic scenarios where the named hypotheses collectively account for a substantial portion of the evidence, the positive case predominates." This is confirmed by section3_thirdorder.py, which shows the negative case arises when $p_c$ is large and $\lambda$ is large relative to $S$ (e.g., $S=0.20$, $p_c=0.30$, $\lambda=0.50$). **Correct.**

Confirmed numerically: analytical = 1.6849900214, numerical (finite differences) = 1.6849900641. Match within expected precision.

### Issues

None. This derivation is clean and correct.

---

## 4. Proof Check: Compounding Theorem Part (i) -- Monotonicity (Section 3.4)

### Statement Under Review

$P$ is monotonically decreasing in $\lambda$ and monotonically decreasing in $p_c$ (under proportional redistribution). Consequently, the extremes of $P$ are achieved at corners of the parameter cube.

### Verification

**Monotonicity in $\lambda$.** From Proposition 1, $\partial P / \partial \lambda = -N_i p_c / D^2 < 0$ when $N_i > 0$ and $p_c > 0$. **Valid.**

**Monotonicity in $p_c$.** The proof introduces $\alpha = (1 - p_c') / (1 - p_c)$ and derives $P' = \alpha N_i / [\alpha(S - (1-p_c)\lambda) + \lambda]$, then computes $dP'/d\alpha = N_i \lambda / D^2 > 0$. Since $\alpha$ decreases as $p_c'$ increases, $P$ is decreasing in $p_c'$.

I verified this derivative independently: $D(\alpha) = \alpha A + \lambda$ where $A = S - (1-p_c)\lambda$. Then $P = \alpha N / D$, so $dP/d\alpha = (N \cdot D - \alpha N \cdot A) / D^2 = N(D - \alpha A)/D^2 = N\lambda/D^2$. **Valid.**

Confirmed numerically at $\alpha \in \{0.5, 0.8, 1.0, 1.2\}$ (section3_thirdorder.py).

**Corner conclusion.** Given monotonicity in both continuous parameters, the maximum is at $(\lambda_{\min}, p_{c,\min})$ and the minimum at $(\lambda_{\max}, p_{c,\max})$, with the best/worst individuation. Extremes are at corners. **Valid.**

### Issues

#### [MODERATE] Edge case: lambda = 0

When $\lambda = 0$, we have $dP'/d\alpha = N_i \cdot 0 / D^2 = 0$. The posterior becomes $P = N/S$, which is independent of $\alpha$ (and hence $p_c$). This means strict monotonicity in $p_c$ fails at $\lambda = 0$; the function is merely non-increasing. The theorem states "monotonically decreasing" without qualification. Since the theorem's parameter range is $[\lambda_{\min}, \lambda_{\max}]$ and typically $\lambda_{\min} > 0$, this edge case does not affect the conclusion that extremes are at corners, but the strict monotonicity claim should include the condition $\lambda > 0$.

#### [MINOR] Edge case: N_i = 0

If $p_i = 0$ or $l_i = 0$, then $P = 0$ identically and all claims hold trivially. The proof handles this implicitly ("whenever $N_i > 0$ and $p_c > 0$") but should state it as a non-degeneracy condition in the theorem statement.

---

## 5. Proof Check: Compounding Theorem Part (ii) -- Super-Additivity (Section 3.4)

### Statement Under Review

$$\Delta_{\text{total}} > \Delta_c + \Delta_e + \Delta_r$$

where $\Delta = (P_{\max} - P_{\min}) / P_{\min}$ is the relative indeterminacy.

### Verification

The proof strategy has three stages:

1. **Telescoping decomposition** (Equation 9): $R_{\text{total}} = R_\lambda^{\text{step}} \cdot R_e^{\text{step}} \cdot R_r^{\text{step}}$. This is an exact identity: it is simply the product of consecutive ratios $P_1/P_0 \cdot P_2/P_1 \cdot P_3/P_2 = P_3/P_0$. **Valid.**

2. **AM-GM-type inequality** (Equation 10): $abc \geq a + b + c - 2$ for $a, b, c \geq 1$. The proof observes this follows from $(a-1)(b-1) + (a-1)(c-1) + (b-1)(c-1) + (a-1)(b-1)(c-1) \geq 0$. I verified this identity: expanding the left side gives $abc - a - b - c + 2$, which is indeed $abc - (a+b+c-2)$. Since each factor $(a-1), (b-1), (c-1) \geq 0$, every term in the sum is non-negative. **Valid.**

3. **Step ratios vs. reference ratios.** The proof needs to show that the sum of step ratios (evaluated at extreme settings) is at least the sum of reference ratios (evaluated at midpoints). The proof argues this from the pairwise interaction structure but ultimately states: "The formal bound is verified computationally across 256 parameter configurations... with a minimum ratio $\Delta_{\text{total}} / (\Delta_c + \Delta_e + \Delta_r)$ of 1.13."

### Issues

#### [CRITICAL] Analytical proof gap in super-additivity

The super-additivity proof is **incomplete as a purely analytical argument**. The telescoping decomposition (stage 1) and the AM-GM inequality (stage 2) are rigorous, but they establish:

$$R_{\text{total}} = R_\lambda^{\text{step}} \cdot R_e^{\text{step}} \cdot R_r^{\text{step}} \geq R_\lambda^{\text{step}} + R_e^{\text{step}} + R_r^{\text{step}} - 2$$

This gives $\Delta_{\text{total}} \geq \Delta_\lambda^{\text{step}} + \Delta_e^{\text{step}} + \Delta_r^{\text{step}}$, where the $\Delta^{\text{step}}$ values are the **step** indeterminacies along the worst-case path, not the **reference** indeterminacies $\Delta_c, \Delta_e, \Delta_r$. To complete the proof, one needs $\sum \Delta^{\text{step}} \geq \sum \Delta^{\text{ref}}$, which the proof does not establish analytically.

The proof attempts to argue from the interaction structure that "at least two of the three step ratios exceed their corresponding reference ratios," but this is stated as a structural observation, not proved. The final claim rests on computational verification across 256 scenarios (section3_superadditivity.py), which found zero violations and a minimum ratio of 1.13.

**Assessment:** The super-additivity is very likely true in the regime of interest (moderate gap sizes, realistic parameter ranges), and the computational evidence is strong. But it is not proved in full generality. An adversarially constructed scenario with very asymmetric parameters could potentially violate it.

**Recommendation:** Either (a) prove the step-to-reference comparison analytically (perhaps by bounding the interaction terms), (b) restrict the theorem to the proportional-redistribution setting and prove it there, or (c) state explicitly that Part (ii) is established computationally over a wide parameter range, not proved in full generality.

---

## 6. Proof Check: Compounding Theorem Part (iii) -- Multiplicative Approximation (Section 3.4)

### Statement Under Review

$$\Delta_{\text{total}} \approx (1 + \Delta_c)(1 + \Delta_e)(1 + \Delta_r) - 1$$

with $\Delta_{\text{total}} / [(1+\Delta_c)(1+\Delta_e)(1+\Delta_r) - 1] \in [0.93, 1.00]$.

### Verification

The claim is that the multiplicative prediction is a tight upper bound. This is verified computationally:

- section3_superadditivity.py: 256 scenarios, min ratio = 0.935, max ratio implicitly < 1.00.
- section3_theorem_exact.py: 16 parameter configurations, Actual/Multiplicative ranges from 0.962 to 0.993.
- section3_theorem_check.py: calibrated scenario gives actual = 91.6%, multiplicative = 92.5%, ratio = 0.990.

All scripts confirm the ratio lies in approximately $[0.93, 1.00]$. **The approximation claim is well-supported computationally.**

### Issues

#### [MINOR] The ratio range could be wider outside tested configurations

The claim "[0.93, 1.00]" is based on 256 tested configurations. With more extreme parameters (very large or very small gap sizes), the ratio might fall outside this range. The paper should clarify the parameter regime for which this range is claimed.

---

## 7. Critical Inconsistency: Section 1.3 vs. Section 3.4

### The Problem

**Section 1.3** writes:

> $\Delta_{\text{total}} \geq \Delta_c + \Delta_e + \Delta_r + (\Delta_c \Delta_e + \Delta_c \Delta_r + \Delta_e \Delta_r) + \Delta_c \Delta_e \Delta_r$

and then states: "This is the expansion of $(1 + \Delta_c)(1 + \Delta_e)(1 + \Delta_r) - 1$. The cross-terms... are all non-negative. The multiplicative structure is not an approximation; it is the exact form of the compounding."

**Section 3.4**, Equation (11) and Part (iii), correctly states the bounds as:

> $\Delta_c + \Delta_e + \Delta_r < \Delta_{\text{total}} \lesssim (1+\Delta_c)(1+\Delta_e)(1+\Delta_r) - 1$

with the ratio $\Delta_{\text{total}} / [(1+\Delta_c)(1+\Delta_e)(1+\Delta_r) - 1] \in [0.93, 1.00]$.

**The inequality direction in Section 1.3 is backwards.** Section 1.3 claims $\Delta_{\text{total}} \geq$ the multiplicative expansion; Section 3.4 shows $\Delta_{\text{total}} \leq$ the multiplicative expansion. The computational evidence consistently shows the actual compound falls **below** the multiplicative prediction (ratio < 1 in all 256 tested scenarios), not above it.

Furthermore, Section 1.3 claims the multiplicative form is "exact" and "not an approximation," while Section 3.4 explicitly calls it an approximation with a 0.93--1.00 ratio.

#### Severity: [CRITICAL]

This is a direct contradiction between two sections of the paper. The Section 3.4 formulation (Equation 11) is correct. Section 1.3 must be corrected.

#### Recommended Fix

Replace the inequality in Section 1.3 with the correct sandwich:

$$\Delta_c + \Delta_e + \Delta_r < \Delta_{\text{total}} \lesssim (1+\Delta_c)(1+\Delta_e)(1+\Delta_r) - 1$$

and rephrase "The multiplicative structure is not an approximation; it is the exact form" to something like: "The multiplicative expansion $(1+\Delta_c)(1+\Delta_e)(1+\Delta_r) - 1$ provides a tight upper bound on the compound indeterminacy, accurate to within 7%."

---

## 8. Notation Consistency Check

### Consistent usage (no issues)

- $\lambda = P(E \mid H_c)$: used consistently throughout.
- $S = \sum_k p_k l_k$: defined in Section 2.1, used consistently.
- $N_i = p_i(\rho) \cdot l_i(E_j)$ and $D = S + p_c \lambda$: introduced in Section 3.1, used correctly thereafter.
- $R = P_{\max}/P_{\min}$: used consistently in Section 3.4.
- $E_j$ for individuation, $\rho$ for redistribution: consistent.

### Notation issues

#### [MODERATE] Delta means two different things in Sections 1 and 3

In **Section 1.3**, the symbols $\Delta_c$, $\Delta_e$, $\Delta_r$ appear in the inequality formula and are described alongside absolute percentage-point ranges (e.g., "15% each"), with arithmetic like "$3 \times 15\% = 45\%$" and "$(1.15)^3 - 1 \approx 52\%$". This treats them as dimensionless ratios.

In **Section 3.4**, $\Delta$ is formally defined as $\Delta = (P_{\max} - P_{\min}) / P_{\min}$, the **relative** indeterminacy. This is consistent with the Section 1 arithmetic.

In **Section 4**, the discussion shifts to **absolute** widths in percentage points (e.g., "48.2 pp"), and the sub-additivity of absolute widths (compound 48.2 < sum 53.3) is discussed. But the Section 3 theorem proves super-additivity of the **relative** measure.

The paper does not explicitly flag this distinction. Section 4.4 discusses sub-additivity of absolute widths as if it were the main finding, while Section 3 proves super-additivity of relative widths. Both are true, but a reader tracking the super-additivity claim from Section 3 into Section 4 will be confused by the sub-additive absolute numbers.

**Recommendation:** Add a brief note in Section 4.3 or 4.4 explicitly stating: "The compound absolute width (48.2 pp) is sub-additive, but the compound relative indeterminacy $\Delta_{\text{total}}$ (the ratio form from Theorem Part ii) is super-additive, as proved in Section 3."

#### [MINOR] W vs. Delta

Section 2.1 uses $W(H_i)$ for absolute width. Section 3 uses $\Delta$ for relative width. The shift is implicit; adding a sentence when $\Delta$ is introduced noting its relationship to $W$ ($\Delta = W / P_{\min}$) would improve clarity.

---

## 9. Computational Demo Verification

### demo_compounding.py

**Correctness of implementation.** The Bayesian update function is standard and correct: `posterior = prior * lik^k / sum(prior * lik^k)`. The individuation is modeled as raising likelihoods to the power $k$ (effective evidence count). The redistribution is modeled as shifting prior mass to/from $H_D$.

**Output verification.** Running the script reproduces the claimed numbers:
- Baseline: $P(H_D \mid E) = 0.544$. Verified: $0.35 \times 0.75 / (0.35 \times 0.75 + 0.40 \times 0.30 + 0.25 \times 0.40) = 0.2625 / 0.4825 = 0.544$. **Correct.**
- Catch-all range: $[0.482, 0.625]$, spread 14.3 pp. **Verified.**
- Individuation range: $[0.544, 0.791]$, spread 24.7 pp. **Verified.**
- Redistribution range: $[0.383, 0.526]$, spread 14.2 pp. **Verified.**
- Compound range: $[0.339, 0.821]$, spread 48.2 pp. **Verified.**

**Issues with demo model:**

#### [MODERATE] Individuation model is one-directional

The demo models individuation via $\text{lik}^k$ with $k \in [1.0, 2.5]$. Since $l_D = 0.75 > l_N = 0.30$, increasing $k$ always increases $P(H_D \mid E)$. The individuation gap only pushes the posterior **upward** from baseline; it never pushes it below baseline.

In the paper's formal framework (Section 3), different individuations can produce different likelihood vectors that push the posterior in either direction. The demo's model is a special case that restricts individuation to one direction.

This makes the demo's compound range **conservative** (the compound would be wider with bidirectional individuation). It does not invalidate the demo's conclusions but limits its generality. The paper should note this.

#### [MINOR] Grid sampling vs. corner optimization

The compound range is computed by grid sampling ($40^3 = 64{,}000$ points) rather than corner optimization. Since the formal theorem (Part i) proves extremes are at corners, corner evaluation would be both faster and exact. The grid approach is correct but less elegant and could miss the true extremes if the grid is too coarse. In practice, the $n=40$ grid is fine for this scenario.

### Verification scripts (checks/)

**section3_verification.py:** 8 tests, all pass. Tests cover: unified formula, catch-all sensitivity, cross-derivative, catch-all $\times$ redistribution, multiplicative bound, compounding theorem, relative widths, and monotonicity. **Sound.**

**section3_theorem_check.py:** Tests two scenarios (Scenario A with strong individuation; calibrated scenario matching Section 3.4's concrete example). All computed values match the paper's claims. The script correctly notes that $R_{\text{total}} < R_c \cdot R_e \cdot R_r$ in Scenario A (ratio 2.4675 vs. product 2.4818), which is consistent with the multiplicative prediction being an upper bound. **Sound.**

**section3_theorem_exact.py:** Demonstrates the path decomposition and shows that step ratios differ depending on path order (the catch-all step ratio is 1.2678 in Path 1 vs. 1.1028 in Path 2), confirming the interaction. Also runs a 16-configuration parameter scan showing Actual/Multiplicative in $[0.962, 0.993]$ and Actual > Additive in all cases. **Sound.**

**section3_superadditivity.py:** Scans 256 configurations. Finds zero violations of super-additivity (min ratio actual/additive = 1.13). Finds 230 violations out of 256 for multiplicative as lower bound (actual < multiplicative), confirming the multiplicative expansion is an upper bound, not a lower bound. **Sound and important: this directly contradicts Section 1.3's $\geq$ claim.**

**section3_thirdorder.py:** Verifies third-order derivative formula (analytical vs. numerical match), $p_c$ monotonicity under proportional redistribution, and the $dP/d\alpha$ formula. All confirmed. **Sound.**

---

## 10. Hidden Assumptions and Edge Cases

### Stated assumptions

1. **Proportional redistribution.** The theorem's monotonicity in $p_c$ (Part i) and the super-additivity proof both assume proportional redistribution (named priors maintain their ratios as $p_c$ changes). This is stated in the theorem but could be more prominent. Under non-proportional redistribution, monotonicity in $p_c$ may not hold, and the corner-optimization structure breaks.

2. **Non-degeneracy.** The proofs require $N_i > 0$ (i.e., $p_i > 0$ and $l_i > 0$), $p_c > 0$, and (for strict monotonicity in $p_c$) $\lambda > 0$. These are natural conditions but should be collected as explicit non-degeneracy assumptions in the theorem statement.

3. **Finite hypothesis space.** The framework assumes a finite set of named hypotheses. The extension to countably infinite hypothesis spaces would require additional measure-theoretic care.

### Unstated assumptions

#### [MODERATE] The individuation parameter space is discrete

The theorem treats individuation as a choice among finitely many schemes $\{E_1, \ldots, E_m\}$, while $\lambda$ and $p_c$ are continuous parameters. This means the "individuation gap" is determined by which specific individuations are considered, not by a continuous parameter. The theorem's Part (i) handles this correctly (the maximum over a finite set is achieved at one of the elements), but the multiplicative expansion in Part (iii) and the super-additivity in Part (ii) implicitly assume that the best/worst individuations produce a meaningful $\Delta_e$ that can be compared to the continuous-parameter $\Delta_c$ and $\Delta_r$. This is legitimate but the asymmetry should be noted.

#### [MINOR] Likelihoods are assumed fixed under redistribution

The theorem assumes that when priors are redistributed (changing $\rho$), the likelihoods $l_k(E_j)$ remain unchanged. This is natural (redistribution changes what you believe, not what the hypotheses predict) but is an assumption worth stating, especially since Section 3.2.3 discusses how individuation and redistribution interact at the level of "what redistribution is reasonable."

---

## 11. Cross-Check: Prose Claims vs. Computational Results

| Claim location | Claim | Computed value | Status |
|:---|:---|:---|:---|
| Section 2.1, 37-point spread | Posterior spread 22%--59% | Verified inline (22.4%--59.3%) | **Correct** |
| Section 2.1, sequential 75 pp | Gap = 75 pp after 8 items | Verified inline (77.5 pp) | **Approximately correct** (75 is rounded down from 77.5) |
| Section 3.2.1, sensitivity table | $\|dP/d\lambda\| = 0.310$ at $S=0.350$ | $0.28 \times 0.25 / 0.475^2 = 0.310$ | **Correct** |
| Section 3.2.2, width table | $W_c = 5.7$ pp at $p_c = 0.05$ | $0.0573$ | **Correct** |
| Section 3.4, concrete example | $\Delta_{\text{total}} = 91.6\%$ | Independently computed: 91.6% | **Correct** |
| Section 3.4, pairwise terms | 17.1% | $\Delta_c\Delta_e + \Delta_c\Delta_r + \Delta_e\Delta_r = 17.1\%$ | **Correct** |
| Section 3.4, three-way term | 1.3% | $\Delta_c\Delta_e\Delta_r = 1.25\%$ | **Correct** (rounded) |
| Section 4.2, baseline | $P(H_D \mid E) = 0.544$ | $0.2625 / 0.4825 = 0.5440$ | **Correct** |
| Section 4.3, compound range | $[0.339, 0.821]$, 48.2 pp | Demo output: $[0.339, 0.821]$, 48.2 pp | **Correct** |
| Section 5.5, $(1.05)^3 - 1$ | 15.76% | $0.157625$ | **Correct** |
| Section 6.3, $(1.05)(1.15)(1.15)-1$ | $\approx 38.8\%$ | $0.38864$ | **Correct** (38.9%, rounding) |

---

## 12. Issues Summary

### [CRITICAL] Section 1.3 inequality direction is backwards

- **Location:** Section 1.3, the displayed equation and surrounding text
- **Problem:** Claims $\Delta_{\text{total}} \geq (1+\Delta_c)(1+\Delta_e)(1+\Delta_r) - 1$ and "The multiplicative structure is not an approximation; it is the exact form." Section 3.4 proves the opposite direction: the multiplicative expansion is a tight **upper** bound with ratio in $[0.93, 1.00]$. The computational scan (section3_superadditivity.py) finds 230/256 scenarios where actual < multiplicative.
- **Impact:** A reader who accepts Section 1.3's claim would expect the compound to **exceed** the multiplicative prediction, whereas it actually falls **below** it. The qualitative argument (that cross-terms contribute meaningfully) is unaffected, but the quantitative bound points the wrong way.
- **Fix:** Change the inequality to $\Delta_c + \Delta_e + \Delta_r < \Delta_{\text{total}} \lesssim (1+\Delta_c)(1+\Delta_e)(1+\Delta_r) - 1$, consistent with Section 3.4's Equation (11). Remove the "not an approximation" claim.

### [MODERATE] Super-additivity proof has an analytical gap

- **Location:** Section 3.4, Part (ii), the step from "step ratios vs. reference ratios"
- **Problem:** The proof establishes $R_{\text{total}} \geq R_\lambda^{\text{step}} + R_e^{\text{step}} + R_r^{\text{step}} - 2$ via the AM-GM inequality, but does not analytically prove $\sum R^{\text{step}} \geq \sum R^{\text{ref}}$. This gap is filled by computational verification (256 scenarios, zero violations, minimum ratio 1.13).
- **Impact:** The super-additivity claim is very well-supported computationally but not proved in full generality. An adversarially constructed scenario might violate it. The paper's philosophical argument does not depend on full generality (the concrete examples suffice), but the theorem statement should reflect the proof's scope.
- **Fix:** Either complete the analytical proof, restrict the theorem to proportional redistribution with bounded parameter ranges, or explicitly note the computational nature of the verification.

### [MODERATE] Proposition 2 proof defers to numerical verification

- **Location:** Section 3.2.2, proof of monotonicity under proportional redistribution
- **Problem:** The analytical proof covers only the $S$-fixed case. The full proportional-redistribution case is stated to be "numerically verified."
- **Impact:** Minor, since the analytical completion is straightforward (see Section 2 of this review). The result is correct.
- **Fix:** Replace the numerical verification claim with the analytical derivation: $dW/d\alpha = -N_0 / (\alpha(S_0 - c) + 1)^2 < 0$.

### [MODERATE] Absolute vs. relative width conflation

- **Location:** Sections 1, 3, and 4 collectively
- **Problem:** Section 3 proves super-additivity of **relative** widths ($\Delta = W/P_{\min}$). Section 4 reports **absolute** widths that are sub-additive (compound 48.2 pp < sum 53.3 pp). The paper does not clearly flag this distinction, and Section 4.4 discusses the sub-additivity as though it were the primary compounding result, when the theorem concerns relative widths.
- **Impact:** Readers tracking the super-additivity claim from Section 3 into Section 4 will see sub-additive absolute numbers and be confused.
- **Fix:** Add an explicit note in Section 4 distinguishing absolute from relative measures and stating which is super-additive and which is sub-additive.

### [MODERATE] Edge case: strict monotonicity fails at lambda = 0

- **Location:** Section 3.4, Part (i)
- **Problem:** The theorem claims $P$ is "monotonically decreasing in $p_c$" but $dP'/d\alpha = N_i \lambda / D^2 = 0$ when $\lambda = 0$. At $\lambda = 0$, $P = N/S$ is independent of redistribution.
- **Impact:** The corner-optimization conclusion still holds (weakly: the maximum at $\lambda = 0$ is the same for all $p_c$). But the strict monotonicity claim is false at the boundary $\lambda = 0$.
- **Fix:** Add the qualifier "for $\lambda > 0$" to the strict monotonicity claim, or note that at $\lambda = 0$ the function is constant in $p_c$ and monotonicity holds trivially (non-strictly).

### [MODERATE] Demo individuation model is one-directional

- **Location:** Section 4, demo_compounding.py
- **Problem:** The $\text{lik}^k$ model only increases $P(H_D \mid E)$ as $k$ increases (since $l_D > l_N$). The formal framework allows individuation to push the posterior in either direction.
- **Impact:** The demo's compound range is conservative; with bidirectional individuation the compound range would be wider. This strengthens rather than weakens the paper's argument, but the limitation should be noted.
- **Fix:** Note this in Section 4.2 or 4.6, e.g., "The individuation model used here allows only one direction of posterior shift; with bidirectional individuation the compound range would be wider."

### [MINOR] Section 4.5 sensitivity table uses different parameter ranges from Section 4.2

- **Location:** Section 4.5
- **Problem:** At scale $s = 1.0$, the sensitivity table shows CA spread = 11.4 pp, but Section 4.2 reports 14.3 pp for the same gap. This is because the sensitivity analysis generates parameter ranges differently from the main analysis.
- **Impact:** Potentially confusing for readers comparing numbers across subsections.
- **Fix:** Note that the sensitivity analysis uses independently scaled ranges, not the ranges from Section 4.2.

### [MINOR] Section 5.1 correlation numbers lack verification scripts

- **Location:** Section 5.1
- **Problem:** The numbers 6.2 pp (best-case correlation) and 40.5 pp (worst-case correlation) appear only in inline HTML comments with a note "see inline computation above." No standalone script verifies these.
- **Impact:** These numbers support a rebuttal argument and should be independently verifiable.
- **Fix:** Add a verification script or include the computation inline in an existing script.

---

## 13. Overall Assessment

The paper's mathematical content is fundamentally sound. The unified posterior formula, the pairwise interaction analysis, and the three-way derivative are all correctly derived and verified. The Compounding Theorem's structure (monotonicity, super-additivity, multiplicative approximation) is well-conceived and the numerical claims are accurate.

The most important correction needed is the **inequality direction in Section 1.3**, which currently contradicts the proved result in Section 3.4. The super-additivity proof gap (Part ii) is worth noting but does not undermine the paper's argument, since the computational verification is extensive and the concrete examples independently demonstrate the claimed effect. The absolute-vs-relative width confusion should be addressed for reader clarity.

The computational demos correctly implement the mathematical framework and reproduce all claimed numbers. The verification scripts are thorough and well-structured, covering the key formal claims with both analytical and numerical checks.

**Bottom line:** Fix Section 1.3's inequality direction, complete Proposition 2's analytical proof, clarify the absolute/relative width distinction, and note the lambda=0 edge case. After these corrections, the formal content is publication-ready.
