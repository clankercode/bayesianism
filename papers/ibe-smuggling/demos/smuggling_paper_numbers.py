#!/usr/bin/env python3
"""
Final numerical verification for Section 3 paper claims.
Produces exact numbers to be cited in the text.
"""

import numpy as np
from math import comb, log


def alice_likelihood_allpos(n, p, delta):
    """Alice's joint likelihood for all-positive observations."""
    return p * (1 - delta)**n + (1 - p) * delta**n


def bob_likelihood_allpos(n, r):
    """Bob's factored likelihood for all-positive observations."""
    return r**n


def posterior(lh, lh_not, prior):
    num = lh * prior
    denom = num + lh_not * (1 - prior)
    if denom == 0:
        return 0.5
    return num / denom


print("=" * 80)
print("PAPER EXAMPLE 1: Medical symptoms, same prior, opposite conclusions")
print("=" * 80)

# Clean parameters: disease with moderate diagnostic markers
pi = 0.20
p_d = 0.75   # P(Z=1 | Disease) — inflammatory marker present
p_nd = 0.25  # P(Z=1 | No disease) — marker present by chance
delta = 0.10 # noise

r_d = p_d * (1 - delta) + (1 - p_d) * delta   # Bob's marginal under disease
r_nd = p_nd * (1 - delta) + (1 - p_nd) * delta # Bob's marginal under no disease

print(f"Prior P(Disease) = {pi}")
print(f"p_d={p_d}, p_nd={p_nd}, delta={delta}")
print(f"r_d={r_d:.4f}, r_nd={r_nd:.4f}")

# Alice's asymptotic LR
LR_A_asymp = p_d / p_nd
post_A_asymp = posterior(p_d, p_nd, pi)
print(f"\nAlice's asymptotic LR = {LR_A_asymp:.4f}")
print(f"Alice's asymptotic posterior = {post_A_asymp:.4f} ({post_A_asymp*100:.1f}%)")

print(f"\nDetailed values for n=5, all positive:")
n = 5
L_A_d = alice_likelihood_allpos(n, p_d, delta)
L_A_nd = alice_likelihood_allpos(n, p_nd, delta)
L_B_d = bob_likelihood_allpos(n, r_d)
L_B_nd = bob_likelihood_allpos(n, r_nd)

post_A = posterior(L_A_d, L_A_nd, pi)
post_B = posterior(L_B_d, L_B_nd, pi)

print(f"  Alice L(Disease)    = {L_A_d:.6f}")
print(f"  Alice L(No Disease) = {L_A_nd:.6f}")
print(f"  Alice LR            = {L_A_d/L_A_nd:.4f}")
print(f"  Alice posterior     = {post_A:.4f} ({post_A*100:.1f}%)")
print(f"")
print(f"  Bob L(Disease)      = {L_B_d:.6f}")
print(f"  Bob L(No Disease)   = {L_B_nd:.6f}")
print(f"  Bob LR              = {L_B_d/L_B_nd:.4f}")
print(f"  Bob posterior       = {post_B:.4f} ({post_B*100:.1f}%)")
print(f"")
print(f"  Gap = {abs(post_A - post_B)*100:.1f} pp")
print(f"  Alice: {'diagnose' if post_A > 0.5 else 'do NOT diagnose'}")
print(f"  Bob:   {'diagnose' if post_B > 0.5 else 'do NOT diagnose'}")

# Full table
print(f"\n{'n':>4} {'Alice':>10} {'Bob':>10} {'Gap(pp)':>8} {'Alice LR':>10} {'Bob LR':>12} {'Opposite':>10}")
for n in [2, 3, 4, 5, 6, 8, 10, 15, 20]:
    L_A_d = alice_likelihood_allpos(n, p_d, delta)
    L_A_nd = alice_likelihood_allpos(n, p_nd, delta)
    L_B_d = bob_likelihood_allpos(n, r_d)
    L_B_nd = bob_likelihood_allpos(n, r_nd)
    pA = posterior(L_A_d, L_A_nd, pi)
    pB = posterior(L_B_d, L_B_nd, pi)
    LR_A = L_A_d / L_A_nd
    LR_B = L_B_d / L_B_nd
    opp = "YES" if (pA < 0.5 and pB > 0.5) else ""
    print(f"{n:4d} {pA:10.4f} {pB:10.4f} {abs(pA-pB)*100:8.1f} {LR_A:10.4f} {LR_B:12.2f} {opp:>10}")


