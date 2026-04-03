#!/usr/bin/env python3
"""
Demo 1: Bayesian network intractability.

Illustrates Section 3 ("The Intractability of Bayesian Inference") by timing
exact inference in dense random Bayesian networks of increasing size. The demo
uses a random layered binary network with latent parent nodes and observed leaf
nodes, then computes an exact posterior by exhaustive marginalization over the
latent state space. Because the latent state space doubles with each additional
hidden variable, inference time quickly hits a practical wall.
"""

from __future__ import annotations

import math
import time
from pathlib import Path

import matplotlib

matplotlib.use("Agg")

import matplotlib.pyplot as plt
import numpy as np
from scipy.special import logsumexp


OUTPUT_DIR = Path(__file__).resolve().parent / "plots"
OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

NODE_COUNTS = [5, 10, 15, 20, 25, 30]
TRIALS_PER_SIZE = 3
LATENT_FRACTION = 0.70

STYLE = {
    "figure.figsize": (8.8, 5.6),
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
    "lines.linewidth": 2.3,
    "savefig.dpi": 300,
    "savefig.bbox": "tight",
}


def setup_style() -> None:
    """Apply a consistent publication-facing matplotlib style."""

    plt.rcParams.update(STYLE)


def save_figure(fig: plt.Figure, stem: str) -> None:
    """Save a figure as high-resolution PNG and vector PDF."""

    fig.savefig(OUTPUT_DIR / f"{stem}.png", dpi=300)
    fig.savefig(OUTPUT_DIR / f"{stem}.pdf")


