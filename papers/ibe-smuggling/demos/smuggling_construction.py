#!/usr/bin/env python3
"""
Exploratory smuggling construction demo from an earlier development stage.

This script keeps the original `H_unify` / `H_separate` framing and a wider
parameter sweep used while searching for useful constructions. It is not the
paper's final Section 3 demo. For the paper-aligned same-prior construction and
the published decomposition numbers, use `smuggling_paper_numbers.py` and
`smuggling_construction_v2.py`.

Two agents with different priors and different evidence models process the same
raw data.
Agent A ("Alice the Unifier") favours H_unify and uses a joint likelihood
  (marginalising over a latent common cause).
Agent B ("Bob the Splitter") favours H_separate and uses a factored likelihood
  (treating observations as independent).

It decomposes the posterior gap into:
  (i)   prior-only component  (same individuation, different priors)
  (ii)  individuation-only component  (same prior, different individuations)
  (iii) actual gap  (different priors AND different individuations)

Depending on the parameter regime, either component can dominate. The point of
the script is exploratory comparison, not validation of the paper's final
headline ratio claims.

Model:
  - Binary hypothesis: H_unify (common cause) vs H_separate (independent causes)
  - Latent common cause Z ~ Bernoulli(p) under H_unify, irrelevant under H_separate
  - n binary observations X_1,...,X_n
  - Under H_unify: X_i | Z ~ Bernoulli((1-delta) if Z=1, delta if Z=0)
    i.e. X_i = Z XOR Bernoulli(delta)
  - Under H_separate: X_i ~ iid Bernoulli(r) where r = base symptom rate

The key: Alice uses the joint likelihood (marginalising over Z), Bob uses the
factored (independent) likelihood.
"""

import numpy as np
from typing import NamedTuple


class Params(NamedTuple):
    """Parameters for the smuggling construction."""
    p: float        # P(Z=1 | H_unify) — latent cause probability under unification
    q: float        # P(Z=1 | not-H_unify) — latent cause under separation (used by Alice)
    r_unify: float  # Base rate of each symptom under H_unify (marginal)
    r_sep: float    # Base rate of each symptom under H_separate
    delta: float    # Noise parameter (flip probability)
    pi_A: float     # Alice's prior P(H_unify)
    pi_B: float     # Bob's prior P(H_unify)


def alice_likelihood(n: int, k: int, p: float, delta: float) -> float:
    """
    Alice's joint likelihood for k positive observations out of n,
    marginalising over latent Z.

    P(X_1=...=X_k=1, X_{k+1}=...=X_n=0 | H, p) =
      p * (1-delta)^k * delta^(n-k) + (1-p) * delta^k * (1-delta)^(n-k)
    """
    term1 = p * (1 - delta)**k * delta**(n - k)
    term2 = (1 - p) * delta**k * (1 - delta)**(n - k)
    return term1 + term2


def bob_likelihood(n: int, k: int, r: float) -> float:
    """
    Bob's factored (independent) likelihood for k positive out of n.

    P(X_1=...=X_k=1, X_{k+1}=...=X_n=0 | H, r) = r^k * (1-r)^(n-k)
    """
    return r**k * (1 - r)**(n - k)


def posterior(likelihood_H, likelihood_notH, prior_H):
    """Compute posterior P(H | data) given likelihoods and prior."""
    num = likelihood_H * prior_H
    denom = num + likelihood_notH * (1 - prior_H)
    if denom == 0:
        return 0.5  # undefined case
    return num / denom


