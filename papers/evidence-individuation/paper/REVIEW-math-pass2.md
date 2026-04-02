# Mathematical Proof Review --- Pass 2

**Paper:** The Evidence Individuation Problem: A Foundational Gap in Bayesian Epistemology
**Reviewer:** Math proof checker (automated, pass 2)
**Date:** 2026-04-03
**Scope:** Focus on the Confidence Inflation Lemma fix from pass 1, downstream references, Divergence Theorem rigor, ESS claim, and numerical consistency.

---

## Summary

Pass 1 identified the Confidence Inflation Lemma as false and recommended restricting to $r_H > 0.5 > r_{\neg H}$. The paper has been updated with this restriction. **However, the restriction is still insufficient.** The condition $r_H > 0.5 > r_{\neg H}$ does not eliminate all violations --- a systematic sweep finds violations in 14.3% of parameter configurations satisfying this condition. The correct sufficient condition is $p + q \geq 1$ (equivalently, the signal parameters straddle $0.5$ with overlap: $q \geq 1 - p$). The paper's characterization of the violation regime ("approximately 0.2% of parameter configurations, all concentrated in the regime $p + q < 0.10$") is wrong on both counts: wrong rate and wrong regime.

All other results (Divergence Theorem, Undetectability Theorem, quantitative examples) remain correct. The ESS claim and the Divergence Theorem statement have moderate issues carried forward from pass 1 that have not yet been addressed.

---

## CRITICAL Issues

### C1. Confidence Inflation Lemma is STILL false as stated

**Location:** Section 3.3 (03-the-fragility.md, lines 93--106)

**Current statement:** The lemma now requires $r_H > 0.5$ and $r_{\neg H} < 0.5$, where $r_H = p(1-\delta) + (1-p)\delta$ and $r_{\neg H} = q(1-\delta) + (1-q)\delta$.

**Counterexamples under the stated restriction:**

| $p$ | $q$ | $\delta$ | $n$ | $r_H$ | $r_{\neg H}$ | Alice dist from prior | Bob dist from prior |
|:---:|:---:|:---:|:---:|:---:|:---:|:---:|:---:|
| 0.55 | 0.01 | 0.11 | 2 | 0.505 | 0.060 | 0.457 | 0.454 |
| 0.55 | 0.01 | 0.16 | 2 | 0.505 | 0.099 | 0.425 | 0.411 |
| 0.51 | 0.01 | 0.25 | 2 | 0.505 | 0.255 | 0.277 | 0.249 |
| 0.80 | 0.10 | 0.41 | 2 | 0.554 | 0.428 | 0.094 | 0.071 |
| 0.95 | 0.01 | 0.49 | 2--60 | 0.506 | 0.492 | (varies) | (less than Alice) |

These are NOT edge cases. A sweep of 900 parameter configurations satisfying $r_H > 0.5 > r_{\neg H}$ (with $\delta \in \{0.01, 0.06, 0.11, \ldots, 0.46\}$) found **129 violating configurations (14.3%)**. The violations span $p + q$ values from 0.56 to 0.96. All violations have $p + q < 1$.

**Root cause:** The condition $r_H > 0.5 > r_{\neg H}$ ensures each individual observation diagnostically favours the correct hypothesis. But when $q$ is small relative to $1 - p$ (i.e., $p + q < 1$), Alice's marginalisation over $Z$ extracts much more discriminative information from the rare-$Z$ branch than Bob's product formula does. Specifically, when $Z = 1$ is rare under $\neg H$ (small $q$), Alice's likelihood ratio benefits from the fact that observing all $X_i = 1$ provides strong evidence that $Z = 1$, which then provides strong evidence for $H$. Bob's product structure does not capture this "surprise" effect as efficiently.

**The correct condition is $p + q \geq 1$.**

A sweep of 496,060 parameter configurations with $p + q > 1$ and $r_H > 0.5 > r_{\neg H}$ found **zero violations** across all $n \in [2, 100]$. The boundary $p + q = 1$ was tested separately and is violation-free. Below $p + q = 1$, violations appear for sufficiently large $\delta$ (e.g., $p = 0.8, q = 0.1, \delta = 0.41$).

The condition $p + q \geq 1$ has a clean interpretation: it means $p$ and $q$ "straddle" 0.5 in the sense that $q \geq 1 - p$. Since $p > q$ is already assumed, $p + q \geq 1$ implies $p > 0.5$ and $q > 1 - p > 0$. This means that under both $H$ and $\neg H$, the latent cause $Z = 1$ is more likely than $Z = 0$ (since $p \geq 0.5$ and $q \geq 0.5$ would be one way, but actually $q$ can be below 0.5 as long as $q \geq 1 - p$).