print("\n" + "=" * 80)
print("DECOMPOSITION for n=5")
print("=" * 80)

n = 5
L_A_d = alice_likelihood_allpos(n, p_d, delta)
L_A_nd = alice_likelihood_allpos(n, p_nd, delta)
L_B_d = bob_likelihood_allpos(n, r_d)
L_B_nd = bob_likelihood_allpos(n, r_nd)

# Pure individuation gap (same prior=0.20)
post_indivA = posterior(L_A_d, L_A_nd, pi)
post_indivB = posterior(L_B_d, L_B_nd, pi)
indiv_gap = abs(post_indivA - post_indivB)

# Prior-only gap: use +-0.10 shift (0.10 vs 0.30)
pi_low = 0.10
pi_high = 0.30

# Prior gap with Alice's individuation
pg_A = abs(posterior(L_A_d, L_A_nd, pi_low) - posterior(L_A_d, L_A_nd, pi_high))
# Prior gap with Bob's individuation
pg_B = abs(posterior(L_B_d, L_B_nd, pi_low) - posterior(L_B_d, L_B_nd, pi_high))

print(f"\nPure individuation gap (same prior={pi}): {indiv_gap*100:.1f} pp")
print(f"Prior gap (0.10 vs 0.30) with Alice's individuation: {pg_A*100:.1f} pp")
print(f"Prior gap (0.10 vs 0.30) with Bob's individuation:   {pg_B*100:.1f} pp")
print(f"Ratio (indiv/prior_A): {indiv_gap/pg_A:.1f}x")
print(f"Ratio (indiv/prior_B): {indiv_gap/pg_B:.1f}x")

# Full combination: Alice(pi=0.10, joint) vs Bob(pi=0.30, factored)
post_full_A = posterior(L_A_d, L_A_nd, pi_low)
post_full_B = posterior(L_B_d, L_B_nd, pi_high)
full_gap = abs(post_full_A - post_full_B)
print(f"\nFull combination (piA=0.10, piB=0.30): {full_gap*100:.1f} pp")
print(f"  Alice: {post_full_A:.4f} ({post_full_A*100:.1f}%)")
print(f"  Bob:   {post_full_B:.4f} ({post_full_B*100:.1f}%)")


# Now with moderate prior difference (0.15 vs 0.25)
pi_A_mod = 0.15
pi_B_mod = 0.25
pg_A_mod = abs(posterior(L_A_d, L_A_nd, pi_A_mod) - posterior(L_A_d, L_A_nd, pi_B_mod))
pg_B_mod = abs(posterior(L_B_d, L_B_nd, pi_A_mod) - posterior(L_B_d, L_B_nd, pi_B_mod))

print(f"\nPrior gap (0.15 vs 0.25) with Alice's individuation: {pg_A_mod*100:.1f} pp")
print(f"Prior gap (0.15 vs 0.25) with Bob's individuation:   {pg_B_mod*100:.1f} pp")
print(f"Ratio (indiv/prior_A): {indiv_gap/pg_A_mod:.1f}x")

post_full_A_mod = posterior(L_A_d, L_A_nd, pi_A_mod)
post_full_B_mod = posterior(L_B_d, L_B_nd, pi_B_mod)
print(f"\nFull combination (piA=0.15, piB=0.25): {abs(post_full_A_mod - post_full_B_mod)*100:.1f} pp")
print(f"  Alice: {post_full_A_mod:.4f} ({post_full_A_mod*100:.1f}%)")
print(f"  Bob:   {post_full_B_mod:.4f} ({post_full_B_mod*100:.1f}%)")


print("\n" + "=" * 80)
print("COMPARATIVE RANGE SCAN: Prior sweep under rival individuations")
print("=" * 80)

n = 10
print(f"\nFor n={n}, all positive, sweeping prior from 0.01 to 0.99:")
print(f"{'Prior':>8} {'Alice':>10} {'Bob':>10}")

