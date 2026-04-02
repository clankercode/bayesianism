"""Formal proof of the Propagation Theorem, with numerical verification.

This script states each theorem and corollary precisely, provides the
algebraic proof in comments, then verifies each claim numerically.

========================================================================
THEOREM (Posterior Indeterminacy):

Let H = {H1, ..., Hn, Hc} be a hypothesis space with priors
p1, ..., pn, pc where pc > 0 and sum(pi) + pc = 1.
Let l1, ..., ln be the likelihoods P(E|Hi) for named hypotheses.
Let lambda = P(E|Hc) be the catch-all likelihood, treated as a free
parameter in [0, 1].

Then for each named hypothesis Hi:

  P(Hi|E) = (pi * li) / (S + pc * lambda)

where S = sum_j(pj * lj) is the named evidence total.

PROOF:
  By Bayes' theorem:
    P(Hi|E) = P(E|Hi) * P(Hi) / P(E)

  The total evidence is:
    P(E) = sum_j P(E|Hj) * P(Hj) + P(E|Hc) * P(Hc)
         = sum_j(pj * lj) + pc * lambda
         = S + pc * lambda

  Therefore:
    P(Hi|E) = (pi * li) / (S + pc * lambda)       QED

========================================================================
COROLLARY 1 (Range):

As lambda varies over [0, 1], P(Hi|E) ranges over:

  [pi * li / (S + pc),  pi * li / S]

The width of this interval is:

  W(Hi) = pi * li * pc / (S * (S + pc))

PROOF:
  P(Hi|E) = (pi * li) / (S + pc * lambda).
  The denominator (S + pc * lambda) is minimized at lambda = 0 giving S,
  and maximized at lambda = 1 giving S + pc.
  Since pi * li >= 0, P(Hi|E) is a decreasing function of the denominator.
  Therefore:
    max P(Hi|E) = pi * li / S            (at lambda = 0)
    min P(Hi|E) = pi * li / (S + pc)     (at lambda = 1)

  Width = pi * li / S  -  pi * li / (S + pc)
        = pi * li * [(S + pc) - S] / [S * (S + pc)]
        = pi * li * pc / [S * (S + pc)]           QED

========================================================================
COROLLARY 2 (Non-negligible indeterminacy):

If pc >= epsilon > 0 and pi * li > 0, then W(Hi) > 0.
Moreover, W is strictly increasing in pc on (0, 1 - S).

PROOF:
  W(Hi) = pi * li * pc / [S * (S + pc)]
  Since pi * li > 0, S > 0, S + pc > 0, and pc > 0, every factor is
  positive, so W > 0.

  To show W is increasing in pc, compute dW/d(pc):
    Let f(pc) = pc / (S + pc).  Then W = (pi * li / S) * f(pc).
    f'(pc) = S / (S + pc)^2 > 0
  So W is strictly increasing in pc.                QED

========================================================================
COROLLARY 3 (Catch-all dominance):

The catch-all posterior is:
  P(Hc|E) = pc * lambda / (S + pc * lambda)

When lambda = 1:
  P(Hc|E) = pc / (S + pc)

If pc > S, the catch-all posterior exceeds every named hypothesis
posterior at lambda = 1.

PROOF:
  P(Hc|E) = P(E|Hc) * P(Hc) / P(E)
           = (pc * lambda) / (S + pc * lambda)

  At lambda = 1: P(Hc|E) = pc / (S + pc).

  For named Hi at lambda = 1:
    P(Hi|E) = pi * li / (S + pc)

  We need P(Hc|E) > P(Hi|E), i.e. pc > pi * li.
  Since S = sum_j(pj * lj), and pc > S >= pi * li for any i,
  the catch-all dominates every named hypothesis.        QED

========================================================================
COROLLARY 4 (Invariance of ratios):

For any two named hypotheses Hi, Hj with pj * lj > 0:

  P(Hi|E) / P(Hj|E) = (pi * li) / (pj * lj)

This ratio is independent of lambda.

PROOF:
  P(Hi|E) / P(Hj|E) = [(pi * li) / (S + pc * lambda)]
                     / [(pj * lj) / (S + pc * lambda)]
                     = (pi * li) / (pj * lj)

  The denominator (S + pc * lambda) cancels.            QED

NOTE ON INTELLECTUAL HONESTY (Corollary 4):
  The catch-all does NOT control which named hypothesis beats which.
  The relative ranking of named hypotheses is determined entirely by
  the products pi * li.  What the catch-all DOES control is:
  (a) The absolute confidence in each named hypothesis
      (the difference between "90% confident in H1" and "30% confident
       in H1" is epistemically enormous)
  (b) Whether the catch-all itself is the most probable hypothesis
  This must be stated precisely in the paper to maintain rigor.
========================================================================
"""
import sys
import os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'demos', 'shared'))

