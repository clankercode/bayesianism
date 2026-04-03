#!/usr/bin/env python3
"""
Compounding problem demonstration.

Shows that when three Bayesian structural gaps (catch-all indeterminacy,
evidence individuation, prior redistribution) are present simultaneously,
their effects interact through the posterior formula. In the worked case,
the compound absolute spread is much larger than any individual spread and
the ratio-metric analysis in the paper tracks it closely.
"""

import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from itertools import product

# ============================================================
# Scenario: Drug trial with three structural gaps
# ============================================================
#
# Hypothesis space: {H_D (drug works), H_N (drug doesn't work), H_C (catch-all)}
# Evidence: Clinical trial data E
#
# Gap 1: Catch-all likelihood P(E|H_C) is arbitrary
# Gap 2: Evidence individuation — are symptoms independent or correlated?
# Gap 3: Prior redistribution — when a new mechanism H_M is conceived,
#         how is prior mass redistributed?
#
# We show the posterior P(H_D|E) ranges much wider when all three
# gaps are present than when any one is present alone.

def bayesian_update(priors: dict, likelihoods: dict, evidence_count: int = 1) -> dict:
    """Standard Bayesian update. Returns posteriors."""
    total = sum(likelihoods[h] ** evidence_count * priors[h] for h in priors)
    return {h: likelihoods[h] ** evidence_count * priors[h] / total for h in priors}


def compute_posterior_range_catchall_only(
    prior_d: float,
    prior_n: float,
    lik_d: float,
    lik_n: float,
    catchall_lik_range: tuple,
    n_points: int = 100
) -> tuple:
    """Range of P(H_D|E) varying only the catch-all likelihood."""
    prior_c = 1.0 - prior_d - prior_n
    posteriors = []
    for lik_c in np.linspace(catchall_lik_range[0], catchall_lik_range[1], n_points):
        priors = {'D': prior_d, 'N': prior_n, 'C': prior_c}
        liks = {'D': lik_d, 'N': lik_n, 'C': lik_c}
        post = bayesian_update(priors, liks)
        posteriors.append(post['D'])
    return min(posteriors), max(posteriors)


def compute_posterior_range_individuation_only(
    prior_d: float,
    prior_n: float,
    prior_c: float,
    lik_d_base: float,
    lik_n_base: float,
    lik_c: float,
    individuation_range: tuple,  # (min_count, max_count) of independent evidence items
) -> tuple:
    """
    Range of P(H_D|E) varying evidence individuation.

    If the agent treats k correlated symptoms as independent,
    the effective likelihood is lik^k (updating k times on independent evidence).
    We model a correlation parameter rho in [0,1] where:
    - rho=0: all symptoms are independent (k updates)
    - rho=1: all symptoms are perfectly correlated (1 update)
    Effective evidence count = 1 + (k-1)*(1-rho)
    """
    min_count, max_count = individuation_range
    posteriors = []
    for eff_count in np.linspace(min_count, max_count, 100):
        priors = {'D': prior_d, 'N': prior_n, 'C': prior_c}
        liks = {'D': lik_d_base, 'N': lik_n_base, 'C': lik_c}
        post = bayesian_update(priors, liks, evidence_count=eff_count)
        posteriors.append(post['D'])
    return min(posteriors), max(posteriors)