**Impact:** The lemma's restriction as currently stated is too weak. The paper's specific examples all satisfy $p + q \geq 1$ (the standard example has $p = 0.7, q = 0.3, p + q = 1.0$; the medical example has $p = 0.80, q = 0.15, p + q = 0.95$... wait, $0.95 < 1$). Let me check:

- Standard: $p = 0.7, q = 0.3 \Rightarrow p + q = 1.0$. OK (boundary, no violations).
- Medical: $p = 0.80, q = 0.15, \delta = 0.10 \Rightarrow p + q = 0.95 < 1$. The medical example parameters are BELOW the safe boundary. However, with $\delta = 0.10$, there are no violations for this specific $(p, q, \delta)$ triple at any $n$ tested --- the violations require larger $\delta$ for this $p + q$ value.

**Recommendation:** The safest fix is one of:

1. **Strengthen the condition to $p + q \geq 1$** and note that the medical example ($p + q = 0.95$) has been verified numerically to satisfy the lemma for its specific $\delta = 0.10$.
2. **Weaken the claim** to: "For all parameter configurations used in this paper, and more broadly for all configurations with $p + q \geq 1$, Bob is always at least as extreme as Alice."
3. **State the finite-$n$ result as a conjecture** with the condition "$r_H > 0.5 > r_{\neg H}$ and $\delta$ sufficiently small" and prove only the asymptotic version.

### C2. Paper's characterization of the violation regime is wrong

**Location:** Section 3.3 (03-the-fragility.md, line 96)

**Current text:**
> A systematic sweep finds violations in approximately 0.2% of parameter configurations, all concentrated in the regime $p + q < 0.10$.

**Problems:**

1. **The 0.2% figure is misleading.** It comes from a sweep with FIXED $\delta = 0.05$ over $(p, q)$ pairs. At $\delta = 0.05$, the restriction $r_H > 0.5 > r_{\neg H}$ happens to eliminate all counterexamples. But the lemma as stated applies for all $\delta \in (0, 0.5)$. Under the stated restriction across all $\delta$ values, the violation rate is 14.3%.

2. **The "$p + q < 0.10$" characterization is wrong.** Under the $r_H > 0.5 > r_{\neg H}$ restriction, all violating configurations have $p + q$ between 0.56 and 0.96. The "$p + q < 0.10$" characterization correctly describes the violation regime of the UNRESTRICTED lemma (before adding $r_H > 0.5 > r_{\neg H}$), but that regime was supposed to have been excluded by the restriction. The text appears to have been carried over from an analysis of the unrestricted lemma and not updated after the restriction was added.

**Fix:** Either strengthen the condition to $p + q \geq 1$ (which actually eliminates all violations) and describe the true violation regime for the weaker condition, or remove the 0.2% claim entirely.

---

## MODERATE Issues (carried forward from pass 1, not yet fixed)

### M1. Divergence Theorem statement is imprecise about quantification over the prior

**Location:** Section 3.2 (03-the-fragility.md, lines 46--50)

**Status: Not fixed from pass 1.**

The theorem states "for any target divergence $D \in (0, 1)$" but the achievable $D$ depends on $\pi$. With $\pi = 0.5, p = 0.7, q = 0.3$, the maximum gap is 0.30, so $D = 0.5$ is unachievable. The proof sketch resolves this by choosing $\pi$ small, but the statement does not mention that $\pi$ must vary.

**Fix:** Either add "there exist $\pi \in (0,1)$ and $p > q$ with $p - q > \varepsilon$" in the existential quantifiers, or bound $D$ as a function of $\pi$.

### M2. The $\varepsilon$ condition in the Divergence Theorem is vacuous

**Location:** Section 3.2 (03-the-fragility.md, line 46)

The condition "any signal-to-noise separation $\varepsilon > 0$ with $p - q > \varepsilon$" is just a verbose way of saying $p > q$, which is already assumed. The $\varepsilon$ plays no role in the proof. It should be removed or justified.

### M3. Effective sample size claim "approximately 1" is imprecise

**Location:** Section 3.6 (03-the-fragility.md, lines 191--193)

**Status: Not fixed from pass 1.**

The paper states the ESS "is approximately 1 for any $n$" and gives the formula $1 + (n-1) \cdot O(\delta^{2n})$. However:

- The natural ESS definition (ratio of $n$-observation LLR to single-observation LLR) converges to $\log(p/q) / \log(r_H/r_{\neg H})$.
- With the paper's standard parameters ($p = 0.7, q = 0.3, \delta = 0.05$), this limit is **1.124**, not 1.
- The discrepancy grows with $\delta$: at $\delta = 0.10$ the ESS is 1.28, at $\delta = 0.20$ it is 1.73, at $\delta = 0.30$ it is 2.63.
- The formula $1 + (n-1) \cdot O(\delta^{2n})$ converges to 1, not to 1.124. The formula tracks the vanishing of the $\delta^n$ correction term in Alice's likelihood but does not account for the fact that even the leading term of Alice's log-likelihood ratio ($\log(p/q)$) differs from the single-observation log-likelihood ratio ($\log(r_H/r_{\neg H})$).

