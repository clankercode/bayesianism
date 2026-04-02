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


def update_repeated(state: State, likelihoods: dict[str, float], n: int) -> State:
    current = state
    for _ in range(n):
        current = update_once(current, likelihoods)
    return current


def update_batched(state: State, likelihoods: dict[str, float], n: int) -> State:
    batched = {k: likelihoods[k] ** n for k in state.masses}
    return update_once(state, batched)


def split_from_catchall(state: State, new_name: str, fraction_of_catchall: float) -> State:
    old_catchall = state.masses["H_c"]
    masses = dict(state.masses)
    masses[new_name] = old_catchall * fraction_of_catchall
    masses["H_c"] = old_catchall * (1.0 - fraction_of_catchall)
    return State(masses=masses)


def max_abs_diff(a: State, b: State) -> float:
    keys = sorted(set(a.masses) | set(b.masses))
    return max(abs(a.masses.get(k, 0.0) - b.masses.get(k, 0.0)) for k in keys)


def print_state(label: str, state: State) -> None:
    print(label)
    for key in sorted(state.masses):
        print(f"  {key} = {state.masses[key]:.8f}")
    print()


def main() -> None:
    print("Galaxy rotation batch invariance check")
    print("=====================================")
    print()

    stage0 = State(
        masses={
            "H_STD": 0.65,
            "H_SYS": 0.20,
            "H_c": 0.15,
        }
    )
    stage1_likelihoods = {
        "H_STD": 0.35,
        "H_SYS": 0.60,
        "H_c": 0.50,
    }

    repeated_20 = update_repeated(stage0, stage1_likelihoods, n=20)
    batched_20 = update_batched(stage0, stage1_likelihoods, n=20)
    diff = max_abs_diff(repeated_20, batched_20)

    print("Pure evidence update: 20 single observations vs 1 batch of 20")
    print("-------------------------------------------------------------")
    print_state("Repeated 20x single updates", repeated_20)
    print_state("Single 20-observation batch", batched_20)
    print(f"max absolute difference = {diff:.12e}")
    print()

    print("Result")
    print("------")
    if diff < 1e-12:
        print("Pure evidence updates are batch-invariant up to numerical precision.")
    else:
        print("Batching changed the result. That would indicate a modeling bug.")
    print()

    print("Split semantics check")
    print("---------------------")
    print("Now compare two policies:")
    print("  1. update for 20 observations, then split H_DM from H_c")
    print("  2. update for 10 observations, split H_DM, then update 10 more observations")
    print()

    split_fraction = 0.45
    policy_a_pre_split = update_repeated(stage0, stage1_likelihoods, n=20)
    policy_a = split_from_catchall(policy_a_pre_split, "H_DM", split_fraction)

    stage_after_10 = update_repeated(stage0, stage1_likelihoods, n=10)
    policy_b_pre = split_from_catchall(stage_after_10, "H_DM", split_fraction)
    stage2_likelihoods = {
        "H_STD": 0.35,
        "H_SYS": 0.60,
        "H_DM": 0.50,
        "H_c": 0.50,
    }
    policy_b = update_repeated(policy_b_pre, stage2_likelihoods, n=10)

    print_state("Policy A: split only after all 20 observations", policy_a)
    print_state("Policy B: split after 10 observations, then keep updating", policy_b)
    print(f"max absolute difference = {max_abs_diff(policy_a, policy_b):.8f}")
    print()

    print("Distinct-likelihood split check")
    print("-------------------------------")
    print("Now let the post-split evidence favor H_DM over residual H_c.")
    print("This is the realistic case where split timing matters.")
    print()

    policy_a_pre_split = update_repeated(stage0, stage1_likelihoods, n=20)
    policy_a_distinct = split_from_catchall(policy_a_pre_split, "H_DM", split_fraction)

    stage_after_10 = update_repeated(stage0, stage1_likelihoods, n=10)
    policy_b_pre_distinct = split_from_catchall(stage_after_10, "H_DM", split_fraction)
    stage2_likelihoods_distinct = {
        "H_STD": 0.35,
        "H_SYS": 0.60,
        "H_DM": 0.75,
        "H_c": 0.45,
    }
    policy_b_distinct = update_repeated(policy_b_pre_distinct, stage2_likelihoods_distinct, n=10)

    print_state("Policy A: split only after all 20 observations", policy_a_distinct)
    print_state("Policy B: split after 10 observations, then update with distinct H_DM likelihood", policy_b_distinct)
    print(f"max absolute difference = {max_abs_diff(policy_a_distinct, policy_b_distinct):.8f}")
    print()

    print("Interpretation")
    print("--------------")
    print("Bayesian evidence updating itself is invariant to batching.")
    print("If post-split descendants inherit the same likelihood, split timing does not matter.")
    print("If the newly explicit hypothesis gets a distinct likelihood, split timing does matter.")
    print("So dm_split and mg_split should not be tied to loop size.")
    print("They should be tied to a historically justified split event or threshold,")
    print("and if a split would occur mid-batch, the batch should be subdivided there.")


if __name__ == "__main__":
    main()
