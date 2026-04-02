"""Demo 3: News Cascade — False Confidence from Echoed Reports

Corresponds to the paper's argument that information ecosystems amplify
the individuation problem. When n news outlets echo a single AP wire
report, a naive agent who treats each outlet as independent confirmation
reaches near-certainty, while an informed agent who recognises the shared
source stays appropriately uncertain.

X-axis: number of outlets (1 to 20)
Y-axis: P(H|E) — confidence that the story is true
Two lines: Alice (informed, joint update) vs Bob (naive, independent update)
"""
import sys
import os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'shared'))

import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import numpy as np
from individuation_engine import joint_update, sequential_independent_update, correlated_evidence_model
from plotting import setup_style, save_figure, COLORS
from scenarios import news_cascade

setup_style()


def main():
    print("Demo 3: News Cascade — False Confidence from Echoed Reports")
    print("=" * 60)

    n_outlets_range = range(1, 21)
    alice_posteriors = []
    bob_posteriors = []

    prior_h = 0.5  # news_cascade uses 0.5 as prior

    for n in n_outlets_range:
        scenario = news_cascade(n_outlets=n)
        model_params = scenario['model_params']
        model = correlated_evidence_model(**model_params)

        alice = joint_update(prior_h, model['joint_likelihood_h'],
                             model['joint_likelihood_not_h'])
        bob = sequential_independent_update(prior_h, model['marginal_likelihoods_h'],
                                            model['marginal_likelihoods_not_h'])

        alice_posteriors.append(alice)
        bob_posteriors.append(bob)

    n_values = list(n_outlets_range)

    # --- Print key results ---
    print(f"\nScenario: {news_cascade(10)['description']}")
    print(f"\nPrior: P(H) = {prior_h}")
    print(f"Model: signal_strength_h=0.9, signal_strength_not_h=0.2, noise=0.02")
    print()
    print(f"{'Outlets':>8}  {'Alice (informed)':>18}  {'Bob (naive)':>18}  {'Divergence':>12}")
    print("-" * 62)
    for i, n in enumerate(n_values):
        div = abs(bob_posteriors[i] - alice_posteriors[i])
        marker = " <--" if n in (1, 5, 10, 15, 20) else ""
        print(f"{n:>8d}  {alice_posteriors[i]:>18.6f}  {bob_posteriors[i]:>18.6f}  {div:>12.6f}{marker}")

    # Highlight the key comparison at n=10
    idx_10 = n_values.index(10)
    alice_10 = alice_posteriors[idx_10]
    bob_10 = bob_posteriors[idx_10]
    print(f"\nKey finding: 10 echoes of one report")
    print(f"  Naive agent (Bob):    P(H|E) = {bob_10:.4f} ({bob_10*100:.2f}%)")
    print(f"  Informed agent (Alice): P(H|E) = {alice_10:.4f} ({alice_10*100:.2f}%)")
    print(f"  Divergence: {abs(bob_10 - alice_10):.4f}")

    # --- Plot ---
    fig, ax = plt.subplots(figsize=(10, 7))

    ax.plot(n_values, alice_posteriors, 'o-', color=COLORS['alice'],
            label='Alice (informed — knows shared source)', markersize=5)
    ax.plot(n_values, bob_posteriors, 's-', color=COLORS['bob'],
            label='Bob (naive — treats as independent)', markersize=5)

    # Reference line at prior
    ax.axhline(y=0.5, color='gray', linestyle='--', linewidth=1, alpha=0.7,
               label='Prior P(H) = 0.5')

    # Annotation at n=10
    annotation_text = (
        f"10 echoes of one report:\n"
        f"  naive = {bob_10*100:.2f}%\n"
        f"  informed = {alice_10*100:.2f}%"
    )
    # Place text box below the curves, arrow pointing to the gap between the two lines at n=10
    midpoint_10 = (alice_10 + bob_10) / 2
    ax.annotate(
        annotation_text,
        xy=(10, midpoint_10),
        xytext=(12, 0.56),
        fontsize=9,
        arrowprops=dict(arrowstyle='->', color='black', lw=1.2),
        bbox=dict(boxstyle='round,pad=0.4', facecolor='lightyellow', alpha=0.9,
                  edgecolor='gray'),
    )

    ax.set_xlabel('Number of news outlets echoing one AP wire report')
    ax.set_ylabel('P(H|E) — Confidence story is true')
    ax.set_title('News Cascade: Echoed Reports Create False Confidence\n'
                 'when evidence is not properly individuated')
    ax.legend(loc='center right')
    ax.set_xlim(0.5, 20.5)
    ax.set_ylim(0.4, 1.02)
    ax.set_xticks(range(1, 21))

    fig.tight_layout()
    save_figure(fig, 'demo3_news_cascade')
    plt.close()

    print("\nKey point: Information cascades create false confidence when")
    print("evidence is not individuated. 20 outlets echoing one AP report")
    print("do not provide 20x the evidence — they provide roughly 1x.")


if __name__ == '__main__':
    main()
