#!/usr/bin/env python3
"""
Exploratory exact analysis of the Section 3 interaction structure.

The correct theorem formulation: the compound ratio R_total
factors EXACTLY as:
  R_total = (N_max/N_min) * (D_max/D_min)

where the numerator ratio captures individuation + redistribution
and the denominator ratio captures all three gaps.

The key insight: the gaps do NOT compound independently via the stronger
product inequality
  R_total >= R_c * R_e * R_r
because the individual R_c, R_e, R_r are computed at base values
for the other parameters. At the extreme corners, the interactions
change the effective ratios.

The correct formulation uses the DIRECT decomposition:
  P_max = max over (lambda, E_j, rho) of P(H_i | E_j; lambda, rho)
  P_min = min over (lambda, E_j, rho) of P(H_i | E_j; lambda, rho)
  Delta_total = (P_max - P_min) / P_min

And the exploratory question was:
1. Does Delta_total > Delta_c + Delta_e + Delta_r hold universally?
   ... actually this isn't always straightforward either. Let me check.

2. The relative ratio form:
   R_total = R_c(at worst) * R_e(at worst) * R_r(at worst) / overlap
   where "at worst" means evaluating each gap's ratio at the parameter
   settings that maximize its effect.

Let me work out what's actually provable.
"""

import numpy as np

def posterior(p_i, l_i, S, p_c, lam):
    return p_i * l_i / (S + p_c * lam)

# The EXACT decomposition:
# P(H_i | E_j; lambda, rho) = p_i(rho) * l_i(E_j) / [S(E_j, rho) + p_c(rho) * lambda]
#
# Define:
#   N(E_j, rho) = p_i(rho) * l_i(E_j)          [numerator]
#   D(E_j, rho, lambda) = S(E_j, rho) + p_c(rho) * lambda   [denominator]
#
# Then P = N/D, and P is:
# - Increasing in N (more prior, better likelihood -> higher posterior)
# - Decreasing in D (bigger denominator -> lower posterior)
#
# For P_max: maximize N, minimize D
# For P_min: minimize N, maximize D
#
# N depends on: individuation (l_i) and redistribution (p_i)
# D depends on: individuation (S), redistribution (S, p_c), and catch-all (lambda)
#
# CRUCIAL INSIGHT: N and D are NOT independent.
# They share the individuation parameter (l_i affects both N and S)
# and the redistribution parameter (p_i affects both N and S).
#
# But their monotonicity directions may differ!
# N = p_i * l_i: wants l_i high for P_max
# S = sum p_k * l_k: l_i contributes to S, so high l_i also increases S (increases D)
# The NET effect on P = N/D when l_i increases depends on
# whether l_i > S/p_i or not (i.e., whether H_i is above or below average).
#
# For H_i above average (l_i > S/p_i), increasing l_i increases P.
# For H_i below average, increasing l_i decreases P.
#
# This is a key subtlety for the individuation interaction!

# ============================================================
# THE CORRECT THEOREM STATEMENT
# ============================================================
#
# Let F be the set of feasible parameter triples (lambda, E_j, rho).
# Let P_max = max_{(lambda,E_j,rho) in F} P(H_i | E_j; lambda, rho)
# Let P_min = min_{(lambda,E_j,rho) in F} P(H_i | E_j; lambda, rho)
#
# Theorem (Compounding):
# If the feasible set F is a product set F = Lambda x E x Rho,
# where Lambda = [lambda_min, lambda_max], E = {E_1, ..., E_m},
# and Rho corresponds to p_c in [p_c_min, p_c_max] with proportional rescaling,
# then:
#
# (i) The extremes P_max and P_min are achieved at corners of the parameter space.
#
# (ii) The compound ratio satisfies:
#     R_total = P_max / P_min >= R_lambda * R_pc
#     where R_lambda = D(max lambda) / D(min lambda) at the settings achieving P_min
#     and R_pc accounts for the redistribution effect at those settings.
#
# Actually, let me think about what's actually PROVABLE and USEFUL.
#
# The simplest true statement is:
# P_max/P_min >= max(R_c, R_e, R_r)
# i.e., the compound ratio is at least as large as any individual ratio.
# But this is trivial.
#
# A stronger statement:
# The WIDTH of the compound range satisfies:
# W_total >= max(W_c, W_e, W_r)
# Also trivial.
#
# The INTERESTING claim is quantitative:
# W_total is STRICTLY LARGER than any single W,
# and the cross-terms show WHY.
#
# Let me verify the exact factored form.

