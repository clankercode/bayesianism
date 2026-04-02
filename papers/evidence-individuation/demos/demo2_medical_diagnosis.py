"""Demo 2: Medical Diagnosis — Lupus Example

Corresponds to the paper's concrete illustration of individuating
correlated evidence in a clinical setting.

A patient presents with fever, rash, and joint pain — three symptoms
that share a common latent cause (systemic inflammation in lupus).
Dr. Alice correctly models the correlation; Dr. Bob treats each
symptom as independent diagnostic evidence. The resulting gap is
clinically dangerous: Bob's posterior is far higher than warranted,
potentially leading to overdiagnosis.
"""
import sys
import os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'shared'))

import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import numpy as np
from individuation_engine import (
    correlated_evidence_model,
    joint_update,
    sequential_independent_update,
    posterior_divergence,
)
from scenarios import medical_diagnosis
from plotting import setup_style, save_figure, COLORS

setup_style()


def main():
    print("Demo 2: Medical Diagnosis — Lupus Example")
    print("=" * 55)

    scenario = medical_diagnosis()
    prior = scenario['prior_h']
    params = scenario['model_params']
    labels = scenario['labels']

    print(f"\n{scenario['description']}")
    print(f"\nModel parameters:")
    print(f"  Prior P(lupus) = {prior}")
    print(f"  n = {params['n']} symptoms: {', '.join(labels)}")
    print(f"  signal_strength_h = {params['signal_strength_h']}"
          f"  (P(inflammation | lupus))")
    print(f"  signal_strength_not_h = {params['signal_strength_not_h']}"
          f"  (P(inflammation | no lupus))")
    print(f"  noise = {params['noise']}")

    # Compute likelihoods
    model = correlated_evidence_model(**params)

    # Compute posteriors
    alice_post = joint_update(prior, model['joint_likelihood_h'],
                              model['joint_likelihood_not_h'])
    bob_post = sequential_independent_update(prior, model['marginal_likelihoods_h'],
                                             model['marginal_likelihoods_not_h'])
    div = posterior_divergence(alice_post, bob_post)

    print(f"\nResults:")
    print(f"  Prior:                 {prior*100:.1f}%")
    print(f"  Dr. Alice (joint):     {alice_post*100:.1f}%")
    print(f"  Dr. Bob (independent): {bob_post*100:.1f}%")
    print(f"  Divergence:            {div['absolute_diff']*100:.1f} percentage points")
    print(f"  Bob/Alice ratio:       {div['ratio']:.2f}x")

    # --- Figure: bar chart ---
    fig, ax = plt.subplots(figsize=(10, 7))

    bar_labels = ['Prior\n(base rate)', 'Dr. Alice\n(joint update)',
                  'Dr. Bob\n(independent)']
    bar_values = [prior, alice_post, bob_post]
    bar_colors = ['#9E9E9E', COLORS['alice'], COLORS['bob']]

    bars = ax.bar(bar_labels, bar_values, color=bar_colors, width=0.55,
                  edgecolor='white', linewidth=1.5, zorder=5)

    # Add value labels on each bar
    for bar, val in zip(bars, bar_values):
        ax.text(bar.get_x() + bar.get_width() / 2, bar.get_height() + 0.015,
                f'{val*100:.1f}%', ha='center', va='bottom', fontsize=14,
                fontweight='bold')

    # Horizontal reference lines
    ax.axhline(y=prior, color='#9E9E9E', linestyle=':', linewidth=1, alpha=0.5)

    # Divergence bracket annotation between Alice and Bob bars
    bracket_x = 2.35
    ax.annotate(
        '',
        xy=(bracket_x, alice_post), xytext=(bracket_x, bob_post),
        arrowprops=dict(arrowstyle='<->', color=COLORS['divergence'], lw=2),
    )
    ax.text(bracket_x + 0.08, (alice_post + bob_post) / 2,
            f'Gap: {div["absolute_diff"]*100:.0f} pp',
            fontsize=11, fontweight='bold', color=COLORS['divergence'],
            va='center')

    # Clinical significance annotation
    annotation_text = (
        f'Clinical significance:\n'
        f'Bob\'s {bob_post*100:.0f}% would likely trigger\n'
        f'aggressive treatment. Alice\'s {alice_post*100:.0f}%\n'
        f'warrants further investigation only.'
    )
    ax.text(0.02, 0.97, annotation_text, transform=ax.transAxes,
            fontsize=10, verticalalignment='top',
            bbox=dict(boxstyle='round,pad=0.5', facecolor='lightyellow',
                      edgecolor='gray', alpha=0.9))

    # Symptom list annotation
    symptom_text = (
        f'Observed symptoms:\n'
        + '\n'.join(f'  {i+1}. {s}' for i, s in enumerate(labels))
        + f'\n\nAll share a latent cause:\n  systemic inflammation'
    )
    ax.text(0.98, 0.97, symptom_text, transform=ax.transAxes,
            fontsize=9, verticalalignment='top', ha='right',
            bbox=dict(boxstyle='round,pad=0.5', facecolor='#E3F2FD',
                      edgecolor='#90CAF9', alpha=0.9))

    ax.set_ylabel('P(Lupus | symptoms)')
    ax.set_title('Lupus Diagnosis: Correlated Symptoms Treated as Independent\n'
                 'Double-Counting the Shared Inflammatory Signal')
    ax.set_ylim(0, max(bar_values) * 1.18)
    ax.set_xlim(-0.6, 2.8)

    fig.tight_layout()
    save_figure(fig, 'demo2_medical_diagnosis')
    plt.close()

    # --- Terminal summary ---
    print()
    print("Key findings:")
    print(f"  Treating 3 correlated symptoms as independent inflates")
    print(f"  the lupus posterior from {alice_post*100:.0f}% to {bob_post*100:.0f}%"
          f" — a {div['absolute_diff']*100:.0f} percentage point gap.")
    print(f"  This gap is clinically significant: it could mean the")
    print(f"  difference between watchful waiting and aggressive treatment.")
    print()
    print("Plots saved to demos/output/")


if __name__ == '__main__':
    main()
