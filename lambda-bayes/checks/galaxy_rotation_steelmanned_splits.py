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


@dataclass(frozen=True)
class LatentConfig:
    name: str
    prior_dm_values: list[float]
    prior_mg_values: list[float]
    stage1_dm_values: list[float]
    stage1_mg_values: list[float]
    stage1_res_values: list[float]
    stage2_mg_values: list[float]
    stage2_res_values: list[float]
    note: str


def latent_split_ranges(
    config: LatentConfig, batch_size: int, n1: int = 20, n2: int = 20
) -> tuple[list[float], list[float]]:
    if n1 % batch_size != 0 or n2 % batch_size != 0:
        raise ValueError("batch size must divide stage counts")

    dm_splits = []
    mg_splits = []

    for prior_dm in config.prior_dm_values:
        for prior_mg in config.prior_mg_values:
            prior_res = 1.0 - prior_dm - prior_mg
            if prior_res <= 0.0:
                continue
            for stage1_dm in config.stage1_dm_values:
                for stage1_mg in config.stage1_mg_values:
                    for stage1_res in config.stage1_res_values:
                        if not (stage1_dm > stage1_mg > stage1_res):
                            continue
                        for stage2_mg in config.stage2_mg_values:
                            for stage2_res in config.stage2_res_values:
                                if stage2_mg < stage2_res:
                                    continue

                                latent = State(
                                    masses={
                                        "DM": prior_dm,
                                        "MG": prior_mg,
                                        "RES": prior_res,
                                    }
                                )

                                stage1_chunks = n1 // batch_size
                                for _ in range(stage1_chunks):
                                    latent = update_batched(
                                        latent,
                                        {
                                            "DM": stage1_dm,
                                            "MG": stage1_mg,
                                            "RES": stage1_res,
                                        },
                                        batch_size,
                                    )

                                dm_split = latent.masses["DM"]
                                residual = normalize(
                                    {
                                        "MG": latent.masses["MG"],
                                        "RES": latent.masses["RES"],
                                    }
                                )
                                residual_state = State(masses=residual)

                                stage2_chunks = n2 // batch_size
                                for _ in range(stage2_chunks):
                                    residual_state = update_batched(
                                        residual_state,
                                        {
                                            "MG": stage2_mg,
                                            "RES": stage2_res,
                                        },
                                        batch_size,
                                    )

                                mg_split = residual_state.masses["MG"]
                                dm_splits.append(dm_split)
                                mg_splits.append(mg_split)

    return dm_splits, mg_splits


def run_explicit_trace(initial_hc: float, initial_hsys: float, dm_split: float, mg_split: float) -> dict[str, float]:
    stage0 = State(
        masses={
            "H_STD": 1.0 - initial_hc - initial_hsys,
            "H_SYS": initial_hsys,
            "H_c": initial_hc,
        }
    )
    stage1 = update_once(
        stage0,
        {
            "H_STD": 0.35,
            "H_SYS": 0.60,
            "H_c": 0.50,
        },
    )
    stage2_prior = split_from_catchall(stage1, "H_DM", dm_split)
    stage2 = update_once(
        stage2_prior,
        {
            "H_STD": 0.20,
            "H_SYS": 0.35,
            "H_DM": 0.75,
            "H_c": 0.45,
        },
    )
    stage3_prior = split_from_catchall(stage2, "H_MG", mg_split)
    stage3 = update_once(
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
        "final_hdm": stage3.masses["H_DM"],
        "final_hmg": stage3.masses["H_MG"],
        "final_hsys": stage3.masses["H_SYS"],
        "final_hc": stage3.masses["H_c"],
    }


def dm_threshold_for_hdm_gt_hsys(initial_hc: float, initial_hsys: float, mg_split: float) -> float:
    lo = 0.0
    hi = 1.0
    for _ in range(80):
        mid = 0.5 * (lo + hi)
        summary = run_explicit_trace(initial_hc, initial_hsys, mid, mg_split)
        if summary["final_hdm"] > summary["final_hsys"]:
            hi = mid
        else:
            lo = mid
    return hi