def exact_decomposition():
    print("=" * 70)
    print("EXACT DECOMPOSITION OF COMPOUND RATIO")
    print("=" * 70)

    # Setup
    p_priors = [0.35, 0.30, 0.15]
    p_c_base_val = 0.20

    lik_a = [0.75, 0.35, 0.20]  # H1 distinctive
    lik_b = [0.55, 0.50, 0.40]  # H1 average

    lam_min, lam_max = 0.20, 0.60
    pc_min, pc_max = 0.12, 0.28

    def cal_priors(p_c_val):
        orig_total = sum(p_priors)
        scale = (1 - p_c_val) / orig_total
        return [p * scale for p in p_priors]

    # Find P_max and P_min at corners
    best_P = -1
    worst_P = 2
    best_params = None
    worst_params = None

    for lam_v in [lam_min, lam_max]:
        for lik_v, ind_label in [(lik_a, 'a'), (lik_b, 'b')]:
            for pc_v in [pc_min, pc_max]:
                ps_v = cal_priors(pc_v)
                S_v = sum(p*l for p, l in zip(ps_v, lik_v))
                N_v = ps_v[0] * lik_v[0]
                D_v = S_v + pc_v * lam_v
                P_v = N_v / D_v
                if P_v > best_P:
                    best_P = P_v
                    best_params = (lam_v, lik_v, pc_v, ind_label, N_v, D_v)
                if P_v < worst_P:
                    worst_P = P_v
                    worst_params = (lam_v, lik_v, pc_v, ind_label, N_v, D_v)

    lam_best, lik_best, pc_best, ind_best, N_best, D_best = best_params
    lam_worst, lik_worst, pc_worst, ind_worst, N_worst, D_worst = worst_params

    print(f"\n  P_max = {best_P:.6f} at (lam={lam_best}, E_{ind_best}, pc={pc_best})")
    print(f"    N = {N_best:.6f}, D = {D_best:.6f}")
    print(f"  P_min = {worst_P:.6f} at (lam={lam_worst}, E_{ind_worst}, pc={pc_worst})")
    print(f"    N = {N_worst:.6f}, D = {D_worst:.6f}")

    R_total = best_P / worst_P
    print(f"\n  R_total = {R_total:.6f}")
    print(f"  = (N_max/N_min) * (D_max/D_min)")
    print(f"  = ({N_best/N_worst:.6f}) * ({D_worst/D_best:.6f})")
    print(f"  = {(N_best/N_worst) * (D_worst/D_best):.6f}")

    # Now do the chain decomposition.
    # We can get from P_min to P_max by changing one parameter at a time.
    # The order matters! Let's try all orderings.

    # Path 1: lambda first, then individuation, then redistribution
    # Start: (lam_worst, E_worst, pc_worst) -> P_min
    # Step 1: change lambda: (lam_best, E_worst, pc_worst)
    ps_v = cal_priors(pc_worst)
    S_v = sum(p*l for p, l in zip(ps_v, lik_worst))
    P_step1 = ps_v[0] * lik_worst[0] / (S_v + pc_worst * lam_best)
    R_lam_step = P_step1 / worst_P

    # Step 2: change individuation: (lam_best, E_best, pc_worst)
    ps_v = cal_priors(pc_worst)
    S_v = sum(p*l for p, l in zip(ps_v, lik_best))
    P_step2 = ps_v[0] * lik_best[0] / (S_v + pc_worst * lam_best)
    R_ind_step = P_step2 / P_step1

    # Step 3: change redistribution: (lam_best, E_best, pc_best) -> P_max
    R_red_step = best_P / P_step2

    print(f"\n  Path 1: lambda -> individuation -> redistribution")
    print(f"    R_lambda = {R_lam_step:.6f}")
    print(f"    R_indiv  = {R_ind_step:.6f}")
    print(f"    R_redist = {R_red_step:.6f}")
    print(f"    Product  = {R_lam_step * R_ind_step * R_red_step:.6f} (should = {R_total:.6f})")

    # Path 2: redistribution first, then lambda, then individuation
    ps_v = cal_priors(pc_best)
    S_v = sum(p*l for p, l in zip(ps_v, lik_worst))
    P_path2_step1 = ps_v[0] * lik_worst[0] / (S_v + pc_best * lam_worst)
    R_red_first = P_path2_step1 / worst_P

    S_v = sum(p*l for p, l in zip(ps_v, lik_worst))
    P_path2_step2 = ps_v[0] * lik_worst[0] / (S_v + pc_best * lam_best)
    R_lam_second = P_path2_step2 / P_path2_step1

    R_ind_third = best_P / P_path2_step2

    print(f"\n  Path 2: redistribution -> lambda -> individuation")
    print(f"    R_redist = {R_red_first:.6f}")
    print(f"    R_lambda = {R_lam_second:.6f}")
    print(f"    R_indiv  = {R_ind_third:.6f}")
    print(f"    Product  = {R_red_first * R_lam_second * R_ind_third:.6f}")

    # KEY OBSERVATION: The individual step ratios DEPEND ON THE ORDER.
    # This is exactly the interaction. The effective catch-all ratio
    # changes depending on what redistribution and individuation settings
    # are already in place.

    print(f"\n  KEY OBSERVATION:")
    print(f"  R_lambda in Path 1 ({R_lam_step:.4f}) != R_lambda in Path 2 ({R_lam_second:.4f})")
    print(f"  The catch-all's effective ratio changes depending on the redistribution setting.")
    print(f"  This IS the pairwise interaction.")

    # The CORRECT theorem statement:
    # R_total = R_1 * R_2 * R_3 where the R_i are PATH-DEPENDENT step ratios.
    # The product is EXACT (it's a telescoping product).
    # But the step ratios differ from the "individual gap ratios" computed at base values.
    # The interaction is captured by the DIFFERENCE between the step ratios
    # and the base-value ratios.

    # For the additive width decomposition:
    # W_total = P_max - P_min
    # = (P_step1 - P_min) + (P_step2 - P_step1) + (P_max - P_step2)
    # = W_lam + W_ind + W_red   (along this path)

    W_lam = P_step1 - worst_P
    W_ind = P_step2 - P_step1
    W_red = best_P - P_step2

    print(f"\n  Width decomposition along Path 1:")
    print(f"    W_lambda = {W_lam:.4f} ({W_lam*100:.1f} pp)")
    print(f"    W_indiv  = {W_ind:.4f} ({W_ind*100:.1f} pp)")
    print(f"    W_redist = {W_red:.4f} ({W_red*100:.1f} pp)")
    print(f"    Sum      = {(W_lam + W_ind + W_red):.4f} = W_total = {(best_P - worst_P):.4f}")

    # Compare to individual widths at base values
    lam_base = 0.40
    pc_base = 0.20

    # W_c at base
    ps_base = cal_priors(pc_base)
    lik_mid = [(a+b)/2 for a, b in zip(lik_a, lik_b)]
    S_mid = sum(p*l for p, l in zip(ps_base, lik_mid))
    P_c_max_base = ps_base[0] * lik_mid[0] / (S_mid + pc_base * lam_min)
    P_c_min_base = ps_base[0] * lik_mid[0] / (S_mid + pc_base * lam_max)
    W_c_base = P_c_max_base - P_c_min_base

    # W_e at base
    S_a_base = sum(p*l for p, l in zip(ps_base, lik_a))
    S_b_base = sum(p*l for p, l in zip(ps_base, lik_b))
    P_e_a = ps_base[0] * lik_a[0] / (S_a_base + pc_base * lam_base)
    P_e_b = ps_base[0] * lik_b[0] / (S_b_base + pc_base * lam_base)
    W_e_base = abs(P_e_a - P_e_b)

    # W_r at base
    P_r_vals = []
    for pc_v in [pc_min, pc_max]:
        ps_v = cal_priors(pc_v)
        S_v = sum(p*l for p, l in zip(ps_v, lik_mid))
        P_r_vals.append(ps_v[0] * lik_mid[0] / (S_v + pc_v * lam_base))
    W_r_base = max(P_r_vals) - min(P_r_vals)

    print(f"\n  Comparison: path widths vs base-value widths:")
    print(f"    Catch-all:      path={W_lam:.4f} vs base={W_c_base:.4f}")
    print(f"    Individuation:  path={W_ind:.4f} vs base={W_e_base:.4f}")
    print(f"    Redistribution: path={W_red:.4f} vs base={W_r_base:.4f}")
    print(f"    Path sum = {(W_lam + W_ind + W_red):.4f} = W_total")
    print(f"    Base sum = {(W_c_base + W_e_base + W_r_base):.4f}")

    # The interaction shows up as the DIFFERENCE:
    interaction_total = (best_P - worst_P) - (W_c_base + W_e_base + W_r_base)
    print(f"\n  Interaction (compound - sum of base widths) = {interaction_total:.4f} ({interaction_total*100:.1f} pp)")

    # This can be positive or negative!
    # Positive: gaps reinforce each other (super-additive)
    # Negative: gaps partially overlap in posterior space (sub-additive)

    print(f"\n  The interaction is {'POSITIVE (super-additive)' if interaction_total > 0 else 'NEGATIVE (sub-additive)'}")
    print(f"  This means the gaps {'reinforce' if interaction_total > 0 else 'partially overlap with'} each other in this scenario.")

    # ============================================================
    # THE REAL THEOREM: super-additivity of the RATIO
    # ============================================================
    print("\n\n" + "=" * 70)
    print("THE REAL THEOREM: RATIO-FORM COMPOUNDING")
    print("=" * 70)

    # The ratio form is the right framing because:
    # R_total = P_max/P_min is ALWAYS >= max(R_c, R_e, R_r)
    # And the PRODUCT decomposition R_total = step1 * step2 * step3
    # shows that EACH STEP contributes multiplicatively.
    #
    # The step ratios at the extremes are at least as large as the
    # step ratios at base values? Let's check.

    # R_lambda at worst redistribution (pc_worst) >= R_lambda at base (pc_base)?
    R_lam_at_worst_pc = (S_v + pc_worst * lam_max) / (S_v + pc_worst * lam_min)
    # But S_v depends on which individuation...

    # Actually, the theorem should be:
    # The posterior range [P_min, P_max] contains the range from ANY single gap.
    # AND: the width is AT LEAST as large as any single gap width.
    # AND: the interaction produces additional indeterminacy beyond any single gap.
    # The multiplicative structure (1+Delta_c)(1+Delta_e)(1+Delta_r)-1 arises
    # as the NATURAL EXPANSION of the ratio decomposition, with the cross-terms
    # being the interaction contribution.

    # Let's compute what fraction of Delta_total comes from interactions:
    Delta_c_base = W_c_base / P_c_min_base
    Delta_e_base = W_e_base / min(P_e_a, P_e_b)
    Delta_r_base = W_r_base / min(P_r_vals)
    Delta_total = (best_P - worst_P) / worst_P

    additive = Delta_c_base + Delta_e_base + Delta_r_base
    multiplicative = (1 + Delta_c_base) * (1 + Delta_e_base) * (1 + Delta_r_base) - 1
    pairwise_terms = (Delta_c_base * Delta_e_base +
                      Delta_c_base * Delta_r_base +
                      Delta_e_base * Delta_r_base)
    threeway_term = Delta_c_base * Delta_e_base * Delta_r_base

    print(f"\n  Base-value relative indeterminacies:")
    print(f"    Delta_c = {Delta_c_base:.4f} ({Delta_c_base*100:.1f}%)")
    print(f"    Delta_e = {Delta_e_base:.4f} ({Delta_e_base*100:.1f}%)")
    print(f"    Delta_r = {Delta_r_base:.4f} ({Delta_r_base*100:.1f}%)")
    print(f"\n  Additive prediction:       {additive:.4f} ({additive*100:.1f}%)")
    print(f"  Multiplicative prediction: {multiplicative:.4f} ({multiplicative*100:.1f}%)")
    print(f"    of which pairwise:       {pairwise_terms:.4f} ({pairwise_terms*100:.1f}%)")
    print(f"    of which three-way:      {threeway_term:.4f} ({threeway_term*100:.1f}%)")
    print(f"  Actual Delta_total:        {Delta_total:.4f} ({Delta_total*100:.1f}%)")

    # ============================================================
    # SCAN: For what parameter regimes is compound > multiplicative?
    # ============================================================
    print("\n\n" + "=" * 70)
    print("PARAMETER SCAN: compound vs multiplicative prediction")
    print("=" * 70)

    results = []
    for lam_range in [(0.1, 0.5), (0.1, 0.7), (0.2, 0.6), (0.3, 0.7)]:
        for pc_range in [(0.10, 0.25), (0.10, 0.35), (0.15, 0.30), (0.15, 0.40)]:
            lam_min_v, lam_max_v = lam_range
            pc_min_v, pc_max_v = pc_range

            # Compound
            corners = []
            for lam_v in [lam_min_v, lam_max_v]:
                for lik_v in [lik_a, lik_b]:
                    for pc_v in [pc_min_v, pc_max_v]:
                        ps_v = cal_priors(pc_v)
                        S_v = sum(p*l for p, l in zip(ps_v, lik_v))
                        P_v = ps_v[0] * lik_v[0] / (S_v + pc_v * lam_v)
                        corners.append(P_v)
            P_comp_max = max(corners)
            P_comp_min = min(corners)
            Delta_total_v = (P_comp_max - P_comp_min) / P_comp_min

            # Individual at base
            lam_base_v = (lam_min_v + lam_max_v) / 2
            pc_base_v = (pc_min_v + pc_max_v) / 2

            ps_base = cal_priors(pc_base_v)
            S_mid_v = sum(p*l for p, l in zip(ps_base, lik_mid))

            P_c_hi = ps_base[0] * lik_mid[0] / (S_mid_v + pc_base_v * lam_min_v)
            P_c_lo = ps_base[0] * lik_mid[0] / (S_mid_v + pc_base_v * lam_max_v)
            dc = (P_c_hi - P_c_lo) / P_c_lo

            S_a_v = sum(p*l for p, l in zip(ps_base, lik_a))
            S_b_v = sum(p*l for p, l in zip(ps_base, lik_b))
            P_ea = ps_base[0] * lik_a[0] / (S_a_v + pc_base_v * lam_base_v)
            P_eb = ps_base[0] * lik_b[0] / (S_b_v + pc_base_v * lam_base_v)
            de = abs(P_ea - P_eb) / min(P_ea, P_eb)

            P_r_lo = None
            P_r_hi = None
            for pc_v in [pc_min_v, pc_max_v]:
                ps_v = cal_priors(pc_v)
                S_v = sum(p*l for p, l in zip(ps_v, lik_mid))
                P_rv = ps_v[0] * lik_mid[0] / (S_v + pc_v * lam_base_v)
                if P_r_lo is None or P_rv < P_r_lo:
                    P_r_lo = P_rv
                if P_r_hi is None or P_rv > P_r_hi:
                    P_r_hi = P_rv
            dr = (P_r_hi - P_r_lo) / P_r_lo

            mult_pred = (1+dc)*(1+de)*(1+dr) - 1
            add_pred = dc + de + dr

            results.append({
                'lam_range': lam_range, 'pc_range': pc_range,
                'Delta_total': Delta_total_v, 'mult': mult_pred, 'add': add_pred,
                'dc': dc, 'de': de, 'dr': dr,
                'ratio_to_mult': Delta_total_v / mult_pred if mult_pred > 0 else float('inf'),
                'ratio_to_add': Delta_total_v / add_pred if add_pred > 0 else float('inf'),
            })

    print(f"\n  {'lam_range':>15} {'pc_range':>15} {'Delta_c':>8} {'Delta_e':>8} {'Delta_r':>8} "
          f"{'Add':>8} {'Mult':>8} {'Actual':>8} {'Act/Mult':>9}")
    for r in results:
        print(f"  {str(r['lam_range']):>15} {str(r['pc_range']):>15} "
              f"{r['dc']*100:>7.1f}% {r['de']*100:>7.1f}% {r['dr']*100:>7.1f}% "
              f"{r['add']*100:>7.1f}% {r['mult']*100:>7.1f}% {r['Delta_total']*100:>7.1f}% "
              f"{r['ratio_to_mult']:>8.3f}")

    print(f"\n  KEY FINDING: Actual/Multiplicative ranges from "
          f"{min(r['ratio_to_mult'] for r in results):.3f} to "
          f"{max(r['ratio_to_mult'] for r in results):.3f}")
    print(f"  The actual compound is consistently CLOSE to the multiplicative prediction")
    print(f"  but can be slightly above or below, depending on the interaction structure.")
    print(f"  The additive prediction consistently UNDERESTIMATES the actual compound.")

    # Check if actual always exceeds additive
    all_above_additive = all(r['Delta_total'] >= r['add'] - 0.001 for r in results)
    print(f"\n  Actual >= Additive in all cases? {all_above_additive}")
    for r in results:
        if r['Delta_total'] < r['add'] - 0.001:
            print(f"    VIOLATION: {r['lam_range']}, {r['pc_range']}: "
                  f"actual={r['Delta_total']:.4f} < add={r['add']:.4f}")


if __name__ == '__main__':
    exact_decomposition()
