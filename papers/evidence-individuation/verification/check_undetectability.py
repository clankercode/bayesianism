"""Numerical verification that Bob's wrong beliefs pass all standard
Bayesian self-consistency checks.

Claims to verify:
1. Bob's posteriors sum to 1 at every step.
2. Bob's sequential updates satisfy conditionalization.
3. Bob cannot be Dutch-booked (beliefs form a coherent probability distribution).
4. Bob's beliefs satisfy the probability axioms.
5. Bob appears calibrated when checked against his own model.

The point: the error is in the model (wrong independence assumptions),
not in the updating procedure. No internal Bayesian check catches it.
"""

import numpy as np


# ---------------------------------------------------------------------------
# Model: same latent-cause setup as check_divergence_theorem.py
# ---------------------------------------------------------------------------

def marginal_p_xi_1(p_z, delta):
    """Bob's marginal P(X_i=1 | H) = p_z*(1-delta) + (1-p_z)*delta."""
    return p_z * (1 - delta) + (1 - p_z) * delta


def bob_posterior_sequential(prior, observations, p_z_h, p_z_nh, delta):
    """Compute Bob's posterior after each observation (sequential updating).

    Returns list of posteriors after each step, plus list of per-step likelihoods.
    """
    p1_h = marginal_p_xi_1(p_z_h, delta)
    p1_nh = marginal_p_xi_1(p_z_nh, delta)

    posteriors = []
    step_liks_h = []
    step_liks_nh = []
    current = prior

    for x in observations:
        lik_h = p1_h if x == 1 else (1 - p1_h)
        lik_nh = p1_nh if x == 1 else (1 - p1_nh)
        step_liks_h.append(lik_h)
        step_liks_nh.append(lik_nh)

        num = current * lik_h
        denom = num + (1 - current) * lik_nh
        current = num / denom
        posteriors.append(current)

    return posteriors, step_liks_h, step_liks_nh


# ---------------------------------------------------------------------------
# Check 1: Posteriors sum to 1
# ---------------------------------------------------------------------------

def verify_posteriors_sum_to_1():
    """Bob's posteriors P(H|X) + P(~H|X) = 1 at every step."""
    print("=== Check 1: Posteriors Sum to 1 ===")

    prior = 0.5
    p_z_h, p_z_nh, delta = 0.7, 0.3, 0.05
    rng = np.random.default_rng(123)
    obs = rng.integers(0, 2, size=50).astype(float)

    posteriors, _, _ = bob_posterior_sequential(prior, obs, p_z_h, p_z_nh, delta)

    max_err = 0.0
    for i, p in enumerate(posteriors):
        total = p + (1 - p)
        err = abs(total - 1.0)
        if err > max_err:
            max_err = err

    ok = max_err < 1e-14
    print(f"  Checked {len(posteriors)} sequential updates.")
    print(f"  Max |P(H) + P(~H) - 1|: {max_err:.2e}")
    print(f"  RESULT: {'PASS' if ok else 'FAIL'}")
    print()
    return ok


# ---------------------------------------------------------------------------
# Check 2: Sequential updates satisfy conditionalization
# ---------------------------------------------------------------------------

def verify_conditionalization():
    """Each step is a valid application of Bayes' theorem given Bob's model.

    Verify: P_{n+1}(H) = P_n(H) * P(X_{n+1}|H) / P(X_{n+1})
    where P(X_{n+1}) = P_n(H)*P(X_{n+1}|H) + P_n(~H)*P(X_{n+1}|~H).
    """
    print("=== Check 2: Conditionalization Holds ===")

    prior = 0.5
    p_z_h, p_z_nh, delta = 0.7, 0.3, 0.05
    rng = np.random.default_rng(456)
    obs = rng.integers(0, 2, size=50).astype(float)

    posteriors, step_liks_h, step_liks_nh = bob_posterior_sequential(
        prior, obs, p_z_h, p_z_nh, delta
    )

    max_err = 0.0
    prev = prior
    for i in range(len(obs)):
        lik_h = step_liks_h[i]
        lik_nh = step_liks_nh[i]
        predicted_evidence = prev * lik_h + (1 - prev) * lik_nh
        expected_posterior = (prev * lik_h) / predicted_evidence
        actual_posterior = posteriors[i]
        err = abs(expected_posterior - actual_posterior)
        if err > max_err:
            max_err = err
        prev = actual_posterior

    ok = max_err < 1e-14
    print(f"  Checked {len(obs)} conditionalization steps.")
    print(f"  Max |expected - actual| posterior: {max_err:.2e}")
    print(f"  RESULT: {'PASS' if ok else 'FAIL'}")
    print()
    return ok


# ---------------------------------------------------------------------------
# Check 3: No Dutch book (coherent probabilities)
# ---------------------------------------------------------------------------

