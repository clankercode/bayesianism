#!/usr/bin/env python3

from __future__ import annotations

from dataclasses import dataclass


@dataclass
class State:
    masses: dict[str, float]


def normalize(masses: dict[str, float]) -> dict[str, float]:
    total = sum(masses.values())
    return {key: value / total for key, value in masses.items()}


def update_once(state: State, likelihoods: dict[str, float]) -> State:
    updated = {key: state.masses[key] * likelihoods[key] for key in state.masses}
    return State(masses=normalize(updated))


def update_batched(state: State, likelihoods: dict[str, float], n: int) -> State:
    if n == 0:
        return state
    return update_once(state, {key: likelihoods[key] ** n for key in state.masses})


def split_from_catchall(state: State, new_name: str, fraction_of_catchall: float) -> State:
    old_catchall = state.masses["H_c"]
    masses = dict(state.masses)
    masses[new_name] = old_catchall * fraction_of_catchall
    masses["H_c"] = old_catchall * (1.0 - fraction_of_catchall)
    return State(masses=masses)


def max_abs_diff(a: State, b: State) -> float:
    keys = sorted(set(a.masses) | set(b.masses))
    return max(abs(a.masses.get(key, 0.0) - b.masses.get(key, 0.0)) for key in keys)


def run_event_split(batch_size: int, split_obs: int, total_obs: int = 20) -> State:
    if total_obs % batch_size != 0:
        raise ValueError("batch size must divide total observations for this sweep")

    state = State(masses={"H_STD": 0.65, "H_SYS": 0.20, "H_c": 0.15})
    pre_split_likelihoods = {"H_STD": 0.35, "H_SYS": 0.60, "H_c": 0.50}
    post_split_likelihoods = {"H_STD": 0.35, "H_SYS": 0.60, "H_DM": 0.75, "H_c": 0.45}
    split_fraction = 0.45

    processed = 0
    split_done = False
    while processed < total_obs:
        chunk = min(batch_size, total_obs - processed)
        next_processed = processed + chunk

        if not split_done and processed < split_obs < next_processed:
            before = split_obs - processed
            after = next_processed - split_obs
            state = update_batched(state, pre_split_likelihoods, before)
            state = split_from_catchall(state, "H_DM", split_fraction)
            split_done = True
            state = update_batched(state, post_split_likelihoods, after)
        else:
            if not split_done and next_processed == split_obs:
                state = update_batched(state, pre_split_likelihoods, chunk)
                state = split_from_catchall(state, "H_DM", split_fraction)
                split_done = True
            else:
                likelihoods = post_split_likelihoods if split_done else pre_split_likelihoods
                state = update_batched(state, likelihoods, chunk)

        processed = next_processed

    return state


def run_cycle_split(batch_size: int, split_obs: int, total_obs: int = 20) -> State:
    if total_obs % batch_size != 0:
        raise ValueError("batch size must divide total observations for this sweep")

    state = State(masses={"H_STD": 0.65, "H_SYS": 0.20, "H_c": 0.15})
    pre_split_likelihoods = {"H_STD": 0.35, "H_SYS": 0.60, "H_c": 0.50}
    post_split_likelihoods = {"H_STD": 0.35, "H_SYS": 0.60, "H_DM": 0.75, "H_c": 0.45}
    split_fraction = 0.45

    processed = 0
    split_done = False
    while processed < total_obs:
        chunk = min(batch_size, total_obs - processed)
        likelihoods = post_split_likelihoods if split_done else pre_split_likelihoods
        state = update_batched(state, likelihoods, chunk)
        processed += chunk
        if not split_done and processed >= split_obs:
            state = split_from_catchall(state, "H_DM", split_fraction)
            split_done = True

    return state


def main() -> None:
    batch_sizes = [1, 2, 4, 5, 10, 20]
    split_points = list(range(1, 20))
    eps = 1e-12

    print("Split-discipline sweep")
    print("======================")
    print("Distinct-likelihood descendant case; total observations = 20.")
    print("Compare disciplined event-based splitting with cycle-based delayed splitting.")
    print()

    global_max = (-1.0, None, None)
    for batch_size in batch_sizes:
        safe_points: list[int] = []
        vulnerable_points: list[tuple[int, float]] = []
        for split_obs in split_points:
            event_state = run_event_split(batch_size, split_obs)
            cycle_state = run_cycle_split(batch_size, split_obs)
            diff = max_abs_diff(event_state, cycle_state)
            if diff <= eps:
                safe_points.append(split_obs)
            else:
                vulnerable_points.append((split_obs, diff))
                if diff > global_max[0]:
                    global_max = (diff, batch_size, split_obs)

        print(f"batch size {batch_size}")
        print(f"  safe split points: {safe_points if safe_points else 'none'}")
        print(f"  vulnerable split count: {len(vulnerable_points)} / {len(split_points)}")
        if vulnerable_points:
            min_point, min_diff = min(vulnerable_points, key=lambda item: item[1])
            max_point, max_diff = max(vulnerable_points, key=lambda item: item[1])
            print(f"  smallest positive error: split {min_point:>2} -> {min_diff:.8f}")
            print(f"  largest error:           split {max_point:>2} -> {max_diff:.8f}")
        print()

    print("Interpretation")
    print("--------------")
    print("Cycle-based splitting is harmless only when the split event already lies on a batch boundary.")
    print("Equivalently: with batch size m, the delayed cycle-based rule is safe only when split_obs is a multiple of m.")
    print("Otherwise, delaying the split until the end of the current batch changes the state materially.")
    print(
        "Worst case in this representative setup: "
        f"batch size {global_max[1]}, split at observation {global_max[2]}, "
        f"max diff = {global_max[0]:.8f}"
    )


if __name__ == "__main__":
    main()
