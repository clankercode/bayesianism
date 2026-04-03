#!/usr/bin/env python3
"""
Investigate repeated Bayesian updates on the same fixed evidence.

Demonstrates: repeated conditioning on a fixed likelihood vector is a power-
posterior dynamic whose limit selects the maximum-likelihood hypotheses.
Paper section: exploratory note for a possible CF/Bayesian limit idea
Key result: repeated same-data updating washes out priors only by driving the
system toward a hard argmax over likelihoods; it does not solve catch-all or
evidence-individuation problems.
"""

from __future__ import annotations

from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np


OUTPUT_DIR = Path(__file__).parent / "plots"
OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

plt.rcParams.update(
    {
        "figure.figsize": (8, 5),
        "font.size": 12,
        "axes.titlesize": 14,
        "axes.labelsize": 12,
        "legend.fontsize": 10,
        "lines.linewidth": 2,
        "figure.dpi": 150,
        "savefig.dpi": 300,
        "savefig.bbox": "tight",
    }
)


def normalize(weights: np.ndarray) -> np.ndarray:
    """Normalize a non-negative vector to sum to 1."""
    total = np.sum(weights)
    if total <= 0 or not np.isfinite(total):
        raise ValueError(f"Invalid normalization total: {total}")
    return weights / total


def iterate_fixed_evidence(
    prior: np.ndarray, likelihoods: np.ndarray, steps: int
) -> np.ndarray:
    """Iterate Bayes updates on the same fixed evidence.

    Demonstrates the discrete replicator/power-posterior dynamic:
        p_i^(t+1) = p_i^(t) L_i / sum_j p_j^(t) L_j

    Args:
        prior: initial posterior/prior over hypotheses.
        likelihoods: fixed P(D | H_i) values for one full body of evidence D.
        steps: number of repeated passes over D.

    Returns:
        Array of shape (steps + 1, len(prior)) recording each iterate.
    """
    state = normalize(prior.astype(float))
    likelihoods = likelihoods.astype(float)
    if np.any(likelihoods < 0):
        raise ValueError("Likelihoods must be non-negative.")

    history = [state.copy()]
    for _ in range(steps):
        state = normalize(state * likelihoods)
        history.append(state.copy())
    return np.asarray(history)


def closed_form(prior: np.ndarray, likelihoods: np.ndarray, t: int) -> np.ndarray:
    """Closed form for t repeated updates on fixed evidence.

    Proposition: p_i^(t) = p_i^(0) L_i^t / sum_j p_j^(0) L_j^t
    """
    powered = prior.astype(float) * np.power(likelihoods.astype(float), t)
    return normalize(powered)


def binary_closed_form(prior_h: float, bayes_factor: float, t: np.ndarray) -> np.ndarray:
    """Closed form for binary repeated updates in odds form.

    O_t = O_0 * BF^t, where BF = P(D|H) / P(D|~H).
    """
    if prior_h < 0 or prior_h > 1:
        raise ValueError("Prior must lie in [0, 1].")
    if prior_h == 0:
        return np.zeros_like(t, dtype=float)
    if prior_h == 1:
        return np.ones_like(t, dtype=float)
    odds_0 = prior_h / (1.0 - prior_h)
    odds_t = odds_0 * np.power(bayes_factor, t.astype(float))
    return odds_t / (1.0 + odds_t)


def limit_description(prior: np.ndarray, likelihoods: np.ndarray) -> str:
    """Describe the asymptotic limit of the repeated-update dynamic."""
    max_l = float(np.max(likelihoods))
    winners = np.flatnonzero(np.isclose(likelihoods, max_l))
    if len(winners) == 1:
        winner = winners[0]
        return (
            f"Unique max likelihood at H{winner + 1} (L={max_l:.3f}) -> "
            f"posterior tends to a point mass on H{winner + 1}."
        )

    restricted_prior = normalize(prior[winners].astype(float))
    pieces = ", ".join(
        f"H{winner + 1}:{mass:.3f}" for winner, mass in zip(winners, restricted_prior)
    )
    return (
        f"Tie among max-likelihood hypotheses at L={max_l:.3f}. "
        f"Limit keeps only tie set with prior-renormalized weights {pieces}."
    )


def cross_validate() -> float:
    """Cross-check iterative updates against the closed form."""
    prior = np.array([0.1, 0.8, 0.1])
    likelihoods = np.array([0.72, 0.70, 0.20])
    history = iterate_fixed_evidence(prior, likelihoods, 80)
    analytic = np.asarray(
        [closed_form(prior, likelihoods, t) for t in range(81)]
    )
    return float(np.max(np.abs(history - analytic)))


def plot_binary_trajectories() -> None:
    """Plot binary trajectories for several Bayes factors."""
    prior_h = 0.01
    steps = np.arange(0, 101)
    bfs = [1.05, 1.20, 0.90, 1.00]

    fig, ax = plt.subplots()
    for bf in bfs:
        trajectory = binary_closed_form(prior_h, bf, steps)
        ax.plot(steps, trajectory, label=f"BF={bf:.2f}")

    ax.set_title("Repeated Same-Data Bayes Updates Saturate to 0 or 1")
    ax.set_xlabel("Repeated passes over the same evidence")
    ax.set_ylabel("Posterior P(H | D repeated t times)")
    ax.set_ylim(-0.02, 1.02)
    ax.grid(True, alpha=0.3)
    ax.legend()
    ax.text(
        0.52,
        0.16,
        "Even weak BF > 1\nforces certainty\nif reused indefinitely.",
        transform=ax.transAxes,
        bbox={"facecolor": "white", "alpha": 0.85, "edgecolor": "0.8"},
    )

    fig.savefig(OUTPUT_DIR / "binary_repeated_updates.png")
    fig.savefig(OUTPUT_DIR / "binary_repeated_updates.svg")
    plt.close(fig)


