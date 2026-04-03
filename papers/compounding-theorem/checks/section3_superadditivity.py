#!/usr/bin/env python3
"""
Computational scan of super-additivity in the tested parameter grid.

The key question is whether Delta_total > Delta_c + Delta_e + Delta_r
holds in the scenarios used to support Section 3. This script is explicitly
computational; it does not claim to settle the universal case.

The claim: the RATIO P_max/P_min for the compound is strictly larger than
any individual ratio. This is trivially true. The interesting claim is
about widths (differences, not ratios).

For WIDTHS: is W_total > W_c + W_e + W_r always true?
The answer is NO (as we saw: -1.0pp). Widths can be sub-additive
because the ranges overlap in posterior space.

For RATIOS: is Delta_total > Delta_c + Delta_e + Delta_r always true?
Let's check extensively.

The ratio Delta = (P_max - P_min) / P_min = R - 1.
So the question is: is R_total - 1 > (R_c - 1) + (R_e - 1) + (R_r - 1)?
i.e., is R_total > R_c + R_e + R_r - 2?

Actually wait. The multiplicative expansion gives:
(1 + Delta_c)(1 + Delta_e)(1 + Delta_r) - 1
= Delta_c + Delta_e + Delta_r + pairwise + threeway

So if Delta_total >= multiplicative, then Delta_total >= additive + cross_terms.
Since cross_terms >= 0 (all Deltas are >= 0), we'd have Delta_total >= additive.

But we showed Delta_total is BELOW multiplicative (ratio ~0.96-0.99).
So we can't use that route. We need to check if Delta_total > additive directly.

The path decomposition tells us:
R_total = R_1_step * R_2_step * R_3_step

where R_i_step is the ratio from changing parameter i at the settings
already changed by previous steps. Since R_i_step >= 1 for each step
(each step moves toward the optimum), we have:

R_total >= max(R_1_step * R_2_step, R_1_step * R_3_step, R_2_step * R_3_step) >= product of any two

And:
Delta_total = R_total - 1 = R_1 * R_2 * R_3 - 1

while:
Delta_c + Delta_e + Delta_r = (R_c - 1) + (R_e - 1) + (R_r - 1)

These use DIFFERENT R values! The path R values are evaluated at extreme settings,
while the base R values are evaluated at midpoints.

Let me just do a massive scan to check if Delta_total > additive holds
throughout the tested grid.
"""

import numpy as np
from itertools import product

def cal_priors(p_priors, p_c_val):
    orig_total = sum(p_priors)
    scale = (1 - p_c_val) / orig_total
    return [p * scale for p in p_priors]


def compute_deltas(p_priors, lik_a, lik_b, lam_range, pc_range):
    """Compute all Delta values for a given scenario."""
    lam_min, lam_max = lam_range
    pc_min, pc_max = pc_range
    lam_base = (lam_min + lam_max) / 2
    pc_base = (pc_min + pc_max) / 2

    lik_mid = [(a+b)/2 for a, b in zip(lik_a, lik_b)]

    # Compound range (corners)
    corners = []
    for lam_v in [lam_min, lam_max]:
        for lik_v in [lik_a, lik_b]:
            for pc_v in [pc_min, pc_max]:
                ps_v = cal_priors(p_priors, pc_v)
                S_v = sum(p*l for p, l in zip(ps_v, lik_v))
                P_v = ps_v[0] * lik_v[0] / (S_v + pc_v * lam_v)
                corners.append(P_v)
    P_max = max(corners)
    P_min = min(corners)
    Delta_total = (P_max - P_min) / P_min if P_min > 0 else float('inf')

    # Individual gaps at base values
    ps_base = cal_priors(p_priors, pc_base)
    S_mid = sum(p*l for p, l in zip(ps_base, lik_mid))

    P_c_hi = ps_base[0] * lik_mid[0] / (S_mid + pc_base * lam_min)
    P_c_lo = ps_base[0] * lik_mid[0] / (S_mid + pc_base * lam_max)
    Delta_c = (P_c_hi - P_c_lo) / P_c_lo if P_c_lo > 0 else 0

    S_a = sum(p*l for p, l in zip(ps_base, lik_a))
    S_b = sum(p*l for p, l in zip(ps_base, lik_b))
    P_e_a = ps_base[0] * lik_a[0] / (S_a + pc_base * lam_base)
    P_e_b = ps_base[0] * lik_b[0] / (S_b + pc_base * lam_base)
    Delta_e = abs(P_e_a - P_e_b) / min(P_e_a, P_e_b) if min(P_e_a, P_e_b) > 0 else 0

    P_r_vals = []
    for pc_v in [pc_min, pc_max]:
        ps_v = cal_priors(p_priors, pc_v)
        S_v = sum(p*l for p, l in zip(ps_v, lik_mid))
        P_r_vals.append(ps_v[0] * lik_mid[0] / (S_v + pc_v * lam_base))
    Delta_r = (max(P_r_vals) - min(P_r_vals)) / min(P_r_vals) if min(P_r_vals) > 0 else 0

    additive = Delta_c + Delta_e + Delta_r
    multiplicative = (1 + Delta_c) * (1 + Delta_e) * (1 + Delta_r) - 1

    return Delta_total, Delta_c, Delta_e, Delta_r, additive, multiplicative