The $O(1)$ characterization is correct and is what matters for the argument. But "approximately 1" is quantitatively wrong.

**Fix:** Change to "The effective sample size is $O(1)$ --- bounded and convergent as $n$ grows --- in contrast to Bob's effective sample size of $n$." Remove the incorrect formula or correct it to the true asymptotic value.

### M4. Section 1.2 parameter-result mismatch for the prior=0.15 case

**Location:** Section 1.2 (01-setup.md, lines 29--39)

**Status: Not fixed from pass 1.**

Section 1.2 states $P(\text{marker} \mid \text{lupus}) = 0.90$ and $P(\text{marker} \mid \text{no lupus}) = 0.10$, producing Alice=61%, Bob=94%, gap=33pp with prior=0.15. This is correct --- the parameters in Section 1.2 are (0.90, 0.10).

But Section 3.5 states "A latent inflammatory marker is active with probability 0.80 under lupus and 0.15 under no-lupus" and claims "With a higher base rate ($\pi = 0.15$), the gap narrows to 33 percentage points: Alice at 61%, Bob at 94%." With parameters (0.80, 0.15) and prior 0.15, the actual results are Alice=48%, Bob=87%, gap=39pp --- NOT 61%/94%/33pp.

The 61%/94%/33pp figures match the Section 1.2 parameters (0.90, 0.10), not the Section 3.5 parameters (0.80, 0.15).

**Fix:** Change Section 3.5's higher-base-rate claim to match the (0.80, 0.15) parameters: "With a higher base rate ($\pi = 0.15$), Alice is at 48%, Bob at 87%, and the gap is 39 percentage points." Or change Section 3.5 to use (0.90, 0.10) consistently with Section 1.2.

### M5. Verification script `check_examples.py` uses different parameters than Sections 3.5/4.1

**Location:** `check_examples.py`, lines 46--49

**Status: Not fixed from pass 1.**

The verification script uses `p_marker_lupus = 0.90, p_marker_no_lupus = 0.10`, while Sections 3.5 and 4.1 state 0.80/0.15. The script produces Alice=61.08%, Bob=94.35% with prior=0.15, which matches Section 3.5's higher-base-rate claim but uses different parameters. The HTML comment in Section 3.5 references this script, creating a false provenance chain:

> Verified numerically: prior=0.05 gives Alice 21.79%, Bob 66.70%, gap 44.9pp.

This claim IS correct for the text parameters (0.80/0.15) at prior=0.05. But the script does not test prior=0.05 at all --- it tests prior=0.15. And the prior=0.15 HTML comment:

> Prior=0.15 gives Alice 61.08%, Bob 94.35%, gap 33.3pp.

is verified by the script but uses the SCRIPT parameters (0.90/0.10), not the TEXT parameters (0.80/0.15).

---

## MINOR Issues (carried forward or new)

### m1. Demo 1 output table error at n=1

**Status: Not fixed from pass 1.** The table shows Alice=Bob=70.0% at n=1, but the correct value with $\delta = 0.05$ is 68.0%. The 70% figure is the asymptotic value reached by n=5.

### m2. Proof sketch for the lemma references "exhaustive numerical verification" but no such script exists

**Location:** Section 3.3, line 106

The text states:
> ...which we leave as a conjecture supported by exhaustive numerical verification.

And the HTML comment says:
> Verified numerically across four parameter configurations, all n from 2 to 100. Zero violations found. See verification/check_divergence_theorem.py, verify_bob_more_extreme()

The `verify_bob_more_extreme()` function tests only four specific configurations (all with small $\delta$: 0.05, 0.10, 0.02, 0.05) that happen to satisfy $p + q \geq 1$. This is not "exhaustive numerical verification" --- it does not test any configuration that violates the lemma. A proper verification should sweep over the full parameter space satisfying the stated conditions and detect the violations.

### m3. The asymptotic part of the lemma proof is correct but understated

The proof sketch's asymptotic argument (lines 98--100) is valid for all $r_H > r_{\neg H}$: Bob's LLR grows as $O(n)$ while Alice's converges to $\log(p/q)$, so Bob is eventually more extreme. This is a clean, correct result. But the finite-$n$ claim (lines 102--106) is where the problems lie. The paper should more clearly separate the two claims: the asymptotic result holds broadly, the finite-$n$ result requires stronger conditions.