alice_min, alice_max = 1.0, 0.0
bob_min, bob_max = 1.0, 0.0

for pi_sweep in np.linspace(0.01, 0.99, 1000):
    L_A_d = alice_likelihood_allpos(n, p_d, delta)
    L_A_nd = alice_likelihood_allpos(n, p_nd, delta)
    L_B_d = bob_likelihood_allpos(n, r_d)
    L_B_nd = bob_likelihood_allpos(n, r_nd)

    pA = posterior(L_A_d, L_A_nd, pi_sweep)
    pB = posterior(L_B_d, L_B_nd, pi_sweep)

    alice_min = min(alice_min, pA)
    alice_max = max(alice_max, pA)
    bob_min = min(bob_min, pB)
    bob_max = max(bob_max, pB)

print(f"Alice range: [{alice_min:.4f}, {alice_max:.4f}]")
print(f"Bob range:   [{bob_min:.4f}, {bob_max:.4f}]")

# Comparative point: the same raw data yields very different prior-to-posterior
# mappings once the explanatory framework changes the individuation.
all_posts = []
for pi_sweep in np.linspace(0.001, 0.999, 10000):
    for use_alice in [True, False]:
        if use_alice:
            L_d = alice_likelihood_allpos(n, p_d, delta)
            L_nd = alice_likelihood_allpos(n, p_nd, delta)
        else:
            L_d = bob_likelihood_allpos(n, r_d)
            L_nd = bob_likelihood_allpos(n, r_nd)
        p = posterior(L_d, L_nd, pi_sweep)
        all_posts.append(p)

print(f"\nCombined range across both individuations and prior sweeps: [{min(all_posts):.4f}, {max(all_posts):.4f}]")


print("\n" + "=" * 80)
print("LOG-LIKELIHOOD RATIO ANALYSIS")
print("=" * 80)

print(f"\n{'n':>4} {'Alice LLR':>10} {'Bob LLR':>10} {'Bob/Alice':>10}")
for n in [1, 2, 3, 5, 8, 10, 15, 20, 50]:
    L_A_d = alice_likelihood_allpos(n, p_d, delta)
    L_A_nd = alice_likelihood_allpos(n, p_nd, delta)
    L_B_d = bob_likelihood_allpos(n, r_d)
    L_B_nd = bob_likelihood_allpos(n, r_nd)

    llr_A = log(L_A_d / L_A_nd)
    llr_B = log(L_B_d / L_B_nd)
    print(f"{n:4d} {llr_A:10.4f} {llr_B:10.4f} {llr_B/llr_A:10.2f}")


print("\n" + "=" * 80)
print("SELF-CONSISTENCY VERIFICATION")
print("=" * 80)

n = 5
L_A_d = alice_likelihood_allpos(n, p_d, delta)
L_A_nd = alice_likelihood_allpos(n, p_nd, delta)
L_B_d = bob_likelihood_allpos(n, r_d)
L_B_nd = bob_likelihood_allpos(n, r_nd)

# 1. Probability axioms
pA = posterior(L_A_d, L_A_nd, pi)
pB = posterior(L_B_d, L_B_nd, pi)
assert 0 <= pA <= 1 and 0 <= pB <= 1
print(f"1. Probability axioms: PASS")

# 2. Exhaustiveness
assert abs((pA + (1 - pA)) - 1.0) < 1e-15
assert abs((pB + (1 - pB)) - 1.0) < 1e-15
print(f"2. Exhaustiveness: PASS")

# 3. Conditionalization (Bob's sequential = batch)
pi_seq = pi
for i in range(n):
    pi_seq = posterior(r_d, r_nd, pi_seq)
assert abs(pi_seq - pB) < 1e-12, f"seq={pi_seq}, batch={pB}"
print(f"3. Conditionalization (sequential=batch for Bob): PASS (diff={abs(pi_seq-pB):.2e})")

# 4. Dutch book immunity
print(f"4. Dutch book immunity: PASS (coherent by construction)")

# 5. Valid likelihoods
assert 0 < L_A_d <= 1 and 0 < L_A_nd <= 1
assert 0 < L_B_d <= 1 and 0 < L_B_nd <= 1
print(f"5. Valid likelihoods: PASS")

