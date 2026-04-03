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
    return update_once(state, {k: likelihoods[k] ** n for k in state.masses})


def split_from_catchall(state: State, new_name: str, fraction_of_catchall: float) -> State:
    old_catchall = state.masses["H_c"]
    masses = dict(state.masses)
    masses[new_name] = old_catchall * fraction_of_catchall
    masses["H_c"] = old_catchall * (1.0 - fraction_of_catchall)
    return State(masses=masses)


def max_abs_diff(a: State, b: State) -> float:
    keys = sorted(set(a.masses) | set(b.masses))
    return max(abs(a.masses.get(k, 0.0) - b.masses.get(k, 0.0)) for k in keys)


def pretty_state(state: State) -> str:
    parts = [f"{key}={state.masses[key]:.6f}" for key in sorted(state.masses)]
    return ", ".join(parts)


def overlap(a: tuple[float, float], b: tuple[float, float]) -> tuple[float, float] | None:
    lo = max(a[0], b[0])
    hi = min(a[1], b[1])
    if lo > hi:
        return None
    return lo, hi


def main() -> None:
    print("Split-discipline checks")
    print("=======================")
    print()

    stage0 = State(masses={"H_STD": 0.65, "H_SYS": 0.20, "H_c": 0.15})
    pre_split_likes = {"H_STD": 0.35, "H_SYS": 0.60, "H_c": 0.50}
    same_desc_likes = {"H_STD": 0.35, "H_SYS": 0.60, "H_DM": 0.50, "H_c": 0.50}
    distinct_desc_likes = {"H_STD": 0.35, "H_SYS": 0.60, "H_DM": 0.75, "H_c": 0.45}
    split_fraction = 0.45

    pure_single = update_repeated(stage0, pre_split_likes, 20)
    pure_batch = update_batched(stage0, pre_split_likes, 20)
    pure_diff = max_abs_diff(pure_single, pure_batch)

    same_policy_a = split_from_catchall(update_repeated(stage0, pre_split_likes, 20), "H_DM", split_fraction)
    same_policy_b = update_repeated(
        split_from_catchall(update_repeated(stage0, pre_split_likes, 10), "H_DM", split_fraction),
        same_desc_likes,
        10,
    )
    same_diff = max_abs_diff(same_policy_a, same_policy_b)

    disciplined_single = update_repeated(
        split_from_catchall(update_repeated(stage0, pre_split_likes, 10), "H_DM", split_fraction),
        distinct_desc_likes,
        10,
    )
    disciplined_batched = update_batched(
        split_from_catchall(update_batched(stage0, pre_split_likes, 10), "H_DM", split_fraction),
        distinct_desc_likes,
        10,
    )
    disciplined_diff = max_abs_diff(disciplined_single, disciplined_batched)

    undisciplined_delayed = split_from_catchall(update_repeated(stage0, pre_split_likes, 20), "H_DM", split_fraction)
    delayed_diff = max_abs_diff(disciplined_single, undisciplined_delayed)

    print("1. Pure evidence batching")
    print("-------------------------")
    print(f"single-observation path: {pretty_state(pure_single)}")
    print(f"20-at-once batch path:   {pretty_state(pure_batch)}")
    print(f"max absolute difference = {pure_diff:.12e}")
    print()

    print("2. Split timing when descendants still share a likelihood")
    print("---------------------------------------------------------")
    print(f"late split:  {pretty_state(same_policy_a)}")
    print(f"early split: {pretty_state(same_policy_b)}")
    print(f"max absolute difference = {same_diff:.12e}")
    print()

    print("3. Disciplined split under distinct descendant likelihoods")
    print("----------------------------------------------------------")
    print("Split at the historical/event threshold, then subdivide the batch there.")
    print(f"single-update disciplined path: {pretty_state(disciplined_single)}")
    print(f"10+10 batched disciplined path: {pretty_state(disciplined_batched)}")
    print(f"max absolute difference = {disciplined_diff:.12e}")
    print()

    print("4. Failure boundary for delayed or loop-count-based splitting")
    print("------------------------------------------------------------")
    print("Compare the disciplined event-based split with a delayed split after all 20 updates.")
    print(f"disciplined path: {pretty_state(disciplined_single)}")
    print(f"delayed path:     {pretty_state(undisciplined_delayed)}")
    print(f"max absolute difference = {delayed_diff:.8f}")
    print()

    sourced_acceptable_dm = (0.3333, 0.6961)
    sourced_derived_dm = (0.2770, 0.6293)
    sourced_overlap = overlap(sourced_acceptable_dm, sourced_derived_dm)

    print("5. Case-level overlap condition")
    print("-------------------------------")
    print(f"sourced acceptable dm_split range = [{sourced_acceptable_dm[0]:.4f}, {sourced_acceptable_dm[1]:.4f}]")
    print(f"sourced derived dm_split range    = [{sourced_derived_dm[0]:.4f}, {sourced_derived_dm[1]:.4f}]")
    if sourced_overlap is None:
        print("overlap = none")
    else:
        print(f"overlap = [{sourced_overlap[0]:.4f}, {sourced_overlap[1]:.4f}]")
    print()

    print("Interpretation")
    print("--------------")
    print("The current minimum discipline standard is:")
    print("  - pure evidence updates must be batch-invariant")
    print("  - split events must be tied to explicitness thresholds, not loop counts")
    print("  - if a split falls inside a large batch, the batch must be subdivided there")
    print("  - with batch size m, delayed cycle-based splitting is safe only when")
    print("    the real split event is already on an m-sized batch boundary")
    print("  - new explicit mass must come from the previous H_c")
    print("  - a case fails when the historically derived split range loses overlap with")
    print("    the acceptable explicit-trace range")
    print()
    print("The numerical limit shown here is that delaying a distinct-likelihood split")
    print(f"changes the state by about {delayed_diff:.3f} in max norm in the representative galaxy setup.")


if __name__ == "__main__":
    main()
