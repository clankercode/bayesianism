#!/usr/bin/env python3
"""
Smuggling Construction v2 — Refined scenario for Section 3.

KEY INSIGHT from v1: When both agents reason about the SAME binary hypothesis
(H_unify vs H_separate), the prior gap can dominate because both agents are
answering the same question. The smuggling effect is clearest when the agents
reach opposite conclusions about a DOWNSTREAM question that both care about.

NEW SCENARIO: Two agents reason about a DIAGNOSTIC question.
  - Hypothesis D: patient has disease X (vs not-X)
  - Both agents observe the same n symptoms
  - Alice (unifier) believes the symptoms share a common cause (an inflammatory
    marker), so she models them as correlated observations
  - Bob (splitter) believes the symptoms arise independently, so he models them
    as independent observations
  - The IBE preference (unification vs splitting) enters through the causal model,
    which determines the likelihood function

In this setup, Alice and Bob can agree on the prior P(D) but DISAGREE on the
posterior because their causal models (= their explanatory frameworks) induce
different likelihoods. This isolates the individuation effect from the prior effect.

Then we add the full smuggling construction: when the IBE preference ALSO affects
the prior (as the compatibilist says it should), the two effects compound.
"""

import numpy as np


def alice_joint_likelihood(n, k, p_disease, p_no_disease, delta):
    """
    Alice's joint likelihood with latent common cause Z.

    P(k positives out of n | H) = sum over z of P(Z=z|H) * P(data|Z=z)
    where P(data|Z=z) = C(n,k) * P(X=1|Z=z)^k * P(X=0|Z=z)^(n-k)

    For all-positive (k=n): p * (1-delta)^n + (1-p) * delta^n
    For general k: see below
    """
    from math import comb
    c = comb(n, k)

    # P(X=1|Z=1) = 1-delta, P(X=1|Z=0) = delta
    # P(X=0|Z=1) = delta, P(X=0|Z=0) = 1-delta

    term_z1 = p_disease * ((1 - delta)**k) * (delta**(n - k))
    term_z0 = (1 - p_disease) * (delta**k) * ((1 - delta)**(n - k))

    return c * (term_z1 + term_z0)


def bob_independent_likelihood(n, k, r):
    """
    Bob's factored likelihood treating symptoms as independent.

    P(k positives out of n | H) = C(n,k) * r^k * (1-r)^(n-k)
    """
    from math import comb
    return comb(n, k) * r**k * (1 - r)**(n - k)


def posterior(lh, lh_not, prior):
    """Bayesian posterior."""
    num = lh * prior
    denom = num + lh_not * (1 - prior)
    if denom == 0:
        return 0.5
    return num / denom


