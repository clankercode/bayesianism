"""Hypothesis-Space Winner Reversal: Computational Demo

Produces three publication-quality plots:
  A. Reversal Zone — heatmap on the prior simplex showing which hypothesis wins
  B. Redistribution Sweep — posterior ratio vs. asymmetry parameter
  C. Subdivision Before/After — grouped bar chart showing the flip

See proof.md for the formal results these plots illustrate.
"""

import os
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.colors import ListedColormap, BoundaryNorm
from matplotlib.patches import Patch

# --- House style (consistent with catch-all-collapse demos) ---
STYLE = {
    'figure.figsize': (10, 7),
    'font.size': 12,
    'axes.titlesize': 14,
    'axes.labelsize': 12,
    'legend.fontsize': 10,
    'lines.linewidth': 2,
    'axes.grid': True,
    'grid.alpha': 0.3,
}

COLORS = {
    'H1': '#2196F3',   # blue
    'H2': '#FF9800',   # orange
    'H3': '#4CAF50',   # green
}

OUTPUT_DIR = os.path.join(os.path.dirname(__file__), 'output')


def setup_style():
    plt.rcParams.update(STYLE)


def save_figure(fig, name, formats=('png', 'svg')):
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    for fmt in formats:
        path = os.path.join(OUTPUT_DIR, f'{name}.{fmt}')
        fig.savefig(path, dpi=150, bbox_inches='tight')
        print(f'  Saved: {path}')


# ── Bayesian machinery ──────────────────────────────────────────────

def posteriors(priors, likelihoods):
    """Return normalised posteriors given priors and likelihoods."""
    numerators = priors * likelihoods
    return numerators / numerators.sum()


def winner(priors, likelihoods):
    """Return index of the winning hypothesis."""
    return int(np.argmax(priors * likelihoods))


# ── Plot A: Reversal Zone on the Prior Simplex ──────────────────────

def plot_reversal_zone():
    """Heatmap: which hypothesis wins as P'(H1), P'(H2) vary (P'(H3) = remainder).

    Uses the likelihoods from Example 1 in proof.md:
      P(E|H1) = 0.50, P(E|H2) = 0.30, P(E|H3) = 0.10
    """
    lik = np.array([0.50, 0.30, 0.10])
    resolution = 500

    # Build grid over the 2-simplex (P'(H1), P'(H2)) where P'(H3) >= 0
    p1 = np.linspace(0.001, 0.999, resolution)
    p2 = np.linspace(0.001, 0.999, resolution)
    P1, P2 = np.meshgrid(p1, p2)
    P3 = 1.0 - P1 - P2

    # Mask invalid region (P3 < 0)
    valid = P3 > 0

    # Compute winner at each point
    # numerators: P'(Hi) * P(E|Hi)
    num1 = P1 * lik[0]
    num2 = P2 * lik[1]
    num3 = P3 * lik[2]

    win_map = np.full_like(P1, np.nan)
    win_map[valid & (num1 >= num2) & (num1 >= num3)] = 0  # H1 wins
    win_map[valid & (num2 > num1) & (num2 >= num3)] = 1   # H2 wins
    win_map[valid & (num3 > num1) & (num3 > num2)] = 2    # H3 wins

    # Colour map: H1=blue, H2=orange, H3=green
    cmap = ListedColormap([COLORS['H1'], COLORS['H2'], COLORS['H3']])
    norm = BoundaryNorm([-0.5, 0.5, 1.5, 2.5], cmap.N)

    fig, ax = plt.subplots(figsize=(9, 8))
    im = ax.pcolormesh(P1, P2, win_map, cmap=cmap, norm=norm, shading='auto')

    # Draw simplex boundary (P1 + P2 = 1)
    ax.plot([0, 1], [1, 0], 'k-', linewidth=1.5, label='Simplex boundary')

    # Mark original prior (0.6, 0.4) — scaled if needed
    ax.plot(0.60, 0.40, 'k*', markersize=15, zorder=5)
    ax.annotate('Original\n(0.6, 0.4)', xy=(0.60, 0.40),
                xytext=(0.68, 0.50), fontsize=10,
                arrowprops=dict(arrowstyle='->', color='black'),
                bbox=dict(boxstyle='round,pad=0.3', facecolor='white', alpha=0.9))

    # Mark the redistributed prior (0.2, 0.4)
    ax.plot(0.20, 0.40, 'kD', markersize=10, zorder=5)
    ax.annotate('Redistributed\n(0.2, 0.4, 0.4)', xy=(0.20, 0.40),
                xytext=(0.05, 0.55), fontsize=10,
                arrowprops=dict(arrowstyle='->', color='black'),
                bbox=dict(boxstyle='round,pad=0.3', facecolor='white', alpha=0.9))

    # Draw proportional redistribution line (constant ratio P1/P2 = 3/2)
    t = np.linspace(0.001, 0.999, 200)
    p1_prop = t * 0.6  # P'(H1) = t * 0.6, P'(H2) = t * 0.4, P'(H3) = 1-t
    p2_prop = t * 0.4
    mask = (p1_prop + p2_prop) < 1
    ax.plot(p1_prop[mask], p2_prop[mask], 'k--', linewidth=1.5, alpha=0.7,
            label='Proportional redistribution\n(ratio preserved, no flip)')

    # Legend
    legend_elements = [
        Patch(facecolor=COLORS['H1'], label='$H_1$ wins'),
        Patch(facecolor=COLORS['H2'], label='$H_2$ wins'),
        Patch(facecolor=COLORS['H3'], label='$H_3$ wins'),
        plt.Line2D([0], [0], color='k', linestyle='--', label='Proportional (safe)'),
    ]
    ax.legend(handles=legend_elements, loc='upper right', fontsize=10)

    ax.set_xlabel("$P'(H_1)$", fontsize=13)
    ax.set_ylabel("$P'(H_2)$", fontsize=13)
    ax.set_title('Winner Reversal Zone\n'
                 'Which hypothesis wins as priors are redistributed?',
                 fontsize=14)
    ax.set_xlim(0, 1)
    ax.set_ylim(0, 1)
    ax.set_aspect('equal')
    ax.grid(False)

    save_figure(fig, 'plot_a_reversal_zone')
    plt.close()
    print("  Plot A complete.\n")


