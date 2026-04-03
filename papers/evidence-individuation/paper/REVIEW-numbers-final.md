# Final Numerical Consistency Check

Date: 2026-04-03

All three verification scripts pass. This review checks whether the numbers cited in prose across Sections 01, 03, 04, and 07 are mutually consistent.

---

## 1. Medical Diagnosis Example

The paper uses **two distinct parameter sets** for the medical example. This is intentional (Section 1.2 is a narrative preview; Sections 3.5/4.1/7.2 are the formal worked example) but needs to be tracked carefully.

### Parameter Set A -- Section 1.2 (narrative preview)

| Parameter | Section 1.2 | check_examples.py |
|:---|:---|:---|
| Prior | 0.15 | 0.15 |
| P(marker \| lupus) | 0.90 | 0.90 |
| P(marker \| no lupus) | 0.10 | 0.10 |
| P(symptom \| marker active) | 0.90 | 0.90 |
| P(symptom \| marker inactive) | 0.10 | 0.10 |
| n symptoms | 3 | 3 |
| Alice posterior | 61% | 61.08% |
| Bob posterior | 94% | 94.35% |
| Gap | 33pp | 33.3pp |

**Verdict: CONSISTENT.** Section 1.2 text and its HTML comment match check_examples.py output.

### Parameter Set B -- Sections 3.5, 4.1, 7.2 (formal worked example)

| Parameter | Sec 3.5 | Sec 4.1 | Sec 7.2 | scenarios.py | Computed |
|:---|:---|:---|:---|:---|:---|
| Prior | 0.05 | 0.05 | 0.05 | 0.05 | -- |
| P(marker \| lupus) | 0.80 | 0.80 | 0.8 | 0.8 | -- |
| P(marker \| no lupus) | 0.15 | -- | **0.2** | 0.15 | -- |
| noise / delta | 0.10 | -- | 0.10 | 0.10 | -- |
| Alice posterior | 22% | 22% | 21.8% | -- | 21.79% |
| Bob posterior | 67% | 67% | 66.7% | -- | 66.70% |
| Gap | 45pp | 45pp | 44.9pp | -- | 44.9pp |

**MISMATCH FOUND: Section 7.2 states "the background rate is P(inflammation | no lupus) = 0.2 (implied by the model)" but the actual parameter used by scenarios.py (and confirmed by the output numbers 21.8%/66.7%) is 0.15, not 0.2.** With q=0.2, the results would be Alice=17.3%, Bob=54.8%. The numbers in Section 7.2's output block are correct (they match q=0.15); only the prose description of the parameter is wrong.

### Section 3.5 high-base-rate variant (prior=0.15, same signal params as Set B)

| Claim | Section 3.5 | Computed |
|:---|:---|:---|
| Alice | 48% (comment: 48.30%) | 48.30% |
| Bob | 87% (comment: 87.04%) | 87.04% |
| Gap | 39pp (comment: 38.7pp) | 38.7pp |

**Verdict: CONSISTENT.**

---

## 2. News Cascade Example

The paper uses **two distinct models** for the news cascade. Sections 1.2, 3.5, and 4.2 use a specific AP-echo model. Section 3.3 (Confidence Inflation Conjecture) and Section 7.3 / Demo 3 use the abstract Z/XOR model. Both produce "approximately 81%" for Alice and "~100%" for Bob, but the exact numbers differ slightly.

### AP-echo model (Sections 1.2, 3.5, 4.2; check_examples.py)

| Parameter | Sec 1.2 | Sec 3.5 | Sec 4.2 | check_examples.py |
|:---|:---|:---|:---|:---|
| Prior | 0.50 | -- | -- | 0.50 |
| P(AP reports \| true) | 0.85 | 0.85 | 0.85 | 0.85 |
| P(AP reports \| false) | 0.20 | 0.20 | 0.20 | 0.20 |
| P(echo \| AP published) | 0.95 | 0.95 | 0.95 | 0.95 |
| P(echo \| AP not published) | 0.02 | 0.02 | 0.02 | 0.02 |
| n echoes | 10 | 10 | 10 | 10 |
| Alice (informed) | ~81% | 81% | ~81% | 80.95% |
| Bob (naive) | ~100% | ~100% | ~100% | ~100% |
| Gap | ~19pp | ~19pp | ~19pp | 19.1pp |

**Verdict: CONSISTENT across all AP-model sections.**

### Abstract Z/XOR model (Section 3.3 CIC reference, Section 7.3 / Demo 3)

| Parameter | Sec 3.3 | Sec 7.3 | scenarios.py |
|:---|:---|:---|:---|
| p (= signal_strength_h) | 0.9 | 0.9 | 0.9 |
| q (= signal_strength_not_h) | 0.2 | 0.2 | 0.2 |
| delta (noise) | -- | 0.02 | 0.02 |
| Alice at n=10 | -- | 81.82% | 81.82% (computed) |
| Bob at n=10 | -- | 100.00% | ~100% |
| Gap | -- | 18.18pp | 18.18pp |

