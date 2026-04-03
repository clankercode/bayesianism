#!/usr/bin/env python3
"""
Demo 3: catch-all sensitivity and combinatorial evaluation.

Illustrates Section 5 ("The Uncomputable Catch-All") in two ways. First, it
shows how the posterior for a favored explicit hypothesis varies across the full
range of possible catch-all likelihoods P(E | H_c). Second, it shows how exact
catch-all evaluation becomes combinatorial when H_c is unpacked into many
previously unconceived alternatives.
"""

from __future__ import annotations

import time
from pathlib import Path

import matplotlib

matplotlib.use("Agg")

import matplotlib.pyplot as plt
import numpy as np


OUTPUT_DIR = Path(__file__).resolve().parent / "plots"
OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

STYLE = {
    "figure.figsize": (9.4, 5.8),
    "font.family": "serif",
    "font.serif": ["STIX Two Text", "Times New Roman", "DejaVu Serif", "STIXGeneral"],
    "mathtext.fontset": "stix",
    "axes.grid": False,
    "axes.spines.top": False,
    "axes.spines.right": False,
    "axes.titlesize": 15,
    "axes.labelsize": 12,
    "font.size": 11,
    "legend.fontsize": 10,
    "xtick.labelsize": 10,
    "ytick.labelsize": 10,
    "lines.linewidth": 2.2,
    "savefig.dpi": 300,
    "savefig.bbox": "tight",
}

EXPLICIT_PRIORS = np.array([0.06, 0.10, 0.08, 0.06], dtype=float)
EXPLICIT_LIKELIHOODS = np.array([0.95, 0.28, 0.18, 0.07], dtype=float)
CATCH_ALL_PRIOR = 0.70

LATENT_MECHANISM_COUNTS = [4, 6, 8, 10, 12, 14, 16, 18]


def setup_style() -> None:
    plt.rcParams.update(STYLE)


def save_figure(fig: plt.Figure, stem: str) -> None:
    fig.savefig(OUTPUT_DIR / f"{stem}.png", dpi=300)
    fig.savefig(OUTPUT_DIR / f"{stem}.pdf")


def posterior_h1(catch_all_likelihood: np.ndarray | float) -> np.ndarray | float:
    """Compute P(H1 | E) as a function of P(E | H_c).

    Demonstrates the Section 5 claim that the posterior remains indeterminate
    until the catch-all likelihood is fixed.
    """

    numerator = EXPLICIT_PRIORS[0] * EXPLICIT_LIKELIHOODS[0]
    denominator = numerator + np.dot(EXPLICIT_PRIORS[1:], EXPLICIT_LIKELIHOODS[1:]) + CATCH_ALL_PRIOR * catch_all_likelihood
    return numerator / denominator


def bit_count(values: np.ndarray) -> np.ndarray:
    """Count set bits for a uint32 vector using unpackbits."""

    unpacked = np.unpackbits(values.view(np.uint8), axis=1)
    return unpacked.sum(axis=1)


def exact_catch_all_evaluation(num_latent_mechanisms: int) -> tuple[float, int, float]:
    """Enumerate all nonempty alternatives inside H_c and time the aggregation.

    Supports Section 5 by making the combinatorial structure explicit: if H_c is
    unpacked into all combinations of unconceived mechanisms, the number of
    alternatives is 2**m - 1 for m latent mechanisms.
    """

    start = time.perf_counter()

    states = np.arange(1, 1 << num_latent_mechanisms, dtype=np.uint32)
    inclusion_counts = bit_count(states[:, None]).astype(float)
    prior_weights = 0.53 ** inclusion_counts * 0.47 ** (num_latent_mechanisms - inclusion_counts)
    likelihoods = 0.12 + 0.80 * (inclusion_counts / num_latent_mechanisms) ** 1.1

    catch_all_likelihood = float(np.dot(prior_weights, likelihoods) / prior_weights.sum())
    elapsed = time.perf_counter() - start
    alternative_count = (1 << num_latent_mechanisms) - 1

    return catch_all_likelihood, alternative_count, elapsed