# ── Plot B: Redistribution Sweep ────────────────────────────────────

def plot_redistribution_sweep():
    """Posterior ratio P(H1|E)/P(H2|E) as redistribution asymmetry varies.

    Fix: P(E|H1)=0.50, P(E|H2)=0.30, P(E|H3)=0.10.
    Original priors: P(H1)=0.60, P(H2)=0.40.
    Add H3 with prior 0.40 total, taken as fraction α from H1 and (1-α) from H2.
    """
    lik = np.array([0.50, 0.30, 0.10])
    p_h3 = 0.40  # total prior mass for H3

    # α = fraction of H3's mass taken from H1
    alpha = np.linspace(0, 1, 500)

    # New priors: P'(H1) = 0.60 - α*p_h3, P'(H2) = 0.40 - (1-α)*p_h3
    p1_new = 0.60 - alpha * p_h3
    p2_new = 0.40 - (1 - alpha) * p_h3

    # Mask valid priors (both > 0)
    valid = (p1_new > 0) & (p2_new > 0)
    alpha_v = alpha[valid]
    p1_v = p1_new[valid]
    p2_v = p2_new[valid]

    # Posterior ratio
    ratio = (lik[0] * p1_v) / (lik[1] * p2_v)

    fig, ax = plt.subplots(figsize=(10, 6))
    ax.plot(alpha_v, ratio, color=COLORS['H1'], linewidth=2.5)
    ax.axhline(y=1.0, color='gray', linestyle=':', linewidth=1.5, label='Reversal boundary')

    # Clip y-axis to show the crossover clearly
    ratio_clipped = np.minimum(ratio, 6.0)
    ax.fill_between(alpha_v, ratio_clipped, 1.0, where=(ratio < 1),
                    color=COLORS['H2'], alpha=0.25, label='$H_2$ wins (reversed)')
    ax.fill_between(alpha_v, ratio_clipped, 1.0, where=(ratio > 1),
                    color=COLORS['H1'], alpha=0.15, label='$H_1$ wins (original)')
    ax.set_ylim(0, 6)

    # Mark proportional point (α = 0.6)
    alpha_prop = 0.60
    p1_prop = 0.60 - alpha_prop * p_h3
    p2_prop = 0.40 - (1 - alpha_prop) * p_h3
    ratio_prop = (lik[0] * p1_prop) / (lik[1] * p2_prop)
    ax.plot(alpha_prop, ratio_prop, 'ko', markersize=10, zorder=5)
    ax.annotate('Proportional\n(ratio preserved)', xy=(alpha_prop, ratio_prop),
                xytext=(alpha_prop + 0.08, ratio_prop + 0.5), fontsize=10,
                arrowprops=dict(arrowstyle='->', color='black'),
                bbox=dict(boxstyle='round,pad=0.3', facecolor='lightyellow', alpha=0.9))

    # Mark the Example 1 point (all mass from H1: α = 1.0)
    # Actually in Ex1, P'(H1)=0.2, P'(H2)=0.4, P'(H3)=0.4
    # So α*0.4 = 0.60 - 0.20 = 0.40, α = 1.0
    ax.plot(1.0, (lik[0] * 0.20) / (lik[1] * 0.40), 'kD', markersize=10, zorder=5)
    ax.annotate('Example 1\n(all from $H_1$)', xy=(1.0, (lik[0] * 0.20) / (lik[1] * 0.40)),
                xytext=(0.78, 0.45), fontsize=10,
                arrowprops=dict(arrowstyle='->', color='black'),
                bbox=dict(boxstyle='round,pad=0.3', facecolor='lightyellow', alpha=0.9))

    # Find crossover alpha
    crossover_mask = np.diff(np.sign(ratio - 1.0)) != 0
    if crossover_mask.any():
        idx = np.where(crossover_mask)[0][0]
        ax.axvline(x=alpha_v[idx], color='red', linestyle='--', linewidth=1, alpha=0.7)
        ax.annotate(f'Crossover α ≈ {alpha_v[idx]:.2f}',
                    xy=(alpha_v[idx], 1.0), xytext=(alpha_v[idx] - 0.20, 0.4),
                    fontsize=10,
                    arrowprops=dict(arrowstyle='->', color='red'),
                    bbox=dict(boxstyle='round,pad=0.3', facecolor='lightyellow', alpha=0.9))

    ax.set_xlabel('α  (fraction of $H_3$ prior mass taken from $H_1$)', fontsize=13)
    ax.set_ylabel('Posterior ratio  $P(H_1|E) / P(H_2|E)$', fontsize=13)
    ax.set_title('Redistribution Sweep: How Asymmetry Causes Winner Reversal\n'
                 '$P(H_3) = 0.40$ redistributed between $H_1$ and $H_2$',
                 fontsize=14)
    ax.legend(loc='upper left', fontsize=10)
    ax.set_xlim(0, 1)

    save_figure(fig, 'plot_b_redistribution_sweep')
    plt.close()
    print("  Plot B complete.\n")