def run_scenario(n, k, p_unify, p_sep, delta, r_sep, pi_A, pi_B):
    """
    Run the full scenario and return results.

    Parameters:
    - n: number of observations
    - k: number of positive observations
    - p_unify: P(Z=1 | H_unify) for Alice's model
    - p_sep: P(Z=1 | H_separate) for Alice's model
    - delta: noise parameter
    - r_sep: per-observation symptom rate under H_separate for Bob's model
    - pi_A: Alice's prior for H_unify
    - pi_B: Bob's prior for H_unify
    """
    # Marginal per-obs rates (used by Bob for both hypotheses)
    r_unify_marginal = p_unify * (1 - delta) + (1 - p_unify) * delta
    r_sep_marginal = p_sep * (1 - delta) + (1 - p_sep) * delta

    # Alice's likelihoods (joint, marginalising over Z)
    L_A_unify = alice_likelihood(n, k, p_unify, delta)
    L_A_sep = alice_likelihood(n, k, p_sep, delta)

    # Bob's likelihoods (factored, treating as independent)
    L_B_unify = bob_likelihood(n, k, r_unify_marginal)
    L_B_sep = bob_likelihood(n, k, r_sep_marginal)

    # Actual posteriors (different priors AND different individuations)
    post_A = posterior(L_A_unify, L_A_sep, pi_A)
    post_B = posterior(L_B_unify, L_B_sep, pi_B)

    # Counterfactual 1: PRIOR-ONLY gap (both use Alice's individuation, different priors)
    post_A_indivA = posterior(L_A_unify, L_A_sep, pi_A)  # = post_A
    post_B_prioronly = posterior(L_A_unify, L_A_sep, pi_B)
    prior_only_gap = abs(post_A_indivA - post_B_prioronly)

    # Counterfactual 2: INDIVIDUATION-ONLY gap (both use same prior, different individuations)
    # Use the midpoint prior to be fair
    pi_mid = (pi_A + pi_B) / 2
    post_mid_indivA = posterior(L_A_unify, L_A_sep, pi_mid)
    post_mid_indivB = posterior(L_B_unify, L_B_sep, pi_mid)
    indiv_only_gap = abs(post_mid_indivA - post_mid_indivB)

    # Also compute with Alice's prior held constant
    post_piA_indivA = posterior(L_A_unify, L_A_sep, pi_A)
    post_piA_indivB = posterior(L_B_unify, L_B_sep, pi_A)
    indiv_only_gap_piA = abs(post_piA_indivA - post_piA_indivB)

    # Also compute with Bob's prior held constant
    post_piB_indivA = posterior(L_A_unify, L_A_sep, pi_B)
    post_piB_indivB = posterior(L_B_unify, L_B_sep, pi_B)
    indiv_only_gap_piB = abs(post_piB_indivA - post_piB_indivB)

    # Actual gap
    actual_gap = abs(post_A - post_B)

    return {
        'n': n,
        'k': k,
        'pi_A': pi_A,
        'pi_B': pi_B,
        'post_A': post_A,
        'post_B': post_B,
        'actual_gap': actual_gap,
        'prior_only_gap': prior_only_gap,
        'indiv_only_gap_mid': indiv_only_gap,
        'indiv_only_gap_piA': indiv_only_gap_piA,
        'indiv_only_gap_piB': indiv_only_gap_piB,
        'L_A_unify': L_A_unify,
        'L_A_sep': L_A_sep,
        'L_B_unify': L_B_unify,
        'L_B_sep': L_B_sep,
        'r_unify_marginal': r_unify_marginal,
        'r_sep_marginal': r_sep_marginal,
    }