def dm_upper_for_residual_catchall(initial_hc: float, initial_hsys: float, mg_split: float) -> float:
    lo = 0.0
    hi = 1.0
    for _ in range(80):
        mid = 0.5 * (lo + hi)
        summary = run_explicit_trace(initial_hc, initial_hsys, mid, mg_split)
        if summary["final_hc"] > 0.05:
            lo = mid
        else:
            hi = mid
    return lo


def mg_upper_for_hdm_gt_hmg(initial_hc: float, initial_hsys: float, dm_split: float) -> float:
    lo = 0.0
    hi = 1.0
    for _ in range(80):
        mid = 0.5 * (lo + hi)
        summary = run_explicit_trace(initial_hc, initial_hsys, dm_split, mid)
        if summary["final_hdm"] > summary["final_hmg"]:
            lo = mid
        else:
            hi = mid
    return lo


def interval(values: list[float]) -> tuple[float, float]:
    return min(values), max(values)


def overlap(a: tuple[float, float], b: tuple[float, float]) -> tuple[float, float] | None:
    lo = max(a[0], b[0])
    hi = min(a[1], b[1])
    if lo > hi:
        return None
    return lo, hi


def max_diff(a: list[float], b: list[float]) -> float:
    return max(abs(x - y) for x, y in zip(sorted(a), sorted(b)))


@dataclass(frozen=True)
class AcceptableBox:
    name: str
    hc_values: list[float]
    hsys_values: list[float]
    mg_values: list[float]
    dm_values: list[float]


def acceptable_ranges(box: AcceptableBox) -> tuple[tuple[float, float], tuple[float, float]]:
    dm_lower_bounds = []
    dm_upper_bounds = []
    mg_upper_bounds = []

    for hc, hsys in product(box.hc_values, box.hsys_values):
        for mg_split in box.mg_values:
            dm_lower_bounds.append(dm_threshold_for_hdm_gt_hsys(hc, hsys, mg_split))
            dm_upper_bounds.append(dm_upper_for_residual_catchall(hc, hsys, mg_split))
        for dm_split in box.dm_values:
            mg_upper_bounds.append(mg_upper_for_hdm_gt_hmg(hc, hsys, dm_split))

    return (max(dm_lower_bounds), min(dm_upper_bounds)), (0.0, min(mg_upper_bounds))