# ── Plot C: Subdivision Before/After ────────────────────────────────

def plot_subdivision():
    """Grouped bar chart: posteriors before and after subdividing H1.

    Uses Example 2 from proof.md (medical diagnosis).
    Before: {Disease, Healthy} = {0.40, 0.60}, liks = {0.80, 0.30}
    After:  {Variant A, Variant B, Healthy} = {0.20, 0.20, 0.60}, liks = {0.85, 0.15, 0.30}
    """
    # Before subdivision
    priors_before = np.array([0.40, 0.60])
    lik_before = np.array([0.80, 0.30])
    post_before = posteriors(priors_before, lik_before)

    # After subdivision
    priors_after = np.array([0.20, 0.20, 0.60])
    lik_after = np.array([0.85, 0.15, 0.30])
    post_after = posteriors(priors_after, lik_after)

    fig, axes = plt.subplots(1, 2, figsize=(13, 6), sharey=True)

    # Left panel: Before
    ax = axes[0]
    labels_before = ['Disease\n($H_1$)', 'Healthy\n($H_2$)']
    colors_before = [COLORS['H1'], COLORS['H2']]
    bars = ax.bar(labels_before, post_before, color=colors_before, width=0.5,
                  edgecolor='black', linewidth=0.8)
    for bar, val in zip(bars, post_before):
        ax.text(bar.get_x() + bar.get_width() / 2, bar.get_height() + 0.01,
                f'{val:.3f}', ha='center', va='bottom', fontsize=12, fontweight='bold')

    # Mark winner
    win_idx = np.argmax(post_before)
    bars[win_idx].set_edgecolor('red')
    bars[win_idx].set_linewidth(3)
    ax.set_title('Before Subdivision\n{Disease, Healthy}', fontsize=13)
    ax.set_ylabel('Posterior $P(H_i | E)$', fontsize=12)
    ax.set_ylim(0, 0.75)
    ax.text(0.02, 0.95, f'Winner: {labels_before[win_idx].split(chr(10))[0]}',
            transform=ax.transAxes, fontsize=12, fontweight='bold',
            verticalalignment='top',
            bbox=dict(boxstyle='round', facecolor=colors_before[win_idx], alpha=0.3))

    # Right panel: After
    ax = axes[1]
    labels_after = ['Variant A\n($H_{1A}$)', 'Variant B\n($H_{1B}$)', 'Healthy\n($H_2$)']
    colors_after = [COLORS['H1'], COLORS['H3'], COLORS['H2']]
    bars = ax.bar(labels_after, post_after, color=colors_after, width=0.5,
                  edgecolor='black', linewidth=0.8)
    for bar, val in zip(bars, post_after):
        ax.text(bar.get_x() + bar.get_width() / 2, bar.get_height() + 0.01,
                f'{val:.3f}', ha='center', va='bottom', fontsize=12, fontweight='bold')

    # Mark winner
    win_idx = np.argmax(post_after)
    bars[win_idx].set_edgecolor('red')
    bars[win_idx].set_linewidth(3)
    ax.set_title('After Subdivision\n{Variant A, Variant B, Healthy}', fontsize=13)
    ax.set_ylim(0, 0.75)
    ax.text(0.02, 0.95, f'Winner: {labels_after[win_idx].split(chr(10))[0]}',
            transform=ax.transAxes, fontsize=12, fontweight='bold',
            verticalalignment='top',
            bbox=dict(boxstyle='round', facecolor=colors_after[win_idx], alpha=0.3))

    fig.suptitle('Winner Reversal via Hypothesis Subdivision\n'
                 'Splitting "Disease" into variants flips the winner to "Healthy"',
                 fontsize=14, y=1.02)
    fig.tight_layout()
    save_figure(fig, 'plot_c_subdivision')
    plt.close()
    print("  Plot C complete.\n")


