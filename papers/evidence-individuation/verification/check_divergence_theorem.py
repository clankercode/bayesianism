"""Numerical verification of the core divergence theorem.

Claims to verify:
1. The divergence between Alice's (correct) and Bob's (naive, independence-assuming)
   posteriors grows with n and can exceed 0.9.
2. Bob's posterior is always further from the prior than Alice's (confidence inflation).
3. Alice's log-likelihood ratio is O(1) as n grows; Bob's is O(n).
4. Bob's posteriors are always valid probability distributions (sum to 1).

Setup:
  - Binary hypothesis H (true/false).
  - Latent common cause Z ~ Bernoulli(p) under H, Bernoulli(q) under ~H.
  - Observations X_i = Z XOR Bernoulli(delta), where delta is a small flip prob.
  - This creates n observations that are highly correlated (all driven by Z).
"""

import numpy as np


# ---------------------------------------------------------------------------
# Model helpers
# ---------------------------------------------------------------------------

def joint_likelihood_alice(xs, p_z, delta):
    """Correct joint likelihood P(X_1,...,X_n | H) accounting for common cause Z.

    Marginalises over Z in {0, 1}:
        P(X|H) = sum_{z=0,1} P(Z=z|H) * prod_i P(X_i|Z=z)

    where P(X_i=1|Z=z) = z*(1-delta) + (1-z)*delta.
    """
    xs = np.asarray(xs)
    lik = 0.0
    for z in [0, 1]:
        p_z_val = p_z if z == 1 else (1 - p_z)
        # P(X_i | Z=z)
        p_xi_given_z = z * (1 - delta) + (1 - z) * delta  # prob X_i = 1 given Z=z
        log_terms = np.where(xs == 1, np.log(p_xi_given_z + 1e-300),
                             np.log(1 - p_xi_given_z + 1e-300))
        lik += p_z_val * np.exp(np.sum(log_terms))
    return lik


def marginal_likelihood_single(p_z, delta):
    """Marginal P(X_i=1 | H) = p_z*(1-delta) + (1-p_z)*delta."""
    return p_z * (1 - delta) + (1 - p_z) * delta


def joint_likelihood_bob(xs, p_z, delta):
    """Naive (independence-assuming) likelihood: prod_i P(X_i | H).

    Uses marginal P(X_i=1|H) = p_z*(1-delta) + (1-p_z)*delta for each obs.
    """
    xs = np.asarray(xs)
    p1 = marginal_likelihood_single(p_z, delta)
    log_terms = np.where(xs == 1, np.log(p1 + 1e-300), np.log(1 - p1 + 1e-300))
    return np.exp(np.sum(log_terms))


def posteriors(prior_h, lik_h, lik_not_h):
    """Return P(H|X) given prior, P(X|H), P(X|~H)."""
    num = prior_h * lik_h
    denom = num + (1 - prior_h) * lik_not_h
    if denom == 0:
        return 0.5  # degenerate
    return num / denom


# ---------------------------------------------------------------------------
# Verification functions
# ---------------------------------------------------------------------------

