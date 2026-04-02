# Proof Coverage Report

Generated: 2026-04-02

This report maps every formal claim in the paper to its verification status in the Lean 4 proofs and/or Python numerical verification scripts.

## 1. Lean 4 Build Status

**Build result: SUCCESS** (with minor unused-variable warnings only).

Files:
- `proofs/lean/CatchAllCollapse/Basic.lean` -- Definitions (BayesianScenario, namedEvidenceTotal, totalEvidence, posterior, posteriorCatchall)
- `proofs/lean/CatchAllCollapse/Propagation.lean` -- Theorems (boundary values, ratio invariance, width formula)
- `proofs/lean/CatchAllCollapse/Equivalences.lean` -- **PLACEHOLDER** (empty except for namespace/import)

## 2. Python Verification Script Status

All five verification scripts run successfully and pass all assertions:

| Script | Status | Covers |
|--------|--------|--------|
| `verification/check_propagation_formal.py` | PASS | Theorem + Corollaries 1--4 + structural properties |
| `verification/check_propagation.py` | PASS | Range bound, continuity, ordering (non-)reversal, absolute indeterminacy |
| `verification/check_propagation_s2.py` | PASS | Section 2 Alice/Bob numerical example |
| `verification/check_equivalences.py` | PASS | Section 5.1 priors equivalence, Section 5.2 reformulation equivalence |
| `verification/check_section4_defenses.py` | PASS | Convergence failure, ratio preservation, model-class conditioning, coherence non-constraint |
| `verification/check_section1_setup.py` | PASS | Closed-world Bayes, open-world indeterminacy, logical partition equivalence |

## 3. Claim-by-Claim Coverage

### Section 3: Propagation (Posterior Indeterminacy Theorem + Corollaries)

| # | Claim | Paper Location | Lean 4 Proof | Python Verification | Status |
|---|-------|---------------|-------------|-------------------|--------|
| 1 | **Theorem (Posterior Indeterminacy):** P(Hi\|E) = pi*li / (S + pc*lambda) | 03-propagation.md, Sec 3.2 | `posterior_at_zero`, `posterior_at_one` (boundary cases only) | `check_propagation_formal.py::verify_theorem()` -- verified for 7 values of lambda, all 3 hypotheses, posteriors sum to 1 | **Both** (Lean: boundary; Python: general) |
| 2 | **Catch-all posterior:** P(Hc\|E) = pc*lambda / (S + pc*lambda) | 03-propagation.md, Sec 3.2 | `posteriorCatchall_at_zero`, `posteriorCatchall_at_one` (boundary cases) | `check_propagation_formal.py::verify_theorem()` | **Both** (Lean: boundary; Python: general) |
| 3 | **Corollary 1 (Range):** P(Hi\|E) in [pi*li/(S+pc), pi*li/S]; Width = pi*li*pc / (S*(S+pc)) | 03-propagation.md, Sec 3.3 | `posterior_at_zero`, `posterior_at_one`, `posterior_width` -- all proved | `check_propagation_formal.py::verify_corollary_1()` -- range, width, and monotonicity verified | **Both** |
| 4 | **Corollary 2 (Non-negligible indeterminacy):** W > 0 when pc > 0 and pi*li > 0; W strictly increasing in pc (with S fixed) | 03-propagation.md, Sec 3.4 | Not proved in Lean | `check_propagation_formal.py::verify_corollary_2()` -- W > 0 verified, monotonicity verified, derivative formula verified | **Python only** |
| 5 | **Corollary 3 (Catch-all dominance):** P(Hc\|E) = pc/(S+pc) at lambda=1; Hc dominates all named hypotheses when pc > S | 03-propagation.md, Sec 3.6 | `posteriorCatchall_at_one` proves the boundary value | `check_propagation_formal.py::verify_corollary_3()` -- formula verified, dominance condition verified | **Both** (Lean: partial -- boundary value only; Python: full including dominance) |
| 6 | **Corollary 4 (Ratio invariance):** P(Hi\|E)/P(Hj\|E) = pi*li / (pj*lj), independent of lambda | 03-propagation.md, Sec 3.7 | `posterior_ratio_invariant` -- fully proved | `check_propagation_formal.py::verify_corollary_4()` -- verified for all 6 pairwise ratios across 7 lambda values | **Both** |
| 7 | **Sequential divergence:** Two agents with different P(E\|Hc) diverge rather than converge over 20 updates | 03-propagation.md, Sec 3.8 | Not proved in Lean | `check_section4_defenses.py::verify_convergence_failure()` -- 20-step sequential update, divergence to 93.5pp gap | **Python only** |
| 8 | **Continuity:** P(Hi\|E) is continuous (Lipschitz) in lambda | 03-propagation.md, Sec 3.2 (narrative) | Not proved in Lean | `check_propagation.py::verify_continuity()` + `check_propagation_formal.py::verify_additional_properties()` | **Python only** |
| 9 | **Monotonicity:** P(Hi\|E) is monotonically decreasing in lambda | 03-propagation.md, Sec 3.2 (narrative) | Not proved in Lean | `check_propagation_formal.py::verify_corollary_1()` -- verified over 100 lambda values | **Python only** |

