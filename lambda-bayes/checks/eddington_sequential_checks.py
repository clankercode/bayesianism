#!/usr/bin/env python3

from __future__ import annotations

from dataclasses import dataclass


@dataclass
class Scenario:
    name: str
    priors: dict[str, float]
    u: float
    components: dict[str, dict[str, float]]


def normalize(masses: dict[str, float]) -> dict[str, float]:
    total = sum(masses.values())
    return {key: value / total for key, value in masses.items()}


def update_once(state: dict[str, float], likelihoods: dict[str, float]) -> dict[str, float]:
    return normalize({key: state[key] * likelihoods[key] for key in state})


def update_sequence(priors: dict[str, float], components: dict[str, dict[str, float]]) -> dict[str, float]:
    state = dict(priors)
    for label in ["E_P", "E_S4", "E_S16"]:
        state = update_once(state, components[label])
    return state


def update_bundled(priors: dict[str, float], components: dict[str, dict[str, float]]) -> dict[str, float]:
    bundled = {}
    for hypothesis in priors:
        product = 1.0
        for label in ["E_P", "E_S4", "E_S16"]:
            product *= components[label][hypothesis]
        bundled[hypothesis] = product
    return update_once(priors, bundled)


def max_abs_diff(a: dict[str, float], b: dict[str, float]) -> float:
    return max(abs(a.get(key, 0.0) - b.get(key, 0.0)) for key in set(a) | set(b))


def print_state(label: str, state: dict[str, float]) -> None:
    print(label)
    for key in sorted(state):
        print(f"  {key} = {state[key]:.7f}")
    print()


def scenario_from_components(name: str, priors: dict[str, float], components: dict[str, dict[str, float]]) -> Scenario:
    return Scenario(name=name, priors=priors, u=priors["H_c"], components=components)


def main() -> None:
    scenarios = [
        scenario_from_components(
            "Scenario A: cautious acceptance with explicit systematics still heavy",
            {
                "H_GR": 0.52,
                "H_N": 0.10,
                "H_SYS": 0.26,
                "H_c": 0.12,
            },
            {
                "E_P": {"H_GR": 0.66, "H_N": 0.28, "H_SYS": 0.42, "H_c": 0.50},
                "E_S4": {"H_GR": 0.86, "H_N": 0.10, "H_SYS": 0.20, "H_c": 0.50},
                "E_S16": {"H_GR": 0.28, "H_N": 0.58, "H_SYS": 0.82, "H_c": 0.50},
            },
        ),
        scenario_from_components(
            "Scenario B: accepted reduction trusted, but not treated as overwhelming",
            {
                "H_GR": 0.62,
                "H_N": 0.08,
                "H_SYS": 0.19,
                "H_c": 0.11,
            },
            {
                "E_P": {"H_GR": 0.72, "H_N": 0.24, "H_SYS": 0.34, "H_c": 0.50},
                "E_S4": {"H_GR": 0.90, "H_N": 0.08, "H_SYS": 0.16, "H_c": 0.50},
                "E_S16": {"H_GR": 0.26, "H_N": 0.56, "H_SYS": 0.80, "H_c": 0.50},
            },
        ),
    ]

    print("Eddington sequential vs bundled checks")
    print("======================================")
    print()
    print("Purpose")
    print("-------")
    print("Show whether the final case should be presented component-by-component")
    print("for Principe / Sobral 4-inch / Sobral astrographic, or as one bundled update.")
    print("Under a fixed hypothesis set and factorized likelihoods, they should agree exactly.")
    print()

    for scenario in scenarios:
        sequential = update_sequence(scenario.priors, scenario.components)
        bundled = update_bundled(scenario.priors, scenario.components)
        diff = max_abs_diff(sequential, bundled)

        print(scenario.name)
        print("-" * len(scenario.name))
        print_state("Sequential posterior", sequential)
        print_state("Bundled posterior", bundled)
        print(f"max absolute difference = {diff:.12e}")
        print()

    print("Interpretation")
    print("--------------")
    print("For Eddington, a component-by-component presentation is preferable because")
    print("it makes the role of H_SYS visible in each data subset.")
    print("But under the current fixed-set factorization assumptions, the bundled and")
    print("sequential presentations are mathematically equivalent up to numerical precision.")
    print("So the choice is interpretive clarity, not a different posterior.")


if __name__ == "__main__":
    main()