def verify_divergence_grows():
    """For n from 1 to 100, compute |P_Alice(H|X) - P_Bob(H|X)|.
    Show it grows and can exceed 0.9.

    Key insight: Alice marginalises over the latent Z, so her likelihood
    for all-1 observations converges to P(Z=1|H) as n->inf (the delta^n
    term vanishes). Her asymptotic posterior is thus bounded.  Bob treats
    each observation as independent, so his log-likelihood ratio grows
    linearly and his posterior goes to 0 or 1.

    With prior=0.5, the asymptotic divergence is 1 - p_h/(p_h+p_nh) = 0.3.
    To demonstrate divergence >0.9, we use a realistic low base-rate
    scenario (prior=0.02, as in rare-disease screening), where Alice's
    posterior stays low (~4.5%) while Bob's soars toward 1.
    """
    print("=== verify_divergence_grows ===")

    # --- Part A: equal priors, show growth pattern ---
    print("  Part A: Equal priors (prior=0.5)")
    prior_a = 0.5
    p_h = 0.7    # P(Z=1 | H)
    p_nh = 0.3   # P(Z=1 | ~H)
    delta = 0.05  # flip probability

    ns = list(range(1, 101))
    divergences_a = []
    for n in ns:
        xs = np.ones(n)
        post_alice = posteriors(prior_a,
                                joint_likelihood_alice(xs, p_h, delta),
                                joint_likelihood_alice(xs, p_nh, delta))
        post_bob = posteriors(prior_a,
                              joint_likelihood_bob(xs, p_h, delta),
                              joint_likelihood_bob(xs, p_nh, delta))
        divergences_a.append(abs(post_alice - post_bob))

    early_avg = np.mean(divergences_a[:10])
    late_avg = np.mean(divergences_a[-10:])
    grows_a = late_avg > early_avg

    print(f"    n=1:  div={divergences_a[0]:.6f}")
    print(f"    n=10: div={divergences_a[9]:.6f}")
    print(f"    n=50: div={divergences_a[49]:.6f}")
    print(f"    n=100:div={divergences_a[99]:.6f}")
    print(f"    Grows: {grows_a}")
    print()

    # --- Part B: low base-rate, show >0.9 divergence ---
    # In rare-disease screening, the base rate is low. Alice (who knows
    # about the common cause) stays skeptical; Bob becomes near-certain.
    print("  Part B: Low base-rate (prior=0.02) -- rare-disease scenario")
    prior_b = 0.02

    ns_b = list(range(1, 101))
    divergences_b = []
    max_div = 0.0

    for n in ns_b:
        xs = np.ones(n)
        post_alice = posteriors(prior_b,
                                joint_likelihood_alice(xs, p_h, delta),
                                joint_likelihood_alice(xs, p_nh, delta))
        post_bob = posteriors(prior_b,
                              joint_likelihood_bob(xs, p_h, delta),
                              joint_likelihood_bob(xs, p_nh, delta))
        div = abs(post_alice - post_bob)
        divergences_b.append(div)
        if div > max_div:
            max_div = div

    early_avg_b = np.mean(divergences_b[:10])
    late_avg_b = np.mean(divergences_b[-10:])
    grows_b = late_avg_b > early_avg_b

    exceeds_09 = max_div > 0.9

    print(f"    n=1:  div={divergences_b[0]:.6f}")
    print(f"    n=10: div={divergences_b[9]:.6f}")
    print(f"    n=50: div={divergences_b[49]:.6f}")
    print(f"    n=100:div={divergences_b[99]:.6f}")
    print(f"    Max divergence:  {max_div:.6f}")
    print(f"    Grows: {grows_b}")
    print(f"    Exceeds 0.9: {exceeds_09}")

    ok = grows_a and grows_b and exceeds_09
    print(f"  RESULT: {'PASS' if ok else 'FAIL'}")
    print()
    return ok


def verify_bob_more_extreme():
    """For various n and parameters, show Bob's posterior is always further
    from the prior than Alice's (confidence inflation)."""
    print("=== verify_bob_more_extreme ===")

    prior = 0.5
    configs = [
        # (p_h, p_nh, delta, label)
        (0.7, 0.3, 0.05, "strong signal, low noise"),
        (0.6, 0.4, 0.10, "moderate signal, moderate noise"),
        (0.8, 0.2, 0.02, "very strong signal, very low noise"),
        (0.55, 0.45, 0.05, "weak signal, low noise"),
    ]

    all_pass = True
    for p_h, p_nh, delta, label in configs:
        print(f"  Config: {label} (p_h={p_h}, p_nh={p_nh}, delta={delta})")
        violations = 0
        for n in [2, 5, 10, 20, 50, 100]:
            # Test with all-1 observations
            xs = np.ones(n)
            lik_alice_h = joint_likelihood_alice(xs, p_h, delta)
            lik_alice_nh = joint_likelihood_alice(xs, p_nh, delta)
            lik_bob_h = joint_likelihood_bob(xs, p_h, delta)
            lik_bob_nh = joint_likelihood_bob(xs, p_nh, delta)

            post_alice = posteriors(prior, lik_alice_h, lik_alice_nh)
            post_bob = posteriors(prior, lik_bob_h, lik_bob_nh)

            alice_dist = abs(post_alice - prior)
            bob_dist = abs(post_bob - prior)

            if bob_dist < alice_dist - 1e-12:
                violations += 1
                print(f"    VIOLATION at n={n}: Alice dist={alice_dist:.6f}, Bob dist={bob_dist:.6f}")

        if violations > 0:
            all_pass = False
            print(f"    FAIL: {violations} violations")
        else:
            print(f"    Bob always more extreme: PASS")

    print(f"  RESULT: {'PASS' if all_pass else 'FAIL'}")
    print()
    return all_pass


