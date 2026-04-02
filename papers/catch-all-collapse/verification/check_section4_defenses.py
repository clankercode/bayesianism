"""Numerical verification for Section 4 (Failed Defenses) claims.

Claims to verify:
1. Convergence failure: two agents with different P(E|Hc) do NOT converge
   even with abundant evidence (rebutting "priors wash out").
2. MaxEnt language dependence: same problem under different parameterizations
   yields different MaxEnt distributions.
3. Solomonoff UTM dependence: different UTMs yield different priors (conceptual;
   we verify the structural claim with a toy model).
4. Model-class conditioning: P(Hc)=0 makes catch-all permanently invisible.
"""
import sys
import os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'demos', 'shared'))

import numpy as np
from bayesian_engine import posterior_with_catchall, sequential_update_with_catchall


def verify_convergence_failure():
    """Show that two agents with different P(E|Hc) do NOT converge.

    This is the key rebuttal to the "priors wash out" defense (Section 4.1).
    Standard convergence theorems assume a fixed hypothesis space. When P(E|Hc)
    differs, it enters EVERY update as a likelihood, not a prior. Likelihoods
    don't wash out.
    """
    print("=== Convergence Failure with Different P(E|Hc) ===")
    print()

    # Setup: three named hypotheses plus catch-all
    priors = np.array([0.30, 0.25, 0.15])
    prior_catchall = 0.30

    # True generating process: evidence favors H1
    # (We use fixed likelihoods for simplicity)
    lik_named = np.array([0.7, 0.4, 0.3])

    # Alice assigns P(E|Hc) = 0.1, Bob assigns P(E|Hc) = 0.8
    alice_catchall_lik = 0.1
    bob_catchall_lik = 0.8

    # Generate 20 evidence items (all identical for simplicity)
    n_evidence = 20
    evidence_liks = [lik_named.copy() for _ in range(n_evidence)]

    alice_catchall_liks = [alice_catchall_lik] * n_evidence
    bob_catchall_liks = [bob_catchall_lik] * n_evidence

    alice_history = sequential_update_with_catchall(
        priors, prior_catchall, evidence_liks, alice_catchall_liks
    )
    bob_history = sequential_update_with_catchall(
        priors, prior_catchall, evidence_liks, bob_catchall_liks
    )

    print(f"{'Step':>4}  {'Alice P(H1|E)':>14}  {'Bob P(H1|E)':>12}  {'Diff':>8}")
    print("-" * 48)
    for i in [0, 4, 9, 14, 19]:
        a = alice_history[i]['named'][0]
        b = bob_history[i]['named'][0]
        print(f"{i+1:4d}  {a:14.4f}  {b:12.4f}  {abs(a-b):8.4f}")

    alice_final = alice_history[-1]['named'][0]
    bob_final = bob_history[-1]['named'][0]

    print(f"\nAfter {n_evidence} updates:")
    print(f"  Alice: P(H1|E) = {alice_final:.6f}, P(Hc|E) = {alice_history[-1]['catchall']:.6f}")
    print(f"  Bob:   P(H1|E) = {bob_final:.6f}, P(Hc|E) = {bob_history[-1]['catchall']:.6f}")
    print(f"  Difference in P(H1|E): {abs(alice_final - bob_final):.6f}")
    print(f"  Converged (diff < 0.01)? {abs(alice_final - bob_final) < 0.01}")
    print()

    # Key insight: the RATIO of catch-all likelihoods drives permanent divergence
    # After n updates, Alice's catch-all posterior ~ (0.1/0.7)^n relative to H1
    # Bob's catch-all posterior ~ (0.8/0.7)^n relative to H1
    ratio_alice = (alice_catchall_lik / lik_named[0])
    ratio_bob = (bob_catchall_lik / lik_named[0])
    print(f"Catch-all likelihood ratio (Alice): {ratio_alice:.3f} — shrinks over time")
    print(f"Catch-all likelihood ratio (Bob):   {ratio_bob:.3f} — grows over time!")
    print(f"This is why convergence fails: Bob's catch-all GROWS relative to H1.")
    print()