def format_duration(seconds: float) -> str:
    """Format a duration in human-readable units."""

    if seconds < 1e-3:
        return f"{seconds * 1e6:.1f} us"
    if seconds < 1.0:
        return f"{seconds * 1e3:.1f} ms"
    if seconds < 60.0:
        return f"{seconds:.2f} s"
    minutes = int(seconds // 60.0)
    return f"{minutes:d} m {seconds - 60.0 * minutes:.1f} s"


def enumerate_hidden_assignments(hidden_count: int) -> np.ndarray:
    """Return the truth table for all hidden assignments.

    Demonstrates the Section 3 point that exact inference scales with the size
    of the latent state space, which here is 2**hidden_count.
    """

    states = np.arange(1 << hidden_count, dtype=np.uint32)
    bit_columns = [
        ((states >> index) & np.uint32(1)).astype(bool) for index in range(hidden_count)
    ]
    return np.column_stack(bit_columns)


def generate_random_layered_network(num_nodes: int, seed: int) -> tuple[np.ndarray, np.ndarray, np.ndarray]:
    """Generate a dense random binary Bayesian network.

    The network has a latent layer of independent root nodes and an observed
    layer of children whose conditional probability tables depend on the full
    latent assignment. This family is deliberately exact-inference-hostile:
    answering even one posterior query requires summing over every latent
    configuration.
    """

    rng = np.random.default_rng(seed)
    hidden_count = max(2, int(round(LATENT_FRACTION * num_nodes)))
    observed_count = max(1, num_nodes - hidden_count)

    hidden_priors = np.clip(rng.beta(2.2, 2.2, size=hidden_count), 0.08, 0.92)
    conditional_tables = np.clip(
        rng.beta(1.4, 1.4, size=(observed_count, 1 << hidden_count)),
        0.04,
        0.96,
    )
    evidence = rng.integers(0, 2, size=observed_count, dtype=np.int8)

    return hidden_priors, conditional_tables, evidence


def exact_posterior_query(
    hidden_priors: np.ndarray,
    conditional_tables: np.ndarray,
    evidence: np.ndarray,
    query_index: int = 0,
) -> tuple[float, int]:
    """Compute an exact posterior by exhaustive marginalization.

    Supports Section 3 by implementing exact Bayesian inference with no
    approximation: the posterior is obtained by summing the joint probability
    over all hidden assignments consistent with the query event.
    """

    hidden_count = len(hidden_priors)
    assignments = enumerate_hidden_assignments(hidden_count)

    log_prior_zero_mass = np.log1p(-hidden_priors).sum()
    log_prior_ratio = np.log(hidden_priors) - np.log1p(-hidden_priors)
    log_weights = log_prior_zero_mass + assignments @ log_prior_ratio

    for child_index, observed_value in enumerate(evidence):
        child_table = conditional_tables[child_index]
        likelihood_column = child_table if observed_value else (1.0 - child_table)
        log_weights = log_weights + np.log(likelihood_column)

    denominator = logsumexp(log_weights)
    numerator = logsumexp(log_weights[assignments[:, query_index]])
    posterior = float(np.exp(numerator - denominator))
    latent_state_count = 1 << hidden_count
    return posterior, latent_state_count


def time_exact_inference(num_nodes: int, seed: int) -> dict[str, float]:
    """Generate one network instance and measure exact inference time."""

    hidden_priors, conditional_tables, evidence = generate_random_layered_network(num_nodes, seed)
    hidden_count = len(hidden_priors)

    start = time.perf_counter()
    posterior, latent_state_count = exact_posterior_query(
        hidden_priors=hidden_priors,
        conditional_tables=conditional_tables,
        evidence=evidence,
        query_index=0,
    )
    elapsed = time.perf_counter() - start

    return {
        "nodes": float(num_nodes),
        "hidden_count": float(hidden_count),
        "observed_count": float(len(evidence)),
        "latent_states": float(latent_state_count),
        "posterior": posterior,
        "elapsed": elapsed,
    }


def summarize_trials(trials: list[dict[str, float]]) -> dict[str, float]:
    """Aggregate repeated timing trials for a fixed network size."""

    elapsed = np.array([trial["elapsed"] for trial in trials], dtype=float)
    return {
        "nodes": trials[0]["nodes"],
        "hidden_count": trials[0]["hidden_count"],
        "observed_count": trials[0]["observed_count"],
        "latent_states": trials[0]["latent_states"],
        "mean_elapsed": float(elapsed.mean()),
        "median_elapsed": float(np.median(elapsed)),
        "min_elapsed": float(elapsed.min()),
        "max_elapsed": float(elapsed.max()),
        "posterior_mean": float(np.mean([trial["posterior"] for trial in trials])),
    }


def plot_scaling(results: list[dict[str, float]]) -> None:
    """Create the publication-quality scaling plot for Demo 1."""

    nodes = np.array([row["nodes"] for row in results], dtype=float)
    times = np.array([row["median_elapsed"] for row in results], dtype=float)
    hidden_counts = np.array([row["hidden_count"] for row in results], dtype=int)
    latent_states = np.array([row["latent_states"] for row in results], dtype=int)

    fig, ax = plt.subplots()

    ax.plot(nodes, times, color="#1f4e79", marker="o", markersize=6)
    ax.set_yscale("log")
    ax.set_xlabel("Network size (nodes)")
    ax.set_ylabel("Exact inference time (seconds)")
    ax.set_title("Exact Bayesian inference hits an exponential wall")

    ax.axhline(1.0, color="#b33a3a", linestyle="--", linewidth=1.3)
    ax.axhline(3600.0, color="#7f7f7f", linestyle=":", linewidth=1.3)
    ax.text(nodes[-1] + 0.35, 1.0, "1 second", va="center", fontsize=10, color="#b33a3a")
    ax.text(nodes[-1] + 0.35, 3600.0, "1 hour", va="center", fontsize=10, color="#555555")

    for x_value, y_value, hidden_count, state_count in zip(nodes, times, hidden_counts, latent_states):
        ax.annotate(
            f"{hidden_count} hidden\n{state_count:,} states",
            xy=(x_value, y_value),
            xytext=(6, 6),
            textcoords="offset points",
            fontsize=8.7,
            color="#333333",
        )

    log_fit = np.polyfit(nodes, np.log(times), deg=1)
    fitted = np.exp(np.polyval(log_fit, nodes))
    ax.plot(nodes, fitted, color="#d18f00", linestyle="-.", linewidth=1.5, label="Exponential fit")

    doubling_rate = math.exp(log_fit[0] * 5.0)
    ax.text(
        0.03,
        0.96,
        (
            "Dense random layered networks\n"
            f"Median time multiplies by about {doubling_rate:.1f}x every 5 nodes"
        ),
        transform=ax.transAxes,
        ha="left",
        va="top",
        fontsize=10,
        bbox={"boxstyle": "round,pad=0.35", "facecolor": "white", "edgecolor": "#b7b7b7"},
    )

    ax.legend(loc="lower right", frameon=False)
    ax.set_xticks(nodes)
    save_figure(fig, "demo_network_intractability")
    plt.close(fig)


def main() -> None:
    """Run the Demo 1 experiment and save its figure."""

    setup_style()

    print("=" * 78)
    print("Demo 1: Network Intractability")
    print("Section supported: Section 3 - The Intractability of Bayesian Inference")
    print("=" * 78)

    all_results: list[dict[str, float]] = []

    for num_nodes in NODE_COUNTS:
        trials = [time_exact_inference(num_nodes, seed=10_000 + 97 * num_nodes + trial) for trial in range(TRIALS_PER_SIZE)]
        summary = summarize_trials(trials)
        all_results.append(summary)

        print(
            f"n={num_nodes:2d}  hidden={int(summary['hidden_count']):2d}  "
            f"states={int(summary['latent_states']):>9,d}  "
            f"median={format_duration(summary['median_elapsed'])}  "
            f"range=[{format_duration(summary['min_elapsed'])}, {format_duration(summary['max_elapsed'])}]  "
            f"query posterior~{summary['posterior_mean']:.3f}"
        )

    plot_scaling(all_results)

    fastest = min(all_results, key=lambda row: row["median_elapsed"])
    slowest = max(all_results, key=lambda row: row["median_elapsed"])
    speed_ratio = slowest["median_elapsed"] / fastest["median_elapsed"]

    print()
    print("Key results:")
    print(
        f"  Across {NODE_COUNTS[0]} -> {NODE_COUNTS[-1]} nodes, median exact-inference time increased by "
        f"{speed_ratio:,.1f}x."
    )
    print(
        f"  The slowest case enumerated {int(slowest['latent_states']):,} latent states and took "
        f"{format_duration(slowest['median_elapsed'])}."
    )
    print("  The scaling curve is close to linear in log-time, which is the visual signature of exponential growth.")
    print(f"Plots saved to: {OUTPUT_DIR}")


if __name__ == "__main__":
    main()
