"""Demo 4: Correlation Sensitivity — The Problem Is Continuous

Corresponds to the paper's argument that evidence individuation is not a
binary question (independent vs identical). Even partial misestimation of
the correlation between observations causes substantial posterior error.

2D heatmap:
  X-axis: true noise level (controls actual correlation)
  Y-axis: assumed noise level (agent's model of correlation)
  Color: |P_true - P_assumed| posterior error

The diagonal (assumed = true) is zero error. Off-diagonal regions show
how misestimating correlation — in either direction — distorts posteriors.
"""
import sys
import os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'shared'))

import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import matplotlib.colors as mcolors
import numpy as np
from individuation_engine import joint_update, correlated_evidence_model
from plotting import setup_style, save_figure, COLORS

setup_style()


def main():
    print("Demo 4: Correlation Sensitivity — The Problem Is Continuous")
    print("=" * 60)

    # Fixed parameters
    n = 10
    prior_h = 0.5
    signal_strength_h = 0.7
    signal_strength_not_h = 0.3

    # Noise grid: 0.01 to 0.45
    noise_values = np.linspace(0.01, 0.45, 80)
    n_grid = len(noise_values)

    # Compute posteriors for each noise level (these are the "true" and "assumed" posteriors)
    posteriors = np.zeros(n_grid)
    for i, noise in enumerate(noise_values):
        model = correlated_evidence_model(
            n=n, noise=noise,
            signal_strength_h=signal_strength_h,
            signal_strength_not_h=signal_strength_not_h,
        )
        posteriors[i] = joint_update(prior_h, model['joint_likelihood_h'],
                                     model['joint_likelihood_not_h'])

    # Build the error matrix: |P(true_noise) - P(assumed_noise)|
    # X-axis (columns) = true noise, Y-axis (rows) = assumed noise
    error_matrix = np.zeros((n_grid, n_grid))
    for i in range(n_grid):       # assumed noise (rows, Y-axis)
        for j in range(n_grid):   # true noise (columns, X-axis)
            error_matrix[i, j] = abs(posteriors[j] - posteriors[i])

    # --- Print key results ---
    print(f"\nParameters: n={n}, prior={prior_h}, signal_h={signal_strength_h}, signal_not_h={signal_strength_not_h}")
    print(f"Noise range: {noise_values[0]:.2f} to {noise_values[-1]:.2f}")
    print()

    # Show some representative posteriors
    sample_indices = [0, 19, 39, 59, 79]
    print(f"{'Noise':>8}  {'Posterior':>12}  {'Interpretation':>30}")
    print("-" * 55)
    for idx in sample_indices:
        noise = noise_values[idx]
        post = posteriors[idx]
        if noise < 0.05:
            interp = "high correlation"
        elif noise < 0.15:
            interp = "moderate correlation"
        elif noise < 0.30:
            interp = "low correlation"
        else:
            interp = "near-independent"
        print(f"{noise:>8.3f}  {post:>12.6f}  {interp:>30}")

    # Show max error
    max_err = np.max(error_matrix)
    max_idx = np.unravel_index(np.argmax(error_matrix), error_matrix.shape)
    print(f"\nMax posterior error: {max_err:.4f}")
    print(f"  Occurs at true_noise={noise_values[max_idx[1]]:.3f}, assumed_noise={noise_values[max_idx[0]]:.3f}")
    print(f"  True posterior: {posteriors[max_idx[1]]:.4f}")
    print(f"  Assumed posterior: {posteriors[max_idx[0]]:.4f}")

    # Show error at a concrete example
    # Agent assumes noise=0.3 (low correlation) but true noise=0.02 (high correlation)
    idx_true = np.argmin(np.abs(noise_values - 0.02))
    idx_assumed = np.argmin(np.abs(noise_values - 0.30))
    err_example = error_matrix[idx_assumed, idx_true]
    print(f"\nExample: True noise=0.02 (high correlation), assumed noise=0.30 (low correlation)")
    print(f"  True posterior:   {posteriors[idx_true]:.4f}")
    print(f"  Assumed posterior: {posteriors[idx_assumed]:.4f}")
    print(f"  Posterior error:  {err_example:.4f}")

    # --- Plot: 2D heatmap ---
    fig, ax = plt.subplots(figsize=(10, 8))

    # Use pcolormesh for the heatmap
    X, Y = np.meshgrid(noise_values, noise_values)
    pcm = ax.pcolormesh(X, Y, error_matrix, cmap='YlOrRd', shading='auto')

    # Add contour lines for clarity — use levels that fit the actual error range
    contour_levels = [0.005, 0.01, 0.02, 0.03, 0.04]
    cs = ax.contour(X, Y, error_matrix, levels=contour_levels,
                    colors='black', linewidths=0.7, alpha=0.6)
    ax.clabel(cs, inline=True, fontsize=8, fmt='%.3f')

    # Diagonal line: correct assumption (zero error)
    ax.plot([noise_values[0], noise_values[-1]],
            [noise_values[0], noise_values[-1]],
            'w--', linewidth=2, label='Correct assumption (zero error)')

    # Colorbar
    cbar = fig.colorbar(pcm, ax=ax, label='|P_true - P_assumed| posterior error')

    # Region labels
    ax.text(0.35, 0.08, 'Underestimates noise\n(overestimates correlation)',
            fontsize=9, color='white', ha='center', va='center',
            bbox=dict(boxstyle='round,pad=0.3', facecolor='black', alpha=0.5))
    ax.text(0.08, 0.35, 'Overestimates noise\n(underestimates correlation)',
            fontsize=9, color='white', ha='center', va='center',
            bbox=dict(boxstyle='round,pad=0.3', facecolor='black', alpha=0.5))

    ax.set_xlabel('True noise level (lower = higher correlation between observations)')
    ax.set_ylabel('Assumed noise level (agent\'s model)')
    ax.set_title(f'Posterior Error from Misestimating Correlation\n'
                 f'(n={n} observations, prior={prior_h})')
    ax.legend(loc='upper left')
    ax.set_aspect('equal')

    fig.tight_layout()
    save_figure(fig, 'demo4_correlation_sensitivity')
    plt.close()

    print("\nKey point: The individuation problem is continuous, not binary.")
    print("Even small misestimation of correlation between evidence sources")
    print("produces substantial posterior errors. There is no sharp boundary")
    print("between 'independent' and 'correlated' — only a spectrum of")
    print("assumptions, each yielding a different posterior.")


if __name__ == '__main__':
    main()