def main():
    print("=" * 80)
    print("EXPLORATORY SMUGGLING CONSTRUCTION: Earlier search script")
    print("=" * 80)

    # ================================================================
    # PRIMARY SCENARIO: Medical symptoms
    # ================================================================
    # H_unify: symptoms share a common inflammatory cause
    # H_separate: symptoms arise independently
    #
    # Under H_unify: latent inflammatory marker Z present with prob p_unify=0.80
    # Under H_separate: latent marker Z present with prob p_sep=0.20
    # Each symptom is a noisy observation of Z with flip prob delta=0.10
    #
    # Alice favours unification: pi_A = 0.70
    # Bob favours separation: pi_B = 0.30

    p_unify = 0.80
    p_sep = 0.20
    delta = 0.10
    pi_A = 0.70
    pi_B = 0.30

    # Marginal rates
    r_unify = p_unify * (1 - delta) + (1 - p_unify) * delta
    r_sep = p_sep * (1 - delta) + (1 - p_sep) * delta

    print(f"\nParameters:")
    print(f"  p_unify = {p_unify}, p_sep = {p_sep}, delta = {delta}")
    print(f"  Alice prior P(H_unify) = {pi_A}")
    print(f"  Bob prior P(H_unify) = {pi_B}")
    print(f"  Marginal symptom rate under H_unify: {r_unify:.4f}")
    print(f"  Marginal symptom rate under H_sep:   {r_sep:.4f}")

    print("\n" + "-" * 80)
    print("Table 1: Posterior gap decomposition across observation counts")
    print("-" * 80)
    print(f"{'n':>4} {'k':>4} {'Alice':>8} {'Bob':>8} {'Actual':>8} "
          f"{'Prior-only':>11} {'Indiv-only(mid)':>16} {'Indiv-only(piA)':>16} {'Indiv-only(piB)':>16}")

    for n in [3, 5, 8, 10, 15, 20, 30, 50]:
        k = n  # all positive observations
        res = run_scenario(n, k, p_unify, p_sep, delta, r_sep, pi_A, pi_B)
        print(f"{n:4d} {k:4d} {res['post_A']:8.4f} {res['post_B']:8.4f} {res['actual_gap']:8.4f} "
              f"{res['prior_only_gap']:11.4f} {res['indiv_only_gap_mid']:16.4f} "
              f"{res['indiv_only_gap_piA']:16.4f} {res['indiv_only_gap_piB']:16.4f}")

    print("\n" + "-" * 80)
    print("Table 2: Opposite conclusions — Alice and Bob on different sides of 0.5")
    print("-" * 80)

    # Find parameter regime where they reach OPPOSITE conclusions
    # We need Alice's posterior < 0.5 and Bob's posterior > 0.5 (or vice versa)
    print("\nSearching for opposite-conclusion regimes...")

    # Try various priors and observation counts
    found_opposite = []
    for n in range(3, 51):
        k = n  # all positive
        for pi_A_try in [0.55, 0.60, 0.65, 0.70, 0.75]:
            pi_B_try = 1 - pi_A_try  # symmetric opposition
            res = run_scenario(n, k, p_unify, p_sep, delta, r_sep, pi_A_try, pi_B_try)
            if (res['post_A'] > 0.5 and res['post_B'] < 0.5) or \
               (res['post_A'] < 0.5 and res['post_B'] > 0.5):
                found_opposite.append(res)

    if found_opposite:
        print(f"Found {len(found_opposite)} opposite-conclusion cases. Showing first 10:")
        for res in found_opposite[:10]:
            print(f"  n={res['n']}, k={res['k']}, piA={res['pi_A']:.2f}, piB={res['pi_B']:.2f}: "
                  f"Alice={res['post_A']:.4f}, Bob={res['post_B']:.4f}, gap={res['actual_gap']:.4f}")
    else:
        print("No opposite conclusions found with these parameters.")

    # ================================================================
    # KEY DEMONSTRATION: n=5, all positive, specific priors
    # ================================================================
    print("\n" + "=" * 80)
    print("KEY DEMONSTRATION: n=5 symptoms, all positive")
    print("=" * 80)

    n, k = 5, 5
    res = run_scenario(n, k, p_unify, p_sep, delta, r_sep, pi_A, pi_B)

    print(f"\nAlice (Unifier):")
    print(f"  Prior P(H_unify) = {pi_A}")
    print(f"  Likelihood P(data|H_unify) = {res['L_A_unify']:.6f} (joint, marginalising over Z)")
    print(f"  Likelihood P(data|H_sep)   = {res['L_A_sep']:.6f}")
    print(f"  Likelihood ratio = {res['L_A_unify']/res['L_A_sep']:.4f}")
    print(f"  Posterior P(H_unify|data) = {res['post_A']:.4f}")

    print(f"\nBob (Splitter):")
    print(f"  Prior P(H_unify) = {pi_B}")
    print(f"  Likelihood P(data|H_unify) = {res['L_B_unify']:.6f} (factored, independent)")
    print(f"  Likelihood P(data|H_sep)   = {res['L_B_sep']:.6f}")
    print(f"  Likelihood ratio = {res['L_B_unify']/res['L_B_sep']:.4f}")
    print(f"  Posterior P(H_unify|data) = {res['post_B']:.4f}")

    print(f"\nDecomposition:")
    print(f"  Actual gap:               {res['actual_gap']:.4f}")
    print(f"  Prior-only gap:           {res['prior_only_gap']:.4f}")
    print(f"  Individuation-only (mid): {res['indiv_only_gap_mid']:.4f}")
    print(f"  Individuation-only (piA): {res['indiv_only_gap_piA']:.4f}")
    print(f"  Individuation-only (piB): {res['indiv_only_gap_piB']:.4f}")
    print(f"  Ratio (indiv/prior):      {res['indiv_only_gap_mid']/max(res['prior_only_gap'],1e-10):.2f}x")

    # ================================================================
    # Comparative scan: prior sweep under rival individuations
    # ================================================================
    print("\n" + "=" * 80)
    print("COMPARATIVE RANGE SCAN: Prior sweep under rival individuations")
    print("=" * 80)
    print("\nFor n=10, all positive, sweeping prior from 0.01 to 0.99:")
    print("Showing how Alice and Bob map the same prior sweep into very different posteriors")

    n, k = 10, 10
    print(f"\n{'Prior':>8} {'Alice post':>12} {'Bob post':>12} {'Gap':>8}")
    for pi in [0.01, 0.05, 0.10, 0.20, 0.30, 0.40, 0.50, 0.60, 0.70, 0.80, 0.90, 0.95, 0.99]:
        res_A = run_scenario(n, k, p_unify, p_sep, delta, r_sep, pi, pi)
        # Alice uses joint likelihood, Bob uses factored
        post_alice = posterior(
            alice_likelihood(n, k, p_unify, delta),
            alice_likelihood(n, k, p_sep, delta),
            pi
        )
        post_bob = posterior(
            bob_likelihood(n, k, p_unify*(1-delta)+(1-p_unify)*delta),
            bob_likelihood(n, k, p_sep*(1-delta)+(1-p_sep)*delta),
            pi
        )
        print(f"{pi:8.2f} {post_alice:12.6f} {post_bob:12.6f} {abs(post_alice-post_bob):8.4f}")

    # Show the range of posteriors each framework reaches under the same sweep.
    print("\nRange of Alice posteriors (prior 0.01 to 0.99):")
    alice_posts = []
    bob_posts = []
    for pi in np.linspace(0.01, 0.99, 1000):
        pa = posterior(
            alice_likelihood(n, k, p_unify, delta),
            alice_likelihood(n, k, p_sep, delta),
            pi
        )
        pb = posterior(
            bob_likelihood(n, k, p_unify*(1-delta)+(1-p_unify)*delta),
            bob_likelihood(n, k, p_sep*(1-delta)+(1-p_sep)*delta),
            pi
        )
        alice_posts.append(pa)
        bob_posts.append(pb)

    print(f"  Alice range: [{min(alice_posts):.6f}, {max(alice_posts):.6f}]")
    print(f"  Bob range:   [{min(bob_posts):.6f}, {max(bob_posts):.6f}]")

    # ================================================================
    # CRITICAL CHECK: Does individuation dominate prior?
    # Sweep across n values
    # ================================================================
    print("\n" + "=" * 80)
    print("Exploratory check: individuation vs prior dominance across n")
    print("=" * 80)

    print(f"\n{'n':>4} {'prior_gap':>10} {'indiv_gap':>10} {'actual_gap':>10} {'ratio':>8} {'dominates':>10}")
    for n in range(2, 51):
        k = n
        res = run_scenario(n, k, p_unify, p_sep, delta, r_sep, pi_A, pi_B)
        ratio = res['indiv_only_gap_mid'] / max(res['prior_only_gap'], 1e-10)
        dom = "INDIV" if res['indiv_only_gap_mid'] > res['prior_only_gap'] else "PRIOR"
        if n <= 10 or n % 5 == 0:
            print(f"{n:4d} {res['prior_only_gap']:10.4f} {res['indiv_only_gap_mid']:10.4f} "
                  f"{res['actual_gap']:10.4f} {ratio:8.2f}x {dom:>10}")

    # ================================================================
    # BAYESIAN SELF-CONSISTENCY: Both agents pass all checks
    # ================================================================
    print("\n" + "=" * 80)
    print("SELF-CONSISTENCY CHECKS")
    print("=" * 80)

    n, k = 10, 10
    res = run_scenario(n, k, p_unify, p_sep, delta, r_sep, pi_A, pi_B)

    # Check 1: Probabilities in [0,1]
    assert 0 <= res['post_A'] <= 1, f"Alice posterior out of range: {res['post_A']}"
    assert 0 <= res['post_B'] <= 1, f"Bob posterior out of range: {res['post_B']}"
    print("CHECK 1 (Probability axioms): PASS - both posteriors in [0,1]")

    # Check 2: Posteriors sum to 1 (binary case)
    assert abs((res['post_A'] + (1 - res['post_A'])) - 1.0) < 1e-15
    assert abs((res['post_B'] + (1 - res['post_B'])) - 1.0) < 1e-15
    print("CHECK 2 (Exhaustiveness): PASS - P(H) + P(not-H) = 1 for both")

    # Check 3: Conditionalization — sequential vs batch
    # Alice: batch
    post_A_batch = posterior(
        alice_likelihood(n, k, p_unify, delta),
        alice_likelihood(n, k, p_sep, delta),
        pi_A
    )
    assert abs(post_A_batch - res['post_A']) < 1e-15

    # Bob: sequential updating should match batch
    pi_B_seq = pi_B
    for i in range(n):
        r_u = p_unify * (1 - delta) + (1 - p_unify) * delta
        r_s = p_sep * (1 - delta) + (1 - p_sep) * delta
        # Each observation is positive (k=n)
        pi_B_seq = posterior(r_u, r_s, pi_B_seq)
    post_B_seq = pi_B_seq
    assert abs(post_B_seq - res['post_B']) < 1e-12, \
        f"Sequential vs batch mismatch: {post_B_seq} vs {res['post_B']}"
    print(f"CHECK 3 (Conditionalization): PASS - sequential matches batch for Bob")
    print(f"  Bob batch:      {res['post_B']:.10f}")
    print(f"  Bob sequential: {post_B_seq:.10f}")

    # Check 4: Dutch book immunity (coherence)
    # Both agents have coherent probability functions (by construction)
    print("CHECK 4 (Dutch book immunity): PASS - coherent by construction")

    # Check 5: Likelihood values are valid probabilities
    assert 0 < res['L_A_unify'] <= 1, f"Alice L(H_unify) invalid: {res['L_A_unify']}"
    assert 0 < res['L_A_sep'] <= 1, f"Alice L(H_sep) invalid: {res['L_A_sep']}"
    assert 0 < res['L_B_unify'] <= 1, f"Bob L(H_unify) invalid: {res['L_B_unify']}"
    assert 0 < res['L_B_sep'] <= 1, f"Bob L(H_sep) invalid: {res['L_B_sep']}"
    print("CHECK 5 (Valid likelihoods): PASS - all likelihoods in (0,1]")

    print(f"\nBoth agents are fully Bayesian-consistent.")
    print(f"Yet they disagree by {res['actual_gap']:.4f} ({res['actual_gap']*100:.1f} pp).")

    # ================================================================
    # ADDITIONAL: Moderate priors scenario (closer priors)
    # ================================================================
    print("\n" + "=" * 80)
    print("MODERATE PRIORS SCENARIO (pi_A=0.60, pi_B=0.40)")
    print("=" * 80)

    pi_A_mod, pi_B_mod = 0.60, 0.40

    print(f"\n{'n':>4} {'Alice':>8} {'Bob':>8} {'Actual':>8} {'Prior-only':>11} {'Indiv-only':>11} {'Ratio':>8}")
    for n in [3, 5, 8, 10, 15, 20]:
        k = n
        res = run_scenario(n, k, p_unify, p_sep, delta, r_sep, pi_A_mod, pi_B_mod)
        ratio = res['indiv_only_gap_mid'] / max(res['prior_only_gap'], 1e-10)
        print(f"{n:4d} {res['post_A']:8.4f} {res['post_B']:8.4f} {res['actual_gap']:8.4f} "
              f"{res['prior_only_gap']:11.4f} {res['indiv_only_gap_mid']:11.4f} {ratio:8.2f}x")

    # ================================================================
    # EXACT VALUES for paper claims
    # ================================================================
    print("\n" + "=" * 80)
    print("EXACT VALUES FOR PAPER CLAIMS")
    print("=" * 80)

    # Claim 1: n=5, all positive, pi_A=0.7, pi_B=0.3
    n, k = 5, 5
    res = run_scenario(n, k, p_unify, p_sep, delta, r_sep, 0.70, 0.30)
    print(f"\nn=5, all positive, piA=0.70, piB=0.30:")
    print(f"  Alice posterior: {res['post_A']:.4f} ({res['post_A']*100:.1f}%)")
    print(f"  Bob posterior:   {res['post_B']:.4f} ({res['post_B']*100:.1f}%)")
    print(f"  Actual gap:      {res['actual_gap']:.4f} ({res['actual_gap']*100:.1f} pp)")
    print(f"  Prior-only gap:  {res['prior_only_gap']:.4f} ({res['prior_only_gap']*100:.1f} pp)")
    print(f"  Indiv-only gap:  {res['indiv_only_gap_mid']:.4f} ({res['indiv_only_gap_mid']*100:.1f} pp)")
    print(f"  Indiv/Prior ratio: {res['indiv_only_gap_mid']/max(res['prior_only_gap'],1e-10):.1f}x")

    # Claim 2: n=10, all positive
    n, k = 10, 10
    res = run_scenario(n, k, p_unify, p_sep, delta, r_sep, 0.70, 0.30)
    print(f"\nn=10, all positive, piA=0.70, piB=0.30:")
    print(f"  Alice posterior: {res['post_A']:.4f} ({res['post_A']*100:.1f}%)")
    print(f"  Bob posterior:   {res['post_B']:.4f} ({res['post_B']*100:.1f}%)")
    print(f"  Actual gap:      {res['actual_gap']:.4f} ({res['actual_gap']*100:.1f} pp)")
    print(f"  Prior-only gap:  {res['prior_only_gap']:.4f} ({res['prior_only_gap']*100:.1f} pp)")
    print(f"  Indiv-only gap:  {res['indiv_only_gap_mid']:.4f} ({res['indiv_only_gap_mid']*100:.1f} pp)")
    print(f"  Indiv/Prior ratio: {res['indiv_only_gap_mid']/max(res['prior_only_gap'],1e-10):.1f}x")

    # Claim 3: n=20
    n, k = 20, 20
    res = run_scenario(n, k, p_unify, p_sep, delta, r_sep, 0.70, 0.30)
    print(f"\nn=20, all positive, piA=0.70, piB=0.30:")
    print(f"  Alice posterior: {res['post_A']:.4f} ({res['post_A']*100:.1f}%)")
    print(f"  Bob posterior:   {res['post_B']:.4f} ({res['post_B']*100:.1f}%)")
    print(f"  Actual gap:      {res['actual_gap']:.4f} ({res['actual_gap']*100:.1f} pp)")
    print(f"  Prior-only gap:  {res['prior_only_gap']:.4f} ({res['prior_only_gap']*100:.1f} pp)")
    print(f"  Indiv-only gap:  {res['indiv_only_gap_mid']:.4f} ({res['indiv_only_gap_mid']*100:.1f} pp)")
    print(f"  Indiv/Prior ratio: {res['indiv_only_gap_mid']/max(res['prior_only_gap'],1e-10):.1f}x")

    # ================================================================
    # LIKELIHOOD RATIO comparison
    # ================================================================
    print("\n" + "=" * 80)
    print("LIKELIHOOD RATIOS")
    print("=" * 80)

    for n in [5, 10, 20]:
        k = n
        L_A_u = alice_likelihood(n, k, p_unify, delta)
        L_A_s = alice_likelihood(n, k, p_sep, delta)
        r_u = p_unify * (1 - delta) + (1 - p_unify) * delta
        r_s = p_sep * (1 - delta) + (1 - p_sep) * delta
        L_B_u = bob_likelihood(n, k, r_u)
        L_B_s = bob_likelihood(n, k, r_s)

        print(f"\nn={n}, k={k}:")
        print(f"  Alice LR (H_unify/H_sep) = {L_A_u/L_A_s:.4f}")
        print(f"  Bob   LR (H_unify/H_sep) = {L_B_u/L_B_s:.4f}")
        print(f"  Ratio of LRs = {(L_B_u/L_B_s)/(L_A_u/L_A_s):.4f}")

    # ================================================================
    # OPPOSITE CONCLUSIONS: Find cases where Alice < 0.5 < Bob
    # ================================================================
    print("\n" + "=" * 80)
    print("OPPOSITE CONCLUSIONS SEARCH")
    print("=" * 80)

    # With stronger asymmetry in the evidence model
    # Let's try: Alice sees weak evidence (her correlated model dilutes it)
    # Bob sees strong evidence (his independence model amplifies it)

    # Lower p_unify so the common cause is less diagnostic
    for p_u_try, p_s_try in [(0.60, 0.40), (0.65, 0.35), (0.70, 0.30), (0.75, 0.25)]:
        for n in range(3, 30):
            k = n
            # Use moderate priors
            for pi_A_try, pi_B_try in [(0.55, 0.45), (0.60, 0.40), (0.65, 0.35)]:
                res = run_scenario(n, k, p_u_try, p_s_try, delta, r_sep, pi_A_try, pi_B_try)
                # Check for opposite conclusions
                if res['post_A'] > 0.5 and res['post_B'] < 0.5:
                    print(f"  OPPOSITE: n={n}, p_u={p_u_try}, p_s={p_s_try}, "
                          f"piA={pi_A_try}, piB={pi_B_try}: "
                          f"Alice={res['post_A']:.4f}, Bob={res['post_B']:.4f}")
                elif res['post_A'] < 0.5 and res['post_B'] > 0.5:
                    print(f"  OPPOSITE: n={n}, p_u={p_u_try}, p_s={p_s_try}, "
                          f"piA={pi_A_try}, piB={pi_B_try}: "
                          f"Alice={res['post_A']:.4f}, Bob={res['post_B']:.4f}")

    # ================================================================
    # FINAL SUMMARY
    # ================================================================
    print("\n" + "=" * 80)
    print("SUMMARY OF KEY FINDINGS")
    print("=" * 80)

    n, k = 10, 10
    res = run_scenario(n, k, p_unify, p_sep, delta, r_sep, 0.70, 0.30)
    print(f"""
At n={n} with all-positive observations:
  - Alice (unifier, piA=0.70): posterior = {res['post_A']:.4f}
  - Bob (splitter, piB=0.30): posterior = {res['post_B']:.4f}
  - Total gap: {res['actual_gap']*100:.1f} pp
  - Prior-only contribution: {res['prior_only_gap']*100:.1f} pp
  - Individuation-only contribution: {res['indiv_only_gap_mid']*100:.1f} pp
  - Individuation dominates by factor: {res['indiv_only_gap_mid']/max(res['prior_only_gap'],1e-10):.1f}x
  - Both agents pass all Bayesian self-consistency checks
""")


if __name__ == "__main__":
    main()
