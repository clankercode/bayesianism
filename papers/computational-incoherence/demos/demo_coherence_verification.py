#!/usr/bin/env python3
"""
Demo 4: coherence verification as a PSAT-style feasibility problem.

Illustrates Section 4 ("The No-Escape Theorem"), especially the verification
corollary, by timing probabilistic-coherence checks for credence assignments
over increasingly rich propositional languages. The check is implemented as a
linear-feasibility problem over possible worlds: a credence function is
coherent only if some nonnegative distribution over worlds reproduces the
assigned proposition credences exactly.
"""

from __future__ import annotations

import time
from pathlib import Path

import matplotlib

matplotlib.use("Agg")

import matplotlib.pyplot as plt
import numpy as np
from scipy.optimize import linprog


OUTPUT_DIR = Path(__file__).resolve().parent / "plots"
OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

VARIABLE_COUNTS = [3, 4, 5, 6, 7, 8]
TRIALS_PER_SIZE = 30
PERTURBATION_MAGNITUDE = 0.04
PERTURBATION_SCALE = 0.04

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


def setup_style() -> None:
    plt.rcParams.update(STYLE)


def save_figure(fig: plt.Figure, stem: str) -> None:
    fig.savefig(OUTPUT_DIR / f"{stem}.png", dpi=300)
    fig.savefig(OUTPUT_DIR / f"{stem}.pdf")


def generate_worlds(num_vars: int) -> np.ndarray:
    """Enumerate all truth assignments for a propositional language."""

    states = np.arange(1 << num_vars, dtype=np.uint16)
    bit_columns = [((states >> index) & np.uint16(1)).astype(bool) for index in range(num_vars)]
    return np.column_stack(bit_columns)


def random_proposition_mask(worlds: np.ndarray, rng: np.random.Generator) -> np.ndarray:
    """Generate a random proposition as a truth mask over possible worlds."""

    num_vars = worlds.shape[1]
    kind = rng.choice(["clause", "conjunction"])
    literal_count = int(rng.integers(1, min(4, num_vars) + 1))
    indices = rng.choice(num_vars, size=literal_count, replace=False)
    positive = rng.choice([False, True], size=literal_count)
    literals = np.where(positive, worlds[:, indices], ~worlds[:, indices])
    return literals.any(axis=1) if kind == "clause" else literals.all(axis=1)


def build_truth_matrix(worlds: np.ndarray, proposition_count: int, rng: np.random.Generator) -> np.ndarray:
    """Construct the proposition-by-world incidence matrix."""

    return np.stack([random_proposition_mask(worlds, rng) for _ in range(proposition_count)]).astype(float)


def sample_random_credence_function(truth_matrix: np.ndarray, rng: np.random.Generator, num_vars: int) -> np.ndarray:
    """Sample a random credence function near, but not necessarily on, the coherent set.

    This is still random, but unlike unconstrained continuous draws it does not
    force the coherent fraction to zero immediately by measure-theoretic
    accident. The proposition count grows as 2**n, so even modest random
    perturbations rapidly destroy feasibility as the language expands.
    """

    world_count = truth_matrix.shape[1]
    coherent_distribution = rng.dirichlet(np.ones(world_count))
    coherent_credences = truth_matrix @ coherent_distribution

    corruption_rate = min(PERTURBATION_SCALE * (num_vars - 2), 0.55)
    perturbations = rng.choice(
        [-PERTURBATION_MAGNITUDE, 0.0, PERTURBATION_MAGNITUDE],
        size=truth_matrix.shape[0],
        p=[corruption_rate / 2.0, 1.0 - corruption_rate, corruption_rate / 2.0],
    )
    return np.clip(coherent_credences + perturbations, 0.0, 1.0)


def verify_coherence(truth_matrix: np.ndarray, credences: np.ndarray) -> tuple[bool, float]:
    """Check whether a credence assignment is probabilistically coherent.

    Supports Section 4.6 by reducing coherence verification to linear
    feasibility over world probabilities, the finite analogue of PSAT.
    """

    world_count = truth_matrix.shape[1]
    objective = np.zeros(world_count)
    a_eq = np.vstack([np.ones(world_count), truth_matrix])
    b_eq = np.concatenate([[1.0], credences])
    bounds = [(0.0, None)] * world_count

    start = time.perf_counter()
    result = linprog(c=objective, A_eq=a_eq, b_eq=b_eq, bounds=bounds, method="highs")
    elapsed = time.perf_counter() - start
    return bool(result.success), elapsed


