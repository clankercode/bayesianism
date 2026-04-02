"""Numerical verification of the Propagation Theorem (Paper Section 3).

Claims to verify:
1. P(Hi|E) is a continuous function of P(E|Hc) — check smoothness.
2. The range of P(Hi|E) as P(E|Hc) varies over [0,1] is substantial
   when P(Hc) > 0.
3. For any desired posterior ordering, there exists a P(E|Hc) that
   produces it (given mild conditions).
4. The range width is at least f(ε, n) where ε = P(Hc).

We derive f(ε, n) analytically and verify numerically.
"""
import sys
import os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'demos', 'shared'))

import numpy as np
from bayesian_engine import posterior_with_catchall, posterior_sensitivity_range


def derive_range_bound():
    """Derive the analytic bound f(ε, n) for the posterior range.

    For hypothesis Hi with prior pi and likelihood li, in a space with
    n named hypotheses and catch-all prior ε:

    When P(E|Hc) = 0: P(Hi|E) = pi*li / Σ(pj*lj)
    When P(E|Hc) = 1: P(Hi|E) = pi*li / (Σ(pj*lj) + ε)

    Range width = pi*li / S - pi*li / (S + ε)
                = pi*li * ε / (S * (S + ε))

    where S = Σ(pj*lj) is the total evidence from named hypotheses.

    This is f(ε, n, pi, li, S) = pi * li * ε / (S * (S + ε))
    """
    print("=== Analytic Bound Derivation ===")
    print()
    print("P(Hi|E) at P(E|Hc)=0:  pi*li / S")
    print("P(Hi|E) at P(E|Hc)=1:  pi*li / (S + ε)")
    print("Width = pi*li*ε / (S*(S + ε))")
    print()

    # Verify with concrete example
    priors = np.array([0.3, 0.2, 0.1])
    epsilon = 0.4
    likelihoods = np.array([0.8, 0.3, 0.5])

    S = (priors * likelihoods).sum()
    for i in range(3):
        analytic_width = priors[i] * likelihoods[i] * epsilon / (S * (S + epsilon))
        numerical = posterior_sensitivity_range(priors, epsilon, likelihoods, i)
        print(f"H{i+1}: analytic width = {analytic_width:.6f}, "
              f"numerical width = {numerical['width']:.6f}, "
              f"match = {abs(analytic_width - numerical['width']) < 1e-4}")

    print()


def verify_continuity():
    """Verify P(Hi|E) is continuous (Lipschitz) in P(E|Hc)."""
    print("=== Continuity Check ===")
    priors = np.array([0.3, 0.5])
    epsilon = 0.2
    likelihoods = np.array([0.8, 0.2])

    result = posterior_sensitivity_range(priors, epsilon, likelihoods, 0, resolution=10000)
    posteriors = result['posteriors']
    diffs = np.abs(np.diff(posteriors))
    max_jump = diffs.max()
    step_size = 1.0 / 10000
    lipschitz = max_jump / step_size

    print(f"Max jump between adjacent samples: {max_jump:.8f}")
    print(f"Step size: {step_size:.8f}")
    print(f"Estimated Lipschitz constant: {lipschitz:.4f}")
    print(f"Continuous: {max_jump < 0.001}")
    print()


def verify_ordering_reversal():
    """Show that varying P(E|Hc) can reverse the posterior ordering of H1 vs H2.

    This is the strongest form of the propagation claim: the catch-all
    doesn't just shift posteriors — it can change which hypothesis is
    favored.
    """
    print("=== Ordering Reversal Check ===")
    # Choose priors and likelihoods where H1 and H2 are close
    priors = np.array([0.35, 0.30, 0.10])
    epsilon = 0.25
    likelihoods = np.array([0.5, 0.6, 0.2])

    # Check at P(E|Hc) = 0 and P(E|Hc) = 1
    result_low = posterior_with_catchall(priors, epsilon, likelihoods, 0.0)
    result_high = posterior_with_catchall(priors, epsilon, likelihoods, 1.0)

    print(f"P(E|Hc) = 0.0: P(H1|E) = {result_low['named'][0]:.4f}, "
          f"P(H2|E) = {result_low['named'][1]:.4f}")
    print(f"P(E|Hc) = 1.0: P(H1|E) = {result_high['named'][0]:.4f}, "
          f"P(H2|E) = {result_high['named'][1]:.4f}")

    h1_favored_low = result_low['named'][0] > result_low['named'][1]
    h1_favored_high = result_high['named'][0] > result_high['named'][1]
    reversal = h1_favored_low != h1_favored_high

    print(f"H1 favored at P(E|Hc)=0: {h1_favored_low}")
    print(f"H1 favored at P(E|Hc)=1: {h1_favored_high}")
    print(f"ORDERING REVERSED: {reversal}")

    if not reversal:
        # Try to find a case that reverses
        print("(Trying different parameters...)")
        # When P(E|Hc) is high, all named posteriors shrink proportionally
        # toward zero. The ratio P(H1|E)/P(H2|E) = p1*l1/(p2*l2) is
        # actually CONSTANT regardless of P(E|Hc)!
        # This is an important finding — document it.
        ratio = (priors[0] * likelihoods[0]) / (priors[1] * likelihoods[1])
        print(f"\nIMPORTANT: P(H1|E)/P(H2|E) = p1*l1/(p2*l2) = {ratio:.4f}")
        print("This ratio is INDEPENDENT of P(E|Hc)!")
        print("The catch-all cannot reverse ordering between named hypotheses.")
        print("BUT it CAN make the catch-all itself the most probable hypothesis,")
        print("and it CAN change the absolute confidence in each named hypothesis.")

    # Show catch-all dominance instead
    print(f"\nP(Hc|E) at P(E|Hc)=0: {result_low['catchall']:.4f}")
    print(f"P(Hc|E) at P(E|Hc)=1: {result_high['catchall']:.4f}")
    print(f"Catch-all dominates at P(E|Hc)=1: "
          f"{result_high['catchall'] > max(result_high['named'])}")
    print()


def verify_absolute_indeterminacy():
    """Show the absolute value of P(Hi|E) varies widely, even if ratios don't.

    The catch-all controls how much total probability goes to named
    hypotheses vs the catch-all. This determines whether you're
    'confident in H1' or 'uncertain about everything'.
    """
    print("=== Absolute Indeterminacy Check ===")
    priors = np.array([0.45, 0.20, 0.10])
    epsilon = 0.25
    likelihoods = np.array([0.6, 0.85, 0.15])

    result = posterior_sensitivity_range(priors, epsilon, likelihoods, 0)
    print(f"P(H1|E) range: [{result['min']:.4f}, {result['max']:.4f}]")
    print(f"Width: {result['width']:.4f}")
    print(f"This means P(H1|E) could be anywhere from {result['min']*100:.1f}% "
          f"to {result['max']*100:.1f}%")
    print(f"depending solely on the arbitrary choice of P(E|Hc)")
    print()


if __name__ == '__main__':
    derive_range_bound()
    verify_continuity()
    verify_ordering_reversal()
    verify_absolute_indeterminacy()
    print("=== All verification checks complete ===")
