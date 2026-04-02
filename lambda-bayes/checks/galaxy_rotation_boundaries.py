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
        "final_hdm": stage3.masses["H_DM"],
        "final_hmg": stage3.masses["H_MG"],
        "final_hsys": stage3.masses["H_SYS"],
        "final_hc": stage3.masses["H_c"],
    }


def stage1_hc_growth_margin(initial_hc: float, initial_hsys: float) -> float:
    summary = run_trace(initial_hc, initial_hsys, dm_split=0.45, mg_split=0.30)
    return summary["stage1_hc"] - initial_hc


def find_dm_threshold_for_hdm_gt_hsys(initial_hc: float, initial_hsys: float, mg_split: float) -> float:
    lo = 0.0
    hi = 1.0
    for _ in range(80):
        mid = 0.5 * (lo + hi)
        summary = run_trace(initial_hc, initial_hsys, mid, mg_split)
        if summary["final_hdm"] > summary["final_hsys"]:
            hi = mid
        else:
            lo = mid
    return hi


def find_dm_threshold_for_residual_catchall(
    initial_hc: float, initial_hsys: float, mg_split: float, target_hc: float = 0.05
) -> float:
    lo = 0.0
    hi = 1.0
    for _ in range(80):
        mid = 0.5 * (lo + hi)
        summary = run_trace(initial_hc, initial_hsys, mid, mg_split)
        if summary["final_hc"] > target_hc:
            lo = mid
        else:
            hi = mid
    return lo


def find_mg_threshold_for_hdm_gt_hmg(initial_hc: float, initial_hsys: float, dm_split: float) -> float:
    lo = 0.0
    hi = 1.0
    for _ in range(80):
        mid = 0.5 * (lo + hi)
        summary = run_trace(initial_hc, initial_hsys, dm_split, mid)
        if summary["final_hdm"] > summary["final_hmg"]:
            lo = mid
        else:
            hi = mid
    return lo


def qualifies(summary: dict[str, float], initial_hc: float) -> bool:
    return (
        summary["stage1_hc"] > initial_hc
        and summary["final_hdm"] > summary["final_hmg"]
        and summary["final_hdm"] > summary["final_hsys"]
        and summary["final_hc"] > 0.05
    )


def find_hc_threshold_for_stability(initial_hsys: float, dm_split: float, mg_split: float) -> float:
    lo = 0.0
    hi = min(0.999999, 1.0 - initial_hsys)
    for _ in range(80):
        mid = 0.5 * (lo + hi)
        summary = run_trace(mid, initial_hsys, dm_split, mg_split)
        if qualifies(summary, mid):
            hi = mid
        else:
            lo = mid
    return hi


def format_range(values: list[float]) -> str:
    return f"[{min(values):.4f}, {max(values):.4f}]"


def main() -> None:
    hc_values = [0.10, 0.15, 0.20, 0.25]
    hsys_values = [0.10, 0.15, 0.20, 0.25]
    dm_values = [0.30, 0.45, 0.60]
    mg_values = [0.20, 0.30, 0.40]

    stage1_margins = []
    final_hdm_values = []
    final_hmg_values = []
    final_hsys_values = []
    final_hc_values = []

    dm_thresholds = []
    dm_residual_thresholds = []
    mg_thresholds = []

    for hc in hc_values:
        for hsys in hsys_values:
            stage1_margins.append(stage1_hc_growth_margin(hc, hsys))
            for dm in dm_values:
                for mg in mg_values:
                    summary = run_trace(hc, hsys, dm, mg)
                    final_hdm_values.append(summary["final_hdm"])
                    final_hmg_values.append(summary["final_hmg"])
                    final_hsys_values.append(summary["final_hsys"])
                    final_hc_values.append(summary["final_hc"])
            for mg in mg_values:
                dm_thresholds.append(find_dm_threshold_for_hdm_gt_hsys(hc, hsys, mg))
                dm_residual_thresholds.append(find_dm_threshold_for_residual_catchall(hc, hsys, mg))
            for dm in dm_values:
                mg_thresholds.append(find_mg_threshold_for_hdm_gt_hmg(hc, hsys, dm))

    print("Galaxy rotation boundary analysis")
    print("================================")
    print()
    print("Global output ranges over the tested box")
    print("----------------------------------------")
    print(f"final_H_DM  in {format_range(final_hdm_values)}")
    print(f"final_H_MG  in {format_range(final_hmg_values)}")
    print(f"final_H_SYS in {format_range(final_hsys_values)}")
    print(f"final_H_c   in {format_range(final_hc_values)}")
    print(f"stage1 H_c growth margin in {format_range(stage1_margins)}")
    print()
    print("Analytic Stage-1 condition")
    print("--------------------------")
    print("Stage-1 anomaly pressure raises H_c iff:")
    print("  3 * H_c0 + 5 * H_SYS0 < 3")
    print("Over the tested box H_c0 in [0.10, 0.25], H_SYS0 in [0.10, 0.25],")
    print(f"the growth margin is always positive, ranging over {format_range(stage1_margins)}.")
    print()
    print("Exact threshold ranges over the tested box")
    print("------------------------------------------")
    print("Minimum dm_split needed for final_H_DM > final_H_SYS:")
    print(f"  dm_split > {format_range(dm_thresholds)}")
    print("Maximum dm_split compatible with final_H_c > 0.05:")
    print(f"  dm_split < {format_range(dm_residual_thresholds)}")
    print("Maximum mg_split compatible with final_H_DM > final_H_MG:")
    print(f"  mg_split < {format_range(mg_thresholds)}")
    print()
    print("Worst-case corners inside the tested box")
    print("----------------------------------------")
    for hsys in [0.20, 0.25]:
        dm_threshold = find_dm_threshold_for_hdm_gt_hsys(0.10, hsys, 0.40)
        print(
            f"H_c0=0.10, H_SYS0={hsys:.2f}, mg_split=0.40 needs "
            f"dm_split > {dm_threshold:.4f} to keep H_DM above H_SYS."
        )
    print()
    print("Minimum H_c0 needed in the weak-split corner")
    print("--------------------------------------------")
    for hsys in [0.20, 0.25]:
        hc_threshold = find_hc_threshold_for_stability(hsys, dm_split=0.30, mg_split=0.40)
        print(
            f"With H_SYS0={hsys:.2f}, dm_split=0.30, mg_split=0.40, "
            f"stability needs H_c0 > {hc_threshold:.4f}."
        )
    print()
    print("Representative baseline")
    print("-----------------------")
    baseline = run_trace(0.15, 0.20, 0.45, 0.30)
    print("For H_c0=0.15, H_SYS0=0.20, dm_split=0.45, mg_split=0.30:")
    print(f"  stage1_H_c = {baseline['stage1_hc']:.4f}")
    print(f"  final_H_DM = {baseline['final_hdm']:.4f}")
    print(f"  final_H_MG = {baseline['final_hmg']:.4f}")
    print(f"  final_H_SYS = {baseline['final_hsys']:.4f}")
    print(f"  final_H_c = {baseline['final_hc']:.4f}")
    print()
    print("Interpretation")
    print("--------------")
    print("The main hard boundary is not whether H_c grows at Stage 1;")
    print("that is robust across the current box.")
    print("The main boundary is whether enough of the evolved catch-all")
    print("is later allowed to become explicit H_DM rather than remaining")
    print("in H_SYS or residual H_c.")


if __name__ == "__main__":
    main()
