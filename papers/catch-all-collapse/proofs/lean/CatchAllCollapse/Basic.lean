/-
  Basic definitions for Bayesian inference with catch-all hypothesis.
  Corresponds to Paper Section 1 (Setup).

  This file defines the core structures and functions used throughout
  the formalization:
  - BayesianScenario: a hypothesis space with n named hypotheses and a catch-all
  - namedEvidenceTotal: S = Σ(pi * li)
  - totalEvidence: P(E) = S + pc * λ
  - posterior: P(Hi|E) for named hypotheses
  - posteriorCatchall: P(Hc|E) for the catch-all
-/
import Mathlib.Data.Real.Basic
import Mathlib.Algebra.BigOperators.Group.Finset
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Ring

namespace CatchAllCollapse

/-- A Bayesian scenario with n named hypotheses and a catch-all.

    This captures the formal setup of the paper: a finite set of named
    hypotheses H1,...,Hn together with a catch-all hypothesis Hc representing
    "none of the above." The priors must be non-negative, the catch-all prior
    must be strictly positive (this is the key assumption), likelihoods must
    be in [0,1], and everything must sum to 1. -/
structure BayesianScenario (n : ℕ) where
  /-- Priors for named hypotheses: P(Hi) -/
  priors : Fin n → ℝ
  /-- Prior for the catch-all hypothesis: P(Hc) -/
  priorCatchall : ℝ
  /-- Likelihoods for named hypotheses: P(E|Hi) -/
  likelihoods : Fin n → ℝ
  /-- All named priors are non-negative -/
  priors_nonneg : ∀ i, 0 ≤ priors i
  /-- Catch-all prior is strictly positive (the key assumption) -/
  priorCatchall_pos : 0 < priorCatchall
  /-- All likelihoods are in [0, 1] -/
  likelihoods_bounded : ∀ i, 0 ≤ likelihoods i ∧ likelihoods i ≤ 1
  /-- Priors sum to 1: Σ P(Hi) + P(Hc) = 1 -/
  priors_sum : (∑ i, priors i) + priorCatchall = 1

/-- Named evidence total: S = Σ_i (P(Hi) * P(E|Hi))

    This is the total contribution to P(E) from the named hypotheses.
    It is a fixed quantity once the scenario is specified (no free parameters). -/
noncomputable def namedEvidenceTotal {n : ℕ} (s : BayesianScenario n) : ℝ :=
  ∑ i, s.priors i * s.likelihoods i

/-- Total evidence: P(E) = S + P(Hc) * λ

    The total evidence depends on the catch-all likelihood λ = P(E|Hc),
    which is the free parameter in the Propagation Theorem. -/
noncomputable def totalEvidence {n : ℕ} (s : BayesianScenario n) (lam : ℝ) : ℝ :=
  namedEvidenceTotal s + s.priorCatchall * lam

/-- Posterior of named hypothesis Hi given catch-all likelihood λ:

    P(Hi|E) = P(Hi) * P(E|Hi) / P(E)
            = (pi * li) / (S + pc * λ)

    This is the central object of study. The theorem shows that as lam varies
    over [0,1], this posterior ranges over a non-trivial interval. -/
noncomputable def posterior {n : ℕ} (s : BayesianScenario n) (i : Fin n) (lam : ℝ) : ℝ :=
  (s.priors i * s.likelihoods i) / totalEvidence s lam

/-- Posterior of the catch-all hypothesis given catch-all likelihood λ:

    P(Hc|E) = P(Hc) * P(E|Hc) / P(E)
            = (pc * λ) / (S + pc * λ)

    At λ=0 this is 0; at λ=1 this is pc/(S+pc). When pc > S, the catch-all
    dominates all named hypotheses at λ=1 (Corollary 3). -/
noncomputable def posteriorCatchall {n : ℕ} (s : BayesianScenario n) (lam : ℝ) : ℝ :=
  (s.priorCatchall * lam) / totalEvidence s lam

end CatchAllCollapse
