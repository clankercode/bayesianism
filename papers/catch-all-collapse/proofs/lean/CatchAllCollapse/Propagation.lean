/-
  Propagation Theorem: posterior indeterminacy as a function of catch-all likelihood.
  Corresponds to Paper Section 3.

  This file states and proves the core results:
  - posterior_at_zero: P(Hi|E) at λ=0 equals pi*li / S
  - posterior_at_one: P(Hi|E) at λ=1 equals pi*li / (S + pc)
  - posteriorCatchall_at_zero: P(Hc|E) at λ=0 is 0
  - posteriorCatchall_at_one: P(Hc|E) at λ=1 equals pc / (S + pc)
  - posterior_ratio_invariant: P(Hi|E)/P(Hj|E) is independent of λ (Corollary 4)
  - posterior_width: W(Hi) = pi*li*pc / (S*(S+pc)) (Corollary 1)
-/
import CatchAllCollapse.Basic

namespace CatchAllCollapse

/-! ### Boundary values -/

/-- At λ=0, the posterior of Hi equals pi*li / S (the maximum value).

    Proof sketch: totalEvidence s 0 = S + pc*0 = S, so
    posterior s i 0 = pi*li / S. -/
theorem posterior_at_zero {n : ℕ} (s : BayesianScenario n) (i : Fin n)
    (hS : 0 < namedEvidenceTotal s) :
    posterior s i 0 = (s.priors i * s.likelihoods i) / namedEvidenceTotal s := by
  simp [posterior, totalEvidence, mul_zero, add_zero]

/-- At λ=1, the posterior of Hi equals pi*li / (S + pc) (the minimum value).

    Proof sketch: totalEvidence s 1 = S + pc*1 = S + pc, so
    posterior s i 1 = pi*li / (S + pc). -/
theorem posterior_at_one {n : ℕ} (s : BayesianScenario n) (i : Fin n)
    (hS : 0 < namedEvidenceTotal s) :
    posterior s i 1 = (s.priors i * s.likelihoods i) / (namedEvidenceTotal s + s.priorCatchall) := by
  simp [posterior, totalEvidence, mul_one]

/-- At λ=0, the catch-all posterior is 0.

    Proof sketch: posteriorCatchall s 0 = pc*0 / (S + pc*0) = 0/S = 0. -/
theorem posteriorCatchall_at_zero {n : ℕ} (s : BayesianScenario n)
    (hS : 0 < namedEvidenceTotal s) :
    posteriorCatchall s 0 = 0 := by
  simp [posteriorCatchall, mul_zero, zero_div]

/-- At λ=1, the catch-all posterior equals pc / (S + pc).

    Proof sketch: posteriorCatchall s 1 = pc*1 / (S + pc*1) = pc / (S + pc). -/
theorem posteriorCatchall_at_one {n : ℕ} (s : BayesianScenario n)
    (hS : 0 < namedEvidenceTotal s) :
    posteriorCatchall s 1 = s.priorCatchall / (namedEvidenceTotal s + s.priorCatchall) := by
  simp [posteriorCatchall, totalEvidence, mul_one]

/-! ### Corollary 4: Ratio invariance -/

/-- The ratio of posteriors for two named hypotheses is independent of λ.

    This is the "intellectual honesty" result: the catch-all controls
    absolute confidence but not relative ranking of named hypotheses.

    Proof: P(Hi|E)/P(Hj|E) = [pi*li/(S+pc*λ)] / [pj*lj/(S+pc*λ)]
                             = (pi*li) / (pj*lj)
    The common denominator (S + pc*λ) cancels.

    The algebraic step (a/c) / (b/c) = a/b when c ≠ 0 holds since
    totalEvidence > 0, via div_div_div_cancel_right. -/
theorem posterior_ratio_invariant {n : ℕ} (s : BayesianScenario n)
    (i j : Fin n) (lam : ℝ) (hlam : 0 ≤ lam)
    (hj : 0 < s.priors j * s.likelihoods j)
    (hE : 0 < totalEvidence s lam) :
    posterior s i lam / posterior s j lam =
    (s.priors i * s.likelihoods i) / (s.priors j * s.likelihoods j) := by
  simp only [posterior]
  have hE' : totalEvidence s lam ≠ 0 := ne_of_gt hE
  field_simp

/-! ### Width formula (Corollary 1)

    The width W(Hi) = posterior s i 0 - posterior s i 1
                    = pi*li/S - pi*li/(S+pc)
                    = pi*li*pc / (S*(S+pc))

    This quantifies the indeterminacy introduced by the catch-all.
    Proved via field_simp + ring after establishing denominator nonzero conditions. -/

/-- The posterior range width equals pi*li*pc / (S*(S+pc)). -/
theorem posterior_width {n : ℕ} (s : BayesianScenario n) (i : Fin n)
    (hS : 0 < namedEvidenceTotal s) :
    posterior s i 0 - posterior s i 1 =
    (s.priors i * s.likelihoods i) * s.priorCatchall /
    (namedEvidenceTotal s * (namedEvidenceTotal s + s.priorCatchall)) := by
  rw [posterior_at_zero s i hS, posterior_at_one s i hS]
  -- Need: a/b - a/(b+c) = a*c / (b*(b+c))
  -- where a = pi*li, b = S (namedEvidenceTotal), c = pc (priorCatchall)
  have hS' : namedEvidenceTotal s ≠ 0 := ne_of_gt hS
  have hSpc : namedEvidenceTotal s + s.priorCatchall ≠ 0 :=
    ne_of_gt (lt_of_lt_of_le hS (le_add_of_nonneg_right (le_of_lt s.priorCatchall_pos)))
  field_simp
  ring

end CatchAllCollapse