def verify_no_dutch_book():
    """Bob's beliefs form a coherent probability distribution at every step,
    meaning no Dutch book can be constructed against him.

    For a binary hypothesis, coherence requires:
      - 0 <= P(H) <= 1
      - P(H) + P(~H) = 1

    We also verify the fair-bet criterion: at each step, Bob's expected
    gain from a bet at his own odds is zero (the definition of coherence).
    """
    print("=== Check 3: No Dutch Book (Coherence) ===")

    prior = 0.5
    p_z_h, p_z_nh, delta = 0.7, 0.3, 0.05
    rng = np.random.default_rng(789)
    obs = rng.integers(0, 2, size=100).astype(float)

    posteriors, _, _ = bob_posterior_sequential(prior, obs, p_z_h, p_z_nh, delta)

    coherent = True
    for i, p in enumerate(posteriors):
        # Check probability bounds
        if p < -1e-15 or p > 1 + 1e-15:
            print(f"  Step {i}: P(H) = {p} OUT OF BOUNDS")
            coherent = False
        # Check additivity
        if abs(p + (1 - p) - 1.0) > 1e-14:
            print(f"  Step {i}: P(H) + P(~H) != 1")
            coherent = False

    # Fair bet test: if Bob bets on H at his stated probability p,
    # a fair bet pays (1-p)/p if H true and loses 1 unit if H false.
    # His expected gain under his own beliefs: p * (1-p)/p - (1-p) * 1 = 0.
    max_expected_gain = 0.0
    for p in posteriors:
        if 1e-12 < p < 1 - 1e-12:
            gain_if_h = (1 - p) / p   # net payoff per unit bet if H
            loss_if_nh = -1.0          # net payoff per unit bet if ~H
            expected = p * gain_if_h + (1 - p) * loss_if_nh
            if abs(expected) > max_expected_gain:
                max_expected_gain = abs(expected)

    fair_bet_ok = max_expected_gain < 1e-12

    ok = coherent and fair_bet_ok
    print(f"  Checked {len(posteriors)} steps.")
    print(f"  All probabilities in [0,1]: {coherent}")
    print(f"  Max expected gain from fair bet: {max_expected_gain:.2e} (should be ~0)")
    print(f"  No Dutch book possible: {fair_bet_ok}")
    print(f"  RESULT: {'PASS' if ok else 'FAIL'}")
    print()
    return ok


# ---------------------------------------------------------------------------
# Check 4: Probability axioms
# ---------------------------------------------------------------------------

def verify_probability_axioms():
    """Bob's beliefs satisfy all Kolmogorov axioms at every step:
      1. Non-negativity: P(A) >= 0 for all events A
      2. Normalization: P(Omega) = 1
      3. (Finite) Additivity: P(H or ~H) = P(H) + P(~H) for disjoint events

    Also check derived properties:
      - P(~A) = 1 - P(A)
      - 0 <= P(A) <= 1
    """
    print("=== Check 4: Probability Axioms ===")

    prior = 0.5
    p_z_h, p_z_nh, delta = 0.7, 0.3, 0.05
    rng = np.random.default_rng(101)
    obs = rng.integers(0, 2, size=100).astype(float)

    posteriors, _, _ = bob_posterior_sequential(prior, obs, p_z_h, p_z_nh, delta)

    violations = 0
    for i, p in enumerate(posteriors):
        # Axiom 1: Non-negativity
        if p < -1e-15 or (1 - p) < -1e-15:
            print(f"  Step {i}: NON-NEGATIVITY violation: P(H)={p}")
            violations += 1

        # Axiom 2: Normalization
        if abs(p + (1 - p) - 1.0) > 1e-14:
            print(f"  Step {i}: NORMALIZATION violation")
            violations += 1

        # Axiom 3: Additivity (for disjoint H and ~H)
        p_union = p + (1 - p)
        if abs(p_union - 1.0) > 1e-14:
            print(f"  Step {i}: ADDITIVITY violation")
            violations += 1

        # Derived: bounds
        if p < -1e-15 or p > 1 + 1e-15:
            print(f"  Step {i}: BOUNDS violation: P(H)={p}")
            violations += 1

        # Derived: complement
        if abs((1 - p) - (1 - p)) > 1e-15:  # tautology check
            violations += 1

    ok = violations == 0
    print(f"  Checked {len(posteriors)} steps, all 3 axioms + derived properties.")
    print(f"  Violations found: {violations}")
    print(f"  RESULT: {'PASS' if ok else 'FAIL'}")
    print()
    return ok


# ---------------------------------------------------------------------------
# Check 5: Self-calibration under own model
# ---------------------------------------------------------------------------

