#!/usr/bin/env python3
"""
Verification script for Section 5.1 correlation numbers.

Reproduces the three key claims:
  1. Best-case pairwise correlation (positive: high λ ↔ high k): ~6.2 pp width
  2. Worst-case pairwise correlation (negative: high λ ↔ low k): ~40.5 pp width
  3. Best pairwise correlation + free redistribution: ~21.4 pp width

Uses the same drug trial parameters as demos/demo_compounding.py.
"""

import numpy as np
from itertools import product


# ============================================================
# Drug trial parameters (identical to demo_compounding.py)
# ============================================================
PRIOR_D = 0.35
PRIOR_N = 0.40
PRIOR_C = 0.25  # = 1 - 0.35 - 0.40

LIK_D = 0.75
LIK_N = 0.30

CATCHALL_LIK_RANGE = (0.15, 0.65)
INDIVIDUATION_RANGE = (1.0, 2.5)
REDISTRIBUTION_RANGE = (0.0, 0.80)
NEW_HYP_PRIOR = 0.15
LIK_M = 0.45


def bayesian_update(priors: dict, likelihoods: dict, evidence_count: float = 1.0) -> dict:
    """Standard Bayesian update with lik^k model."""
    total = sum(likelihoods[h] ** evidence_count * priors[h] for h in priors)
    return {h: likelihoods[h] ** evidence_count * priors[h] / total for h in priors}


def posterior_hd(lam, k, frac_d=None):
    """
    Compute P(H_D | E) for given catch-all likelihood, evidence count,
    and optional redistribution fraction.

    If frac_d is None, use original priors (no redistribution).
    If frac_d is a float, add H_M with NEW_HYP_PRIOR, taking frac_d from H_D.
    """
    if frac_d is None:
        priors = {'D': PRIOR_D, 'N': PRIOR_N, 'C': PRIOR_C}
        liks = {'D': LIK_D, 'N': LIK_N, 'C': lam}
    else:
        mass_from_d = NEW_HYP_PRIOR * frac_d
        mass_from_others = NEW_HYP_PRIOR * (1 - frac_d)
        other_total = PRIOR_N + PRIOR_C
        new_prior_n = PRIOR_N - mass_from_others * (PRIOR_N / other_total)
        new_prior_c = PRIOR_C - mass_from_others * (PRIOR_C / other_total)
        new_prior_d = PRIOR_D - mass_from_d

        new_prior_d = max(0.001, new_prior_d)
        new_prior_n = max(0.001, new_prior_n)
        new_prior_c = max(0.001, new_prior_c)

        priors = {'D': new_prior_d, 'N': new_prior_n, 'C': new_prior_c, 'M': NEW_HYP_PRIOR}
        liks = {'D': LIK_D, 'N': LIK_N, 'C': lam, 'M': LIK_M}

    post = bayesian_update(priors, liks, evidence_count=k)
    return post['D']


def check_pairwise_correlation():
    """
    Check 1 & 2: Pairwise correlation between catch-all and individuation.

    Positive correlation: high λ ↔ high k (both increase with t)
    Negative correlation: high λ ↔ low k (λ increases, k decreases with t)
    """
    n_points = 500
    lam_min, lam_max = CATCHALL_LIK_RANGE
    k_min, k_max = INDIVIDUATION_RANGE

    # Positive correlation: as t goes 0→1, λ increases AND k increases
    # This compresses the range because high λ pushes P(H_D) down
    # while high k pushes P(H_D) up (since lik_d > lik_n)
    pos_posteriors = []
    for t in np.linspace(0, 1, n_points):
        lam = lam_min + (lam_max - lam_min) * t
        k = k_min + (k_max - k_min) * t
        pos_posteriors.append(posterior_hd(lam, k))

    pos_min = min(pos_posteriors)
    pos_max = max(pos_posteriors)
    pos_width = pos_max - pos_min

    # Negative correlation: as t goes 0→1, λ increases AND k decreases
    # This expands the range because both effects push in the same direction
    neg_posteriors = []
    for t in np.linspace(0, 1, n_points):
        lam = lam_min + (lam_max - lam_min) * t
        k = k_max - (k_max - k_min) * t
        neg_posteriors.append(posterior_hd(lam, k))

    neg_min = min(neg_posteriors)
    neg_max = max(neg_posteriors)
    neg_width = neg_max - neg_min

    print("=" * 70)
    print("CHECK 1 & 2: Pairwise correlation (catch-all × individuation)")
    print("=" * 70)
    print(f"\n  Positive correlation (high λ ↔ high k):")
    print(f"    P(H_D|E) ∈ [{pos_min:.4f}, {pos_max:.4f}]")
    print(f"    Width = {pos_width:.4f} ({pos_width*100:.1f} pp)")
    print(f"    Expected: ~6.2 pp")
    print(f"    Match: {'YES' if abs(pos_width*100 - 6.2) < 1.0 else 'NO'}")

    print(f"\n  Negative correlation (high λ ↔ low k):")
    print(f"    P(H_D|E) ∈ [{neg_min:.4f}, {neg_max:.4f}]")
    print(f"    Width = {neg_width:.4f} ({neg_width*100:.1f} pp)")
    print(f"    Expected: ~40.5 pp")
    print(f"    Match: {'YES' if abs(neg_width*100 - 40.5) < 1.0 else 'NO'}")

    return pos_width, neg_width