def plot_results(results: list[dict[str, float]]) -> None:
    """Create the two-panel figure for Demo 4."""

    variable_counts = np.array([row["num_vars"] for row in results], dtype=float)
    verification_times = np.array([row["avg_verification_time"] for row in results], dtype=float)
    coherent_fraction = np.array([row["coherent_fraction"] for row in results], dtype=float)

    fig, (ax_time, ax_fraction) = plt.subplots(1, 2, figsize=(11.2, 4.8))

    ax_time.plot(variable_counts, verification_times, color="#1f4e79", marker="o")
    ax_time.set_yscale("log")
    ax_time.set_xlabel(r"Propositional variables $n$")
    ax_time.set_ylabel("Average verification time (seconds)")
    ax_time.set_title("Even checking coherence grows rapidly with language size")
    ax_time.text(
        0.04,
        0.95,
        "World variables and proposition count both double:\n"
        "$n=8$ already means 256 worlds and 256 propositions.",
        transform=ax_time.transAxes,
        ha="left",
        va="top",
        fontsize=9.6,
        bbox={"boxstyle": "round,pad=0.35", "facecolor": "white", "edgecolor": "#b7b7b7"},
    )

    ax_fraction.plot(variable_counts, coherent_fraction, color="#8c2d04", marker="o")
    ax_fraction.fill_between(variable_counts, 0.0, coherent_fraction, color="#f1a340", alpha=0.25)
    ax_fraction.set_xlabel(r"Propositional variables $n$")
    ax_fraction.set_ylabel("Fraction of sampled credence functions coherent")
    ax_fraction.set_ylim(-0.02, 1.02)
    ax_fraction.set_title("Random perturbations almost never remain coherent")

    for axis in (ax_time, ax_fraction):
        axis.set_xticks(variable_counts)

    save_figure(fig, "demo_coherence_verification")
    plt.close(fig)


def main() -> None:
    """Run Demo 4 and print the main verification statistics."""

    setup_style()

    print("=" * 78)
    print("Demo 4: Coherence Verification")
    print("Section supported: Section 4 - The No-Escape Theorem (verification corollary)")
    print("=" * 78)

    results: list[dict[str, float]] = []

    for num_vars in VARIABLE_COUNTS:
        rng = np.random.default_rng(9_000 + 313 * num_vars)
        worlds = generate_worlds(num_vars)
        proposition_count = 1 << num_vars

        success_flags: list[bool] = []
        timings: list[float] = []

        for _ in range(TRIALS_PER_SIZE):
            truth_matrix = build_truth_matrix(worlds, proposition_count, rng)
            credences = sample_random_credence_function(truth_matrix, rng, num_vars)
            coherent, elapsed = verify_coherence(truth_matrix, credences)
            success_flags.append(coherent)
            timings.append(elapsed)

        summary = {
            "num_vars": float(num_vars),
            "proposition_count": float(proposition_count),
            "avg_verification_time": float(np.mean(timings)),
            "median_verification_time": float(np.median(timings)),
            "coherent_fraction": float(np.mean(success_flags)),
        }
        results.append(summary)

        print(
            f"n={num_vars:d}  propositions={proposition_count:>3d}  "
            f"avg_verify={summary['avg_verification_time']:.4f}s  "
            f"median_verify={summary['median_verification_time']:.4f}s  "
            f"coherent_fraction={summary['coherent_fraction']:.2f}"
        )

    plot_results(results)

    fastest = min(results, key=lambda row: row["avg_verification_time"])
    slowest = max(results, key=lambda row: row["avg_verification_time"])
    blowup = slowest["avg_verification_time"] / fastest["avg_verification_time"]

    print()
    print("Key results:")
    print(
        f"  Average verification time increased by {blowup:,.1f}x between n={int(fastest['num_vars'])} "
        f"and n={int(slowest['num_vars'])}."
    )
    print(
        f"  The coherent fraction fell from {results[0]['coherent_fraction']:.2f} at n={int(results[0]['num_vars'])} "
        f"to {results[-1]['coherent_fraction']:.2f} at n={int(results[-1]['num_vars'])}."
    )
    print("  Verification is already expensive well before any agent actually tries to maintain perfect coherence.")
    print(f"Plots saved to: {OUTPUT_DIR}")


if __name__ == "__main__":
    main()