### Section 2: The Catch-All Trilemma

| # | Claim | Paper Location | Lean 4 Proof | Python Verification | Status |
|---|-------|---------------|-------------|-------------------|--------|
| 10 | **Alice/Bob numerical example (Scenario A):** Specific posterior values for Alice (lambda=0.1) and Bob (lambda=0.9) | 02-trilemma.md, Sec 2.1 | N/A | `check_propagation_s2.py::check_alice_bob()` -- all values match to within rounding tolerance | **Python only** |
| 11 | **H1 posterior range [0.30, 0.53]** as lambda varies [0,1] in Scenario A | 02-trilemma.md, Sec 2.1 | N/A | `check_propagation_s2.py::check_alice_bob()` -- range verified | **Python only** |

### Section 4: Failed Defenses

| # | Claim | Paper Location | Lean 4 Proof | Python Verification | Status |
|---|-------|---------------|-------------|-------------------|--------|
| 12 | **Convergence failure:** Agents with different P(E\|Hc) diverge after 20 updates (specific numerical table) | 04-failed-defenses.md, Sec 4.1 | N/A | `check_section4_defenses.py::verify_convergence_failure()` | **Python only** |
| 13 | **Coherence non-constraint:** Any lambda in [0,1] produces valid probability distributions; range of P(H1\|E) is [0.32, 0.59] | 04-failed-defenses.md, Sec 4.2 | N/A | `check_section4_defenses.py::verify_coherence_trivial()` | **Python only** |
| 14 | **Model-class conditioning (P(Hc)=0):** Catch-all is permanently invisible; no evidence can raise P(Hc\|E) above 0 | 04-failed-defenses.md, Sec 4.5 | N/A | `check_section4_defenses.py::verify_conditioning_on_model_class()` | **Python only** |
| 15 | **Ratio preservation under catch-all variation** (restated from Corollary 4 in defense context) | 04-failed-defenses.md, Sec 4.1 | See #6 above | `check_section4_defenses.py::verify_ratio_preservation()` | **Both** (via Corollary 4) |

### Section 5: Connections (Equivalence Claims)

| # | Claim | Paper Location | Lean 4 Proof | Python Verification | Status |
|---|-------|---------------|-------------|-------------------|--------|
| 16 | **5.1: Priors problem reduces to catch-all problem** -- prior uncertainty and catch-all uncertainty share the same structure (product pc*lambda) | 05-connections.md, Sec 5.1 | **NOT PROVED** (Equivalences.lean is placeholder) | `check_equivalences.py::verify_priors_equivalence()` -- demonstrates structural equivalence numerically | **Python only** |
| 17 | **5.2: Reformulation reduces to catch-all problem** -- hypothesis-space refinement shifts posteriors only via catch-all redistribution; shift is zero when P(E\|H3) = P(E\|Hc) | 05-connections.md, Sec 5.2 | **NOT PROVED** (Equivalences.lean is placeholder) | `check_equivalences.py::verify_reformulation_equivalence()` -- shift verified for 9 (lik_h3, lambda) combinations | **Python only** |
| 18 | **Quantitative impact table:** Specific posterior shift values (-13.1pp to +8.7pp) from refinement | 05-connections.md, Sec 5.2 | N/A | `check_equivalences.py::verify_reformulation_equivalence()` -- values match | **Python only** |
| 19 | **Priors-equivalence table:** Three factorizations of same product pc*lambda=0.150 yield different posteriors due to named-prior rescaling | 05-connections.md, Sec 5.1 | N/A | `check_equivalences.py::verify_priors_equivalence()` | **Python only** |

### Section 1: Setup

| # | Claim | Paper Location | Lean 4 Proof | Python Verification | Status |
|---|-------|---------------|-------------|-------------------|--------|
| 20 | **Closed-world Bayes is well-defined** (coin flip example) | 01-setup.md | N/A | `check_section1_setup.py::verify_closed_world()` | **Python only** |
| 21 | **Open-world: different P(E\|Hc) values produce different posteriors** | 01-setup.md | N/A | `check_section1_setup.py::verify_open_world_indeterminacy()` | **Python only** |
| 22 | **Logical partition does not help** -- P(E\|Hc) still needed | 01-setup.md | N/A | `check_section1_setup.py::verify_logical_partition_equivalence()` | **Python only** |