def plot_multihypothesis_convergence() -> None:
    """Plot multi-hypothesis convergence under repeated fixed-data updates."""
    prior = np.array([0.10, 0.80, 0.10])
    likelihoods = np.array([0.72, 0.70, 0.20])
    history = iterate_fixed_evidence(prior, likelihoods, 80)

    fig, ax = plt.subplots()
    for idx in range(history.shape[1]):
        ax.plot(history[:, idx], label=f"H{idx + 1} (L={likelihoods[idx]:.2f})")

    ax.set_title("Priors Wash Out Only by Selecting the Highest Likelihood")
    ax.set_xlabel("Repeated passes over the same evidence")
    ax.set_ylabel("Posterior mass")
    ax.set_ylim(-0.02, 1.02)
    ax.grid(True, alpha=0.3)
    ax.legend()
    ax.text(
        0.50,
        0.18,
        "H1 starts far behind\nbut wins because 0.72 > 0.70.",
        transform=ax.transAxes,
        bbox={"facecolor": "white", "alpha": 0.85, "edgecolor": "0.8"},
    )

    fig.savefig(OUTPUT_DIR / "multihypothesis_convergence.png")
    fig.savefig(OUTPUT_DIR / "multihypothesis_convergence.svg")
    plt.close(fig)


def plot_catch_all_threshold() -> None:
    """Plot how the limit depends on the catch-all likelihood."""
    prior = np.array([0.40, 0.25, 0.35])
    lambdas = np.linspace(0.45, 0.95, 400)
    horizon = 60
    h1_mass = []
    hc_mass = []
    for lam in lambdas:
        likelihoods = np.array([0.70, 0.55, lam])
        final_state = closed_form(prior, likelihoods, horizon)
        h1_mass.append(final_state[0])
        hc_mass.append(final_state[2])

    fig, ax = plt.subplots()
    ax.plot(lambdas, h1_mass, label="H1 mass after 60 passes")
    ax.plot(lambdas, hc_mass, label="Catch-all mass after 60 passes")
    ax.axvline(0.70, color="0.4", linestyle="--", label="Tie threshold lambda=0.70")
    ax.set_title("Repeated Updates Do Not Resolve the Catch-All")
    ax.set_xlabel("Catch-all likelihood lambda = P(D | H_c)")
    ax.set_ylabel("Posterior mass after many repeated passes")
    ax.set_ylim(-0.02, 1.02)
    ax.grid(True, alpha=0.3)
    ax.legend()
    ax.text(
        0.08,
        0.18,
        "If lambda > 0.70,\ncatch-all wins.\nIf lambda < 0.70,\nH1 wins.",
        transform=ax.transAxes,
        bbox={"facecolor": "white", "alpha": 0.85, "edgecolor": "0.8"},
    )

    fig.savefig(OUTPUT_DIR / "catch_all_threshold.png")
    fig.savefig(OUTPUT_DIR / "catch_all_threshold.svg")
    plt.close(fig)


def print_summary() -> None:
    """Print the key numerical takeaways."""
    print("=" * 70)
    print("Demo: Iterated Bayes Limit on Fixed Evidence")
    print("=" * 70)

    max_err = cross_validate()
    print(f"Cross-validation max |iterative - closed form| = {max_err:.3e}")

    print("\nBinary case:")
    prior_h = 0.01
    for bf in [1.05, 1.20, 0.90, 1.00]:
        for t in [1, 10, 50, 100]:
            posterior = float(binary_closed_form(prior_h, bf, np.array([t]))[0])
            print(f"  prior={prior_h:.2f}, BF={bf:.2f}, t={t:3d} -> {posterior:.6f}")

    print("\nMulti-hypothesis unique-max case:")
    prior = np.array([0.10, 0.80, 0.10])
    likelihoods = np.array([0.72, 0.70, 0.20])
    final_state = closed_form(prior, likelihoods, 80)
    print(f"  prior      = {np.array2string(prior, precision=3)}")
    print(f"  likelihood = {np.array2string(likelihoods, precision=3)}")
    print(f"  state@80   = {np.array2string(final_state, precision=6)}")
    print(f"  limit      = {limit_description(prior, likelihoods)}")

    print("\nTie case:")
    tie_prior = np.array([0.05, 0.25, 0.70])
    tie_likelihoods = np.array([0.80, 0.80, 0.20])
    tie_state = closed_form(tie_prior, tie_likelihoods, 80)
    print(f"  prior      = {np.array2string(tie_prior, precision=3)}")
    print(f"  likelihood = {np.array2string(tie_likelihoods, precision=3)}")
    print(f"  state@80   = {np.array2string(tie_state, precision=6)}")
    print(f"  limit      = {limit_description(tie_prior, tie_likelihoods)}")

    print("\nCatch-all threshold case:")
    catch_prior = np.array([0.40, 0.25, 0.35])
    for lam in [0.60, 0.70, 0.80]:
        likelihoods = np.array([0.70, 0.55, lam])
        state = closed_form(catch_prior, likelihoods, 60)
        print(
            f"  lambda={lam:.2f}, state@60={np.array2string(state, precision=6)}"
        )

    print("\nEdge cases:")
    for prior_h in [0.0, 1.0, 1e-10]:
        posterior = float(binary_closed_form(prior_h, 1.2, np.array([50]))[0])
        print(f"  prior={prior_h:.1e}, BF=1.2, t=50 -> {posterior:.6f}")

    print(f"\nPlots saved to: {OUTPUT_DIR}")
    print("=" * 70)


def main() -> None:
    plot_binary_trajectories()
    plot_multihypothesis_convergence()
    plot_catch_all_threshold()
    print_summary()


if __name__ == "__main__":
    main()
