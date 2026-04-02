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
    return ", ".join(f"{key}={state.masses[key]:.8f}" for key in sorted(state.masses))


def run_event_split(batch_size: int, total_obs: int = 20, split_obs: int = 10) -> State:
    if total_obs % batch_size != 0:
        raise ValueError("batch size must divide total observations for this demo")

    state = State(masses={"H_STD": 0.65, "H_SYS": 0.20, "H_c": 0.15})
    pre_split_likelihoods = {"H_STD": 0.35, "H_SYS": 0.60, "H_c": 0.50}
    post_split_likelihoods = {"H_STD": 0.35, "H_SYS": 0.60, "H_DM": 0.75, "H_c": 0.45}
    split_fraction = 0.45

    processed = 0
    split_done = False
    while processed < total_obs:
        remaining = total_obs - processed
        chunk = min(batch_size, remaining)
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


def run_cycle_split(batch_size: int, total_obs: int = 20, split_obs: int = 10) -> State:
    if total_obs % batch_size != 0:
        raise ValueError("batch size must divide total observations for this demo")

    state = State(masses={"H_STD": 0.65, "H_SYS": 0.20, "H_c": 0.15})
    pre_split_likelihoods = {"H_STD": 0.35, "H_SYS": 0.60, "H_c": 0.50}
    post_split_likelihoods = {"H_STD": 0.35, "H_SYS": 0.60, "H_DM": 0.75, "H_c": 0.45}
    split_fraction = 0.45

    processed = 0
    split_done = False
    while processed < total_obs:
        remaining = total_obs - processed
        chunk = min(batch_size, remaining)
        likelihoods = post_split_likelihoods if split_done else pre_split_likelihoods
        state = update_batched(state, likelihoods, chunk)
        processed += chunk
        if not split_done and processed >= split_obs:
            state = split_from_catchall(state, "H_DM", split_fraction)
            split_done = True

    return state


def main() -> None:
    batch_sizes = [1, 2, 4, 5, 10, 20]

    print("Split-discipline demo")
    print("=====================")
    print()
    print("Disciplined event-based split")
    print("-----------------------------")
    print("Rule: split at the historically justified explicitness event,")
    print("not at the end of an arbitrary loop cycle. If a batch crosses")
    print("the split event, subdivide the batch at that event boundary.")
    print()

    event_results = {batch_size: run_event_split(batch_size) for batch_size in batch_sizes}
    event_ref = event_results[1]
    for batch_size in batch_sizes:
        state = event_results[batch_size]
        diff = max_abs_diff(event_ref, state)
        print(f"batch size {batch_size:>2}: {pretty_state(state)}")
        print(f"  max diff vs batch size 1 = {diff:.12e}")
    print()

    print("Undisciplined cycle-based split")
    print("-------------------------------")
    print("Rule: split only at the end of the current batch if the threshold")
    print("has been crossed. This lets the split timing drift with loop size.")
    print()

    cycle_results = {batch_size: run_cycle_split(batch_size) for batch_size in batch_sizes}
    cycle_ref = cycle_results[1]
    for batch_size in batch_sizes:
        state = cycle_results[batch_size]
        diff = max_abs_diff(cycle_ref, state)
        print(f"batch size {batch_size:>2}: {pretty_state(state)}")
        print(f"  max diff vs batch size 1 = {diff:.12e}")
    print()

    print("Failure boundary")
    print("----------------")
    print("Event-based splitting is invariant across 1, 2, 4, 5, 10, and 20 updates per cycle.")
    print("Cycle-based splitting stays invariant only while the cycle boundaries happen to match")
    print("the split event. Once a cycle straddles the split event, the result changes materially.")
    print()

    print("Strongest comparison")
    print("--------------------")
    print(
        "max diff between disciplined batch-1 and undisciplined batch-20 = "
        f"{max_abs_diff(event_results[1], cycle_results[20]):.8f}"
    )


if __name__ == "__main__":
    main()