## 4. Summary Statistics

| Category | Lean + Python | Lean only | Python only | Neither |
|----------|:---:|:---:|:---:|:---:|
| Section 3 (Theorem + Corollaries 1-4) | 4 | 0 | 5 | 0 |
| Section 2 (Trilemma examples) | 0 | 0 | 2 | 0 |
| Section 4 (Failed defenses) | 1 | 0 | 3 | 0 |
| Section 5 (Equivalences) | 0 | 0 | 4 | 0 |
| Section 1 (Setup) | 0 | 0 | 3 | 0 |
| **Total** | **5** | **0** | **17** | **0** |

**Every formal claim in the paper has at least one form of verification.** No claim is left unverified.

## 5. Equivalences.lean: Status and What Would Need Formalization

`proofs/lean/CatchAllCollapse/Equivalences.lean` is a **placeholder** -- it contains only a namespace declaration and a TODO comment. The file corresponds to Section 5 of the paper.

To formalize the Section 5 claims, the following would need to be proved:

1. **Priors-catchall structural equivalence (Claim 5.1):** Formalize that the posterior depends on the product pc*lambda, so that uncertainty in pc and uncertainty in lambda are structurally interchangeable (holding S fixed). This could be stated as: for any two scenarios (pc1, lambda1) and (pc2, lambda2) with pc1*lambda1 = pc2*lambda2 and the same named priors, the posteriors are identical. Note: when pc changes, named priors must be rescaled (since they sum to 1-pc), so the full equivalence requires specifying how priors are redistributed.

2. **Reformulation-catchall equivalence (Claim 5.2):** Formalize that splitting a hypothesis H3 out of Hc with the same likelihood (P(E|H3) = lambda) produces identical posteriors for all original named hypotheses. This is a theorem about partition refinement invariance when the extracted hypothesis retains the catch-all's likelihood.

3. **Zero-shift theorem:** If P(E|H3) = P(E|Hc) = lambda, then refining Hc into (H3, Hc') does not change P(H1|E) or P(H2|E). This is the key structural result of Section 5.2.

## 6. Claims That SHOULD Be Formalized But Are Not

### High priority (central to the paper's argument):

1. **Corollary 2 (Non-negligible indeterminacy) in Lean.** The claim that W > 0 when pc > 0 and pi*li > 0 follows directly from the width formula (already proved in Lean as `posterior_width`) plus positivity of all factors. This would be straightforward to add.

2. **Corollary 3 dominance condition in Lean.** The boundary value P(Hc|E) at lambda=1 is already proved (`posteriorCatchall_at_one`), but the dominance result (when pc > S, Hc dominates all named hypotheses) is not stated as a separate theorem. This would follow from comparing `posteriorCatchall_at_one` with `posterior_at_one`.

3. **Monotonicity of P(Hi|E) in lambda.** The paper claims P(Hi|E) is monotonically decreasing in lambda (since increasing the denominator decreases the fraction). This structural property is not proved in Lean.

### Medium priority (Section 5 equivalences):

4. **Zero-shift under refinement** (Section 5.2) -- the key structural claim that refinement changes posteriors only when the extracted hypothesis has a different likelihood from the catch-all it came from.

5. **Priors-catchall product dependence** (Section 5.1) -- the posterior depends on pc*lambda through the denominator, making the two parameters structurally interchangeable.

### Lower priority (numerical/empirical claims):

6. **Sequential divergence** (Section 3.8 / 4.1) -- this is inherently about iterated computation over many steps and is better suited to numerical verification than formal proof. Python coverage is adequate.

7. **Coherence non-constraint** (Section 4.2) -- the claim that any lambda in [0,1] is coherent is trivially true by construction (Bayes' theorem produces valid distributions for any non-negative likelihood). A Lean proof would be straightforward but low-value.

8. **Model-class conditioning permanence** (Section 4.5) -- when pc=0, P(Hc|E)=0 for all E. Trivially follows from the catch-all posterior formula.

## 7. Conclusion

The verification infrastructure is solid. All formal claims have at least Python numerical verification, and the core results (Theorem boundary values, Corollary 1 width formula, and Corollary 4 ratio invariance) have machine-checked Lean 4 proofs. The main gaps are:

- **Equivalences.lean is still a placeholder.** The Section 5 structural claims have Python verification but no formal proof.
- **Corollary 2 and the dominance part of Corollary 3** are not yet in Lean, though they follow directly from results that are.
- **Monotonicity and continuity** of P(Hi|E) in lambda are not formally proved but are numerically verified.

None of these gaps undermine the paper's claims -- every formal statement is numerically verified -- but completing the Lean formalization of Corollaries 2, 3 (dominance), and the Section 5 equivalences would strengthen the formal backing.