**Verdict: CONSISTENT within the abstract model.**

### Cross-model note

The prose in Sections 1.2, 3.5, and 4.2 says "roughly 81%" and "~19pp gap," which is compatible with both models (80.95% vs 81.82%). Section 7.3's output shows 81.82% and "Divergence: 0.1818" -- this is from the abstract model and differs from the AP model's 80.95% / 19.05pp. The summary tables in Sections 3.5 and 4.9 cite "81%" and "19pp" which rounds correctly from the AP model. No hard conflict, but the two models are not exactly the same and the paper does not explicitly note the switch. This is a minor presentation issue, not a numerical error.

---

## 3. Meta-Analysis Example

| Claim | Sec 1.2 | Sec 3.5 | Sec 4.3 | check_examples.py | Computed |
|:---|:---|:---|:---|:---|:---|
| k studies | 5 | 5 | 5 | 5 | -- |
| n per study | 100 | 100 | 100 | 100 | -- |
| Overlap (rho) | 60% | 60% | 60% | 0.60 | -- |
| True effect | -- | 0.3 | 0.3 | 0.3 | -- |
| sigma | -- | 1.0 | 1.0 | 1.0 | -- |
| Naive SE | 0.045 | 0.045 | 0.045 | 0.0447 | 0.0447 |
| Correct SE | 0.083 | 0.083 | 0.083 | 0.0825 | 0.0825 |
| CI ratio | -- | 1.84x | 1.84x | 1.84x | 1.844x |
| Precision inflation | 3.4x | 3.40x | 3.4x | 3.40x | 3.40x |

**Verdict: CONSISTENT.** All sections agree. The "0.045" and "0.083" are appropriate roundings of 0.0447 and 0.0825.

---

## 4. Divergence Theorem "95pp" Claim

| Claim | Section 1.5 | Section 3.2 | Section 3.4 | check_divergence_theorem.py |
|:---|:---|:---|:---|:---|
| Prior | 0.02 (implied) | 0.02 | -- | 0.02 |
| p | -- | 0.7 | -- | 0.7 |
| q | -- | 0.3 | -- | 0.3 |
| delta | -- | 0.05 | -- | 0.05 |
| Max divergence | >95pp | ~0.955 | 95.5pp | 0.954545 |

Section 1.5 says "exceeds 95 percentage points." Section 3.2 computes the asymptotic gap as approximately 0.955. Section 3.4 says "wrong by up to 95.5 percentage points." The verification script confirms 0.954545.

Asymptotic formula: 1 - (0.02 * 0.7) / (0.02 * 0.7 + 0.98 * 0.3) = 1 - 0.04545 = 0.95454...

**Verdict: CONSISTENT.** "95pp" (Sec 1.5), "~0.955" (Sec 3.2), "95.5pp" (Sec 3.4) are all correct roundings of 95.45pp.

---

## 5. Confidence Inflation Conjecture -- p + q >= 1 Condition

| Example | p | q | p+q | Section 3.3 claim | Correct? |
|:---|:---|:---|:---|:---|:---|
| Standard (Sec 3.1) | 0.7 | 0.3 | 1.0 | "p+q = 1.0" | YES |
| News cascade | 0.9 | 0.2 | 1.1 | "p+q = 1.1" | YES |
| Sec 1.2 medical | 0.90 | 0.10 | 1.0 | "p+q = 1.0, on the boundary" | YES |
| Sec 3.5 medical | 0.80 | 0.15 | 0.95 | "p+q = 0.95, falls just below" | YES |

Section 3.3 explicitly notes the Sec 3.5 medical params fall below the condition and have been verified numerically regardless. The sweep count "496,060 configurations" is consistent between the text and HTML comment.

**Verdict: CONSISTENT.**

---

## 6. Demo 1 Numbers

| n | Alice (Sec 7.1) | Alice (computed) | Bob (Sec 7.1) | Bob (computed) | Gap (Sec 7.1) | Gap (computed) |
|:---|:---|:---|:---|:---|:---|:---|
| 1 | 68.0% | 68.0% | 68.00% | 68.00% | 0.0000 | 0.0000 |
| 5 | 70.0% | 70.0% | 97.74% | 97.74% | 0.2774 | 0.2774 |
| 10 | 70.0% | 70.0% | 99.95% | 99.95% | 0.2995 | 0.2995 |
| 20 | 70.0% | 70.0% | 100.00% | 100.00% | 0.3000 | 0.3000 |
| 50 | 70.0% | 70.0% | 100.00% | 100.00% | 0.3000 | 0.3000 |

