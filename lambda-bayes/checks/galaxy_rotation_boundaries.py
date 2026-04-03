#!/usr/bin/env python3

from __future__ import annotations

from dataclasses import dataclass
from itertools import product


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


@dataclass(frozen=True)
class ParameterBox:
    name: str
    hc_values: list[float]
    hsys_values: list[float]
    dm_values: list[float]
    mg_values: list[float]
    note: str


def analyze_box(box: ParameterBox) -> dict[str, object]:
    stage1_margins = []
    final_hdm_values = []
    final_hmg_values = []
    final_hsys_values = []
    final_hc_values = []

    dm_thresholds = []
    dm_residual_thresholds = []
    mg_thresholds = []

    for hc, hsys in product(box.hc_values, box.hsys_values):
        stage1_margins.append(stage1_hc_growth_margin(hc, hsys))
        for dm, mg in product(box.dm_values, box.mg_values):
            summary = run_trace(hc, hsys, dm, mg)
            final_hdm_values.append(summary["final_hdm"])
            final_hmg_values.append(summary["final_hmg"])
            final_hsys_values.append(summary["final_hsys"])
            final_hc_values.append(summary["final_hc"])
        for mg in box.mg_values:
            dm_thresholds.append(find_dm_threshold_for_hdm_gt_hsys(hc, hsys, mg))
            dm_residual_thresholds.append(find_dm_threshold_for_residual_catchall(hc, hsys, mg))
        for dm in box.dm_values:
            mg_thresholds.append(find_mg_threshold_for_hdm_gt_hmg(hc, hsys, dm))

    return {
        "stage1_margins": stage1_margins,
        "final_hdm_values": final_hdm_values,
        "final_hmg_values": final_hmg_values,
        "final_hsys_values": final_hsys_values,
        "final_hc_values": final_hc_values,
        "dm_thresholds": dm_thresholds,
        "dm_residual_thresholds": dm_residual_thresholds,
        "mg_thresholds": mg_thresholds,
    }


def print_box_summary(box: ParameterBox, analysis: dict[str, object]) -> None:
    stage1_margins = analysis["stage1_margins"]
    final_hdm_values = analysis["final_hdm_values"]
    final_hmg_values = analysis["final_hmg_values"]
    final_hsys_values = analysis["final_hsys_values"]
    final_hc_values = analysis["final_hc_values"]
    dm_thresholds = analysis["dm_thresholds"]
    dm_residual_thresholds = analysis["dm_residual_thresholds"]
    mg_thresholds = analysis["mg_thresholds"]

    print(box.name)
    print("-" * len(box.name))
    print(box.note)
    print(f"H_c0 values: {box.hc_values}")
    print(f"H_SYS0 values: {box.hsys_values}")
    print(f"dm_split values: {box.dm_values}")
    print(f"mg_split values: {box.mg_values}")
    print()
    print(f"final_H_DM  in {format_range(final_hdm_values)}")
    print(f"final_H_MG  in {format_range(final_hmg_values)}")
    print(f"final_H_SYS in {format_range(final_hsys_values)}")
    print(f"final_H_c   in {format_range(final_hc_values)}")
    print(f"stage1 H_c growth margin in {format_range(stage1_margins)}")
    print("Minimum dm_split needed for final_H_DM > final_H_SYS:")
    print(f"  dm_split > {format_range(dm_thresholds)}")
    print("Maximum dm_split compatible with final_H_c > 0.05:")
    print(f"  dm_split < {format_range(dm_residual_thresholds)}")
    print("Maximum mg_split compatible with final_H_DM > final_H_MG:")
    print(f"  mg_split < {format_range(mg_thresholds)}")
    print()


def main() -> None:
    broad_box = ParameterBox(
        name="Broad exploratory box",
        hc_values=[0.10, 0.15, 0.20, 0.25],
        hsys_values=[0.10, 0.15, 0.20, 0.25],
        dm_values=[0.30, 0.45, 0.60],
        mg_values=[0.20, 0.30, 0.40],
        note="Initial wide scan used to find the qualitative shape of the longitudinal trace.",
    )
    sourced_box = ParameterBox(
        name="Narrower sourced box",
        hc_values=[0.12, 0.15, 0.18],
        hsys_values=[0.15, 0.20, 0.25],
        dm_values=[0.35, 0.45, 0.55, 0.65],
        mg_values=[0.05, 0.10, 0.20, 0.30],
        note=(
            "Historically tightened box: no late-1950s crisis, persistent systematics worries, "
            "stronger but not overwhelming dark-halo explicitness by the mid-1970s, and "
            "a later modified-gravity split that remains positive but comparatively modest."
        ),
    )
    best_current_box = ParameterBox(
        name="Best-current tighter sourced box",
        hc_values=[0.12, 0.14, 0.16],
        hsys_values=[0.18, 0.22, 0.25],
        dm_values=[0.40, 0.50, 0.60],
        mg_values=[0.05, 0.10, 0.20],
        note=(
            "Best current no-overclaiming tightening: no early crisis, nontrivial systematics, "
            "substantial but not near-exhaustive dark-halo explicitness by the mid-1970s, and "
            "a later modified-gravity split that stays clearly smaller than the hidden-mass family."
        ),
    )

    broad = analyze_box(broad_box)
    sourced = analyze_box(sourced_box)
    best_current = analyze_box(best_current_box)

    print("Galaxy rotation boundary analysis")
    print("================================")
    print()
    print_box_summary(broad_box, broad)
    print_box_summary(sourced_box, sourced)
    print_box_summary(best_current_box, best_current)

    print()
    print("Analytic Stage-1 condition")
    print("--------------------------")
    print("Stage-1 anomaly pressure raises H_c iff:")
    print("  3 * H_c0 + 5 * H_SYS0 < 3")
    print("Over both boxes tested here, the growth margin stays positive.")
    print(
        "For the narrower sourced box, the margin ranges over "
        f"{format_range(sourced['stage1_margins'])}."
    )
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
    print("The narrower sourced box keeps that same structure while avoiding")
    print("the least historical corners of the broad exploratory scan.")


if __name__ == "__main__":
    main()