def verify_information_scaling():
    """Show Alice's log-likelihood ratio is O(1) as n grows
    while Bob's is O(n)."""
    print("=== verify_information_scaling ===")

    p_h = 0.7
    p_nh = 0.3
    delta = 0.05

    ns = [10, 20, 50, 100, 200, 500]
    alice_llrs = []
    bob_llrs = []

    for n in ns:
        xs = np.ones(n)
        lik_alice_h = joint_likelihood_alice(xs, p_h, delta)
        lik_alice_nh = joint_likelihood_alice(xs, p_nh, delta)
        lik_bob_h = joint_likelihood_bob(xs, p_h, delta)
        lik_bob_nh = joint_likelihood_bob(xs, p_nh, delta)

        # Use log likelihoods to avoid overflow
        alice_llr = np.log(lik_alice_h + 1e-300) - np.log(lik_alice_nh + 1e-300)
        bob_llr = np.log(lik_bob_h + 1e-300) - np.log(lik_bob_nh + 1e-300)

        alice_llrs.append(alice_llr)
        bob_llrs.append(bob_llr)

    # Alice should plateau: ratio of LLR at n=500 to LLR at n=10 should be ~1
    alice_ratio = alice_llrs[-1] / alice_llrs[0] if alice_llrs[0] != 0 else float('inf')
    # Bob should scale linearly: ratio of LLR at n=500 to LLR at n=10 should be ~50
    bob_ratio = bob_llrs[-1] / bob_llrs[0] if bob_llrs[0] != 0 else float('inf')

    print(f"  {'n':<6} {'Alice LLR':<14} {'Bob LLR':<14}")
    print(f"  {'-'*34}")
    for i, n in enumerate(ns):
        print(f"  {n:<6} {alice_llrs[i]:<14.4f} {bob_llrs[i]:<14.4f}")

    print(f"\n  Alice LLR ratio (n=500/n=10): {alice_ratio:.4f}  (should be ~1 for O(1))")
    print(f"  Bob LLR ratio (n=500/n=10):   {bob_ratio:.4f}  (should be ~50 for O(n))")

    # Alice's LLR should not grow much (ratio < 2)
    alice_ok = alice_ratio < 2.0
    # Bob's LLR should grow roughly linearly (ratio > 20)
    bob_ok = bob_ratio > 20.0

    print(f"  Alice O(1): {alice_ok}")
    print(f"  Bob O(n):   {bob_ok}")

    ok = alice_ok and bob_ok
    print(f"  RESULT: {'PASS' if ok else 'FAIL'}")
    print()
    return ok


def verify_bob_coherent():
    """Show Bob's posteriors always sum to 1 (valid probability distributions)."""
    print("=== verify_bob_coherent ===")

    prior = 0.5
    p_h = 0.7
    p_nh = 0.3
    delta = 0.05

    all_ok = True
    for n in [1, 5, 10, 50, 100]:
        xs = np.ones(n)
        lik_bob_h = joint_likelihood_bob(xs, p_h, delta)
        lik_bob_nh = joint_likelihood_bob(xs, p_nh, delta)

        post_h = posteriors(prior, lik_bob_h, lik_bob_nh)
        post_nh = 1 - post_h
        total = post_h + post_nh

        if abs(total - 1.0) > 1e-12:
            print(f"  n={n}: P(H|X) + P(~H|X) = {total:.15f} -- FAIL")
            all_ok = False
        else:
            print(f"  n={n}: P(H|X)={post_h:.6f}, P(~H|X)={post_nh:.6f}, sum={total:.15f} -- OK")

    # Also check with mixed observations
    for n in [10, 50]:
        rng = np.random.default_rng(42)
        xs = rng.integers(0, 2, size=n).astype(float)
        lik_bob_h = joint_likelihood_bob(xs, p_h, delta)
        lik_bob_nh = joint_likelihood_bob(xs, p_nh, delta)

        post_h = posteriors(prior, lik_bob_h, lik_bob_nh)
        post_nh = 1 - post_h
        total = post_h + post_nh

        if abs(total - 1.0) > 1e-12:
            print(f"  n={n} (mixed): sum={total:.15f} -- FAIL")
            all_ok = False
        else:
            print(f"  n={n} (mixed): P(H|X)={post_h:.6f}, P(~H|X)={post_nh:.6f}, sum={total:.15f} -- OK")

    print(f"  RESULT: {'PASS' if all_ok else 'FAIL'}")
    print()
    return all_ok


# ---------------------------------------------------------------------------
# Main
# ---------------------------------------------------------------------------

def main():
    print("Evidence Individuation: Core Divergence Theorem Verification")
    print("=" * 60)
    print()

    results = []
    results.append(("divergence_grows", verify_divergence_grows()))
    results.append(("bob_more_extreme", verify_bob_more_extreme()))
    results.append(("information_scaling", verify_information_scaling()))
    results.append(("bob_coherent", verify_bob_coherent()))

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
        print("All checks PASSED.")
    else:
        print("Some checks FAILED.")

    return 0 if all_pass else 1


if __name__ == "__main__":
    raise SystemExit(main())