Additional claims in Section 7.1:
- "68.0% --- slightly below the asymptotic 70%": Correct (r_H = 0.68, asymptotic = p/(p+q) = 0.70).
- "r_H = 0.7 x 0.95 + 0.3 x 0.05 = 0.68": Correct.
- "asymptotic posterior is p/(p+q) = 0.7/1.0 = 70%": Correct.
- "maximum divergence is 30 percentage points": Correct (0.3000).

**Verdict: CONSISTENT.**

---

## 7. Information-Theoretic Values (Section 3.6)

| Claim | Section 3.6 | Verification script | Computed |
|:---|:---|:---|:---|
| Alice LLR converges to log(p/q) ~ 0.847 | 0.847 | 0.8473 | 0.8473 |
| Alice LLR ratio n=500/n=10 | -- | 1.0000 | 1.0000 |
| Bob LLR at n=10 | 7.54 | 7.5377 | 7.54 |
| Bob LLR at n=100 | 75.38 | 75.3772 | 75.38 |
| Bob LLR at n=500 | 376.89 | 376.8859 | 376.89 |
| Bob LLR ratio n=500/n=10 | -- | 50.0000 | 50.0000 |

**Verdict: CONSISTENT.** All values match to the precision stated.

---

## 8. Undetectability Theorem Checks (Section 3.4)

| Check | Section 3.4 claim | check_undetectability.py |
|:---|:---|:---|
| Posteriors sum to 1 | max error 0.00e+00 | 0.00e+00 |
| Conditionalization holds | max error 0.00e+00 | 0.00e+00 |
| No Dutch book | max gain 1.11e-16 | 1.11e-16 |
| Probability axioms | 0 violations in 100 steps | 0 violations |
| Self-calibration | max error 0.078 | 0.078 |

**Verdict: CONSISTENT.**

---

## 9. Summary Table Cross-Check (Sections 3.5 and 4.9)

| Domain | Sec 3.5 table | Sec 4.9 table | Match? |
|:---|:---|:---|:---|
| Medical (low base rate) | 22% / 67% / 45pp | 22% / 67% / 45pp | YES |
| Medical (high base rate) | 48% / 87% / 39pp | (not in 4.9) | N/A |
| News cascade | 81% / ~100% / 19pp | 81% / ~100% / 19pp | YES |
| Meta-analysis | Precision 3.4x | Precision inflated 3.4x, CI 1.84x width | YES |

**Verdict: CONSISTENT.**

---

## Issues Found

### MISMATCH (1 found)

**Section 7.2: P(inflammation | no lupus) stated as 0.2, should be 0.15.**

Location: Section 07-computational-demos.md, Demo 2 setup paragraph.

Text reads: "the background rate is P(inflammation | no lupus) = 0.2 (implied by the model)"

Actual value (from scenarios.py and confirmed by matching the output numbers 21.8%/66.7%): **0.15**.

The output numbers in the same section are correct (they were computed with 0.15). Only the prose description of the parameter is wrong. With 0.2, the results would be Alice=17.3%, Bob=54.8% -- which does not match the stated 21.8%/66.7%.

### NOTES (not errors, but worth flagging)

1. **Two distinct medical parameter sets.** Section 1.2 uses (prior=0.15, p=0.90, q=0.10) yielding Alice=61%, Bob=94%, gap=33pp. Sections 3.5/4.1/7.2 use (prior=0.05, p=0.80, q=0.15) yielding Alice=22%, Bob=67%, gap=45pp. Both are clearly presented as different scenarios -- no confusion, just different illustrative parameter choices. The verification script check_examples.py verifies the Section 1.2 parameters (prior=0.15, p=0.90, q=0.10), not the Section 3.5 parameters. This is fine since both produce their stated outputs.

2. **Two distinct news cascade models.** Sections 1.2/3.5/4.2 use an AP-echo model (p_ap=0.85, echo=0.95/0.02) giving Alice=80.95%. Section 7.3 / Demo 3 uses the abstract Z/XOR model (p=0.9, q=0.2, delta=0.02) giving Alice=81.82%. All prose rounds to "~81%" and "~19pp", so there is no hard conflict, but the exact numbers differ (80.95% vs 81.82%, gap 19.05pp vs 18.18pp). The paper does not explicitly note the model switch between sections.

---

## Verification Script Results

| Script | Result |
|:---|:---|
| `check_divergence_theorem.py` | ALL PASS (4/4 checks) |
| `check_examples.py` | ALL PASS (3/3 checks) |
| `check_undetectability.py` | ALL PASS (5/5 checks) |

---

## Final Verdict

**One numerical mismatch found:** Section 7.2 cites P(inflammation | no lupus) = 0.2 in prose, but the actual parameter is 0.15. The computed results in the same section are correct. Fix: change "0.2" to "0.15" in the Section 7.2 prose.

All other numerical claims are consistent across sections, match the verification scripts, and match independent recomputation.
