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


def uniformly_dominated_survivors(likelihood_matrix: np.ndarray) -> list[int]:
    """Return hypotheses not uniformly dominated across admissible carvings.

    Hypothesis j uniformly dominates i iff L_j(c) > L_i(c) for every carving c.
    Survivors are the undominated hypotheses. This yields a binary live/eliminated
    classification without multiplying across alternative evidence carvings.
    """
    num_hypotheses = likelihood_matrix.shape[1]
    survivors = []
    for i in range(num_hypotheses):
        dominated = False
        for j in range(num_hypotheses):
            if i == j:
                continue
            if np.all(likelihood_matrix[:, j] > likelihood_matrix[:, i]):
                dominated = True
                break
        if not dominated:
            survivors.append(i)
    return survivors


def plot_carving_robust_survivors() -> None:
    """Plot an example of survivor semantics under carving ambiguity."""
    carvings = ["Coarse", "Fine"]
    likelihood_matrix = np.array(
        [
            [0.82, 0.78, 0.60],
            [0.74, 0.80, 0.55],
        ]
    )
    survivors = uniformly_dominated_survivors(likelihood_matrix)

    x = np.arange(len(carvings))
    fig, ax = plt.subplots()
    markers = ["o", "s", "^"]
    for idx in range(likelihood_matrix.shape[1]):
        label = f"H{idx + 1}"
        if idx in survivors:
            label += " survives"
        else:
            label += " eliminated"
        ax.plot(x, likelihood_matrix[:, idx], marker=markers[idx], label=label)

    ax.set_title("Carving-Robust Survivor Rule Eliminates Only Uniform Losers")
    ax.set_xlabel("Admissible evidence carving")
    ax.set_ylabel("Likelihood of the full evidence body")
    ax.set_xticks(x, carvings)
    ax.set_ylim(0.45, 0.90)
    ax.grid(True, alpha=0.3)
    ax.legend()
    ax.text(
        0.49,
        0.10,
        "H3 loses under every carving,\nso it is safely eliminable.\nH1 and H2 remain live.",
        transform=ax.transAxes,
        bbox={"facecolor": "white", "alpha": 0.85, "edgecolor": "0.8"},
    )

    fig.savefig(OUTPUT_DIR / "carving_robust_survivors.png")
    fig.savefig(OUTPUT_DIR / "carving_robust_survivors.svg")
    plt.close(fig)


def simulate_hypothesis_birth(
    prior: np.ndarray,
    likelihoods: np.ndarray,
    birth_step: int,
    new_mass: float,
    new_likelihood: float,
    total_steps: int,
) -> tuple[np.ndarray, np.ndarray]:
    """Simulate repeated updates with a new hypothesis introduced midstream.

    The new hypothesis is inserted with explicit mass `new_mass`, scaling the
    existing state by `1 - new_mass`. This is schematic rather than orthodox
    Bayesianism, but hypothesis birth is exactly the open-world move being tested.
    """
    if not (0.0 < new_mass < 1.0):
        raise ValueError("new_mass must lie strictly between 0 and 1.")
    if birth_step >= total_steps:
        raise ValueError("birth_step must be smaller than total_steps.")

    state = normalize(prior.astype(float))
    current_likelihoods = likelihoods.astype(float)
    history = [state.copy()]

    for step in range(1, total_steps + 1):
        state = normalize(state * current_likelihoods)
        if step == birth_step:
            state = np.concatenate([(1.0 - new_mass) * state, np.array([new_mass])])
            current_likelihoods = np.concatenate(
                [current_likelihoods, np.array([new_likelihood])]
            )
        history.append(state.copy())

    width = max(len(row) for row in history)
    padded = np.full((len(history), width), np.nan)
    for idx, row in enumerate(history):
        padded[idx, : len(row)] = row
    return padded, current_likelihoods


def plot_hypothesis_birth_instability() -> None:
    """Plot how a later-conceived better hypothesis overturns the apparent limit."""
    prior = np.array([0.10, 0.90])
    likelihoods = np.array([0.72, 0.70])
    birth_step = 35
    total_steps = 420
    new_mass = 1e-3
    new_likelihood = 0.74

    history, final_likelihoods = simulate_hypothesis_birth(
        prior=prior,
        likelihoods=likelihoods,
        birth_step=birth_step,
        new_mass=new_mass,
        new_likelihood=new_likelihood,
        total_steps=total_steps,
    )

    fig, ax = plt.subplots()
    for idx in range(history.shape[1]):
        valid = np.isfinite(history[:, idx])
        ax.plot(
            np.flatnonzero(valid),
            history[valid, idx],
            label=f"H{idx + 1} (L={final_likelihoods[idx]:.2f})",
        )

    ax.axvline(birth_step, color="0.35", linestyle="--", label="Birth step")
    ax.set_title("Open-World Hypothesis Birth Destroys Finality")
    ax.set_xlabel("Repeated passes over the same evidence")
    ax.set_ylabel("Posterior mass")
    ax.set_ylim(-0.02, 1.02)
    ax.grid(True, alpha=0.3)
    ax.legend()
    ax.text(
        0.53,
        0.15,
        "A later-conceived H3\nstarts at 0.001 but wins\nbecause 0.74 > 0.72.",
        transform=ax.transAxes,
        bbox={"facecolor": "white", "alpha": 0.85, "edgecolor": "0.8"},
    )

    fig.savefig(OUTPUT_DIR / "hypothesis_birth_instability.png")
    fig.savefig(OUTPUT_DIR / "hypothesis_birth_instability.svg")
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

    print("\nCarving-robust survivor example:")
    likelihood_matrix = np.array(
        [
            [0.82, 0.78, 0.60],
            [0.74, 0.80, 0.55],
        ]
    )
    survivors = uniformly_dominated_survivors(likelihood_matrix)
    survivor_labels = ", ".join(f"H{idx + 1}" for idx in survivors)
    print("  carvings = [[0.82, 0.78, 0.60], [0.74, 0.80, 0.55]]")
    print(f"  survivors = {survivor_labels}")

    print("\nOpen-world birth example:")
    history, final_likelihoods = simulate_hypothesis_birth(
        prior=np.array([0.10, 0.90]),
        likelihoods=np.array([0.72, 0.70]),
        birth_step=35,
        new_mass=1e-3,
        new_likelihood=0.74,
        total_steps=420,
    )
    print(
        "  final state = "
        f"{np.array2string(history[-1, np.isfinite(history[-1])], precision=6)}"
    )
    print(
        f"  final likelihoods = {np.array2string(final_likelihoods, precision=3)}"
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
    plot_carving_robust_survivors()
    plot_hypothesis_birth_instability()
    print_summary()


if __name__ == "__main__":
    main()