# ── Plot D: Ecology Mechanism Decomposition ─────────────────────────

def plot_ecology():
    """Grouped bar chart: posteriors before and after decomposing predation mechanism.

    Uses Example 3 from proof.md (ecology).
    Before: {Invasive, Climate} = {0.55, 0.45}, liks = {0.70, 0.50}
    After:  {Predation, Competition, Climate} = {0.30, 0.25, 0.45}, liks = {0.35, 0.55, 0.50}
    """
    # Before decomposition
    priors_before = np.array([0.55, 0.45])
    lik_before = np.array([0.70, 0.50])
    post_before = posteriors(priors_before, lik_before)

    # After decomposition
    priors_after = np.array([0.30, 0.25, 0.45])
    lik_after = np.array([0.35, 0.55, 0.50])
    post_after = posteriors(priors_after, lik_after)

    fig, axes = plt.subplots(1, 2, figsize=(14, 6), sharey=True)

    # Left panel: Before
    ax = axes[0]
    labels_before = ['Invasive\nPredator ($H_1$)', 'Climate\nChange ($H_2$)']
    colors_before = [COLORS['H1'], COLORS['H2']]
    bars = ax.bar(labels_before, post_before, color=colors_before, width=0.5,
                  edgecolor='black', linewidth=0.8)
    for bar, val in zip(bars, post_before):
        ax.text(bar.get_x() + bar.get_width() / 2, bar.get_height() + 0.01,
                f'{val:.3f}', ha='center', va='bottom', fontsize=12, fontweight='bold')
    win_idx = np.argmax(post_before)
    bars[win_idx].set_edgecolor('red')
    bars[win_idx].set_linewidth(3)
    ax.set_title('Before Decomposition\n{Invasive Predator, Climate Change}', fontsize=12)
    ax.set_ylabel('Posterior $P(H_i | E)$', fontsize=12)
    ax.set_ylim(0, 0.70)
    ax.text(0.02, 0.95, f'Winner: Invasive Predator',
            transform=ax.transAxes, fontsize=11, fontweight='bold',
            verticalalignment='top',
            bbox=dict(boxstyle='round', facecolor=COLORS['H1'], alpha=0.3))

    # Right panel: After
    ax = axes[1]
    labels_after = ['Direct\nPredation ($H_{1A}$)', 'Nesting\nCompetition ($H_{1B}$)',
                    'Climate\nChange ($H_2$)']
    colors_after = [COLORS['H1'], COLORS['H3'], COLORS['H2']]
    bars = ax.bar(labels_after, post_after, color=colors_after, width=0.4,
                  edgecolor='black', linewidth=0.8)
    for bar, val in zip(bars, post_after):
        ax.text(bar.get_x() + bar.get_width() / 2, bar.get_height() + 0.01,
                f'{val:.3f}', ha='center', va='bottom', fontsize=12, fontweight='bold')
    win_idx = np.argmax(post_after)
    bars[win_idx].set_edgecolor('red')
    bars[win_idx].set_linewidth(3)
    ax.set_title('After Mechanism Decomposition\n{Predation, Competition, Climate}', fontsize=12)
    ax.set_ylim(0, 0.70)
    ax.text(0.02, 0.95, f'Winner: Climate Change',
            transform=ax.transAxes, fontsize=11, fontweight='bold',
            verticalalignment='top',
            bbox=dict(boxstyle='round', facecolor=COLORS['H2'], alpha=0.3))

    fig.suptitle('Winner Reversal via Mechanism Decomposition (Ecology)\n'
                 'Asking "how does the predator cause decline?" changes "whether" it does',
                 fontsize=13, y=1.02)
    fig.tight_layout()
    save_figure(fig, 'plot_d_ecology')
    plt.close()
    print("  Plot D complete.\n")


