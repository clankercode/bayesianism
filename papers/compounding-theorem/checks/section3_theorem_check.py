#!/usr/bin/env python3
"""
Focused verification of the Section 3 interaction claims.

This script is exploratory support for the paper's narrower claims:
1. P = N/(D) where N = p_i(rho) * l_i(E_j) and D = S(E_j,rho) + p_c(rho)*lambda
2. P is monotone decreasing in lambda
3. P is monotone decreasing in p_c (under proportional redistribution)
4. Different individuations produce different posterior ratios
5. The extrema of the compound range occur at corners of the parameter cube
6. The multiplicative guide and additive comparison can be checked directly

It is not treated as a standalone proof of a universal compounding theorem.
"""

import numpy as np


def posterior(p_i, l_i, S, p_c, lam):
    """Unified posterior P(H_i | E_j; lambda, rho)."""
    return p_i * l_i / (S + p_c * lam)


def scenario_A():
    """
    Scenario where individuation strongly affects the RATIO p_i*l_i / S.

    Key: individuation E_a makes H_1 look better relative to H_2,
    while E_b makes H_1 look worse. This creates a genuine individuation
    effect on the posterior RATIO, not just the posterior level.

    E_a: H_1's data is strong, H_2's data is weak -> high N/S for H_1
    E_b: H_1's data is moderate, H_2's data is also strong -> lower N/S for H_1
    """
    print("=" * 70)
    print("SCENARIO A: Strong individuation effect on posterior ratio")
    print("=" * 70)

    # Base priors (before redistribution)
    p1_base, p2_base = 0.45, 0.30  # p_c_base = 0.25

    # Two individuations:
    # E_a: H_1 fits data well, H_2 fits poorly
    l1_a, l2_a = 0.80, 0.25
    # E_b: H_1 fits data moderately, H_2 fits well too
    l1_b, l2_b = 0.55, 0.70

    # Catch-all lambda range
    lam_min, lam_max = 0.10, 0.75

    # Redistribution: p_c range
    p_c_min, p_c_max = 0.15, 0.35

    # Compute everything
    # Under redistribution, named priors scale proportionally:
    # p_i(p_c) = p_i_base * (1 - p_c) / (1 - p_c_base)
    p_c_base = 1 - p1_base - p2_base  # = 0.25

    def priors(p_c_val):
        scale = (1 - p_c_val) / (p1_base + p2_base)
        return p1_base * scale, p2_base * scale

    # ---- Individual gap ranges ----
    # Fix base values for the other two parameters
    lam_base = 0.40
    p_c_base_val = 0.25

    # Gap 1: Catch-all (vary lambda, fix individuation to weighted average, fix p_c)
    p1_v, p2_v = priors(p_c_base_val)
    l1_v = (l1_a + l1_b) / 2  # average individuation
    l2_v = (l2_a + l2_b) / 2
    S_v = p1_v * l1_v + p2_v * l2_v
    P_ca_max = posterior(p1_v, l1_v, S_v, p_c_base_val, lam_min)
    P_ca_min = posterior(p1_v, l1_v, S_v, p_c_base_val, lam_max)
    R_c = P_ca_max / P_ca_min

    # Gap 2: Individuation (vary E_j, fix lambda, fix p_c)
    p1_v, p2_v = priors(p_c_base_val)
    S_a = p1_v * l1_a + p2_v * l2_a
    S_b = p1_v * l1_b + p2_v * l2_b
    P_ind_a = posterior(p1_v, l1_a, S_a, p_c_base_val, lam_base)
    P_ind_b = posterior(p1_v, l1_b, S_b, p_c_base_val, lam_base)
    P_ind_max = max(P_ind_a, P_ind_b)
    P_ind_min = min(P_ind_a, P_ind_b)
    R_e = P_ind_max / P_ind_min

    # Gap 3: Redistribution (vary p_c, fix lambda, fix individuation)
    l1_v = (l1_a + l1_b) / 2
    l2_v = (l2_a + l2_b) / 2
    P_red_vals = []
    for p_c_val in [p_c_min, p_c_max]:
        p1_v, p2_v = priors(p_c_val)
        S_v = p1_v * l1_v + p2_v * l2_v
        P_red_vals.append(posterior(p1_v, l1_v, S_v, p_c_val, lam_base))
    R_r = max(P_red_vals) / min(P_red_vals)

    print(f"\n  Individual gap ratios (P_max/P_min):")
    print(f"    R_c (catch-all):       {R_c:.4f}  (Delta_c = {(R_c-1)*100:.1f}%)")
    print(f"    R_e (individuation):   {R_e:.4f}  (Delta_e = {(R_e-1)*100:.1f}%)")
    print(f"    R_r (redistribution):  {R_r:.4f}  (Delta_r = {(R_r-1)*100:.1f}%)")
    print(f"    Product: {R_c * R_e * R_r:.4f}")

    # ---- Compound range ----
    # Search all corners of the 3D parameter cube:
    # lambda in {lam_min, lam_max}
    # individuation in {E_a, E_b}
    # p_c in {p_c_min, p_c_max}

    corners = []
    print(f"\n  Corner analysis:")
    for lam_val in [lam_min, lam_max]:
        for ind_label, l1_v, l2_v in [('a', l1_a, l2_a), ('b', l1_b, l2_b)]:
            for p_c_val in [p_c_min, p_c_max]:
                p1_v, p2_v = priors(p_c_val)
                S_v = p1_v * l1_v + p2_v * l2_v
                P_v = posterior(p1_v, l1_v, S_v, p_c_val, lam_val)
                corners.append(P_v)
                print(f"    lam={lam_val:.2f}, E_{ind_label}, p_c={p_c_val:.2f}: "
                      f"P={P_v:.6f}  (N={p1_v*l1_v:.4f}, S={S_v:.4f})")

    P_comp_max = max(corners)
    P_comp_min = min(corners)
    R_total = P_comp_max / P_comp_min

    print(f"\n  Compound range: [{P_comp_min:.6f}, {P_comp_max:.6f}]")
    print(f"  R_total = {R_total:.4f}  (Delta_total = {(R_total-1)*100:.1f}%)")
    print(f"\n  Comparison:")
    print(f"    R_total =   {R_total:.4f}")
    print(f"    Product =   {R_c * R_e * R_r:.4f}")
    print(f"    Heuristic product comparison satisfied? {R_total >= R_c * R_e * R_r - 0.001}")

    # ---- Width analysis ----
    W_c = P_ca_max - P_ca_min
    W_e = P_ind_max - P_ind_min
    W_r = max(P_red_vals) - min(P_red_vals)
    W_total = P_comp_max - P_comp_min
    W_additive = W_c + W_e + W_r

    Delta_c = W_c / P_ca_min if P_ca_min > 0 else 0
    Delta_e = W_e / P_ind_min if P_ind_min > 0 else 0
    Delta_r = W_r / min(P_red_vals) if min(P_red_vals) > 0 else 0
    Delta_total = W_total / P_comp_min if P_comp_min > 0 else 0

    print(f"\n  Width analysis:")
    print(f"    W_c = {W_c:.4f} ({W_c*100:.1f} pp)")
    print(f"    W_e = {W_e:.4f} ({W_e*100:.1f} pp)")
    print(f"    W_r = {W_r:.4f} ({W_r*100:.1f} pp)")
    print(f"    Sum = {W_additive:.4f} ({W_additive*100:.1f} pp)")
    print(f"    Compound = {W_total:.4f} ({W_total*100:.1f} pp)")

    print(f"\n  Relative widths (Delta = W/P_min):")
    print(f"    Delta_c = {Delta_c:.4f} ({Delta_c*100:.1f}%)")
    print(f"    Delta_e = {Delta_e:.4f} ({Delta_e*100:.1f}%)")
    print(f"    Delta_r = {Delta_r:.4f} ({Delta_r*100:.1f}%)")
    print(f"    Sum = {(Delta_c + Delta_e + Delta_r):.4f}")
    print(f"    Mult = {((1+Delta_c)*(1+Delta_e)*(1+Delta_r)-1):.4f}")
    print(f"    Actual = {Delta_total:.4f}")

    # Cross-terms
    pairwise = Delta_c * Delta_e + Delta_c * Delta_r + Delta_e * Delta_r
    threeway = Delta_c * Delta_e * Delta_r
    print(f"\n  Cross-terms:")
    print(f"    Pairwise: {pairwise:.4f} ({pairwise*100:.1f}%)")
    print(f"    Three-way: {threeway:.4f} ({threeway*100:.1f}%)")
    print(f"    Total cross-terms: {(pairwise + threeway):.4f} ({(pairwise + threeway)*100:.1f}%)")

    return R_total, R_c, R_e, R_r