import numpy as np
from bayesian_engine import posterior_with_catchall

TOLERANCE = 1e-10


def verify_theorem():
    """Verify the core Posterior Indeterminacy theorem."""
    print("=" * 60)
    print("THEOREM: Posterior Indeterminacy")
    print("=" * 60)

    priors = np.array([0.3, 0.2, 0.1])
    pc = 0.4
    liks = np.array([0.8, 0.3, 0.5])
    S = (priors * liks).sum()

    print(f"Setup: priors={priors}, pc={pc}, likelihoods={liks}")
    print(f"S (named evidence total) = {S:.6f}")
    print()

    # For several values of lambda, verify P(Hi|E) = pi*li / (S + pc*lambda)
    for lam in [0.0, 0.1, 0.25, 0.5, 0.75, 0.9, 1.0]:
        result = posterior_with_catchall(priors, pc, liks, lam)
        denom = S + pc * lam
        for i in range(3):
            predicted = priors[i] * liks[i] / denom
            actual = result['named'][i]
            assert abs(predicted - actual) < TOLERANCE, \
                f"FAILED: H{i+1} at lambda={lam}: predicted={predicted}, actual={actual}"
        # Also verify catch-all posterior
        predicted_hc = pc * lam / denom
        actual_hc = result['catchall']
        assert abs(predicted_hc - actual_hc) < TOLERANCE, \
            f"FAILED: Hc at lambda={lam}: predicted={predicted_hc}, actual={actual_hc}"
        # Verify posteriors sum to 1
        total = sum(result['named']) + result['catchall']
        assert abs(total - 1.0) < TOLERANCE, \
            f"FAILED: posteriors don't sum to 1 at lambda={lam}: total={total}"

    print("Verified P(Hi|E) = pi*li / (S + pc*lambda) for all i and")
    print("  lambda in {0.0, 0.1, 0.25, 0.5, 0.75, 0.9, 1.0}")
    print("Verified P(Hc|E) = pc*lambda / (S + pc*lambda)")
    print("Verified all posteriors sum to 1")
    print("PASSED")
    print()


def verify_corollary_1():
    """Verify Corollary 1: Range of posteriors."""
    print("=" * 60)
    print("COROLLARY 1: Range")
    print("=" * 60)

    priors = np.array([0.3, 0.2, 0.1])
    pc = 0.4
    liks = np.array([0.8, 0.3, 0.5])
    S = (priors * liks).sum()

    for i in range(3):
        expected_max = priors[i] * liks[i] / S
        expected_min = priors[i] * liks[i] / (S + pc)
        expected_width = priors[i] * liks[i] * pc / (S * (S + pc))

        r_at_0 = posterior_with_catchall(priors, pc, liks, 0.0)
        r_at_1 = posterior_with_catchall(priors, pc, liks, 1.0)

        actual_max = r_at_0['named'][i]
        actual_min = r_at_1['named'][i]
        actual_width = actual_max - actual_min

        print(f"H{i+1}:")
        print(f"  predicted range: [{expected_min:.8f}, {expected_max:.8f}]")
        print(f"  actual    range: [{actual_min:.8f}, {actual_max:.8f}]")
        print(f"  predicted width: {expected_width:.8f}")
        print(f"  actual    width: {actual_width:.8f}")

        assert abs(expected_max - actual_max) < TOLERANCE
        assert abs(expected_min - actual_min) < TOLERANCE
        assert abs(expected_width - actual_width) < TOLERANCE

    # Also verify monotonicity: posterior decreases as lambda increases
    lambdas = np.linspace(0, 1, 100)
    for i in range(3):
        prev = None
        for lam in lambdas:
            r = posterior_with_catchall(priors, pc, liks, lam)
            curr = r['named'][i]
            if prev is not None:
                assert curr <= prev + TOLERANCE, \
                    f"FAILED: P(H{i+1}|E) not decreasing at lambda={lam}"
            prev = curr

    print("Verified monotonic decrease of P(Hi|E) as lambda increases")
    print("PASSED")
    print()