def check_correlated_plus_redistribution():
    """
    Check 3: Best pairwise correlation + free redistribution.

    Catch-all and individuation are perfectly positively correlated
    (locked to the same parameter t), but redistribution varies freely.
    """
    n_corr = 100
    n_redist = 100
    lam_min, lam_max = CATCHALL_LIK_RANGE
    k_min, k_max = INDIVIDUATION_RANGE
    frac_min, frac_max = REDISTRIBUTION_RANGE

    all_posteriors = []
    for t in np.linspace(0, 1, n_corr):
        lam = lam_min + (lam_max - lam_min) * t
        k = k_min + (k_max - k_min) * t
        for frac_d in np.linspace(frac_min, frac_max, n_redist):
            p = posterior_hd(lam, k, frac_d=frac_d)
            all_posteriors.append(p)

    comp_min = min(all_posteriors)
    comp_max = max(all_posteriors)
    comp_width = comp_max - comp_min

    print("\n" + "=" * 70)
    print("CHECK 3: Positive correlation + free redistribution")
    print("=" * 70)
    print(f"\n  Catch-all & individuation positively correlated,")
    print(f"  redistribution free over [{frac_min}, {frac_max}]:")
    print(f"    P(H_D|E) ∈ [{comp_min:.4f}, {comp_max:.4f}]")
    print(f"    Width = {comp_width:.4f} ({comp_width*100:.1f} pp)")
    print(f"    Expected: ~21.4 pp")
    print(f"    Match: {'YES' if abs(comp_width*100 - 21.4) < 1.0 else 'NO'}")

    # Check if it spans the 0.50 threshold
    spans_threshold = comp_min < 0.50 < comp_max
    print(f"\n    Spans 0.50 threshold: {'YES' if spans_threshold else 'NO'}")

    return comp_width, comp_min, comp_max


def check_individual_gaps():
    """
    For comparison: compute the individual gap spreads.
    """
    # Individuation only (catch-all fixed at 0.40, no redistribution)
    ind_posteriors = []
    for k in np.linspace(INDIVIDUATION_RANGE[0], INDIVIDUATION_RANGE[1], 500):
        ind_posteriors.append(posterior_hd(0.40, k))
    ind_min = min(ind_posteriors)
    ind_max = max(ind_posteriors)
    ind_width = ind_max - ind_min

    # Catch-all only (k=1, no redistribution)
    ca_posteriors = []
    for lam in np.linspace(CATCHALL_LIK_RANGE[0], CATCHALL_LIK_RANGE[1], 500):
        ca_posteriors.append(posterior_hd(lam, 1.0))
    ca_min = min(ca_posteriors)
    ca_max = max(ca_posteriors)
    ca_width = ca_max - ca_min

    # Redistribution only (catch-all at 0.40, k=1)
    red_posteriors = []
    for frac_d in np.linspace(REDISTRIBUTION_RANGE[0], REDISTRIBUTION_RANGE[1], 500):
        red_posteriors.append(posterior_hd(0.40, 1.0, frac_d=frac_d))
    red_min = min(red_posteriors)
    red_max = max(red_posteriors)
    red_width = red_max - red_min

    print("\n" + "=" * 70)
    print("INDIVIDUAL GAP COMPARISON")
    print("=" * 70)
    print(f"  Catch-all only:       {ca_width*100:.1f} pp  [{ca_min:.3f}, {ca_max:.3f}]")
    print(f"  Individuation only:   {ind_width*100:.1f} pp  [{ind_min:.3f}, {ind_max:.3f}]")
    print(f"  Redistribution only:  {red_width*100:.1f} pp  [{red_min:.3f}, {red_max:.3f}]")
    print(f"  Worst individual gap: {max(ca_width, ind_width, red_width)*100:.1f} pp")

    return ca_width, ind_width, red_width


