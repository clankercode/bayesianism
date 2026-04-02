#!/usr/bin/env python3

from __future__ import annotations

from dataclasses import dataclass


@dataclass
class State:
    masses: dict[str, float]


def normalize(masses: dict[str, float]) -> dict[str, float]:
    total = sum(masses.values())
    return {k: v / total for k, v in masses.items()}


def update(state: State, likelihoods: dict[str, float]) -> State:
    updated = {k: state.masses[k] * likelihoods[k] for k in state.masses}
    return State(masses=normalize(updated))


def split_from_catchall(state: State, new_name: str, fraction_of_catchall: float) -> State:
    old_catchall = state.masses["H_c"]
    new_mass = old_catchall * fraction_of_catchall
    masses = dict(state.masses)
    masses["H_c"] = old_catchall - new_mass
    masses[new_name] = new_mass
    return State(masses=masses)


def run_trace(initial_hc: float, initial_hsys: float, dm_split: float, mg_split: float) -> dict[str, float]:
    stage0 = State(
        masses={
            "H_STD": 1.0 - initial_hc - initial_hsys,
            "H_SYS": initial_hsys,
            "H_c": initial_hc,
        }
    )
    stage1 = update(
        stage0,
        {
            "H_STD": 0.35,
            "H_SYS": 0.60,
            "H_c": 0.50,
        },
    )
    stage2_prior = split_from_catchall(stage1, "H_DM", dm_split)
    stage2 = update(
        stage2_prior,
        {
            "H_STD": 0.20,
            "H_SYS": 0.35,
            "H_DM": 0.75,
            "H_c": 0.45,
        },
    )
    stage3_prior = split_from_catchall(stage2, "H_MG", mg_split)
    stage3 = update(
        stage3_prior,
        {
            "H_STD": 0.10,
            "H_SYS": 0.20,
            "H_DM": 0.70,
            "H_MG": 0.55,
            "H_c": 0.35,
        },
    )
    return {
        "stage1_hc": stage1.masses["H_c"],
        "stage2_hc": stage2.masses["H_c"],
        "final_hdm": stage3.masses["H_DM"],
        "final_hmg": stage3.masses["H_MG"],
        "final_hsys": stage3.masses["H_SYS"],
        "final_hc": stage3.masses["H_c"],
    }


def qualifies(summary: dict[str, float], initial_hc: float) -> bool:
    return (
        summary["stage1_hc"] > initial_hc
        and summary["final_hdm"] > summary["final_hmg"]
        and summary["final_hdm"] > summary["final_hsys"]
        and summary["final_hc"] > 0.05
    )


def main() -> None:
    initial_hc_values = [0.10, 0.15, 0.20, 0.25]
    initial_hsys_values = [0.10, 0.15, 0.20, 0.25]
    dm_split_values = [0.30, 0.45, 0.60]
    mg_split_values = [0.20, 0.30, 0.40]

    total = 0
    stable = 0
    unstable_cases = []

    print("Galaxy rotation trace sweep")
    print("===========================")
    print("Criterion for qualitative stability:")
    print("  1. stage-1 anomaly pressure raises H_c")
    print("  2. final H_DM > final H_MG")
    print("  3. final H_DM > final H_SYS")
    print("  4. final H_c remains > 0.05")
    print()

    for initial_hc in initial_hc_values:
        for initial_hsys in initial_hsys_values:
            if initial_hc + initial_hsys >= 1.0:
                continue
            for dm_split in dm_split_values:
                for mg_split in mg_split_values:
                    total += 1
                    summary = run_trace(initial_hc, initial_hsys, dm_split, mg_split)
                    ok = qualifies(summary, initial_hc)
                    stable += int(ok)
                    if ok:
                        print(
                            f"stable: H_c0={initial_hc:.2f}, H_SYS0={initial_hsys:.2f}, "
                            f"dm_split={dm_split:.2f}, mg_split={mg_split:.2f}, "
                            f"stage1_H_c={summary['stage1_hc']:.4f}, final_H_DM={summary['final_hdm']:.4f}, "
                            f"final_H_MG={summary['final_hmg']:.4f}, final_H_SYS={summary['final_hsys']:.4f}, "
                            f"final_H_c={summary['final_hc']:.4f}"
                        )
                    else:
                        unstable_cases.append((initial_hc, initial_hsys, dm_split, mg_split, summary))

    print()
    print(f"stable combinations: {stable} / {total}")
    print()
    print("unstable combinations")
    print("---------------------")
    for initial_hc, initial_hsys, dm_split, mg_split, summary in unstable_cases:
        print(
            f"H_c0={initial_hc:.2f}, H_SYS0={initial_hsys:.2f}, dm_split={dm_split:.2f}, "
            f"mg_split={mg_split:.2f}, final_H_DM={summary['final_hdm']:.4f}, "
            f"final_H_SYS={summary['final_hsys']:.4f}, final_H_c={summary['final_hc']:.4f}"
        )
    print()
    print("pattern")
    print("-------")
    print("Every unstable case occurs when the initial catch-all is low,")
    print("the initial systematics bucket is already relatively high,")
    print("and the later split into H_DM is weak.")


if __name__ == "__main__":
    main()