def verify_corollary_2():
    """Verify Corollary 2: Non-negligible indeterminacy."""
    print("=" * 60)
    print("COROLLARY 2: Non-negligible indeterminacy")
    print("=" * 60)

    priors = np.array([0.3, 0.2, 0.1])
    liks = np.array([0.8, 0.3, 0.5])
    S = (priors * liks).sum()

    # Part 1: Width > 0 whenever pc > 0 and pi*li > 0
    print("Part 1: W > 0 for all pc > 0")
    for test_pc in [0.001, 0.01, 0.05, 0.1, 0.2, 0.4, 0.6]:
        w = priors[0] * liks[0] * test_pc / (S * (S + test_pc))
        print(f"  pc={test_pc:.3f}: W(H1) = {w:.8f} > 0: {w > 0}")
        assert w > 0
    print()

    # Part 2: Width is increasing in pc
    print("Part 2: W is increasing in pc")
    prev_w = 0.0
    for test_pc in np.linspace(0.001, 0.8, 100):
        w = priors[0] * liks[0] * test_pc / (S * (S + test_pc))
        assert w > prev_w, f"FAILED: W not increasing at pc={test_pc}"
        prev_w = w
    print("  Verified W(H1) strictly increasing over pc in [0.001, 0.8]")

    # Part 3: Verify the derivative formula f'(pc) = S/(S+pc)^2 > 0
    print("Part 3: Verify dW/d(pc) > 0 via numerical differentiation")
    h = 1e-8
    for test_pc in [0.05, 0.1, 0.3, 0.5]:
        w_plus = priors[0] * liks[0] * (test_pc + h) / (S * (S + test_pc + h))
        w_minus = priors[0] * liks[0] * (test_pc - h) / (S * (S + test_pc - h))
        numerical_deriv = (w_plus - w_minus) / (2 * h)
        # Analytic: dW/d(pc) = (pi*li/S) * S / (S+pc)^2
        #                    = pi*li / (S+pc)^2
        analytic_deriv = priors[0] * liks[0] / (S + test_pc)**2
        print(f"  pc={test_pc:.2f}: numerical dW/dpc = {numerical_deriv:.8f}, "
              f"analytic = {analytic_deriv:.8f}, "
              f"match = {abs(numerical_deriv - analytic_deriv) < 1e-4}")
        assert abs(numerical_deriv - analytic_deriv) < 1e-4

    print("PASSED")
    print()