def compute_posterior_range_redistribution_only(
    original_prior_d: float,
    original_prior_n: float,
    lik_d: float,
    lik_n: float,
    lik_c: float,
    lik_m: float,
    new_hyp_prior: float,
    redistribution_range: tuple,  # (min_fraction_from_d, max_fraction_from_d)
) -> tuple:
    """
    Range of P(H_D|E) varying how prior mass is redistributed
    when a new hypothesis H_M is added.

    fraction_from_d: what fraction of H_M's prior comes from H_D
    (rest comes from H_N and H_C proportionally)
    """
    original_prior_c = 1.0 - original_prior_d - original_prior_n
    posteriors = []
    for frac_d in np.linspace(redistribution_range[0], redistribution_range[1], 100):
        # H_M gets new_hyp_prior total. frac_d of it comes from H_D.
        mass_from_d = new_hyp_prior * frac_d
        mass_from_others = new_hyp_prior * (1 - frac_d)

        # Split mass_from_others proportionally between H_N and H_C
        other_total = original_prior_n + original_prior_c
        if other_total > 0:
            new_prior_n = original_prior_n - mass_from_others * (original_prior_n / other_total)
            new_prior_c = original_prior_c - mass_from_others * (original_prior_c / other_total)
        else:
            new_prior_n = original_prior_n
            new_prior_c = original_prior_c
        new_prior_d = original_prior_d - mass_from_d

        # Ensure valid
        new_prior_d = max(0.001, new_prior_d)
        new_prior_n = max(0.001, new_prior_n)
        new_prior_c = max(0.001, new_prior_c)

        priors = {'D': new_prior_d, 'N': new_prior_n, 'C': new_prior_c, 'M': new_hyp_prior}
        liks = {'D': lik_d, 'N': lik_n, 'C': lik_c, 'M': lik_m}
        post = bayesian_update(priors, liks)
        posteriors.append(post['D'])
    return min(posteriors), max(posteriors)


def compute_compound_range(
    original_prior_d: float,
    original_prior_n: float,
    lik_d_base: float,
    lik_n_base: float,
    catchall_lik_range: tuple,
    individuation_range: tuple,
    redistribution_range: tuple,
    new_hyp_prior: float,
    lik_m: float,
    n_samples: int = 50
) -> tuple:
    """
    Range of P(H_D|E) when ALL THREE gaps vary simultaneously.
    Uses grid sampling over the three-dimensional parameter space.
    """
    original_prior_c = 1.0 - original_prior_d - original_prior_n
    posteriors = []

    catchall_liks = np.linspace(catchall_lik_range[0], catchall_lik_range[1], n_samples)
    eff_counts = np.linspace(individuation_range[0], individuation_range[1], n_samples)
    frac_ds = np.linspace(redistribution_range[0], redistribution_range[1], n_samples)

    for lik_c, eff_count, frac_d in product(catchall_liks, eff_counts, frac_ds):
        # Apply redistribution
        mass_from_d = new_hyp_prior * frac_d
        mass_from_others = new_hyp_prior * (1 - frac_d)
        other_total = original_prior_n + original_prior_c
        if other_total > 0:
            new_prior_n = original_prior_n - mass_from_others * (original_prior_n / other_total)
            new_prior_c = original_prior_c - mass_from_others * (original_prior_c / other_total)
        else:
            new_prior_n = original_prior_n
            new_prior_c = original_prior_c
        new_prior_d = original_prior_d - mass_from_d

        new_prior_d = max(0.001, new_prior_d)
        new_prior_n = max(0.001, new_prior_n)
        new_prior_c = max(0.001, new_prior_c)

        priors = {'D': new_prior_d, 'N': new_prior_n, 'C': new_prior_c, 'M': new_hyp_prior}
        liks = {'D': lik_d_base, 'N': lik_n_base, 'C': lik_c, 'M': lik_m}
        post = bayesian_update(priors, liks, evidence_count=eff_count)
        posteriors.append(post['D'])

    return min(posteriors), max(posteriors)


