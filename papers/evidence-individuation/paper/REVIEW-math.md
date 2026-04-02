# Mathematical Proof Review

**Paper:** The Evidence Individuation Problem: A Foundational Gap in Bayesian Epistemology
**Reviewer:** Math proof checker (automated)
**Date:** 2026-04-03
**Scope:** All formal claims, derivations, proofs, and quantitative assertions in Sections 1--4 and 7, cross-checked against the verification scripts.

---

## Summary

The paper's central mathematical machinery is sound. The Divergence Theorem (Section 3.2) and Undetectability Theorem (Section 3.4) are correct as verified both analytically and computationally. However, the **Confidence Inflation Lemma (Section 3.3) is false as stated** -- a genuine counterexample exists in parameter regimes where both p and q are small. The proof sketch for this lemma is also mathematically garbled. There is additionally a parameter mismatch between Section 1.2's prose and its numerical claims, and several moderate imprecisions in theorem statements and quantitative descriptions.

All three verification scripts pass and correctly implement the models described. The numerical claims in the paper match the verification outputs wherever the parameters are consistent.

---

## CRITICAL Issues

### C1. Confidence Inflation Lemma is false as stated

**Location:** Section 3.3 (03-the-fragility.md, lines 90--108)

**Statement under review:**
> Under the setup of Section 3.1, Bob's posterior is always at least as far from the prior as Alice's. That is, |P_Bob(H|X) - pi| >= |P_Alice(H|X) - pi|, with equality only when n = 1 (where both agents coincide) or delta = 0.5 (pure noise).

**Counterexample:** Set p = 0.06, q = 0.01, delta = 0.05, n = 2, prior = 0.5, and all observations X_i = 1.

- Alice posterior = 0.8309 (distance from prior: 0.3309)
- Bob posterior = 0.7565 (distance from prior: 0.2565)
- Alice is MORE extreme than Bob.

This is not an isolated point. A systematic sweep over the (p, q) parameter space with delta = 0.05 finds 42 violating configurations out of ~19,400 tested (0.2%), all concentrated in the regime where both p and q are small (p + q < 0.10). Symmetric violations occur in the all-zeros case when both p and q are close to 1.

**Root cause:** When both p and q are near 0, the event Z = 1 is rare under both hypotheses. Observing all X_i = 1 (which strongly implies Z = 1) is highly surprising, and Alice's marginalisation over Z extracts more discriminative information from this surprise than Bob's independence-based multiplication. Alice's likelihood ratio can exceed Bob's in this regime.

**Impact on the paper:** The lemma is invoked in Section 4.9 ("misindividuation always inflates confidence, never dilutes it") and several other places. The claim is true for the parameter regimes used in the paper's examples (p = 0.7, q = 0.3, etc., where p and q straddle 0.5), but the blanket statement is incorrect.

**Fix:** Add a condition such as "whenever r_H > 0.5 and r_{not-H} < 0.5" (i.e., the observations are more likely than not under H and less likely than not under not-H), or equivalently "whenever p(1-delta) + (1-p)delta > 0.5 > q(1-delta) + (1-q)delta". Alternatively, restrict to the all-positive case with p > 0.5 > q, which is the natural parameter regime for the paper's examples. The paper should acknowledge the restriction and note that the result does not hold universally.

### C2. Confidence Inflation Lemma proof sketch is mathematically garbled

**Location:** Section 3.3, proof sketch (03-the-fragility.md, lines 96--106)

The proof sketch contains the following problematic passage:

> The inequality follows because f(x) = x^n is convex for n >= 2 and x > 0, and:
> [E[X]]^n >= E[X^n] does not hold in general
> but the relevant comparison is between the geometric mean (Bob) and the arithmetic mean (Alice's marginalisation), where Bob's product structure always amplifies the evidence.

This reasoning is confused in multiple ways:

1. **Jensen's inequality goes the wrong direction for the intended argument.** For convex f(x) = x^n (n >= 2), Jensen gives E[X^n] >= (E[X])^n. This means Alice's numerator (which is E[X^n]) is LARGER than Bob's numerator (which is (E[X])^n). The same holds for the denominator. The ratio comparison does not follow from component-wise inequality.

2. **The paper acknowledges the inequality doesn't hold** but then asserts the conclusion anyway via an appeal to "geometric mean vs arithmetic mean" that does not constitute a proof.

3. **The actual reason** Bob's likelihood ratio exceeds Alice's (in the valid parameter regime) involves the ratio structure: Bob's ratio (r_H/r_{not-H})^n grows exponentially while Alice's ratio converges to p/q. But this only proves the result asymptotically (for large n), not for all n >= 2 as claimed. A correct proof for all n >= 2 in the valid parameter regime would require a more careful analysis of the ratio h(w)/g(w) = [w*a + (1-w)*b]^n / [w*a^n + (1-w)*b^n] and showing it is non-decreasing in w over the relevant range.

**Fix:** Either provide a correct proof (restricting the parameter regime appropriately) or label the result as a conjecture with numerical verification for the cases used in the paper. The asymptotic version (for sufficiently large n) is straightforward and should be stated separately.

---

## MODERATE Issues

### M1. Section 1.2 parameter-result mismatch

**Location:** Section 1.2 (01-setup.md, lines 29--39)

The text states:
> A latent inflammatory marker is active with probability 0.80 under lupus and 0.15 under no-lupus.

But the numerical results cited -- "Alice arrives at a posterior of approximately 61%, while Bob arrives at approximately 94%. The gap is 33 percentage points" -- require parameters p_marker_lupus = 0.90, p_marker_no_lupus = 0.10 (as used in the verification script `check_examples.py`).

With the text's stated parameters (0.80, 0.15) and prior = 0.15, the correct results are:
- Alice = 48.3%, Bob = 87.0%, gap = 38.7pp

The HTML comment in Section 1.2 references the verification script, which uses the different parameters.

**Impact:** A reader who attempts to reproduce the calculation from the stated parameters will get different numbers. This undermines trust in the numerical claims.

**Fix:** Either change the text to state "probability 0.90 under lupus and 0.10 under no-lupus" (matching the verification script), or recompute the results with the stated parameters (0.80, 0.15) and update the numbers to Alice = 48%, Bob = 87%, gap = 39pp. Note that Section 3.5 and 4.1 use a different prior (0.05) with parameters (0.80, 0.15) and get the correct numbers (Alice = 22%, Bob = 67%); the issue is specific to the prior = 0.15 case in Section 1.2.

### M2. Divergence Theorem statement is imprecise about quantification over the prior

**Location:** Section 3.2 (03-the-fragility.md, lines 46--50)

The theorem states:
> Let p > q ... and let delta in (0, 0.5). For any target divergence D in (0, 1) and any signal-to-noise separation epsilon > 0 with p - q > epsilon, there exists N such that for all n > N: |P_Alice - P_Bob| > D

As stated, this appears to claim that for ANY fixed (p, q, delta, pi), ANY D in (0, 1) is achievable for large enough n. This is false. For fixed pi, the maximum achievable gap is:

    1 - pi * p / (pi * p + (1 - pi) * q)

With pi = 0.5, p = 0.7, q = 0.3, the maximum gap is 0.30. You cannot achieve D = 0.5 no matter how large n is.

The proof sketch reveals that achieving D close to 1 requires choosing pi small. So the theorem is true if the prior pi is allowed to vary, but the statement does not make this explicit.

**Fix:** Either (a) add "there exist pi in (0, 1)" to the existential quantifiers, or (b) state the bound as "D < 1 - pi * p / (pi * p + (1 - pi) * q)" for fixed pi, or (c) split into two results: one showing the gap is positive for any fixed parameters (weaker) and one showing the gap can be made arbitrarily close to 1 by appropriate parameter choice (stronger, existential over pi).

### M3. Effective sample size claim "approximately 1" is imprecise

**Location:** Section 3.6 (03-the-fragility.md, lines 190--191)

The paper states:
> The effective sample size is approximately 1 for any n --- more precisely, it is 1 + (n-1) * O(delta^{2n}), which converges to 1 exponentially fast.

The natural definition of effective sample size (ratio of n-observation LLR to single-observation LLR) converges to:

    log(p/q) / log(r_H/r_{not-H})

With p = 0.7, q = 0.3, delta = 0.05, this equals approximately 1.124, not 1.

The O(1) characterisation is correct -- the ESS is bounded and does not grow with n. But saying it is "approximately 1" is imprecise. The ESS converges to a value strictly greater than 1 (for delta > 0), because Alice's marginalisation over Z extracts slightly more information than a single noisy observation provides.

The formula 1 + (n-1) * O(delta^{2n}) also does not capture this. As n grows, the correction term vanishes, but the ESS does not converge to exactly 1. The formula seems to track the contribution from the delta^n term in Alice's likelihood, not the overall ESS ratio.

**Fix:** Either define ESS precisely and give the correct asymptotic value, or weaken the claim to "the effective sample size is O(1)" without claiming it equals approximately 1. The main argument (Bob's ESS is O(n), Alice's is O(1)) is unaffected.

---

## MINOR Issues

### m1. Demo 1 output table error at n=1

**Location:** Section 7.1 (07-computational-demos.md, line 16)

The demo output table shows:
```
  n= 1:  Alice = 0.7000 (70.0%)
```

The actual value at n = 1 with delta = 0.05 is:

    P_Alice(H|X, n=1) = 0.68 / (0.68 + 0.32) = 0.6800 (68.0%)

The 70.0% figure is the asymptotic value (delta^n -> 0), which is reached by n = 5 but not at n = 1. At n = 1, delta^1 = 0.05 is non-negligible.

Since both Alice and Bob agree at n = 1 (the lemma correctly states equality at n = 1), this error also means Bob should be listed as 68.0% at n = 1, not 70.0%.

### m2. Notation for r_H, r_{not-H} not formally introduced

**Location:** Section 3.2 proof (03-the-fragility.md, line 68)

The quantities r_H = p(1-delta) + (1-p)delta and r_{not-H} = q(1-delta) + (1-q)delta are introduced mid-proof with "Let r_H = ..." but are not defined in the Setup (Section 3.1). Since they are used throughout the subsequent analysis (Sections 3.3, 3.6), they should be formally defined in Section 3.1 alongside the other model components.

### m3. Demo 2 conflates delta with p_sym_inactive

**Location:** Section 7.2 (07-computational-demos.md, lines 38--39)

The demo description says "the noise parameter is delta = 0.10" but the medical model uses p_sym_inactive = 0.10 (the probability of a symptom appearing when the marker is inactive). This is not the same as the XOR flip probability delta from Section 3.1. The two models are structurally analogous but parametrically different. Calling both "delta" may confuse readers who try to plug the value into the XOR formulas.

### m4. Verification script parameter mismatch with Section 3.5

**Location:** `check_examples.py`, lines 43--48 vs. Section 3.5 text

The verification script `check_examples.py` uses p_marker_lupus = 0.90, p_marker_no_lupus = 0.10 for the medical example. Sections 3.5 and 4.1 state p_marker_lupus = 0.80, p_marker_no_lupus = 0.15. The results cited in Sections 3.5 and 4.1 (Alice = 22%, Bob = 67% with prior = 0.05) match the text's parameters (0.80, 0.15), NOT the verification script's parameters (0.90, 0.10).

So the verification script does not actually verify the numbers in Sections 3.5/4.1 for the low-base-rate case. It verifies different numbers (Alice = 31.9%, Bob = 83.3% with prior = 0.05 and script params). The script verifies the prior = 0.15 case only.

The HTML comments in Section 3.5 and 4.1 cite the verification script but state different parameters than the script uses. This creates a false provenance chain.

### m5. News cascade parameter variation across sections

The news cascade example uses slightly different parameters in different sections:
- Section 1.2 / 4.2: P(AP|H) = 0.85, P(AP|not-H) = 0.20 --> Alice = 80.95%
- Section 7.3 (Demo 3): P(report|H) = 0.9, P(report|not-H) = 0.2 --> Alice = 81.82%

These are presented as the "same" example but produce different numbers. While acceptable (different sections can use different parameters), the reader may be confused by the shift from 81% to 82%.

---

## Verified Correct

The following claims have been independently verified and confirmed correct:

1. **Divergence Theorem core result:** Alice's LLR converges to log(p/q) = 0.8473 (O(1)); Bob's LLR scales as n * log(r_H/r_{not-H}) (O(n)). The ratio at n=500 vs n=10 is 1.0000 for Alice and 50.0000 for Bob. CORRECT.

2. **Maximum divergence:** With pi = 0.02, p = 0.7, q = 0.3, delta = 0.05, the gap reaches 0.9545 (95.5pp). CORRECT.

3. **Undetectability Theorem:** All five checks pass -- posteriors sum to 1 (max error: 0.00e+00), conditionalization holds (max error: 0.00e+00), no Dutch book (max expected gain: 1.11e-16), probability axioms satisfied (0 violations), self-calibration under own model (max error: 0.078). CORRECT.

4. **Medical example (prior = 0.05, params 0.80/0.15):** Alice = 21.79%, Bob = 66.70%, gap = 44.9pp. CORRECT (matches Sections 3.5 and 4.1).

5. **News cascade (prior = 0.50, AP 0.85/0.20):** Informed = 80.95%, Naive approximately 100%, gap approximately 19pp. CORRECT.

6. **Meta-analysis:** Naive SE = 0.0447, Correct SE = 0.0825, CI ratio = 1.84x, precision inflation = 3.40x. The formula Var = (sigma^2/kn) * [1 + (k-1)*rho] is correct for the described model. CORRECT.

7. **Logistic posterior formula:** P(H|X) = 1 / (1 + exp(-Lambda - log(pi/(1-pi)))) matches standard Bayes. CORRECT.

8. **Equality at n = 1:** Alice and Bob produce identical likelihoods and posteriors when n = 1, as claimed. CORRECT.

9. **Edge cases (delta = 0.5, p = q):** At delta = 0.5, observations carry no information and both posteriors equal the prior. When p = q, the latent variable does not discriminate and both posteriors equal the prior. These cases behave as expected. CORRECT.

---

## Recommendations

1. **Urgent:** Fix the Confidence Inflation Lemma. Either restrict the parameter regime or weaken the claim. The paper's narrative ("double-counting always inflates confidence") is correct for the examples presented but needs qualification.

2. **Important:** Fix the Section 1.2 parameter-result mismatch. The simplest fix: change "0.80" to "0.90" and "0.15" to "0.10" in the medical example text.

3. **Important:** Clarify the Divergence Theorem's quantification over the prior. The result is correct but the statement is ambiguous.

4. **Moderate:** Update the verification script `check_examples.py` to match the parameters stated in Sections 3.5/4.1, or vice versa, so the provenance chain is accurate.

5. **Moderate:** Correct the Demo 1 output table at n = 1 (68.0%, not 70.0%).

6. **Low priority:** Clean up notation (define r_H and r_{not-H} in Setup) and resolve the delta/p_sym_inactive conflation.
