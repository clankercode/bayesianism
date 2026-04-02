"""Demo 4: Hypothesis Space Refinement Instability

Corresponds to Paper Section 5.2 (Reformulation ↔ Catch-All).

Start with {H1, H2, Hc}. Refine to {H1, H2, H3, Hc'} by 'discovering'
H3 (pulling it out of Hc). Show that posteriors change in ways that depend
entirely on how catch-all likelihood is redistributed.
"""
import sys
import os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'shared'))

import numpy as np
import matplotlib.pyplot as plt
from bayesian_engine import posterior_with_catchall
from plotting import setup_style, save_figure, COLORS

setup_style()


def main():
    print("Demo 4: Hypothesis Space Refinement Instability")
    print("=" * 55)

    # --- Before refinement: {H1, H2, Hc} ---
    priors_before = np.array([0.40, 0.25])
    prior_hc_before = 0.35
    liks_before = np.array([0.7, 0.3])

    print("\nBefore refinement: {H1, H2, Hc}")
    print(f"  Priors: P(H1)={priors_before[0]}, P(H2)={priors_before[1]}, "
          f"P(Hc)={prior_hc_before}")
    print(f"  Likelihoods: P(E|H1)={liks_before[0]}, P(E|H2)={liks_before[1]}")
    print()

    # Compute posteriors for range of P(E|Hc)
    lc_range = np.linspace(0, 1, 200)
    posteriors_before = []
    for lc in lc_range:
        r = posterior_with_catchall(priors_before, prior_hc_before, liks_before, lc)
        posteriors_before.append(r)

    # --- After refinement: {H1, H2, H3, Hc'} ---
    # H3 is pulled out of Hc. We need to assign it a prior and likelihood.
    # The key question: how to split Hc's prior and likelihood?
    print("After refinement: {H1, H2, H3, Hc'}")
    print("H3 is a newly conceived hypothesis extracted from the catch-all.")
    print()

    # Try several redistribution strategies
    strategies = {
        'Conservative (H3 gets 5% of Hc)': {
            'priors': np.array([0.40, 0.25, 0.05 * 0.35]),
            'prior_hc': 0.95 * 0.35,
            'lik_h3': 0.5,
        },
        'Moderate (H3 gets 30% of Hc)': {
            'priors': np.array([0.40, 0.25, 0.30 * 0.35]),
            'prior_hc': 0.70 * 0.35,
            'lik_h3': 0.5,
        },
        'Aggressive (H3 gets 60% of Hc)': {
            'priors': np.array([0.40, 0.25, 0.60 * 0.35]),
            'prior_hc': 0.40 * 0.35,
            'lik_h3': 0.5,
        },
    }

    # Also vary H3's likelihood
    lik_h3_values = [0.1, 0.5, 0.9]

    fig, axes = plt.subplots(len(strategies), len(lik_h3_values),
                              figsize=(18, 14))

    for row, (strat_name, strat) in enumerate(strategies.items()):
        for col, lik_h3 in enumerate(lik_h3_values):
            ax = axes[row, col]
            priors_after = strat['priors'].copy()
            prior_hc_after = strat['prior_hc']
            liks_after = np.append(strat['priors'][:0], [])  # placeholder

            h1_before_vals = []
            h1_after_vals = []

            for lc_before in lc_range:
                # Before refinement
                r_before = posterior_with_catchall(
                    priors_before, prior_hc_before, liks_before, lc_before)
                h1_before_vals.append(r_before['named'][0])

                # After refinement: use same P(E|Hc') as P(E|Hc) for the
                # residual catch-all (a natural but arbitrary choice)
                liks_with_h3 = np.array([0.7, 0.3, lik_h3])
                r_after = posterior_with_catchall(
                    priors_after, prior_hc_after, liks_with_h3, lc_before)
                h1_after_vals.append(r_after['named'][0])

            ax.plot(lc_range, h1_before_vals, label='Before (H1)', color=COLORS['H1'])
            ax.plot(lc_range, h1_after_vals, '--', label='After (H1)',
                    color=COLORS['H1'], alpha=0.7)
            ax.fill_between(lc_range, h1_before_vals, h1_after_vals,
                           alpha=0.2, color=COLORS['H1'])
            ax.set_xlabel('P(E|Hc)')
            ax.set_ylabel('P(H1|E)')
            ax.set_ylim(0, 1)

            if row == 0:
                ax.set_title(f'P(E|H3) = {lik_h3}')
            if col == 0:
                ax.set_ylabel(f'{strat_name}\nP(H1|E)')
            ax.legend(fontsize=7)

    fig.suptitle('Hypothesis Space Refinement: How "Discovering" H3\n'
                 'Changes P(H1|E) Depending on Arbitrary Redistribution',
                 fontsize=14, y=1.02)
    fig.tight_layout()
    save_figure(fig, 'demo4_refinement')
    plt.close()

    # --- Terminal summary ---
    print("Impact of refinement on P(H1|E) at P(E|Hc)=0.5:")
    print(f"{'Strategy':<40} {'P(E|H3)':<10} {'Before':<10} {'After':<10} {'Shift':<10}")
    print("-" * 80)
    for strat_name, strat in strategies.items():
        r_before = posterior_with_catchall(priors_before, prior_hc_before, liks_before, 0.5)
        before_val = r_before['named'][0]
        for lik_h3 in [0.1, 0.5, 0.9]:
            liks_with_h3 = np.array([0.7, 0.3, lik_h3])
            r_after = posterior_with_catchall(
                strat['priors'], strat['prior_hc'], liks_with_h3, 0.5)
            after_val = r_after['named'][0]
            print(f"{strat_name:<40} {lik_h3:<10.1f} {before_val:<10.4f} {after_val:<10.4f} "
                  f"{after_val - before_val:<+10.4f}")

    print()
    print("Key point: 'Discovering' a new hypothesis shouldn't change your")
    print("confidence in existing ones (if the new hypothesis was always")
    print("possible). But in Bayesian reasoning, it does — because there's")
    print("no principled way to redistribute catch-all probability.")


if __name__ == '__main__':
    main()