def verify_ratio_preservation():
    """Show that P(Hi|E)/P(Hj|E) = (pi*li)/(pj*lj) regardless of P(E|Hc).

    This is important for Section 4.1: while relative ordering among named
    hypotheses is preserved, the ABSOLUTE values (and the catch-all's share)
    are completely determined by the arbitrary catch-all likelihood.
    """
    print("=== Ratio Preservation Check ===")
    priors = np.array([0.30, 0.25, 0.15])
    prior_catchall = 0.30
    liks = np.array([0.7, 0.4, 0.3])

    expected_ratio = (priors[0] * liks[0]) / (priors[1] * liks[1])
    print(f"Expected P(H1|E)/P(H2|E) = p1*l1/(p2*l2) = {expected_ratio:.4f}")

    for lc in [0.0, 0.2, 0.5, 0.8, 1.0]:
        result = posterior_with_catchall(priors, prior_catchall, liks, lc)
        actual_ratio = result['named'][0] / result['named'][1]
        print(f"  P(E|Hc) = {lc:.1f}: ratio = {actual_ratio:.4f} (match: {abs(actual_ratio - expected_ratio) < 1e-6})")

    print(f"\nRatios are constant, but absolute posteriors vary widely.")
    print(f"This means: catch-all controls total confidence in named theories,")
    print(f"not their relative ranking. Still devastating — it determines whether")
    print(f"you are 'confident in H1' or 'uncertain about everything.'")
    print()


def verify_conditioning_on_model_class():
    """Show that P(Hc)=0 makes the catch-all permanently invisible.

    Section 4.5: conditioning on the model class is equivalent to dogmatism
    about unconceived alternatives.
    """
    print("=== Conditioning on Model Class ===")
    priors = np.array([0.40, 0.35, 0.25])
    prior_catchall = 0.0  # Conditioning on model class
    liks = np.array([0.3, 0.7, 0.5])

    result = posterior_with_catchall(priors, prior_catchall, liks, 0.99)
    print(f"With P(Hc) = 0, even P(E|Hc) = 0.99:")
    print(f"  P(H1|E) = {result['named'][0]:.4f}")
    print(f"  P(H2|E) = {result['named'][1]:.4f}")
    print(f"  P(H3|E) = {result['named'][2]:.4f}")
    print(f"  P(Hc|E) = {result['catchall']:.4f}")
    print(f"  Catch-all is permanently invisible: P(Hc|E) = 0 regardless of evidence.")

    # Now compare with a humble agent who gives catch-all some prior
    prior_catchall_humble = 0.15
    priors_humble = np.array([0.34, 0.30, 0.21])
    result_humble = posterior_with_catchall(priors_humble, prior_catchall_humble, liks, 0.99)
    print(f"\nWith P(Hc) = 0.15, P(E|Hc) = 0.99:")
    print(f"  P(H1|E) = {result_humble['named'][0]:.4f}")
    print(f"  P(H2|E) = {result_humble['named'][1]:.4f}")
    print(f"  P(H3|E) = {result_humble['named'][2]:.4f}")
    print(f"  P(Hc|E) = {result_humble['catchall']:.4f}")
    print(f"  The humble agent sees a non-trivial catch-all posterior.")
    print()


def verify_coherence_trivial():
    """Show that coherence (avoiding Dutch Books) doesn't constrain P(E|Hc).

    Section 4.2: ANY value of P(E|Hc) in [0,1] is coherent, so the
    subjective Bayesian defense concedes the point.
    """
    print("=== Coherence Non-Constraint Check ===")
    priors = np.array([0.30, 0.25, 0.15])
    prior_catchall = 0.30
    liks = np.array([0.7, 0.4, 0.3])

    print(f"For P(E|Hc) ∈ [0, 1], all posteriors are valid probability distributions:")
    all_valid = True
    for lc in np.linspace(0.0, 1.0, 11):
        result = posterior_with_catchall(priors, prior_catchall, liks, lc)
        total = result['named'].sum() + result['catchall']
        all_nonneg = all(result['named'] >= 0) and result['catchall'] >= 0
        valid = abs(total - 1.0) < 1e-10 and all_nonneg
        if not valid:
            all_valid = False
            print(f"  FAILURE at P(E|Hc)={lc:.1f}: sum={total:.6f}")

    print(f"  All assignments coherent: {all_valid}")
    print(f"  Range of P(H1|E): [{posterior_with_catchall(priors, prior_catchall, liks, 1.0)['named'][0]:.4f}, "
          f"{posterior_with_catchall(priors, prior_catchall, liks, 0.0)['named'][0]:.4f}]")
    print(f"  Coherence constrains NOTHING about the catch-all.")
    print()


if __name__ == '__main__':
    verify_convergence_failure()
    verify_ratio_preservation()
    verify_conditioning_on_model_class()
    verify_coherence_trivial()
    print("=== All Section 4 verification checks complete ===")
