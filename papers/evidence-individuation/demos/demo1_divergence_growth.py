"""Demo 1: Divergence Growth — Alice vs Bob

Corresponds to the paper's headline result. Shows how the gap between
Alice (informed, joint update on correlated evidence) and Bob (naive,
sequential independent updates) grows with n observations.

Alice correctly accounts for the correlation structure among observations.
Bob treats each observation as independent, effectively double-counting
the shared latent signal. As n increases, Bob's posterior shoots toward 1
while Alice's stabilizes — demonstrating that the individuation choice
has unbounded consequences.
"""
import sys
import os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'shared'))

import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import numpy as np
from individuation_engine import compute_divergence_curve
from plotting import setup_style, save_figure, COLORS

setup_style()


def main():
    print("Demo 1: Divergence Growth — Alice vs Bob")
    print("=" * 55)

    # Compute divergence curve with default model parameters
    n_max = 50
    curve = compute_divergence_curve(
        n_range=range(1, n_max + 1),
        prior_h=0.5,
        signal_strength_h=0.7,
        signal_strength_not_h=0.3,
        noise=0.05,
    )

    ns = np.array(curve['n_values'])
    alice = np.array(curve['alice_posteriors'])
    bob = np.array(curve['bob_posteriors'])
    abs_div = np.array([d['absolute_diff'] for d in curve['divergences']])

    # Print key values
    print(f"\nModel parameters:")
    print(f"  Prior P(H) = 0.5")
    print(f"  signal_strength_h = 0.7, signal_strength_not_h = 0.3, noise = 0.05")
    print()
    for n_show in [1, 5, 10, 20, 50]:
        idx = n_show - 1
        print(f"  n={n_show:2d}:  Alice = {alice[idx]:.4f} ({alice[idx]*100:.1f}%)"
              f"    Bob = {bob[idx]:.6f} ({bob[idx]*100:.2f}%)"
              f"    Gap = {abs_div[idx]:.4f}")

    # --- Figure: two-panel plot ---
    fig, (ax1, ax2) = plt.subplots(2, 1, figsize=(10, 10), height_ratios=[3, 2])

    # --- Panel 1: Alice vs Bob posteriors ---
    ax1.plot(ns, alice, color=COLORS['alice'], label='Alice (joint update)',
             linewidth=2.5, zorder=5)
    ax1.plot(ns, bob, color=COLORS['bob'], label='Bob (independent updates)',
             linewidth=2.5, zorder=5)

    # Shaded divergence region
    ax1.fill_between(ns, alice, bob, alpha=0.15, color=COLORS['divergence'],
                     label='Divergence gap')

    # Annotation at n=10
    idx_10 = 9  # n=10 is index 9
    ax1.annotate(
        f'n=10\nAlice: {alice[idx_10]*100:.0f}%\nBob: {bob[idx_10]*100:.1f}%',
        xy=(10, (alice[idx_10] + bob[idx_10]) / 2),
        xytext=(18, 0.55),
        fontsize=10,
        arrowprops=dict(arrowstyle='->', color='black', lw=1.2),
        bbox=dict(boxstyle='round,pad=0.4', facecolor='lightyellow',
                  edgecolor='gray', alpha=0.9),
    )

    ax1.set_xlabel('n (number of correlated observations)')
    ax1.set_ylabel('P(H | E)  posterior probability')
    ax1.set_title('How Evidence Individuation Drives Posterior Divergence')
    ax1.set_ylim(0.4, 1.02)
    ax1.set_xlim(1, n_max)
    ax1.legend(loc='center right', framealpha=0.9)
    ax1.axhline(y=1.0, color='gray', linestyle=':', linewidth=0.8, alpha=0.5)

    # --- Panel 2: absolute divergence ---
    ax2.plot(ns, abs_div, color=COLORS['divergence'], linewidth=2.5)
    ax2.fill_between(ns, 0, abs_div, alpha=0.15, color=COLORS['divergence'])

    ax2.set_xlabel('n (number of correlated observations)')
    ax2.set_ylabel('|P_Alice - P_Bob|')
    ax2.set_title('Absolute Divergence Between Alice and Bob')
    ax2.set_xlim(1, n_max)
    ax2.set_ylim(0, max(abs_div) * 1.08)

    # Mark where divergence exceeds 0.10 and 0.20
    for threshold, label_y_offset in [(0.10, 0.02), (0.20, 0.02)]:
        cross_indices = np.where(abs_div >= threshold)[0]
        if len(cross_indices) > 0:
            cross_n = ns[cross_indices[0]]
            ax2.axhline(y=threshold, color='gray', linestyle='--', linewidth=0.8,
                        alpha=0.6)
            ax2.text(n_max - 1, threshold + label_y_offset,
                     f'Gap = {threshold:.0%}', fontsize=9, ha='right',
                     color='gray')

    fig.tight_layout(pad=2.0)
    save_figure(fig, 'demo1_divergence_growth')
    plt.close()

    # --- Terminal summary ---
    print()
    print("Key findings:")
    print(f"  Alice stabilizes around {alice[-1]*100:.1f}% as n -> {n_max}")
    print(f"  Bob reaches {bob[-1]*100:.4f}% (near certainty) at n={n_max}")
    print(f"  Maximum divergence: {max(abs_div)*100:.1f} percentage points")
    print(f"  At n=10, Bob is {bob[idx_10]/alice[idx_10]:.1f}x more confident than Alice")
    print()
    print("Plots saved to demos/output/")


if __name__ == '__main__':
    main()