### m4. Section 4.9 reference to the lemma

**Location:** Section 4.9 (04-examples.md, line 97)

The text states:
> in the parameter regimes of all the examples presented here --- where individual observations are diagnostic ($r_H > 0.5 > r_{\neg H}$) --- misindividuation inflates confidence, never dilutes it (the Confidence Inflation Lemma of Section 3.3)

This correctly restricts the claim to the paper's examples. However, the condition cited ($r_H > 0.5 > r_{\neg H}$) does not suffice --- it's the condition stated in the lemma, but the lemma is false under that condition. What actually holds is that the specific parameter configurations in the paper's examples have been verified numerically. The parenthetical should reference the actual verified configurations, not the insufficient condition.

### m5. Section 8.3 reference to the lemma

**Location:** Section 8.3 (08-conclusion.md, line 21)

> the Confidence Inflation Lemma (Section 3.3) establishes that, in the natural parameter regime where individual observations are diagnostic ($r_H > 0.5 > r_{\neg H}$), misindividuation inflates the posterior of whichever hypothesis the evidence favours

Same issue as m4: cites the insufficient condition.

---

## Verified Correct (unchanged from pass 1)

1. **Divergence Theorem core result:** Alice's LLR converges to $\log(p/q) = 0.8473$ (confirmed $O(1)$); Bob's LLR scales linearly (ratio 50.0000 for $n = 500/n = 10$). CORRECT.

2. **Maximum divergence:** With $\pi = 0.02$, gap reaches 0.9545. CORRECT.

3. **Undetectability Theorem:** All five checks pass. CORRECT.

4. **Medical example (prior=0.05, params 0.80/0.15):** Alice=21.79%, Bob=66.70%, gap=44.9pp. CORRECT --- matches Section 3.5 and 4.1 text.

5. **News cascade:** Informed=80.95%, Naive approximately 100%. CORRECT.

6. **Meta-analysis:** Naive SE=0.0447, Correct SE=0.0825, ratio=1.84x, precision inflation=3.40x. CORRECT.

7. **All three verification scripts pass.** CORRECT (but `verify_bob_more_extreme` tests only four configurations that happen to work).

---

## Recommendations (Priority Order)

1. **[CRITICAL] Fix the Confidence Inflation Lemma.** The condition $r_H > 0.5 > r_{\neg H}$ is insufficient. Either:
   - Strengthen to $p + q \geq 1$ (which eliminates all violations in a 496,060-configuration sweep).
   - Or weaken to an asymptotic claim (for sufficiently large $n$, given $r_H > r_{\neg H}$) plus numerical verification for the paper's specific examples.
   - Delete the 0.2% claim and the "$p + q < 0.10$" characterization, which describe the wrong regime.

2. **[CRITICAL] Update the "0.2% concentrated in $p + q < 0.10$" text.** This describes the violation regime of the ORIGINAL unrestricted lemma, not the current restricted version. Under the current restriction, violations are at 14.3% and span $p + q \in [0.56, 0.96]$.

3. **[MODERATE] Fix the Divergence Theorem quantification.** Make the role of $\pi$ explicit. Remove the vacuous $\varepsilon$ condition.

4. **[MODERATE] Fix the ESS "approximately 1" claim.** The asymptotic ESS is 1.124, not 1. Change to $O(1)$.

5. **[MODERATE] Fix the Section 3.5 parameter-result mismatch for prior=0.15.** Either change the numbers or the parameters to be self-consistent.

6. **[MODERATE] Update `verify_bob_more_extreme()` in `check_divergence_theorem.py`** to sweep the full parameter space under the lemma's stated conditions and detect violations. The current "exhaustive" claim is unjustified.

7. **[MINOR] Fix Demo 1 n=1 value** (68.0%, not 70.0%).

8. **[MINOR] Update downstream references to the lemma** (Sections 4.9, 5 intro, 7.5, 8.3) to cite the correct sufficient condition once it is determined.

---

## Overall Verdict

**INVALID --- FIXABLE (Confidence Inflation Lemma); remainder VALID WITH MODERATE ISSUES**

The Divergence Theorem, Undetectability Theorem, and quantitative examples are correct. The Confidence Inflation Lemma needs a stronger restriction than currently stated. The correct condition ($p + q \geq 1$) has been identified and verified over 496,060 configurations with zero violations. The fix is straightforward but requires careful updating of the lemma statement, its proof sketch, the violation characterization, the verification script, and all downstream references.

The paper's main argument --- that misindividuation produces large, undetectable posterior distortions --- does not depend on the Confidence Inflation Lemma. The lemma is a supporting result that characterizes the *direction* of the error; the *magnitude* and *undetectability* are established by the Divergence and Undetectability Theorems, which are correct.