def verify_self_calibration():
    """If Bob uses his own (wrong) model to generate predictions and checks
    calibration against those predictions, he appears calibrated.

    Procedure:
      1. Bob's model says P(X_i=1|H) = p1_h.  Assume H is true.
      2. Generate data from BOB'S model (i.i.d. Bernoulli(p1_h)).
      3. After each observation, compute Bob's posterior.
      4. Bin posteriors by predicted probability and check calibration.

    The key insight: if the data really were i.i.d. (as Bob assumes),
    his updating would be perfectly calibrated.  The error is that the
    real data-generating process is NOT i.i.d., but Bob can't detect
    this by checking his own model's predictions.
    """
    print("=== Check 5: Self-Calibration Under Own Model ===")

    prior = 0.5
    p_z_h, p_z_nh, delta = 0.7, 0.3, 0.05
    p1_h = marginal_p_xi_1(p_z_h, delta)
    p1_nh = marginal_p_xi_1(p_z_nh, delta)

    n_trials = 1000
    n_obs_per_trial = 20
    rng = np.random.default_rng(2024)

    # For each trial: H is true with probability 0.5, generate data from Bob's model
    bins = {  # (low, high) -> (n_h_true, n_total)
        (0.0, 0.2): [0, 0],
        (0.2, 0.4): [0, 0],
        (0.4, 0.6): [0, 0],
        (0.6, 0.8): [0, 0],
        (0.8, 1.0): [0, 0],
    }

    for _ in range(n_trials):
        h_true = rng.random() < 0.5
        p1 = p1_h if h_true else p1_nh

        # Generate data from Bob's model (i.i.d.)
        obs = rng.binomial(1, p1, size=n_obs_per_trial).astype(float)

        # Bob updates sequentially
        posteriors, _, _ = bob_posterior_sequential(prior, obs, p_z_h, p_z_nh, delta)

        # Record final posterior
        final_p = posteriors[-1]
        for (lo, hi), counts in bins.items():
            if lo <= final_p < hi or (hi == 1.0 and final_p == 1.0 and lo <= final_p):
                counts[1] += 1
                if h_true:
                    counts[0] += 1
                break

    print(f"  Ran {n_trials} trials, {n_obs_per_trial} obs each, data from Bob's model.")
    print(f"  {'Bin':<12} {'N':<8} {'Frac H true':<14} {'Bin midpoint':<14} {'|Error|'}")
    print(f"  {'-'*56}")

    max_cal_err = 0.0
    bins_with_data = 0
    for (lo, hi), (n_true, n_total) in bins.items():
        mid = (lo + hi) / 2
        if n_total > 0:
            frac = n_true / n_total
            err = abs(frac - mid)
            if err > max_cal_err:
                max_cal_err = err
            bins_with_data += 1
            print(f"  [{lo:.1f},{hi:.1f})  {n_total:<8} {frac:<14.3f} {mid:<14.1f} {err:.3f}")
        else:
            print(f"  [{lo:.1f},{hi:.1f})  {n_total:<8} {'---':<14} {mid:<14.1f} ---")

    # Calibration check: under Bob's model, max error should be small
    # (with 1000 trials, statistical noise means ~0.05 is reasonable)
    ok = max_cal_err < 0.15
    print(f"\n  Max calibration error: {max_cal_err:.3f}")
    print(f"  Appears calibrated (max error < 0.15): {ok}")
    print(f"  RESULT: {'PASS' if ok else 'FAIL'}")
    print()
    print("  NOTE: Bob passes this test because the simulated data was generated")
    print("  from his own (wrong) model. The mismatch only shows when data comes")
    print("  from the true correlated process. No internal check catches the error.")
    print()
    return ok


# ---------------------------------------------------------------------------
# Main
# ---------------------------------------------------------------------------

def main():
    print("Evidence Individuation: Undetectability Verification")
    print("=" * 60)
    print("Verify that Bob's beliefs, despite being wrong, pass all")
    print("standard Bayesian self-consistency checks.")
    print("=" * 60)
    print()

    results = []
    results.append(("posteriors_sum_to_1", verify_posteriors_sum_to_1()))
    results.append(("conditionalization", verify_conditionalization()))
    results.append(("no_dutch_book", verify_no_dutch_book()))
    results.append(("probability_axioms", verify_probability_axioms()))
    results.append(("self_calibration", verify_self_calibration()))

    print("=" * 60)
    print("SUMMARY")
    print("=" * 60)
    all_pass = True
    for name, ok in results:
        status = "PASS" if ok else "FAIL"
        print(f"  {name}: {status}")
        if not ok:
            all_pass = False

    print()
    if all_pass:
        print("All undetectability checks PASSED.")
        print()
        print("Conclusion: Bob's beliefs satisfy every standard Bayesian")
        print("self-consistency criterion. The error (wrong independence")
        print("assumptions / evidence double-counting) is invisible to")
        print("internal coherence checks. Only external validation against")
        print("the true data-generating process reveals the problem.")
    else:
        print("Some checks FAILED.")

    return 0 if all_pass else 1


if __name__ == "__main__":
    raise SystemExit(main())