def verify_corollary_3():
    """Verify Corollary 3: Catch-all dominance."""
    print("=" * 60)
    print("COROLLARY 3: Catch-all dominance")
    print("=" * 60)

    priors = np.array([0.3, 0.2, 0.1])
    pc = 0.4
    liks = np.array([0.8, 0.3, 0.5])
    S = (priors * liks).sum()

    # Part 1: P(Hc|E) formula
    print("Part 1: P(Hc|E) = pc*lambda / (S + pc*lambda)")
    for lam in [0.0, 0.25, 0.5, 0.75, 1.0]:
        r = posterior_with_catchall(priors, pc, liks, lam)
        denom = S + pc * lam
        if denom > 0:
            predicted = pc * lam / denom
        else:
            predicted = 0.0
        print(f"  lambda={lam:.2f}: predicted P(Hc|E)={predicted:.6f}, "
              f"actual={r['catchall']:.6f}")
        assert abs(predicted - r['catchall']) < TOLERANCE

    # Part 2: At lambda=1, P(Hc|E) = pc/(S+pc)
    print()
    print("Part 2: At lambda=1, P(Hc|E) = pc/(S+pc)")
    r_at_1 = posterior_with_catchall(priors, pc, liks, 1.0)
    predicted_hc_1 = pc / (S + pc)
    print(f"  predicted: {predicted_hc_1:.6f}, actual: {r_at_1['catchall']:.6f}")
    assert abs(predicted_hc_1 - r_at_1['catchall']) < TOLERANCE

    # Part 3: Dominance when pc > S
    print()
    print("Part 3: Catch-all dominance when pc > S")
    print(f"  S = {S:.4f}, pc = {pc:.4f}")
    print(f"  pc > S? {pc > S}")

    if pc > S:
        print(f"  P(Hc|E) at lambda=1: {r_at_1['catchall']:.6f}")
        print(f"  max P(Hi|E) at lambda=1: {max(r_at_1['named']):.6f}")
        assert r_at_1['catchall'] > max(r_at_1['named']), \
            "FAILED: catch-all should dominate when pc > S"
        print("  Catch-all dominates all named hypotheses: True")
    else:
        # Use different parameters where pc > S
        print("  (pc <= S with these params, trying different scenario)")
        # Create a scenario where catch-all dominates
        priors2 = np.array([0.05, 0.05, 0.05])
        pc2 = 0.85
        liks2 = np.array([0.3, 0.2, 0.1])
        S2 = (priors2 * liks2).sum()
        print(f"  New scenario: priors={priors2}, pc={pc2}, liks={liks2}")
        print(f"  S2 = {S2:.4f}, pc2 = {pc2:.4f}, pc2 > S2? {pc2 > S2}")
        r2 = posterior_with_catchall(priors2, pc2, liks2, 1.0)
        print(f"  P(Hc|E) at lambda=1: {r2['catchall']:.6f}")
        print(f"  max P(Hi|E) at lambda=1: {max(r2['named']):.6f}")
        assert r2['catchall'] > max(r2['named']), \
            "FAILED: catch-all should dominate when pc > S"
        print("  Catch-all dominates all named hypotheses: True")

    print("PASSED")
    print()


def verify_corollary_4():
    """Verify Corollary 4: Invariance of ratios."""
    print("=" * 60)
    print("COROLLARY 4: Invariance of ratios")
    print("=" * 60)

    priors = np.array([0.3, 0.2, 0.1])
    pc = 0.4
    liks = np.array([0.8, 0.3, 0.5])

    # Check all pairs of named hypotheses
    for i in range(3):
        for j in range(3):
            if i == j:
                continue
            predicted_ratio = (priors[i] * liks[i]) / (priors[j] * liks[j])
            print(f"H{i+1}/H{j+1}: predicted ratio = {predicted_ratio:.6f}")
            for lam in [0.0, 0.1, 0.25, 0.5, 0.75, 0.9, 1.0]:
                r = posterior_with_catchall(priors, pc, liks, lam)
                actual_ratio = r['named'][i] / r['named'][j]
                assert abs(predicted_ratio - actual_ratio) < TOLERANCE, \
                    f"FAILED at lambda={lam}: predicted={predicted_ratio}, actual={actual_ratio}"
            print(f"  Verified constant across lambda in {{0.0, 0.1, 0.25, 0.5, 0.75, 0.9, 1.0}}")

    print()
    print("Key insight: The denominator (S + pc*lambda) cancels in the ratio.")
    print("Named hypothesis ranking is determined by pi*li alone,")
    print("independent of the catch-all likelihood.")
    print("PASSED")
    print()