def check_credal_sets():
    """
    Check Section 5.3 credal set numbers.

    The claim: two individual credal sets (widths 11.4 pp and 17.7 pp)
    produce a product credal set of width 31.8 pp, exceeding the sum (29.1 pp).

    The credal sets correspond to catch-all and individuation gaps
    computed at reference redistribution (no H_M).
    """
    # Credal set 1: catch-all varies, individuation fixed at reference k=1.0
    # But with a narrower range than the full gap to get ~11.4 pp
    # The paper says "two individual credal sets" — these are a subset of the
    # full gap ranges, representing a more constrained scenario.
    # Let's find what sub-ranges produce 11.4 pp and 17.7 pp.

    # Actually, the credal set example in D3 uses a different pair of gaps.
    # The paper says "two individual credal sets (widths 11.4 pp and 17.7 pp)"
    # without specifying which gaps. Let's compute catch-all and individuation
    # credal sets at narrower ranges and see if we can reproduce the numbers.

    # Try: catch-all range [0.25, 0.55] (narrower than full [0.15, 0.65])
    # and individuation range [1.0, 2.0] (narrower than full [1.0, 2.5])
    # These represent a "constrained" agent who has some domain knowledge.

    # Approach: scan pairs of sub-ranges to find which produce 11.4 and 17.7 pp
    # Actually, the simpler approach: the credal set widths are computed at
    # FIXED redistribution (no H_M), so we just need catch-all and individuation.

    # Let's try the reference catch-all range [0.20, 0.60] centered on 0.40
    ca_range_d3 = (0.20, 0.60)
    ind_range_d3 = (1.0, 2.0)

    # Catch-all credal set (individuation fixed at k=1)
    ca_posts = []
    for lam in np.linspace(ca_range_d3[0], ca_range_d3[1], 500):
        ca_posts.append(posterior_hd(lam, 1.0))
    ca_width = max(ca_posts) - min(ca_posts)

    # Individuation credal set (catch-all fixed at 0.40)
    ind_posts = []
    for k in np.linspace(ind_range_d3[0], ind_range_d3[1], 500):
        ind_posts.append(posterior_hd(0.40, k))
    ind_width = max(ind_posts) - min(ind_posts)

    # Product credal set (both vary jointly)
    prod_posts = []
    for lam in np.linspace(ca_range_d3[0], ca_range_d3[1], 100):
        for k in np.linspace(ind_range_d3[0], ind_range_d3[1], 100):
            prod_posts.append(posterior_hd(lam, k))
    prod_width = max(prod_posts) - min(prod_posts)

    sum_width = ca_width + ind_width

    print("\n" + "=" * 70)
    print("CHECK 4: Section 5.3 credal set numbers")
    print("=" * 70)
    print(f"\n  Catch-all range: {ca_range_d3}, Individuation range: {ind_range_d3}")
    print(f"  Catch-all credal width:      {ca_width*100:.1f} pp (expected ~11.4)")
    print(f"  Individuation credal width:  {ind_width*100:.1f} pp (expected ~17.7)")
    print(f"  Sum of individual widths:    {sum_width*100:.1f} pp (expected ~29.1)")
    print(f"  Product credal width:        {prod_width*100:.1f} pp (expected ~31.8)")
    print(f"  Exceeds sum by:              {(prod_width - sum_width)*100:.1f} pp")

    ca_match = abs(ca_width * 100 - 11.4) < 1.0
    ind_match = abs(ind_width * 100 - 17.7) < 1.0
    prod_match = abs(prod_width * 100 - 31.8) < 1.5
    exceeds = prod_width > sum_width

    print(f"\n  CA width match:   {'YES' if ca_match else 'NO'}")
    print(f"  Ind width match:  {'YES' if ind_match else 'NO'}")
    print(f"  Prod width match: {'YES' if prod_match else 'NO'}")
    print(f"  Product > sum:    {'YES' if exceeds else 'NO'}")

    return ca_match and ind_match and prod_match and exceeds


def main():
    pos_w, neg_w = check_pairwise_correlation()
    comp_w, comp_min, comp_max = check_correlated_plus_redistribution()
    ca_w, ind_w, red_w = check_individual_gaps()
    credal_pass = check_credal_sets()

    print("\n" + "=" * 70)
    print("SUMMARY")
    print("=" * 70)
    print(f"  Best-case pairwise correlation:        {pos_w*100:.1f} pp")
    print(f"  Worst-case pairwise correlation:       {neg_w*100:.1f} pp")
    print(f"  Best pairwise + free redistribution:   {comp_w*100:.1f} pp")
    print(f"  Worst individual gap (individuation):  {ind_w*100:.1f} pp")
    print()

    if comp_w < ind_w:
        print(f"  NOTE: Under favorable correlation + free redistribution,")
        print(f"  the compound ({comp_w*100:.1f} pp) is SMALLER than the worst")
        print(f"  individual gap ({ind_w*100:.1f} pp).")
        if comp_min < 0.50 < comp_max:
            print(f"  However, it still SPANS the 0.50 decision threshold")
            print(f"  [{comp_min:.3f}, {comp_max:.3f}].")
    print()

    # Verify all claims match
    all_pass = True
    if abs(pos_w * 100 - 6.2) >= 1.0:
        print(f"  FAIL: positive correlation width {pos_w*100:.1f} pp != ~6.2 pp")
        all_pass = False
    if abs(neg_w * 100 - 40.5) >= 1.0:
        print(f"  FAIL: negative correlation width {neg_w*100:.1f} pp != ~40.5 pp")
        all_pass = False
    if abs(comp_w * 100 - 21.4) >= 1.0:
        print(f"  FAIL: correlated+redist width {comp_w*100:.1f} pp != ~21.4 pp")
        all_pass = False
    if not credal_pass:
        print(f"  FAIL: credal set numbers don't match Section 5.3")
        all_pass = False

    if all_pass:
        print("  ALL CHECKS PASSED ✓")
    else:
        print("  SOME CHECKS FAILED — review numbers")

    return all_pass


if __name__ == '__main__':
    main()
