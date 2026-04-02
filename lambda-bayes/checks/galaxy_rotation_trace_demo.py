#!/usr/bin/env python3

from __future__ import annotations

from dataclasses import dataclass


@dataclass
class State:
    name: str
    masses: dict[str, float]


def normalize(masses: dict[str, float]) -> dict[str, float]:
    total = sum(masses.values())
    return {k: v / total for k, v in masses.items()}


def update(state: State, likelihoods: dict[str, float], label: str) -> State:
    updated = {k: state.masses[k] * likelihoods[k] for k in state.masses}
    return State(name=label, masses=normalize(updated))


def split_from_catchall(state: State, new_name: str, fraction_of_catchall: float, label: str) -> State:
    assert "H_c" in state.masses
    old_catchall = state.masses["H_c"]
    new_mass = old_catchall * fraction_of_catchall
    remaining_catchall = old_catchall - new_mass
    masses = dict(state.masses)
    masses["H_c"] = remaining_catchall
    masses[new_name] = new_mass
    return State(name=label, masses=masses)


def print_state(state: State) -> None:
    print(state.name)
    for key in sorted(state.masses):
        print(f"  {key} = {state.masses[key]:.4f}")
    print(f"  total = {sum(state.masses.values()):.4f}")
    print()


def main() -> None:
    print("Galaxy-rotation representative longitudinal trace")
    print("===============================================")
    print("This is a source-backed stage trace with illustrative weights, not a final historical fit.")
    print()

    stage0 = State(
        name="Stage 0 priors: pre-anomaly background",
        masses={
            "H_STD": 0.65,
            "H_SYS": 0.20,
            "H_c": 0.15,
        },
    )
    print_state(stage0)

    stage1 = update(
        stage0,
        {
            "H_STD": 0.35,
            "H_SYS": 0.60,
            "H_c": 0.50,
        },
        "Stage 1 posteriors: anomalous outer-rotation indications",
    )
    print_state(stage1)

    stage2_prior = split_from_catchall(
        stage1,
        new_name="H_DM",
        fraction_of_catchall=0.45,
        label="Stage 2 priors: unseen-mass family split from catch-all",
    )
    print_state(stage2_prior)

    stage2 = update(
        stage2_prior,
        {
            "H_STD": 0.20,
            "H_SYS": 0.35,
            "H_DM": 0.75,
            "H_c": 0.45,
        },
        "Stage 2 posteriors: dark-halo family becomes explicit",
    )
    print_state(stage2)

    stage3_prior = split_from_catchall(
        stage2,
        new_name="H_MG",
        fraction_of_catchall=0.30,
        label="Stage 3 priors: modified-gravity family split from catch-all",
    )
    print_state(stage3_prior)

    stage3 = update(
        stage3_prior,
        {
            "H_STD": 0.10,
            "H_SYS": 0.20,
            "H_DM": 0.70,
            "H_MG": 0.55,
            "H_c": 0.35,
        },
        "Stage 3 posteriors: modified-gravity family becomes explicit",
    )
    print_state(stage3)

    print("Interpretation")
    print("--------------")
    print("The important thing here is not the exact numbers.")
    print("The important thing is that:")
    print("  1. priors are carried forward rather than silently reset")
    print("  2. new explicit hypotheses take mass from H_c")
    print("  3. H_c remains present at every stage")
    print("  4. anomaly-driven hypothesis growth can be represented without changing the rules midstream")
    print("  5. the dark-matter family can become dominant later without having to be explicit from the beginning")


if __name__ == "__main__":
    main()
