"""Shared plotting configuration and utilities.

Publication-quality plots with consistent styling across all
evidence individuation demos.
"""
import matplotlib
matplotlib.use('Agg')  # Non-interactive backend
import matplotlib.pyplot as plt
import numpy as np
import os

# House style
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
    # Hypothesis colors (kept for compatibility with multi-hypothesis plots)
    'H1': '#2196F3',   # blue
    'H2': '#FF9800',   # orange
    'H3': '#4CAF50',   # green
    'Hc': '#F44336',   # red
    # Agent colors for Alice/Bob comparison
    'alice': '#2196F3',      # blue  — the informed agent (joint update)
    'bob': '#F44336',        # red   — the naive agent (independent update)
    'divergence': '#9C27B0', # purple — the gap between them
}

OUTPUT_DIR = os.path.join(os.path.dirname(os.path.dirname(__file__)), 'output')


def setup_style():
    """Apply house style to matplotlib."""
    plt.rcParams.update(STYLE)


def save_figure(fig, name: str, formats=('png', 'svg')):
    """Save figure to output directory in multiple formats."""
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    for fmt in formats:
        path = os.path.join(OUTPUT_DIR, f'{name}.{fmt}')
        fig.savefig(path, dpi=150, bbox_inches='tight')
        print(f'  Saved: {path}')


def annotate_key_point(ax, text: str, xy, fontsize=10):
    """Add an annotation arrow pointing to a key feature."""
    ax.annotate(
        text, xy=xy, fontsize=fontsize,
        arrowprops=dict(arrowstyle='->', color='black'),
        bbox=dict(boxstyle='round,pad=0.3', facecolor='lightyellow', alpha=0.8),
        xytext=(xy[0] + 0.1, xy[1] + 0.05),
    )