def verify_additional_properties():
    """Additional structural properties that follow from the theorem."""
    print("=" * 60)
    print("ADDITIONAL: Structural properties")
    print("=" * 60)

    priors = np.array([0.3, 0.2, 0.1])
    pc = 0.4
    liks = np.array([0.8, 0.3, 0.5])
    S = (priors * liks).sum()

    # Property: Total named posterior + catch-all posterior = 1
    print("Property: Posterior normalization")
    for lam in np.linspace(0, 1, 20):
        r = posterior_with_catchall(priors, pc, liks, lam)
        total = sum(r['named']) + r['catchall']
        assert abs(total - 1.0) < TOLERANCE
    print("  Verified: sum of all posteriors = 1 for 20 values of lambda")

    # Property: Named posteriors are continuous in lambda
    print("Property: Continuity (Lipschitz) of P(Hi|E) in lambda")
    lambdas = np.linspace(0, 1, 10000)
    for i in range(3):
        posteriors = []
        for lam in lambdas:
            r = posterior_with_catchall(priors, pc, liks, lam)
            posteriors.append(r['named'][i])
        posteriors = np.array(posteriors)
        diffs = np.abs(np.diff(posteriors))
        max_jump = diffs.max()
        step = 1.0 / 10000
        lipschitz_est = max_jump / step
        print(f"  H{i+1}: max jump = {max_jump:.10f}, "
              f"Lipschitz est = {lipschitz_est:.4f}")
        # Analytic Lipschitz: |d/dlambda [pi*li/(S+pc*lam)]| = pi*li*pc/(S+pc*lam)^2
        # Max at lambda=0: pi*li*pc/S^2
        max_lip = priors[i] * liks[i] * pc / S**2
        print(f"       analytic max Lipschitz = {max_lip:.4f}")
        assert lipschitz_est < max_lip + 1.0  # allow generous margin

    # Property: At lambda=0, catch-all has zero posterior
    print("Property: P(Hc|E) = 0 when lambda = 0")
    r_zero = posterior_with_catchall(priors, pc, liks, 0.0)
    assert abs(r_zero['catchall']) < TOLERANCE
    print(f"  P(Hc|E) at lambda=0: {r_zero['catchall']:.10f}")

    # Property: Width formula matches across multiple scenarios
    print("Property: Width formula verified across diverse scenarios")
    test_cases = [
        (np.array([0.5, 0.3]), 0.2, np.array([0.9, 0.1])),
        (np.array([0.1, 0.1, 0.1, 0.1]), 0.6, np.array([0.5, 0.5, 0.5, 0.5])),
        (np.array([0.45, 0.05]), 0.5, np.array([0.99, 0.01])),
        (np.array([0.01]), 0.99, np.array([0.5])),
    ]
    for priors_t, pc_t, liks_t in test_cases:
        S_t = (priors_t * liks_t).sum()
        for i in range(len(priors_t)):
            predicted_w = priors_t[i] * liks_t[i] * pc_t / (S_t * (S_t + pc_t))
            r0 = posterior_with_catchall(priors_t, pc_t, liks_t, 0.0)
            r1 = posterior_with_catchall(priors_t, pc_t, liks_t, 1.0)
            actual_w = r0['named'][i] - r1['named'][i]
            assert abs(predicted_w - actual_w) < TOLERANCE, \
                f"FAILED: width mismatch for priors={priors_t}, pc={pc_t}, liks={liks_t}, i={i}"
    print("  Verified across 4 different scenario configurations")

    print("PASSED")
    print()


if __name__ == '__main__':
    print()
    print("PROPAGATION THEOREM — FORMAL VERIFICATION")
    print("=" * 60)
    print()
    verify_theorem()
    verify_corollary_1()
    verify_corollary_2()
    verify_corollary_3()
    verify_corollary_4()
    verify_additional_properties()
    print("=" * 60)
    print("ALL THEOREMS AND COROLLARIES VERIFIED SUCCESSFULLY")
    print("=" * 60)