def main():
    print("=" * 80)
    print("SMUGGLING CONSTRUCTION v2: Same prior, different individuations")
    print("=" * 80)

    # ================================================================
    # SCENARIO 1: SAME PRIOR — Individuation-only divergence
    # ================================================================
    # Both agents agree on P(Disease) = 0.30 (moderate prior)
    # They observe n symptoms, k of which are positive
    #
    # Under Disease: latent inflammatory marker Z present with prob p=0.85
    # Under No-Disease: marker present with prob q=0.15
    # Each symptom is noisy observation of Z: flip prob delta=0.08
    #
    # Alice sees the correlated structure -> joint likelihood
    # Bob sees independent symptoms -> factored likelihood

    pi = 0.30  # SAME prior for both
    p_disease = 0.85  # P(Z=1 | Disease)
    p_no_disease = 0.15  # P(Z=1 | No Disease)
    delta = 0.08

    # Marginal rates for Bob
    r_disease = p_disease * (1 - delta) + (1 - p_disease) * delta
    r_no_disease = p_no_disease * (1 - delta) + (1 - p_no_disease) * delta

    print(f"\nShared prior P(Disease) = {pi}")
    print(f"p_disease = {p_disease}, p_no_disease = {p_no_disease}, delta = {delta}")
    print(f"Bob's marginal rates: r_disease = {r_disease:.4f}, r_no_disease = {r_no_disease:.4f}")

    print(f"\n{'n':>4} {'k':>4} {'Alice':>10} {'Bob':>10} {'Gap (pp)':>10} {'Same prior?':>12}")
    for n in [3, 5, 8, 10, 15, 20]:
        k = n  # all positive
        L_A_d = alice_joint_likelihood(n, k, p_disease, p_no_disease, delta)  # Wait this is wrong
        # Alice uses DIFFERENT p values under Disease vs No-Disease
        # Under Disease: P(Z=1) = p_disease = 0.85
        # Under No-Disease: P(Z=1) = p_no_disease = 0.15

        # Alice's likelihood under Disease
        L_A_disease = alice_joint_likelihood(n, k, p_disease, 0, delta)  # Hmm need to think about this

        # Actually let me be more careful. The likelihood is:
        # P(data | Disease) using Alice's correlated model
        # P(data | Disease) using Bob's independent model

        # Alice's model under Disease: Z ~ Bern(p_disease), X_i | Z ~ noisy copy
        # For k=n (all positive):
        L_A_disease = p_disease * (1 - delta)**n + (1 - p_disease) * delta**n
        L_A_no_disease = p_no_disease * (1 - delta)**n + (1 - p_no_disease) * delta**n

        # Bob's model under Disease: X_i ~ iid Bern(r_disease)
        L_B_disease = r_disease**n
        L_B_no_disease = r_no_disease**n

        post_A = posterior(L_A_disease, L_A_no_disease, pi)
        post_B = posterior(L_B_disease, L_B_no_disease, pi)
        gap = abs(post_A - post_B) * 100

        print(f"{n:4d} {k:4d} {post_A:10.4f} {post_B:10.4f} {gap:10.1f} {'YES':>12}")

    # ================================================================
    # SCENARIO 2: OPPOSITE CONCLUSIONS with same prior
    # ================================================================
    print("\n" + "=" * 80)
    print("SCENARIO 2: Finding opposite conclusions with SAME prior")
    print("=" * 80)

    # We need: Alice's posterior < 0.5, Bob's posterior > 0.5 (or vice versa)
    # with the SAME prior.
    #
    # Alice's evidence saturates (converges to finite LR)
    # Bob's evidence grows without bound (LR grows as power of n)
    #
    # If the raw evidence mildly favours Disease, Alice's saturated LR may not
    # overcome a low prior, but Bob's amplified LR will.

    print("\nSearching over parameter space...")

    best_opposite = None
    best_gap = 0

    for pi_try in np.arange(0.05, 0.50, 0.05):
        for p_d in np.arange(0.55, 0.95, 0.05):
            p_nd = 1 - p_d  # Symmetric: P(Z=1|no disease) = 1 - P(Z=1|disease)
            for delta_try in np.arange(0.05, 0.20, 0.02):
                r_d = p_d * (1 - delta_try) + (1 - p_d) * delta_try
                r_nd = p_nd * (1 - delta_try) + (1 - p_nd) * delta_try

                for n in range(3, 25):
                    k = n  # all positive
                    L_A_d = p_d * (1 - delta_try)**n + (1 - p_d) * delta_try**n
                    L_A_nd = p_nd * (1 - delta_try)**n + (1 - p_nd) * delta_try**n
                    L_B_d = r_d**n
                    L_B_nd = r_nd**n

                    pA = posterior(L_A_d, L_A_nd, pi_try)
                    pB = posterior(L_B_d, L_B_nd, pi_try)

                    if (pA < 0.5 and pB > 0.5):
                        gap = pB - pA
                        if gap > best_gap:
                            best_gap = gap
                            best_opposite = {
                                'pi': pi_try, 'p_d': p_d, 'p_nd': p_nd,
                                'delta': delta_try, 'n': n, 'k': k,
                                'pA': pA, 'pB': pB, 'gap': gap,
                                'r_d': r_d, 'r_nd': r_nd,
                                'L_A_d': L_A_d, 'L_A_nd': L_A_nd,
                                'L_B_d': L_B_d, 'L_B_nd': L_B_nd,
                            }

    if best_opposite:
        b = best_opposite
        print(f"\nBest opposite-conclusion case:")
        print(f"  Prior P(Disease) = {b['pi']:.2f} (SAME for both agents)")
        print(f"  p_disease = {b['p_d']:.2f}, p_no_disease = {b['p_nd']:.2f}")
        print(f"  delta = {b['delta']:.2f}")
        print(f"  n = {b['n']}, k = {b['k']} (all positive)")
        print(f"  Bob's marginal rates: r_d = {b['r_d']:.4f}, r_nd = {b['r_nd']:.4f}")
        print(f"  Alice's LR = {b['L_A_d']/b['L_A_nd']:.4f}")
        print(f"  Bob's LR   = {b['L_B_d']/b['L_B_nd']:.4f}")
        print(f"  Alice posterior = {b['pA']:.4f} (< 0.5 -> does NOT diagnose)")
        print(f"  Bob posterior   = {b['pB']:.4f} (> 0.5 -> DOES diagnose)")
        print(f"  Gap = {b['gap']*100:.1f} pp")
        print(f"\n  SAME data, SAME prior, OPPOSITE conclusions!")
        print(f"  The only difference: how they individuate the evidence.")
    else:
        print("No opposite conclusions found. Trying asymmetric setup...")

    # ================================================================
    # SCENARIO 3: Full smuggling — prior + individuation compounding
    # ================================================================
    print("\n" + "=" * 80)
    print("SCENARIO 3: Full smuggling (prior + individuation)")
    print("=" * 80)

    if best_opposite:
        b = best_opposite
        # Now add the IBE-prior effect on top
        # Alice (unifier) gets a slightly LOWER prior for Disease because her
        # model requires a common cause mechanism that she's uncertain about
        # Bob (splitter) gets a slightly HIGHER prior because his model is simpler
        # (independent symptoms, no latent variable)
        # Actually, let's flip this:
        # The smuggling claim is that the explanatory framework determines BOTH
        # the prior and the individuation.

        # A unifier who sees common causes everywhere:
        #   - Uses correlated model (Alice's individuation)
        #   - May assign either higher or lower prior depending on specifics
        # A splitter who prefers independent causes:
        #   - Uses factored model (Bob's individuation)
        #   - May assign either higher or lower prior depending on specifics

        # The key point: with the SAME prior they already reach opposite
        # conclusions. Adding different priors makes it worse.

        # Keep this exploratory extension away from boundary-case priors so the
        # printed gap is not driven by a degenerate 0 or 1 prior.
        pi_A_full = max(0.05, b['pi'] - 0.05)  # unifier is more cautious about disease
        pi_B_full = min(0.95, b['pi'] + 0.05)  # splitter is more willing to diagnose

        pA_full = posterior(b['L_A_d'], b['L_A_nd'], pi_A_full)
        pB_full = posterior(b['L_B_d'], b['L_B_nd'], pi_B_full)

        print(f"\nWith IBE-adjusted priors:")
        print(f"  Alice prior = {pi_A_full:.2f}, Bob prior = {pi_B_full:.2f}")
        print(f"  Alice posterior = {pA_full:.4f}")
        print(f"  Bob posterior   = {pB_full:.4f}")
        print(f"  Gap = {abs(pA_full - pB_full)*100:.1f} pp")

    # ================================================================
    # SCENARIO 4: Detailed example for the paper
    # ================================================================
    print("\n" + "=" * 80)
    print("SCENARIO 4: Paper-ready example with careful decomposition")
    print("=" * 80)

    # Use parameters that give a clean, compelling demonstration
    # Want: moderate parameters, intuitively reasonable, opposite conclusions

    # Disease with moderate base rate
    # Symptoms that are genuinely correlated via inflammatory marker

    pi = 0.20  # 20% base rate
    p_d = 0.75  # Under disease, marker present 75% of time
    p_nd = 0.25  # Under no disease, marker present 25% of time
    delta = 0.10  # 10% noise

    r_d = p_d * (1 - delta) + (1 - p_d) * delta  # = 0.675 + 0.025 = 0.700
    r_nd = p_nd * (1 - delta) + (1 - p_nd) * delta  # = 0.225 + 0.075 = 0.300

    print(f"\nParameters: pi={pi}, p_d={p_d}, p_nd={p_nd}, delta={delta}")
    print(f"Marginal rates: r_d={r_d:.4f}, r_nd={r_nd:.4f}")

    print(f"\n{'n':>4} {'Alice':>10} {'Bob':>10} {'Gap':>8} {'Alice LR':>10} {'Bob LR':>10} {'LR ratio':>10} {'Opposite?':>10}")

    for n in range(2, 25):
        k = n  # all positive
        L_A_d = p_d * (1 - delta)**n + (1 - p_d) * delta**n
        L_A_nd = p_nd * (1 - delta)**n + (1 - p_nd) * delta**n
        L_B_d = r_d**n
        L_B_nd = r_nd**n

        pA = posterior(L_A_d, L_A_nd, pi)
        pB = posterior(L_B_d, L_B_nd, pi)

        LR_A = L_A_d / L_A_nd
        LR_B = L_B_d / L_B_nd

        gap = abs(pA - pB) * 100
        opposite = "YES" if (pA < 0.5 and pB > 0.5) or (pA > 0.5 and pB < 0.5) else ""

        print(f"{n:4d} {pA:10.4f} {pB:10.4f} {gap:8.1f} {LR_A:10.4f} {LR_B:10.4f} {LR_B/LR_A:10.2f} {opposite:>10}")

    # ================================================================
    # SCENARIO 5: Lower base rate for clearer opposite conclusions
    # ================================================================
    print("\n" + "=" * 80)
    print("SCENARIO 5: Lower base rate for opposite conclusions")
    print("=" * 80)

    pi = 0.10  # 10% base rate
    p_d = 0.75
    p_nd = 0.25
    delta = 0.10

    r_d = p_d * (1 - delta) + (1 - p_d) * delta
    r_nd = p_nd * (1 - delta) + (1 - p_nd) * delta

    print(f"\nParameters: pi={pi}, p_d={p_d}, p_nd={p_nd}, delta={delta}")
    print(f"Marginal rates: r_d={r_d:.4f}, r_nd={r_nd:.4f}")

    print(f"\n{'n':>4} {'Alice':>10} {'Bob':>10} {'Gap':>8} {'Opposite?':>10}")

    for n in range(2, 25):
        k = n
        L_A_d = p_d * (1 - delta)**n + (1 - p_d) * delta**n
        L_A_nd = p_nd * (1 - delta)**n + (1 - p_nd) * delta**n
        L_B_d = r_d**n
        L_B_nd = r_nd**n

        pA = posterior(L_A_d, L_A_nd, pi)
        pB = posterior(L_B_d, L_B_nd, pi)

        gap = abs(pA - pB) * 100
        opposite = "YES" if (pA < 0.5 and pB > 0.5) else ""

        print(f"{n:4d} {pA:10.4f} {pB:10.4f} {gap:8.1f} {opposite:>10}")

    # ================================================================
    # SCENARIO 6: Even lower base rate
    # ================================================================
    print("\n" + "=" * 80)
    print("SCENARIO 6: Very low base rate (pi=0.05)")
    print("=" * 80)

    pi = 0.05
    p_d = 0.80
    p_nd = 0.20
    delta = 0.10

    r_d = p_d * (1 - delta) + (1 - p_d) * delta
    r_nd = p_nd * (1 - delta) + (1 - p_nd) * delta

    print(f"\nParameters: pi={pi}, p_d={p_d}, p_nd={p_nd}, delta={delta}")
    print(f"Marginal rates: r_d={r_d:.4f}, r_nd={r_nd:.4f}")

    # Alice's asymptotic LR
    LR_A_asymp = p_d / p_nd
    post_A_asymp = posterior(p_d, p_nd, pi)
    print(f"Alice asymptotic LR = {LR_A_asymp:.4f}")
    print(f"Alice asymptotic posterior = {post_A_asymp:.4f}")

    print(f"\n{'n':>4} {'Alice':>10} {'Bob':>10} {'Gap':>8} {'Opposite?':>10}")

    for n in range(2, 25):
        k = n
        L_A_d = p_d * (1 - delta)**n + (1 - p_d) * delta**n
        L_A_nd = p_nd * (1 - delta)**n + (1 - p_nd) * delta**n
        L_B_d = r_d**n
        L_B_nd = r_nd**n

        pA = posterior(L_A_d, L_A_nd, pi)
        pB = posterior(L_B_d, L_B_nd, pi)

        gap = abs(pA - pB) * 100
        opposite = "YES" if (pA < 0.5 and pB > 0.5) else ""

        print(f"{n:4d} {pA:10.4f} {pB:10.4f} {gap:8.1f} {opposite:>10}")

    # ================================================================
    # OPTIMAL SEARCH: Find the cleanest opposite-conclusion example
    # ================================================================
    print("\n" + "=" * 80)
    print("OPTIMAL SEARCH: Cleanest opposite-conclusion case")
    print("=" * 80)

    best = None
    best_balance = float('inf')  # Want both posteriors close to 0.5 but on opposite sides

    for pi_try in np.arange(0.02, 0.40, 0.01):
        for p_d in np.arange(0.55, 0.95, 0.01):
            p_nd = 1 - p_d
            for delta_try in [0.05, 0.08, 0.10, 0.12, 0.15]:
                r_d = p_d * (1 - delta_try) + (1 - p_d) * delta_try
                r_nd = p_nd * (1 - delta_try) + (1 - p_nd) * delta_try

                for n in range(3, 30):
                    k = n
                    L_A_d = p_d * (1 - delta_try)**n + (1 - p_d) * delta_try**n
                    L_A_nd = p_nd * (1 - delta_try)**n + (1 - p_nd) * delta_try**n
                    L_B_d = r_d**n
                    L_B_nd = r_nd**n

                    pA = posterior(L_A_d, L_A_nd, pi_try)
                    pB = posterior(L_B_d, L_B_nd, pi_try)

                    if pA < 0.5 and pB > 0.5:
                        # Measure how "balanced" the opposite conclusion is
                        # Want both far from 0.5 (clear disagreement)
                        balance = abs(pA - 0.3) + abs(pB - 0.7)  # target 30% vs 70%
                        if balance < best_balance:
                            best_balance = balance
                            best = {
                                'pi': pi_try, 'p_d': p_d, 'p_nd': p_nd,
                                'delta': delta_try, 'n': n, 'pA': pA, 'pB': pB,
                                'r_d': r_d, 'r_nd': r_nd,
                                'L_A_d': L_A_d, 'L_A_nd': L_A_nd,
                                'L_B_d': L_B_d, 'L_B_nd': L_B_nd,
                            }

    if best:
        b = best
        print(f"\nBest balanced opposite-conclusion case:")
        print(f"  Prior P(Disease) = {b['pi']:.2f}")
        print(f"  p_disease = {b['p_d']:.2f}, p_no_disease = {b['p_nd']:.2f}")
        print(f"  delta = {b['delta']:.2f}")
        print(f"  n = {b['n']} (all positive)")
        print(f"  Bob's marginal rates: r_d = {b['r_d']:.4f}, r_nd = {b['r_nd']:.4f}")
        print(f"  Alice LR = {b['L_A_d']/b['L_A_nd']:.4f}")
        print(f"  Bob LR   = {b['L_B_d']/b['L_B_nd']:.4f}")
        print(f"  Alice posterior = {b['pA']:.4f} (< 0.5)")
        print(f"  Bob posterior   = {b['pB']:.4f} (> 0.5)")
        print(f"  Gap = {abs(b['pA'] - b['pB'])*100:.1f} pp")

        # Now find more examples near this regime
        print(f"\nNearby examples (same p_d, p_nd, delta):")
        for n in range(2, 25):
            k = n
            L_A_d = b['p_d'] * (1 - b['delta'])**n + (1 - b['p_d']) * b['delta']**n
            L_A_nd = b['p_nd'] * (1 - b['delta'])**n + (1 - b['p_nd']) * b['delta']**n
            L_B_d = b['r_d']**n
            L_B_nd = b['r_nd']**n

            pA = posterior(L_A_d, L_A_nd, b['pi'])
            pB = posterior(L_B_d, L_B_nd, b['pi'])

            opp = "<<<" if (pA < 0.5 and pB > 0.5) else ""
            print(f"  n={n:3d}: Alice={pA:.4f}, Bob={pB:.4f}, gap={abs(pA-pB)*100:.1f}pp {opp}")

    # ================================================================
    # DECOMPOSITION at the best point
    # ================================================================
    if best:
        b = best
        print("\n" + "=" * 80)
        print("DECOMPOSITION AT BEST OPPOSITE-CONCLUSION POINT")
        print("=" * 80)

        n = b['n']
        pi = b['pi']

        L_A_d = b['L_A_d']
        L_A_nd = b['L_A_nd']
        L_B_d = b['L_B_d']
        L_B_nd = b['L_B_nd']

        # Full scenario: different individuations, same prior
        post_A = posterior(L_A_d, L_A_nd, pi)
        post_B = posterior(L_B_d, L_B_nd, pi)
        indiv_gap = abs(post_A - post_B)

        print(f"\nSame prior ({pi:.2f}), different individuations:")
        print(f"  Alice: {post_A:.4f}")
        print(f"  Bob:   {post_B:.4f}")
        print(f"  Gap:   {indiv_gap*100:.1f} pp (PURE INDIVIDUATION EFFECT)")

        # Now add moderate prior difference
        pi_A = pi - 0.02
        pi_B = pi + 0.02

        # Prior-only gap (both use Alice's individuation)
        post_piA_indivA = posterior(L_A_d, L_A_nd, pi_A)
        post_piB_indivA = posterior(L_A_d, L_A_nd, pi_B)
        prior_gap_A = abs(post_piA_indivA - post_piB_indivA)

        # Prior-only gap (both use Bob's individuation)
        post_piA_indivB = posterior(L_B_d, L_B_nd, pi_A)
        post_piB_indivB = posterior(L_B_d, L_B_nd, pi_B)
        prior_gap_B = abs(post_piA_indivB - post_piB_indivB)

        print(f"\nDifferent priors ({pi_A:.2f} vs {pi_B:.2f}), same individuation:")
        print(f"  Using Alice's individuation: gap = {prior_gap_A*100:.1f} pp")
        print(f"  Using Bob's individuation:   gap = {prior_gap_B*100:.1f} pp")

        # Full: different priors AND different individuations
        post_full_A = posterior(L_A_d, L_A_nd, pi_A)
        post_full_B = posterior(L_B_d, L_B_nd, pi_B)
        full_gap = abs(post_full_A - post_full_B)

        print(f"\nDifferent priors AND different individuations:")
        print(f"  Alice (pi={pi_A:.2f}, correlated model): {post_full_A:.4f}")
        print(f"  Bob   (pi={pi_B:.2f}, independent model): {post_full_B:.4f}")
        print(f"  Full gap: {full_gap*100:.1f} pp")

        print(f"\nDecomposition summary:")
        print(f"  Individuation-only gap: {indiv_gap*100:.1f} pp")
        print(f"  Prior-only gap:         {max(prior_gap_A, prior_gap_B)*100:.1f} pp")
        print(f"  Full gap:               {full_gap*100:.1f} pp")
        print(f"  Ratio (indiv/prior):    {indiv_gap/max(prior_gap_A, prior_gap_B, 1e-10):.1f}x")


if __name__ == "__main__":
    main()