def main():
    print("=" * 70)
    print("EXTENSIVE SCAN: Is Delta_total > additive always?")
    print("=" * 70)

    violations_additive = 0
    violations_mult = 0
    total_scenarios = 0
    min_ratio_to_add = float('inf')
    min_ratio_to_mult = float('inf')

    # Scan over many scenarios
    prior_configs = [
        [0.35, 0.30, 0.15],
        [0.50, 0.20, 0.10],
        [0.30, 0.30, 0.20],
        [0.40, 0.25, 0.10],
    ]

    lik_configs = [
        # (lik_a, lik_b) — two individuations
        ([0.75, 0.35, 0.20], [0.55, 0.50, 0.40]),
        ([0.80, 0.30, 0.15], [0.50, 0.60, 0.45]),
        ([0.70, 0.40, 0.30], [0.60, 0.55, 0.35]),
        ([0.90, 0.20, 0.10], [0.45, 0.70, 0.50]),
    ]

    lam_configs = [
        (0.10, 0.50), (0.10, 0.70), (0.20, 0.60), (0.05, 0.80),
    ]

    pc_configs = [
        (0.10, 0.25), (0.10, 0.35), (0.15, 0.30), (0.05, 0.40),
    ]

    for p_priors in prior_configs:
        for lik_a, lik_b in lik_configs:
            for lam_range in lam_configs:
                for pc_range in pc_configs:
                    total_scenarios += 1
                    try:
                        dt, dc, de, dr, add, mult = compute_deltas(
                            p_priors, lik_a, lik_b, lam_range, pc_range)
                    except:
                        continue

                    if add > 0:
                        ratio_to_add = dt / add
                        min_ratio_to_add = min(min_ratio_to_add, ratio_to_add)
                        if dt < add - 0.001:
                            violations_additive += 1

                    if mult > 0:
                        ratio_to_mult = dt / mult
                        min_ratio_to_mult = min(min_ratio_to_mult, ratio_to_mult)
                        if dt < mult - 0.001:
                            violations_mult += 1

    print(f"\n  Total scenarios tested: {total_scenarios}")
    print(f"\n  Super-additivity (Delta_total > additive):")
    print(f"    Violations: {violations_additive}")
    print(f"    Min ratio (actual/additive): {min_ratio_to_add:.4f}")
    print(f"\n  Multiplicative guide (compare Delta_total to multiplicative):")
    print(f"    Violations: {violations_mult}")
    print(f"    Min ratio (actual/multiplicative): {min_ratio_to_mult:.4f}")

    # ============================================================
    # More precise check: the bound Delta_total >= additive
    # ============================================================
    print("\n\n" + "=" * 70)
    print("PRECISE CHECK: Super-additivity for the example scenario")
    print("=" * 70)

    p_priors = [0.35, 0.30, 0.15]
    lik_a = [0.75, 0.35, 0.20]
    lik_b = [0.55, 0.50, 0.40]
    lam_range = (0.20, 0.60)
    pc_range = (0.12, 0.28)

    dt, dc, de, dr, add, mult = compute_deltas(
        p_priors, lik_a, lik_b, lam_range, pc_range)

    print(f"  Delta_c = {dc:.4f} ({dc*100:.1f}%)")
    print(f"  Delta_e = {de:.4f} ({de*100:.1f}%)")
    print(f"  Delta_r = {dr:.4f} ({dr*100:.1f}%)")
    print(f"  Additive = {add:.4f} ({add*100:.1f}%)")
    print(f"  Multiplicative = {mult:.4f} ({mult*100:.1f}%)")
    print(f"  Actual = {dt:.4f} ({dt*100:.1f}%)")
    print(f"  Excess over additive = {(dt-add):.4f} ({(dt-add)*100:.1f}%)")
    print(f"  Excess over multiplicative = {(dt-mult):.4f} ({(dt-mult)*100:.1f}%)")


if __name__ == '__main__':
    main()