def main() -> None:
    exploratory = LatentConfig(
        name="Exploratory latent-mixture steelman",
        prior_dm_values=[0.15, 0.25, 0.35],
        prior_mg_values=[0.01, 0.03, 0.05],
        stage1_dm_values=[0.53, 0.54],
        stage1_mg_values=[0.51, 0.52],
        stage1_res_values=[0.49, 0.50],
        stage2_mg_values=[0.50, 0.51],
        stage2_res_values=[0.49, 0.50],
        note="Original wide latent box used to test the steelman idea without much historical tightening.",
    )
    sourced = LatentConfig(
        name="Historically tightened latent-mixture steelman",
        prior_dm_values=[0.15, 0.22, 0.30],
        prior_mg_values=[0.005, 0.015, 0.03],
        stage1_dm_values=[0.515, 0.525],
        stage1_mg_values=[0.500, 0.505],
        stage1_res_values=[0.490, 0.495],
        stage2_mg_values=[0.50, 0.51],
        stage2_res_values=[0.49, 0.50],
        note=(
            "Dark-matter ideas are present but not yet overwhelming inside H_c before the mid-1970s split; "
            "modified-gravity remains a smaller latent share until after 1983."
        ),
    )
    broad_box = AcceptableBox(
        name="broad exploratory explicit box",
        hc_values=[0.10, 0.15, 0.20, 0.25],
        hsys_values=[0.10, 0.15, 0.20, 0.25],
        dm_values=[0.30, 0.45, 0.60],
        mg_values=[0.20, 0.30, 0.40],
    )
    sourced_box = AcceptableBox(
        name="narrower sourced explicit box",
        hc_values=[0.12, 0.15, 0.18],
        hsys_values=[0.15, 0.20, 0.25],
        dm_values=[0.35, 0.45, 0.55, 0.65],
        mg_values=[0.05, 0.10, 0.20, 0.30],
    )
    best_current_box = AcceptableBox(
        name="best-current tighter sourced explicit box",
        hc_values=[0.12, 0.14, 0.16],
        hsys_values=[0.18, 0.22, 0.25],
        dm_values=[0.40, 0.50, 0.60],
        mg_values=[0.05, 0.10, 0.20],
    )

    print("Galaxy rotation steelmanned split analysis")
    print("=========================================")
    print()
    batch_sizes = [1, 2, 4, 5, 10, 20]
    for config in [exploratory, sourced]:
        print(config.name)
        print("-" * len(config.name))
        print(config.note)
        print()
        print("Latent-mixture ranges by batch size")
        print("-----------------------------------")
        all_ranges = {}
        for batch_size in batch_sizes:
            dm_values, mg_values = latent_split_ranges(config, batch_size)
            all_ranges[batch_size] = (dm_values, mg_values)
            dm_range = interval(dm_values)
            mg_range = interval(mg_values)
            print(
                f"batch size {batch_size:>2}: "
                f"dm_split in [{dm_range[0]:.4f}, {dm_range[1]:.4f}], "
                f"mg_split in [{mg_range[0]:.4f}, {mg_range[1]:.4f}]"
            )

        print()
        print("Batch invariance")
        print("----------------")
        ref_dm, ref_mg = all_ranges[1]
        for batch_size in batch_sizes[1:]:
            dm_values, mg_values = all_ranges[batch_size]
            print(
                f"vs batch size {batch_size:>2}: "
                f"max |dm_split diff| = {max_diff(ref_dm, dm_values):.12e}, "
                f"max |mg_split diff| = {max_diff(ref_mg, mg_values):.12e}"
            )

        derived_dm_range = interval(ref_dm)
        derived_mg_range = interval(ref_mg)
        print()
        print("Overlap with explicit-trace acceptable boxes")
        print("--------------------------------------------")
        for box in [broad_box, sourced_box, best_current_box]:
            dm_acceptable, mg_acceptable = acceptable_ranges(box)
            dm_overlap = overlap(derived_dm_range, dm_acceptable)
            mg_overlap = overlap(derived_mg_range, mg_acceptable)
            print(
                f"{box.name}: dm acceptable [{dm_acceptable[0]:.4f}, {dm_acceptable[1]:.4f}], "
                f"mg acceptable [{mg_acceptable[0]:.4f}, {mg_acceptable[1]:.4f}]"
            )
            print(
                "  dm overlap: "
                + ("none" if dm_overlap is None else f"[{dm_overlap[0]:.4f}, {dm_overlap[1]:.4f}]")
            )
            print(
                "  mg overlap: "
                + ("none" if mg_overlap is None else f"[{mg_overlap[0]:.4f}, {mg_overlap[1]:.4f}]")
            )
        print()

    print("Interpretation")
    print("--------------")
    print("This is the steelmanned Bayesian version of the split problem.")
    print("The split fractions are derived from cumulative evidence within a structured H_c,")
    print("and they are invariant to whether the same evidence arrives 1-at-a-time or 20-at-a-time.")
    print("Under both the broad and the narrower sourced boxes, the historically tightened")
    print("latent model still overlaps the acceptable explicit-trace region.")
    print("So the present galaxy case does not yet force a non-overlap problem for Bayesianism.")


if __name__ == "__main__":
    main()