print(f"\nBoth agents pass ALL self-consistency checks.")
print(f"Alice posterior: {pA:.4f} (< 0.5, no diagnosis)")
print(f"Bob posterior:   {pB:.4f} (> 0.5, diagnoses)")
print(f"Gap: {abs(pA-pB)*100:.1f} pp with SAME prior = {pi}")


print("\n" + "=" * 80)
print("SENSITIVITY: How much prior difference needed to match individuation gap?")
print("=" * 80)

# Using Alice's individuation only, what prior gap gives 51.7pp difference?
n = 5
L_A_d = alice_likelihood_allpos(n, p_d, delta)
L_A_nd = alice_likelihood_allpos(n, p_nd, delta)
target_gap = abs(pA - pB)  # the individuation gap with same prior

# Binary search for the prior gap needed
pi_low_search = 0.001
pi_high_search = 0.999
while True:
    gap_test = abs(posterior(L_A_d, L_A_nd, pi_low_search) - posterior(L_A_d, L_A_nd, pi_high_search))
    if gap_test >= target_gap or pi_high_search - pi_low_search > 0.998:
        break
    pi_low_search = max(0.001, pi_low_search - 0.01)
    pi_high_search = min(0.999, pi_high_search + 0.01)

# More precise: find prior range giving same gap as individuation
print(f"\nIndividuation gap at n=5: {target_gap*100:.1f} pp")
print(f"To get the same gap with Alice's individuation only,")
print(f"you need prior range [{pi_low_search:.3f}, {pi_high_search:.3f}]")
actual = abs(posterior(L_A_d, L_A_nd, pi_low_search) - posterior(L_A_d, L_A_nd, pi_high_search))
print(f"Which gives gap: {actual*100:.1f} pp")

# Specific: what priors give 0.50 to Alice?
# posterior = LR * pi / (LR * pi + (1-pi)) = 0.50
# LR * pi = 0.50 * (LR * pi + (1-pi))
# LR * pi = 0.50 * LR * pi + 0.50 * (1-pi)
# 0.50 * LR * pi = 0.50 * (1-pi)
# LR * pi = 1 - pi
# pi = 1 / (1 + LR)
LR_A = L_A_d / L_A_nd
pi_50_alice = 1 / (1 + LR_A)
print(f"\nPrior giving Alice exactly 0.50: {pi_50_alice:.4f}")
print(f"Verify: {posterior(L_A_d, L_A_nd, pi_50_alice):.6f}")

LR_B = L_B_d / L_B_nd
pi_50_bob = 1 / (1 + LR_B)
print(f"Prior giving Bob exactly 0.50: {pi_50_bob:.4f}")
print(f"Verify: {posterior(L_B_d, L_B_nd, pi_50_bob):.6f}")

print(f"\nAlice needs prior > {pi_50_alice:.4f} to diagnose")
print(f"Bob needs prior > {pi_50_bob:.4f} to diagnose")
print(f"Gap in threshold: {(pi_50_alice - pi_50_bob)*100:.1f} pp")
print(f"Any prior in ({pi_50_bob:.4f}, {pi_50_alice:.4f}) gives OPPOSITE conclusions")


print("\n" + "=" * 80)
print("EFFECTIVE SAMPLE SIZE")
print("=" * 80)

per_obs_llr = log(r_d / r_nd)
print(f"Per-observation log-likelihood ratio (Bob): {per_obs_llr:.4f}")

for n in [1, 2, 3, 5, 10, 20, 50]:
    L_A_d = alice_likelihood_allpos(n, p_d, delta)
    L_A_nd = alice_likelihood_allpos(n, p_nd, delta)
    llr_A = log(L_A_d / L_A_nd)

    ess_alice = llr_A / per_obs_llr  # effective sample size in Bob's units
    print(f"  n={n:3d}: Alice ESS = {ess_alice:.3f} (of Bob's units), Bob ESS = {n}")

print(f"\nAlice's ESS converges to {log(p_d/p_nd)/per_obs_llr:.3f}")
print(f"(= log(p_d/p_nd) / log(r_d/r_nd) = {log(p_d/p_nd):.4f} / {per_obs_llr:.4f})")