def main():
    # ============================================================
    # Scenario parameters
    # ============================================================
    # Drug trial: moderately positive evidence
    prior_d = 0.35  # Prior: drug works
    prior_n = 0.40  # Prior: drug doesn't work
    # prior_c = 0.25 (catch-all: unconceived mechanism)

    lik_d = 0.75    # P(positive trial | drug works)
    lik_n = 0.30    # P(positive trial | drug doesn't work)

    # Gap ranges calibrated to produce moderate individual indeterminacy
    # in the paper's worked example (about 14-25 pp).
    catchall_lik_range = (0.15, 0.65)     # P(E|H_C) unknown
    individuation_range = (1.0, 2.5)       # 1 to 2.5 effective independent observations
    redistribution_range = (0.0, 0.8)      # fraction of H_M's prior from H_D
    new_hyp_prior = 0.15                   # prior for new hypothesis H_M
    lik_m = 0.45                           # P(E|H_M)

    # ============================================================
    # Compute individual gap ranges
    # ============================================================
    prior_c = 1.0 - prior_d - prior_n

    # Baseline (no gaps — fixed values)
    baseline_priors = {'D': prior_d, 'N': prior_n, 'C': prior_c}
    baseline_liks = {'D': lik_d, 'N': lik_n, 'C': 0.40}
    baseline_post = bayesian_update(baseline_priors, baseline_liks)
    baseline_d = baseline_post['D']

    # Gap 1: Catch-all only
    ca_min, ca_max = compute_posterior_range_catchall_only(
        prior_d, prior_n, lik_d, lik_n, catchall_lik_range
    )
    ca_range = ca_max - ca_min

    # Gap 2: Individuation only
    ind_min, ind_max = compute_posterior_range_individuation_only(
        prior_d, prior_n, prior_c, lik_d, lik_n, 0.40, individuation_range
    )
    ind_range = ind_max - ind_min

    # Gap 3: Redistribution only
    red_min, red_max = compute_posterior_range_redistribution_only(
        prior_d, prior_n, lik_d, lik_n, 0.40, lik_m,
        new_hyp_prior, redistribution_range
    )
    red_range = red_max - red_min

    # ============================================================
    # Compute compound range (all three simultaneously)
    # ============================================================
    comp_min, comp_max = compute_compound_range(
        prior_d, prior_n, lik_d, lik_n,
        catchall_lik_range, individuation_range, redistribution_range,
        new_hyp_prior, lik_m, n_samples=40
    )
    comp_range = comp_max - comp_min

    # Additive prediction
    additive = ca_range + ind_range + red_range

    # ============================================================
    # Print results
    # ============================================================
    print("=" * 70)
    print("COMPOUNDING DEMONSTRATION: Bayesian Structural Gaps Interact")
    print("=" * 70)
    print()
    print(f"Scenario: Drug trial with moderately positive evidence")
    print(f"  P(H_D) = {prior_d:.2f}, P(H_N) = {prior_n:.2f}, P(H_C) = {prior_c:.2f}")
    print(f"  P(E|H_D) = {lik_d:.2f}, P(E|H_N) = {lik_n:.2f}")
    print(f"  Baseline posterior P(H_D|E) = {baseline_d:.3f}")
    print()
    print("-" * 70)
    print("INDIVIDUAL GAPS (moderate 14-25 pp indeterminacy):")
    print("-" * 70)
    print(f"  Gap 1 (Catch-all):       P(H_D|E) ∈ [{ca_min:.3f}, {ca_max:.3f}]  "
          f"range = {ca_range:.3f} ({ca_range*100:.1f} pp)")
    print(f"  Gap 2 (Individuation):   P(H_D|E) ∈ [{ind_min:.3f}, {ind_max:.3f}]  "
          f"range = {ind_range:.3f} ({ind_range*100:.1f} pp)")
    print(f"  Gap 3 (Redistribution):  P(H_D|E) ∈ [{red_min:.3f}, {red_max:.3f}]  "
          f"range = {red_range:.3f} ({red_range*100:.1f} pp)")
    print()
    print(f"  Sum of individual ranges (additive prediction): {additive:.3f} ({additive*100:.1f} pp)")
    print()
    print("-" * 70)
    print("COMPOUND GAP (all three varying simultaneously):")
    print("-" * 70)
    print(f"  P(H_D|E) ∈ [{comp_min:.3f}, {comp_max:.3f}]  "
          f"range = {comp_range:.3f} ({comp_range*100:.1f} pp)")
    print()
    print(f"  Compound/additive ratio: {comp_range/additive:.2f}x")
    print(f"  Absolute difference from additive: {(comp_range - additive)*100:.1f} pp")
    print()

    print(f"  The compound range covers {comp_range*100:.0f}% of the [0,1] interval.")
    print(f"  Individual gaps cover {ca_range*100:.0f}%, {ind_range*100:.0f}%, {red_range*100:.0f}% respectively.")
    print()
    print(f"  KEY RESULT: Each gap alone is 'manageable' ({ca_range*100:.0f}-{ind_range*100:.0f} pp).")
    print(f"  Combined, the posterior spans {comp_range*100:.0f} pp — from rejection")
    print(f"  to approval under the paper's 0.50 threshold. The verdict is underdetermined.")

    print()
    print("-" * 70)
    print("DECISION IMPLICATIONS:")
    print("-" * 70)
    print(f"  Drug approval threshold: P(H_D|E) > 0.50")
    print(f"  Under catch-all alone: {'Approve' if ca_min > 0.5 else 'THRESHOLD DEPENDS ON CATCH-ALL PARAMETER'}")
    print(f"  Under compound gaps: {'Approve' if comp_min > 0.5 else 'THRESHOLD DEPENDS ON GAP PARAMETERS'}")
    if comp_min < 0.5 < comp_max:
        print(f"  → The compound range SPANS the decision threshold!")
        print(f"    Approval depends on THREE jointly underdetermined parameters.")
    print()

    # ============================================================
    # Generate plot
    # ============================================================
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(14, 6))

    # Plot 1: Bar chart of ranges
    gaps = ['Catch-all\nonly', 'Individuation\nonly', 'Redistribution\nonly',
            'Sum\n(additive)', 'Compound\n(actual)']
    ranges = [ca_range * 100, ind_range * 100, red_range * 100,
              additive * 100, comp_range * 100]
    colors = ['#4e79a7', '#59a14f', '#e15759', '#76b7b2', '#b07aa1']

    bars = ax1.bar(gaps, ranges, color=colors, edgecolor='black', linewidth=0.5)
    ax1.set_ylabel('Posterior Indeterminacy (percentage points)', fontsize=11)
    ax1.set_title('Individual Gaps vs. Compound Indeterminacy', fontsize=13, fontweight='bold')
    ax1.axhline(y=additive * 100, color='#76b7b2', linestyle='--', alpha=0.7, label='Additive prediction')

    # Add value labels
    for bar, val in zip(bars, ranges):
        ax1.text(bar.get_x() + bar.get_width()/2., bar.get_height() + 0.5,
                f'{val:.1f}', ha='center', va='bottom', fontsize=10, fontweight='bold')

    ax1.legend(fontsize=10)
    ax1.set_ylim(0, max(ranges) * 1.15)

    # Plot 2: Posterior ranges as intervals
    y_positions = [4, 3, 2, 1, 0]
    labels = ['Catch-all only', 'Individuation only', 'Redistribution only',
              'Sum (additive)', 'Compound (actual)']
    mins = [ca_min, ind_min, red_min,
            max(0, baseline_d - additive/2), comp_min]
    maxs = [ca_max, ind_max, red_max,
            min(1, baseline_d + additive/2), comp_max]

    for i, (y, label, lo, hi) in enumerate(zip(y_positions, labels, mins, maxs)):
        color = colors[i]
        ax2.barh(y, hi - lo, left=lo, height=0.6, color=color, alpha=0.7, edgecolor='black')
        ax2.text(hi + 0.01, y, f'[{lo:.2f}, {hi:.2f}]', va='center', fontsize=9)

    ax2.axvline(x=0.50, color='red', linestyle='--', linewidth=1.5, alpha=0.8, label='Decision threshold (0.50)')
    ax2.axvline(x=baseline_d, color='gray', linestyle=':', linewidth=1, alpha=0.8, label=f'Baseline ({baseline_d:.2f})')
    ax2.set_yticks(y_positions)
    ax2.set_yticklabels(labels, fontsize=10)
    ax2.set_xlabel('P(H_D | E)', fontsize=11)
    ax2.set_title('Posterior Ranges Under Different Gap Combinations', fontsize=13, fontweight='bold')
    ax2.set_xlim(0, 1)
    ax2.legend(fontsize=9, loc='lower right')

    plt.tight_layout()
    plt.savefig('papers/compounding-theorem/demos/compounding_demonstration.png', dpi=150, bbox_inches='tight')
    plt.savefig('papers/compounding-theorem/demos/compounding_demonstration.svg', bbox_inches='tight')
    print("Plots saved to papers/compounding-theorem/demos/")
    print()

    # ============================================================
    # Sensitivity analysis: how does compounding grow?
    # ============================================================
    print("-" * 70)
    print("SENSITIVITY: Compounding ratio vs. individual gap size")
    print("-" * 70)

    scales = [0.5, 0.75, 1.0, 1.25, 1.5]
    print(f"{'Scale':>8} {'CA range':>10} {'Ind range':>10} {'Red range':>10} "
          f"{'Additive':>10} {'Compound':>10} {'Ratio':>8}")

    baseline_catchall = 0.40
    catchall_half_width = 0.25

    for scale in scales:
        # Anchor the sensitivity scan to the main worked case: s = 1.00 should
        # reproduce the Section 4 catch-all interval [0.15, 0.65]. This is a
        # bounded scaling experiment rather than a pure proportional one because
        # the catch-all interval and redistribution range are capped to stay in
        # valid probability bounds.
        ca_r_s = (
            max(0.01, baseline_catchall - catchall_half_width * scale),
            min(0.99, baseline_catchall + catchall_half_width * scale),
        )
        ind_r_s = (1.0, 1.0 + 1.5*scale)  # scale individuation range
        red_r_s = (0.0, min(0.95, 0.8*scale))  # scale redistribution range

        ca_lo, ca_hi = compute_posterior_range_catchall_only(prior_d, prior_n, lik_d, lik_n, ca_r_s)
        ind_lo, ind_hi = compute_posterior_range_individuation_only(
            prior_d, prior_n, prior_c, lik_d, lik_n, 0.40, ind_r_s)
        red_lo, red_hi = compute_posterior_range_redistribution_only(
            prior_d, prior_n, lik_d, lik_n, 0.40, lik_m, new_hyp_prior, red_r_s)
        comp_lo, comp_hi = compute_compound_range(
            prior_d, prior_n, lik_d, lik_n, ca_r_s, ind_r_s, red_r_s,
            new_hyp_prior, lik_m, n_samples=25)

        ca_r = ca_hi - ca_lo
        ind_r = ind_hi - ind_lo
        red_r = red_hi - red_lo
        add_r = ca_r + ind_r + red_r
        comp_r = comp_hi - comp_lo
        ratio = comp_r / add_r if add_r > 0 else float('inf')

        print(f"{scale:>8.2f} {ca_r*100:>9.1f}% {ind_r*100:>9.1f}% {red_r*100:>9.1f}% "
              f"{add_r*100:>9.1f}% {comp_r*100:>9.1f}% {ratio:>7.2f}x")

    print()
    print("=" * 70)
    print("Key finding: When individual gaps are each 'manageable' (roughly 14-25 pp),")
    print("the compound range (~48 pp) still spans the paper's decision threshold,")
    print("so the approval verdict is underdetermined. The compound is sub-additive")
    print("(gaps overlap), but the gaps are still structurally entangled, so")
    print("one-gap-at-a-time repair understates how much joint constraint is needed.")
    print("=" * 70)


if __name__ == '__main__':
    main()