def plot_results(likelihood_grid: np.ndarray, posterior_grid: np.ndarray, timing_results: list[dict[str, float]]) -> None:
    """Create the two-panel figure for Demo 3."""

    fig, (ax_posterior, ax_timing) = plt.subplots(1, 2, figsize=(11.2, 4.8))

    ax_posterior.plot(likelihood_grid, posterior_grid, color="#1f4e79")
    ax_posterior.axhline(EXPLICIT_PRIORS[0], color="#8c8c8c", linestyle=":", linewidth=1.2, label="Prior on $H_1$")
    ax_posterior.set_xlabel(r"Catch-all likelihood $P(E \mid H_c)$")
    ax_posterior.set_ylabel(r"Posterior $P(H_1 \mid E)$")
    ax_posterior.set_title("The catch-all likelihood alone can flip the posterior verdict")
    ax_posterior.text(
        0.03,
        0.96,
        (
            "Fixed explicit hypotheses:\n"
            "$H_1$ looks favored when $P(E|H_c)$ is small,\n"
            "and collapses when the catch-all fits the data."
        ),
        transform=ax_posterior.transAxes,
        ha="left",
        va="top",
        fontsize=9.6,
        bbox={"boxstyle": "round,pad=0.35", "facecolor": "white", "edgecolor": "#b7b7b7"},
    )
    ax_posterior.legend(loc="upper right", frameon=False)

    alternatives = np.array([row["alternatives"] for row in timing_results], dtype=float)
    times = np.array([row["elapsed"] for row in timing_results], dtype=float)

    ax_timing.plot(alternatives, times, color="#8c2d04", marker="o")
    ax_timing.set_xscale("log")
    ax_timing.set_yscale("log")
    ax_timing.set_xlabel(r"Alternatives hidden inside $H_c$ (log scale)")
    ax_timing.set_ylabel("Exact evaluation time (seconds)")
    ax_timing.set_title("Unpacking H_c makes evaluation combinatorial")

    for row in timing_results:
        ax_timing.annotate(
            f"m={int(row['mechanisms'])}",
            xy=(row["alternatives"], row["elapsed"]),
            xytext=(5, 6),
            textcoords="offset points",
            fontsize=8.6,
        )

    save_figure(fig, "demo_catch_all_uncomputability")
    plt.close(fig)


def main() -> None:
    """Run Demo 3 and save its figure."""

    setup_style()

    print("=" * 78)
    print("Demo 3: Catch-All Uncomputability")
    print("Section supported: Section 5 - The Uncomputable Catch-All")
    print("=" * 78)

    likelihood_grid = np.linspace(0.0, 1.0, 401)
    posterior_grid = posterior_h1(likelihood_grid)

    print("Posterior sensitivity to the catch-all likelihood:")
    for catch_all_likelihood in [0.00, 0.05, 0.20, 0.40, 0.80, 1.00]:
        posterior = float(posterior_h1(catch_all_likelihood))
        print(
            f"  P(E|H_c)={catch_all_likelihood:>4.2f}  ->  "
            f"P(H1|E)={posterior:.3f}"
        )

    timing_results: list[dict[str, float]] = []
    print()
    print("Exact catch-all evaluation by enumeration of unconceived alternatives:")
    for mechanism_count in LATENT_MECHANISM_COUNTS:
        catch_all_likelihood, alternative_count, elapsed = exact_catch_all_evaluation(mechanism_count)
        timing_results.append(
            {
                "mechanisms": float(mechanism_count),
                "alternatives": float(alternative_count),
                "catch_all_likelihood": catch_all_likelihood,
                "elapsed": elapsed,
            }
        )
        print(
            f"  latent mechanisms={mechanism_count:2d}  alternatives={alternative_count:>7,d}  "
            f"P(E|H_c)={catch_all_likelihood:.4f}  exact_eval={elapsed:.4f}s"
        )

    plot_results(likelihood_grid, posterior_grid, timing_results)

    posterior_swing = float(posterior_grid.max() - posterior_grid.min())
    slowest = max(timing_results, key=lambda row: row["elapsed"])
    fastest = min(timing_results, key=lambda row: row["elapsed"])
    growth = slowest["elapsed"] / fastest["elapsed"]

    print()
    print("Key results:")
    print(
        f"  As P(E|H_c) ranges from 0 to 1, P(H1|E) swings by {posterior_swing:.3f} "
        f"(from {posterior_grid.max():.3f} down to {posterior_grid.min():.3f})."
    )
    print(
        f"  Enumerating the contents of H_c grew from {int(fastest['alternatives']):,} to "
        f"{int(slowest['alternatives']):,} alternatives and increased exact evaluation time by "
        f"{growth:,.1f}x."
    )
    print("  The posterior is therefore hostage to a quantity that is itself expensive to compute exactly.")
    print(f"Plots saved to: {OUTPUT_DIR}")


if __name__ == "__main__":
    main()
