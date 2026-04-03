#!/usr/bin/env python3

from __future__ import annotations

from dataclasses import dataclass


@dataclass
class State:
    masses: dict[str, float]


def normalize(masses: dict[str, float]) -> dict[str, float]:
    total = sum(masses.values())
    return {k: v / total for k, v in masses.items()}


def update_once(state: State, likelihoods: dict[str, float]) -> State:
    updated = {k: state.masses[k] * likelihoods[k] for k in state.masses}
    return State(masses=normalize(updated))


def update_sequence(state: State, sequence: list[dict[str, float]]) -> State:
    current = state
    for likelihoods in sequence:
        current = update_once(current, likelihoods)
    return current


def bundled_likelihood(sequence: list[dict[str, float]]) -> dict[str, float]:
    result: dict[str, float] = {}
    for key in sequence[0]:
        product = 1.0
        for likelihoods in sequence:
            product *= likelihoods[key]
        result[key] = product
    return result


def posterior_interval(target_mass: float, conceived_mass: float, catch_all_mass: float) -> tuple[float, float]:
    best = target_mass / conceived_mass
    worst = target_mass / (conceived_mass + catch_all_mass)
    return worst, best


def robust_threshold_half(target_mass: float, conceived_mass: float) -> float:
    return 2 * target_mass - conceived_mass


def max_abs_diff(a: State, b: State) -> float:
    keys = sorted(set(a.masses) | set(b.masses))
    return max(abs(a.masses.get(k, 0.0) - b.masses.get(k, 0.0)) for k in keys)


def pretty_state(state: State) -> str:
    return ", ".join(f"{key}={state.masses[key]:.7f}" for key in sorted(state.masses))


def run_case(
    name: str,
    *,
    priors: dict[str, float],
    sequence: list[dict[str, float]],
) -> None:
    initial = State(masses=priors)
    sequential = update_sequence(initial, sequence)
    bundled = update_once(initial, bundled_likelihood(sequence))
    diff = max_abs_diff(sequential, bundled)

    bundled_like = bundled_likelihood(sequence)
    target_mass = priors["H_PHL"] * bundled_like["H_PHL"]
    conceived_mass = (
        priors["H_PHL"] * bundled_like["H_PHL"]
        + priors["H_MOD"] * bundled_like["H_MOD"]
        + priors["H_SYS"] * bundled_like["H_SYS"]
    )
    u = priors["H_c"]
    threshold = robust_threshold_half(target_mass, conceived_mass)
    worst, best = posterior_interval(target_mass, conceived_mass, u)
    q_threshold = threshold / u

    print(name)
    print("-" * len(name))
    print(f"Sequential posterior: {pretty_state(sequential)}")
    print(f"Bundled posterior:    {pretty_state(bundled)}")
    print(f"max absolute difference = {diff:.12e}")
    print(f"ell_PHL = {bundled_like['H_PHL']:.7f}")
    print(f"ell_MOD = {bundled_like['H_MOD']:.7f}")
    print(f"ell_SYS = {bundled_like['H_SYS']:.7f}")
    print(f"posterior interval for H_PHL = ({worst:.7f}, {best:.7f})")
    print(f"u-threshold at 0.5 = {threshold:.7f}")
    print(f"q-threshold at 0.5 = {q_threshold:.7f}")
    print()


def main() -> None:
    print("Phlogiston factorized-evidence checks")
    print("====================================")
    print("Three-part evidence factorization:")
    print("  E_comb   = recurring combustion/calcination support")
    print("  E_closed = closed-vessel / saturation-style pressure")
    print("  E_pneu   = fixed-air / inflammable-air pneumatic findings")
    print()
    print("These are still illustrative likelihood factorizations, not a final archival decomposition.")
    print()

    scenario_a_priors = {"H_PHL": 0.48, "H_MOD": 0.20, "H_SYS": 0.12, "H_c": 0.20}
    scenario_a_sequence = [
        {"H_PHL": 0.88, "H_MOD": 0.78, "H_SYS": 0.62, "H_c": 1.0},
        {"H_PHL": 0.82, "H_MOD": 0.87, "H_SYS": 0.76, "H_c": 1.0},
        {"H_PHL": 0.94, "H_MOD": 0.88, "H_SYS": 0.74, "H_c": 1.0},
    ]
    run_case(
        "Scenario A: cautious strict-1773 factorization",
        priors=scenario_a_priors,
        sequence=scenario_a_sequence,
    )

    scenario_b_priors = {"H_PHL": 0.58, "H_MOD": 0.16, "H_SYS": 0.10, "H_c": 0.16}
    scenario_b_sequence = [
        {"H_PHL": 0.90, "H_MOD": 0.74, "H_SYS": 0.58, "H_c": 1.0},
        {"H_PHL": 0.84, "H_MOD": 0.83, "H_SYS": 0.72, "H_c": 1.0},
        {"H_PHL": 0.98, "H_MOD": 0.91, "H_SYS": 0.72, "H_c": 1.0},
    ]
    run_case(
        "Scenario B: framework-confident factorization",
        priors=scenario_b_priors,
        sequence=scenario_b_sequence,
    )

    print("Interpretation")
    print("--------------")
    print("This does not yet solve the historical sourcing problem.")
    print("But it does show that the phlogiston case no longer needs to rely on a single opaque omnibus likelihood.")
    print("Under the current factorization, the bundled and sequential presentations agree exactly up to")
    print("floating-point precision, so the choice is interpretive clarity rather than a different posterior.")


if __name__ == "__main__":
    main()