# ── Plot E: Consistent Decomposition Comparison ─────────────────────

def plot_consistent_decomposition():
    """Side-by-side: consistent vs inconsistent decomposition for ecology.

    Shows that even with consistent likelihoods (averaging to 0.70),
    both individual sub-mechanisms lose to climate.
    """
    # Before decomposition
    priors_before = np.array([0.55, 0.45])
    lik_before = np.array([0.70, 0.50])
    post_before = posteriors(priors_before, lik_before)

    # Consistent decomposition
    priors_after = np.array([0.30, 0.25, 0.45])
    lik_consistent = np.array([0.60, 0.82, 0.50])
    post_consistent = posteriors(priors_after, lik_consistent)

    # Inconsistent decomposition (original)
    lik_inconsistent = np.array([0.35, 0.55, 0.50])
    post_inconsistent = posteriors(priors_after, lik_inconsistent)

    fig, axes = plt.subplots(1, 3, figsize=(18, 6), sharey=True)

    # Panel 1: Before
    ax = axes[0]
    labels = ['Invasive\nPredator', 'Climate\nChange']
    colors = [COLORS['H1'], COLORS['H2']]
    bars = ax.bar(labels, post_before, color=colors, width=0.5,
                  edgecolor='black', linewidth=0.8)
    for bar, val in zip(bars, post_before):
        ax.text(bar.get_x() + bar.get_width() / 2, bar.get_height() + 0.01,
                f'{val:.3f}', ha='center', va='bottom', fontsize=11, fontweight='bold')
    bars[0].set_edgecolor('red')
    bars[0].set_linewidth(3)
    ax.set_title('Before Decomposition', fontsize=12)
    ax.set_ylabel('Posterior $P(H_i | E)$', fontsize=11)
    ax.set_ylim(0, 0.70)
    ax.text(0.02, 0.95, 'Winner: Invasive',
            transform=ax.transAxes, fontsize=10, fontweight='bold',
            verticalalignment='top',
            bbox=dict(boxstyle='round', facecolor=COLORS['H1'], alpha=0.3))

    # Panel 2: Consistent decomposition
    ax = axes[1]
    labels = ['Predation\n(0.60)', 'Competition\n(0.82)', 'Climate\n(0.50)']
    colors = [COLORS['H1'], COLORS['H3'], COLORS['H2']]
    bars = ax.bar(labels, post_consistent, color=colors, width=0.4,
                  edgecolor='black', linewidth=0.8)
    for bar, val in zip(bars, post_consistent):
        ax.text(bar.get_x() + bar.get_width() / 2, bar.get_height() + 0.01,
                f'{val:.3f}', ha='center', va='bottom', fontsize=11, fontweight='bold')
    bars[2].set_edgecolor('red')
    bars[2].set_linewidth(3)
    ax.set_title('Consistent Decomposition\n(sub-liks avg to 0.70)', fontsize=12)
    ax.text(0.02, 0.95, 'Winner: Climate',
            transform=ax.transAxes, fontsize=10, fontweight='bold',
            verticalalignment='top',
            bbox=dict(boxstyle='round', facecolor=COLORS['H2'], alpha=0.3))
    # Show composite
    composite = post_consistent[0] + post_consistent[1]
    ax.axhline(y=composite, color='gray', linestyle=':', linewidth=1, alpha=0.5)
    ax.text(0.98, composite + 0.01, f'Composite: {composite:.3f}',
            transform=ax.get_yaxis_transform(), ha='right', fontsize=9, color='gray')

    # Panel 3: Inconsistent decomposition
    ax = axes[2]
    labels = ['Predation\n(0.35)', 'Competition\n(0.55)', 'Climate\n(0.50)']
    bars = ax.bar(labels, post_inconsistent, color=colors, width=0.4,
                  edgecolor='black', linewidth=0.8)
    for bar, val in zip(bars, post_inconsistent):
        ax.text(bar.get_x() + bar.get_width() / 2, bar.get_height() + 0.01,
                f'{val:.3f}', ha='center', va='bottom', fontsize=11, fontweight='bold')
    bars[2].set_edgecolor('red')
    bars[2].set_linewidth(3)
    ax.set_title('Inconsistent Decomposition\n(sub-liks avg to 0.44)', fontsize=12)
    ax.text(0.02, 0.95, 'Winner: Climate',
            transform=ax.transAxes, fontsize=10, fontweight='bold',
            verticalalignment='top',
            bbox=dict(boxstyle='round', facecolor=COLORS['H2'], alpha=0.3))
    composite_inc = post_inconsistent[0] + post_inconsistent[1]
    ax.axhline(y=composite_inc, color='gray', linestyle=':', linewidth=1, alpha=0.5)
    ax.text(0.98, composite_inc + 0.01, f'Composite: {composite_inc:.3f}',
            transform=ax.get_yaxis_transform(), ha='right', fontsize=9, color='gray')

    fig.suptitle('Consistent vs Inconsistent Decomposition\n'
                 'Climate wins individually in BOTH cases — consistent decomposition '
                 'is not an escape',
                 fontsize=13, y=1.02)
    fig.tight_layout()
    save_figure(fig, 'plot_e_consistent_vs_inconsistent')
    plt.close()
    print("  Plot E complete.\n")


