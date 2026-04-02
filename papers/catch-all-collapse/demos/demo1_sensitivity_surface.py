"""Demo 1: Posterior Sensitivity Surface

Corresponds to Paper Section 3 (Propagation) and Section 6 (Demos).

Shows how P(H1|E) varies as a function of both P(H_c) (catch-all prior)
and P(E|H_c) (catch-all likelihood). The resulting surface demonstrates
that posteriors are not approximately determined — they vary widely
depending on arbitrary catch-all parameters.
"""
import sys
import os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'shared'))

import numpy as np
import matplotlib.pyplot as plt
from mpl_toolkits.mplot3d import Axes3D
from bayesian_engine import posterior_with_catchall
from plotting import setup_style, save_figure, COLORS
from scenarios import theory_comparison

setup_style()


def compute_surface(scenario, resolution=100):
    """Compute posterior surface over (P(Hc), P(E|Hc)) grid."""
    base_priors = scenario['priors_named']
    base_likelihoods = scenario['likelihoods_named']
    total_named_prior = base_priors.sum()

    # Grid: P(Hc) from 0.01 to 0.5, P(E|Hc) from 0 to 1
    pc_range = np.linspace(0.01, 0.50, resolution)
    lc_range = np.linspace(0.0, 1.0, resolution)
    PC, LC = np.meshgrid(pc_range, lc_range)

    # For each (P(Hc), P(E|Hc)), scale named priors to sum to 1-P(Hc)
    surfaces = {name: np.empty_like(PC) for name in scenario['names'] + ['Catch-all']}

    for i in range(resolution):
        for j in range(resolution):
            pc = PC[i, j]
            lc = LC[i, j]
            # Scale named priors proportionally to fill 1-pc
            scale = (1 - pc) / total_named_prior
            priors_scaled = base_priors * scale
            result = posterior_with_catchall(priors_scaled, pc, base_likelihoods, lc)
            for k, name in enumerate(scenario['names']):
                surfaces[name][i, j] = result['named'][k]
            surfaces['Catch-all'][i, j] = result['catchall']

    return PC, LC, surfaces


def main():
    print("Demo 1: Posterior Sensitivity Surface")
    print("=" * 50)

    scenario = theory_comparison()
    print(f"\nScenario: {scenario['description']}")
    print(f"Named hypotheses: {scenario['names']}")
    print(f"Base priors: {scenario['priors_named']}")
    print(f"Likelihoods: {scenario['likelihoods_named']}")
    print()

    PC, LC, surfaces = compute_surface(scenario)

    # --- Plot 1: 3D surface for H1 ---
    fig = plt.figure(figsize=(12, 8))
    ax = fig.add_subplot(111, projection='3d')
    ax.plot_surface(PC, LC, surfaces[scenario['names'][0]],
                    cmap='viridis', alpha=0.8, edgecolor='none')
    ax.set_xlabel('P(H_c) — catch-all prior')
    ax.set_ylabel('P(E|H_c) — catch-all likelihood')
    ax.set_zlabel(f'P({scenario["names"][0]}|E)')
    ax.set_title(f'Posterior of {scenario["names"][0]} vs. Catch-All Parameters\n'
                 f'(The surface shows the indeterminacy due to arbitrary catch-all choices)')
    save_figure(fig, 'demo1_surface_H1')
    plt.close()

    # --- Plot 2: Slices at fixed P(Hc) ---
    fig, axes = plt.subplots(1, 3, figsize=(18, 5))
    pc_values = [0.05, 0.15, 0.35]
    pc_indices = [np.argmin(np.abs(PC[0, :] - pc)) for pc in pc_values]

    for ax_idx, (ax, pc_idx, pc_val) in enumerate(zip(axes, pc_indices, pc_values)):
        lc_vals = LC[:, pc_idx]
        for name in scenario['names']:
            ax.plot(lc_vals, surfaces[name][:, pc_idx], label=name)
        ax.plot(lc_vals, surfaces['Catch-all'][:, pc_idx],
                label='Catch-all', color=COLORS['Hc'], linestyle='--')
        ax.set_xlabel('P(E|H_c)')
        ax.set_ylabel('Posterior probability')
        ax.set_title(f'P(H_c) = {pc_val:.2f}')
        ax.legend()
        ax.set_ylim(0, 1)

    fig.suptitle('How Posteriors Vary with Catch-All Likelihood\n'
                 '(Each panel: a different catch-all prior)', y=1.02)
    fig.tight_layout()
    save_figure(fig, 'demo1_slices')
    plt.close()

    # --- Terminal summary ---
    print("Key findings:")
    h1 = surfaces[scenario['names'][0]]
    print(f"  P({scenario['names'][0]}|E) range: "
          f"[{h1.min():.4f}, {h1.max():.4f}]")
    print(f"  Width of indeterminacy: {h1.max() - h1.min():.4f}")
    print(f"  This means: depending on catch-all assumptions,")
    print(f"  confidence in the established theory ranges from "
          f"{h1.min()*100:.1f}% to {h1.max()*100:.1f}%.")
    print()
    print("Plots saved to demos/output/")


if __name__ == '__main__':
    main()