def theorem_proof_structure():
    """
    Explore the exact ratio decomposition behind the Section 3 analysis.

    The tempting but false stronger claim is: R_total >= R_c * R_e * R_r

    What survives is the exact numerator/denominator decomposition:
    P_max / P_min = [N_max / D_min] / [N_min / D_max]
                  = (N_max / N_min) * (D_max / D_min)

    where:
    - N = p_i(rho) * l_i(E_j)  [numerator]
    - D = S(E_j, rho) + p_c(rho) * lambda  [denominator]

    The individuation affects N through l_i(E_j).
    The catch-all affects D through lambda.
    The redistribution affects both N (through p_i) and D (through S and p_c).

    The ratio N_max/N_min captures the individuation + redistribution effect on the numerator.
    The ratio D_max/D_min captures all three effects on the denominator.
    """
    print("\n" + "=" * 70)
    print("THEOREM PROOF STRUCTURE")
    print("=" * 70)

    # The key decomposition for the proof:
    # P = N / D
    # N = p_i(rho) * l_i(E_j)
    # D = S(E_j, rho) + p_c(rho) * lambda
    #
    # P is maximized when N is max AND D is min.
    # P is minimized when N is min AND D is max.
    #
    # So R_total = P_max/P_min = (N_max/N_min) * (D_max/D_min)
    #
    # The question is: can we decompose this into individual gap contributions?
    #
    # Consider the "one-gap-at-a-time" ratios:
    # R_c = D_max(lambda only) / D_min(lambda only) holding individuation and redistribution fixed
    # R_e_num = N_max(individuation only) / N_min(individuation only)
    # R_e_den comes from how individuation affects S in the denominator
    # R_r comes from how redistribution affects both N and D
    #
    # The issue is that the gaps don't decompose cleanly into separate
    # multiplicative factors of N_max/N_min and D_max/D_min.
    # They INTERACT in D.

    # The correct theorem statement uses the ratio form directly:

    # Set up a clean scenario
    p1_base, p2_base = 0.45, 0.30
    p_c_base = 0.25

    # Individuations
    l1_a, l2_a = 0.80, 0.25  # H1 looks good
    l1_b, l2_b = 0.55, 0.70  # H1 looks less good

    lam_min, lam_max = 0.10, 0.75
    p_c_min, p_c_max = 0.15, 0.35

    def priors(p_c_val):
        scale = (1 - p_c_val) / (p1_base + p2_base)
        return p1_base * scale, p2_base * scale

    # Find the MAX posterior (search corners)
    # P = p1(rho)*l1(Ej) / (p1(rho)*l1(Ej) + p2(rho)*l2(Ej) + p_c(rho)*lambda)
    # For MAX P(H1): want l1 high and l2 low (individuation E_a), p_c low, lambda low
    # For MIN P(H1): want l1 low and l2 high (individuation E_b), p_c high, lambda high

    p1_max, p2_max = priors(p_c_min)
    N_max = p1_max * l1_a
    S_max_setting = p1_max * l1_a + p2_max * l2_a
    D_min = S_max_setting + p_c_min * lam_min
    P_max = N_max / D_min

    p1_min, p2_min = priors(p_c_max)
    N_min = p1_min * l1_b
    S_min_setting = p1_min * l1_b + p2_min * l2_b
    D_max = S_min_setting + p_c_max * lam_max
    P_min = N_min / D_max

    R_total = P_max / P_min

    print(f"\n  P_max = {P_max:.6f} at (E_a, p_c={p_c_min}, lam={lam_min})")
    print(f"  P_min = {P_min:.6f} at (E_b, p_c={p_c_max}, lam={lam_max})")
    print(f"  R_total = {R_total:.4f}")
    print(f"  W_total = {P_max - P_min:.4f} ({(P_max - P_min)*100:.1f} pp)")

    # Decompose R_total:
    # R_total = (N_max/N_min) * (D_max/D_min)
    N_ratio = N_max / N_min
    D_ratio = D_max / D_min
    print(f"\n  Decomposition: R_total = (N_max/N_min) * (D_max/D_min)")
    print(f"    N_max/N_min = {N_ratio:.4f}")
    print(f"    D_max/D_min = {D_ratio:.4f}")
    print(f"    Product = {N_ratio * D_ratio:.4f} (should = R_total = {R_total:.4f})")
    assert abs(N_ratio * D_ratio - R_total) < 1e-10

    # Now the question: how much does each gap contribute to N_ratio and D_ratio?

    # N = p_i(rho) * l_i(E_j)
    # N changes with individuation (l_i changes) and redistribution (p_i changes)
    # but NOT with catch-all lambda.

    # D = S(E_j, rho) + p_c(rho) * lambda
    # D changes with all three: individuation (S changes), redistribution (S and p_c change),
    # and catch-all (lambda changes).

    # So the catch-all contributes ONLY through D, while individuation and redistribution
    # contribute through BOTH N and D. This asymmetry is why the interaction is non-trivial.

    # The catch-all contribution to D_ratio:
    # Holding E_j and rho at their respective extreme settings:
    # D_max uses lam_max; D_min uses lam_min.
    # The catch-all-only ratio at the D_max setting (E_b, p_c_max):
    D_at_lam_max = S_min_setting + p_c_max * lam_max
    D_at_lam_min = S_min_setting + p_c_max * lam_min
    R_c_at_worst = D_at_lam_max / D_at_lam_min

    # And at the D_min setting (E_a, p_c_min):
    D_at_lam_max_best = S_max_setting + p_c_min * lam_max
    D_at_lam_min_best = S_max_setting + p_c_min * lam_min
    R_c_at_best = D_at_lam_max_best / D_at_lam_min_best

    print(f"\n  Catch-all contribution to D_ratio:")
    print(f"    At worst setting (E_b, p_c_max): R_c = {R_c_at_worst:.4f}")
    print(f"    At best setting (E_a, p_c_min):  R_c = {R_c_at_best:.4f}")
    print(f"    The catch-all effect is AMPLIFIED at the worst setting (higher p_c).")
    print(f"    This is the catch-all x redistribution interaction.")

    # Key insight for the paper's running example:
    # Let's compute a calibrated scenario where the relative gaps are moderate
    # and the compound ratio is large.
    print("\n\n" + "=" * 70)
    print("CALIBRATED SCENARIO: Moderate relative gaps, large compound ratio")
    print("=" * 70)

    # Calibrate parameters so the relative gaps stay moderate while the
    # compound ratio remains large.
    # Use 3 named hypotheses for realism
    p_priors = [0.35, 0.30, 0.15]  # p_c = 0.20
    p_c_cal = 0.20

    # Individuation E_a vs E_b (for H_1):
    # E_a: H_1 looks distinctive; E_b: H_1 looks average
    lik_a = [0.75, 0.35, 0.20]  # H_1 is best
    lik_b = [0.55, 0.50, 0.40]  # H_1 barely leads

    # Lambda range
    lam_cal_min, lam_cal_max = 0.20, 0.60

    # p_c range
    pc_cal_min, pc_cal_max = 0.12, 0.28

    def cal_priors(p_c_val):
        orig_total = sum(p_priors)
        scale = (1 - p_c_val) / orig_total
        return [p * scale for p in p_priors]

    # Individual gaps at base values
    lam_cal_base = 0.40
    pc_cal_base = 0.20
    lik_base = [(a+b)/2 for a, b in zip(lik_a, lik_b)]

    # Base posterior
    ps = cal_priors(pc_cal_base)
    S_cal = sum(p*l for p, l in zip(ps, lik_base))
    P_cal_base = ps[0] * lik_base[0] / (S_cal + pc_cal_base * lam_cal_base)
    print(f"\n  Base posterior P(H_1|E) = {P_cal_base:.4f}")

    # Catch-all gap
    P_c_max = ps[0] * lik_base[0] / (S_cal + pc_cal_base * lam_cal_min)
    P_c_min = ps[0] * lik_base[0] / (S_cal + pc_cal_base * lam_cal_max)
    W_c = P_c_max - P_c_min
    Delta_c = W_c / P_c_min

    # Individuation gap
    ps_b = cal_priors(pc_cal_base)
    S_a = sum(p*l for p, l in zip(ps_b, lik_a))
    S_b = sum(p*l for p, l in zip(ps_b, lik_b))
    P_e_a = ps_b[0] * lik_a[0] / (S_a + pc_cal_base * lam_cal_base)
    P_e_b = ps_b[0] * lik_b[0] / (S_b + pc_cal_base * lam_cal_base)
    P_e_max = max(P_e_a, P_e_b)
    P_e_min = min(P_e_a, P_e_b)
    W_e = P_e_max - P_e_min
    Delta_e = W_e / P_e_min

    # Redistribution gap
    P_r_vals = []
    for pc_v in [pc_cal_min, pc_cal_max]:
        ps_v = cal_priors(pc_v)
        S_v = sum(p*l for p, l in zip(ps_v, lik_base))
        P_r_vals.append(ps_v[0] * lik_base[0] / (S_v + pc_v * lam_cal_base))
    W_r = max(P_r_vals) - min(P_r_vals)
    Delta_r = W_r / min(P_r_vals)

    print(f"\n  Individual gaps:")
    print(f"    Catch-all:       W={W_c:.4f} ({W_c*100:.1f} pp), Delta={Delta_c:.4f} ({Delta_c*100:.1f}%)")
    print(f"    Individuation:   W={W_e:.4f} ({W_e*100:.1f} pp), Delta={Delta_e:.4f} ({Delta_e*100:.1f}%)")
    print(f"    Redistribution:  W={W_r:.4f} ({W_r*100:.1f} pp), Delta={Delta_r:.4f} ({Delta_r*100:.1f}%)")

    # Compound
    all_corners = []
    for lam_v in [lam_cal_min, lam_cal_max]:
        for lik_v, ind_label in [(lik_a, 'a'), (lik_b, 'b')]:
            for pc_v in [pc_cal_min, pc_cal_max]:
                ps_v = cal_priors(pc_v)
                S_v = sum(p*l for p, l in zip(ps_v, lik_v))
                P_v = ps_v[0] * lik_v[0] / (S_v + pc_v * lam_v)
                all_corners.append(P_v)

    P_comp_max = max(all_corners)
    P_comp_min = min(all_corners)
    W_total = P_comp_max - P_comp_min
    Delta_total = W_total / P_comp_min

    additive = Delta_c + Delta_e + Delta_r
    multiplicative = (1 + Delta_c) * (1 + Delta_e) * (1 + Delta_r) - 1
    pairwise = Delta_c * Delta_e + Delta_c * Delta_r + Delta_e * Delta_r
    threeway = Delta_c * Delta_e * Delta_r

    print(f"\n  Compound gap:")
    print(f"    Range: [{P_comp_min:.4f}, {P_comp_max:.4f}]")
    print(f"    W = {W_total:.4f} ({W_total*100:.1f} pp)")
    print(f"    Delta_total = {Delta_total:.4f} ({Delta_total*100:.1f}%)")
    print(f"\n  Comparison:")
    print(f"    Additive:       {additive:.4f} ({additive*100:.1f}%)")
    print(f"    Multiplicative: {multiplicative:.4f} ({multiplicative*100:.1f}%)")
    print(f"    Actual:         {Delta_total:.4f} ({Delta_total*100:.1f}%)")
    print(f"\n  Cross-terms:")
    print(f"    Pairwise:  {pairwise:.4f} ({pairwise*100:.1f}%)")
    print(f"    Three-way: {threeway:.4f} ({threeway*100:.1f}%)")
    print(f"    Total:     {(pairwise + threeway):.4f} ({(pairwise + threeway)*100:.1f}%)")
    print(f"\n  Actual >= Multiplicative? {Delta_total >= multiplicative - 0.001}")


if __name__ == '__main__':
    scenario_A()
    theorem_proof_structure()