# ── Terminal summary ────────────────────────────────────────────────

def print_summary():
    """Print numerical summaries to terminal."""
    print("=" * 60)
    print("HYPOTHESIS-SPACE WINNER REVERSAL — NUMERICAL SUMMARY")
    print("=" * 60)

    print("\n─── Example 1: New Hypothesis ───")
    lik = np.array([0.50, 0.30])
    priors_2 = np.array([0.60, 0.40])
    post_2 = posteriors(priors_2, lik)
    print(f"  {'{H1, H2}':>20}:  P(H1|E) = {post_2[0]:.4f},  P(H2|E) = {post_2[1]:.4f}")
    print(f"  {'Winner':>20}:  H1  (ratio = {post_2[0]/post_2[1]:.3f})")

    lik_3 = np.array([0.50, 0.30, 0.10])
    priors_3 = np.array([0.20, 0.40, 0.40])
    post_3 = posteriors(priors_3, lik_3)
    print(f"  {'{H1, H2, H3}':>20}:  P(H1|E) = {post_3[0]:.4f},  P(H2|E) = {post_3[1]:.4f},  P(H3|E) = {post_3[2]:.4f}")
    print(f"  {'Winner':>20}:  H2  (ratio = {post_3[0]/post_3[1]:.3f})")
    print(f"  {'REVERSAL':>20}:  H1 → H2  ✓")

    print("\n─── Example 2: Subdivision ───")
    priors_before = np.array([0.40, 0.60])
    lik_before = np.array([0.80, 0.30])
    post_before = posteriors(priors_before, lik_before)
    print(f"  {'Before':>20}:  P(Disease|E) = {post_before[0]:.4f},  P(Healthy|E) = {post_before[1]:.4f}")
    print(f"  {'Winner':>20}:  Disease  (ratio = {post_before[0]/post_before[1]:.3f})")

    priors_after = np.array([0.20, 0.20, 0.60])
    lik_after = np.array([0.85, 0.15, 0.30])
    post_after = posteriors(priors_after, lik_after)
    print(f"  {'After':>20}:  P(VarA|E) = {post_after[0]:.4f},  P(VarB|E) = {post_after[1]:.4f},  P(Healthy|E) = {post_after[2]:.4f}")
    print(f"  {'Winner':>20}:  Healthy  (ratio VarA/Healthy = {post_after[0]/post_after[2]:.3f})")
    print(f"  {'REVERSAL':>20}:  Disease → Healthy  ✓")

    print("\n─── Example 3: Ecology Mechanism Decomposition ───")
    priors_eco = np.array([0.55, 0.45])
    lik_eco = np.array([0.70, 0.50])
    post_eco = posteriors(priors_eco, lik_eco)
    print(f"  {'Before':>20}:  P(Invasive|E) = {post_eco[0]:.4f},  P(Climate|E) = {post_eco[1]:.4f}")
    print(f"  {'Winner':>20}:  Invasive  (ratio = {post_eco[0]/post_eco[1]:.3f})")

    priors_eco3 = np.array([0.30, 0.25, 0.45])
    lik_eco3 = np.array([0.35, 0.55, 0.50])
    post_eco3 = posteriors(priors_eco3, lik_eco3)
    print(f"  {'After':>20}:  P(Predation|E) = {post_eco3[0]:.4f},  P(Competition|E) = {post_eco3[1]:.4f},  P(Climate|E) = {post_eco3[2]:.4f}")
    print(f"  {'Winner':>20}:  Climate  (ratio Predation/Climate = {post_eco3[0]/post_eco3[2]:.3f})")
    print(f"  {'REVERSAL':>20}:  Invasive → Climate  ✓")

    print("\n─── Consistent Decomposition (Medical) ───")
    priors_cd = np.array([0.20, 0.20, 0.60])
    lik_cd = np.array([0.85, 0.75, 0.30])
    post_cd = posteriors(priors_cd, lik_cd)
    print(f"  {'Consistent':>20}:  P(VarA|E) = {post_cd[0]:.4f},  P(VarB|E) = {post_cd[1]:.4f},  P(Healthy|E) = {post_cd[2]:.4f}")
    print(f"  {'Composite':>20}:  {post_cd[0]+post_cd[1]:.4f}  (unchanged from original)")
    print(f"  {'Winner':>20}:  Healthy  (VarA/Healthy = {post_cd[0]/post_cd[2]:.3f})")
    print(f"  {'':>20}   Sub-liks avg: {0.85*0.5+0.75*0.5:.2f} = 0.80 ✓")

    print("\n─── Consistent Decomposition (Ecology) ───")
    priors_ecd = np.array([0.30, 0.25, 0.45])
    lik_ecd = np.array([0.60, 0.82, 0.50])
    post_ecd = posteriors(priors_ecd, lik_ecd)
    print(f"  {'Consistent':>20}:  P(Predation|E) = {post_ecd[0]:.4f},  P(Competition|E) = {post_ecd[1]:.4f},  P(Climate|E) = {post_ecd[2]:.4f}")
    print(f"  {'Composite':>20}:  {post_ecd[0]+post_ecd[1]:.4f}  (unchanged from original)")
    print(f"  {'Winner':>20}:  Climate beats BOTH  ✓")
    print(f"  {'':>20}   Sub-liks weighted avg: {0.60*30/55+0.82*25/55:.4f} = 0.70 ✓")

    print("\n─── Theorem 1 check (proportional redistribution) ───")
    # Take 40% of mass proportionally: P'(H1) = 0.6*0.6 = 0.36, P'(H2) = 0.4*0.6 = 0.24
    priors_prop = np.array([0.36, 0.24, 0.40])
    post_prop = posteriors(priors_prop, lik_3)
    print(f"  {'Proportional':>20}:  P(H1|E) = {post_prop[0]:.4f},  P(H2|E) = {post_prop[1]:.4f},  P(H3|E) = {post_prop[2]:.4f}")
    print(f"  {'Winner':>20}:  H1  (ratio = {post_prop[0]/post_prop[1]:.3f})  — NO reversal, as Theorem 1 predicts")

    print()


# ── Main ────────────────────────────────────────────────────────────

def main():
    setup_style()
    print_summary()

    print("Generating plots...")
    plot_reversal_zone()
    plot_redistribution_sweep()
    plot_subdivision()
    plot_ecology()
    plot_consistent_decomposition()
    print("All plots saved to:", OUTPUT_DIR)


if __name__ == '__main__':
    main()
