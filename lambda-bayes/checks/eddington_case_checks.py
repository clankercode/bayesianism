#!/usr/bin/env python3

from __future__ import annotations

from itertools import product as cartesian_product


def product(values: list[float]) -> float:
    out = 1.0
    for value in values:
        out *= value
    return out


def posterior_interval(target_mass: float, conceived_mass: float, catch_all_mass: float) -> tuple[float, float]:
    best = target_mass / conceived_mass
    worst = target_mass / (conceived_mass + catch_all_mass)
    return worst, best


def robust_threshold_half(target_mass: float, conceived_mass: float) -> float:
    return 2 * target_mass - conceived_mass


def print_threshold_band(name: str, *, threshold_min: float, threshold_max: float, u: float) -> None:
    print(name)
    print(f"  u-threshold band at 0.5 = ({threshold_min:.7f}, {threshold_max:.7f})")
    print(f"  q-threshold band at 0.5 = ({threshold_min / u:.7f}, {threshold_max / u:.7f})")
    print()


def threshold_band_from_component_ranges(
    *,
    p_gr: float,
    p_n: float,
    p_sys: float,
    u: float,
    likes_gr_band: list[tuple[float, float]],
    likes_n_band: list[tuple[float, float]],
    likes_sys_band: list[tuple[float, float]],
) -> tuple[float, float, float, float]:
    thresholds = []
    worsts = []
    bests = []
    for likes_gr in cartesian_product(*likes_gr_band):
        for likes_n in cartesian_product(*likes_n_band):
            for likes_sys in cartesian_product(*likes_sys_band):
                ell_gr = product(list(likes_gr))
                ell_n = product(list(likes_n))
                ell_sys = product(list(likes_sys))
                target_mass = ell_gr * p_gr
                conceived_mass = target_mass + ell_n * p_n + ell_sys * p_sys
                threshold = robust_threshold_half(target_mass, conceived_mass)
                worst, best = posterior_interval(target_mass, conceived_mass, u)
                thresholds.append(threshold)
                worsts.append(worst)
                bests.append(best)
    return min(thresholds), max(thresholds), min(worsts), max(bests)


def scan_envelope_box(
    *,
    p_gr_values: list[float],
    p_n_values: list[float],
    p_sys_values: list[float],
    u_range: tuple[float, float],
    likes_gr_band: list[tuple[float, float]],
    likes_n_band: list[tuple[float, float]],
    likes_sys_band: list[tuple[float, float]],
) -> tuple[tuple[float, float], tuple[float, float], tuple[float, float], tuple[float, float]]:
    u_values = []
    thresholds = []
    q_thresholds = []
    worsts = []
    bests = []

    for p_gr in p_gr_values:
        for p_n in p_n_values:
            for p_sys in p_sys_values:
                u = 1.0 - p_gr - p_n - p_sys
                if not (u_range[0] - 1e-12 <= u <= u_range[1] + 1e-12):
                    continue
                u_values.append(u)
                for likes_gr in cartesian_product(*likes_gr_band):
                    for likes_n in cartesian_product(*likes_n_band):
                        for likes_sys in cartesian_product(*likes_sys_band):
                            ell_gr = product(list(likes_gr))
                            ell_n = product(list(likes_n))
                            ell_sys = product(list(likes_sys))
                            target_mass = ell_gr * p_gr
                            conceived_mass = target_mass + ell_n * p_n + ell_sys * p_sys
                            threshold = robust_threshold_half(target_mass, conceived_mass)
                            worst, best = posterior_interval(target_mass, conceived_mass, u)
                            thresholds.append(threshold)
                            q_thresholds.append(threshold / u)
                            worsts.append(worst)
                            bests.append(best)

    return (
        (min(u_values), max(u_values)),
        (min(thresholds), max(thresholds)),
        (min(q_thresholds), max(q_thresholds)),
        (min(worsts), max(bests)),
    )


def check_exploratory_scenario(
    name: str,
    *,
    p_gr: float,
    p_n: float,
    p_sys: float,
    u: float,
    likes_gr: list[float],
    likes_n: list[float],
    likes_sys: list[float],
) -> None:
    ell_gr = product(likes_gr)
    ell_n = product(likes_n)
    ell_sys = product(likes_sys)
    target_mass = ell_gr * p_gr
    conceived_mass = target_mass + ell_n * p_n + ell_sys * p_sys
    threshold = robust_threshold_half(target_mass, conceived_mass)
    worst, best = posterior_interval(target_mass, conceived_mass, u)
    q_threshold = threshold / u

    print(name)
    print(f"  ell_GR = {ell_gr:.7f}")
    print(f"  ell_N = {ell_n:.7f}")
    print(f"  ell_SYS = {ell_sys:.7f}")
    print(f"  ell_GR * p_GR = {target_mass:.7f}")
    print(f"  D = {conceived_mass:.7f}")
    print(f"  u-threshold at 0.5 = {threshold:.7f}")
    print(f"  posterior interval for GR = ({worst:.7f}, {best:.7f})")
    print(f"  q-threshold at 0.5 = {q_threshold:.7f}")
    print(f"  robust above 0.5 with this u? {'yes' if worst > 0.5 else 'no'}")
    print()


def main() -> None:
    likes_gr_band = [(0.60, 0.78), (0.80, 0.92), (0.22, 0.40)]
    likes_n_band = [(0.18, 0.35), (0.05, 0.14), (0.45, 0.70)]
    likes_sys_band = [(0.25, 0.45), (0.12, 0.28), (0.70, 0.90)]

    print("Source-constrained Eddington scenarios")
    print("--------------------------------------")
    print("Evidence components:")
    print("  E_P  = sparse but supportive Principe result")
    print("  E_S4 = stronger Sobral 4-inch supportive result")
    print("  E_S16 = unreliable Sobral astrographic/16-inch result")
    print()

    check_exploratory_scenario(
        "Scenario A: cautious acceptance with explicit systematics still heavy",
        p_gr=0.52,
        p_n=0.10,
        p_sys=0.26,
        u=0.12,
        likes_gr=[0.66, 0.86, 0.28],
        likes_n=[0.28, 0.10, 0.58],
        likes_sys=[0.42, 0.20, 0.82],
    )

    check_exploratory_scenario(
        "Scenario B: accepted reduction trusted, but not treated as overwhelming",
        p_gr=0.62,
        p_n=0.08,
        p_sys=0.19,
        u=0.11,
        likes_gr=[0.72, 0.90, 0.26],
        likes_n=[0.24, 0.08, 0.56],
        likes_sys=[0.34, 0.16, 0.80],
    )

    print("Narrowed Eddington threshold bands")
    print("---------------------------------")
    print("Likelihood component bands:")
    print("  H_GR : E_P in [0.60, 0.78], E_S4 in [0.80, 0.92], E_S16 in [0.22, 0.40]")
    print("  H_N  : E_P in [0.18, 0.35], E_S4 in [0.05, 0.14], E_S16 in [0.45, 0.70]")
    print("  H_SYS: E_P in [0.25, 0.45], E_S4 in [0.12, 0.28], E_S16 in [0.70, 0.90]")
    print()

    threshold_min, threshold_max, worst_min, best_max = threshold_band_from_component_ranges(
        p_gr=0.52,
        p_n=0.10,
        p_sys=0.26,
        u=0.12,
        likes_gr_band=likes_gr_band,
        likes_n_band=likes_n_band,
        likes_sys_band=likes_sys_band,
    )
    print_threshold_band("Envelope A representative point", threshold_min=threshold_min, threshold_max=threshold_max, u=0.12)
    print(f"  posterior interval band for GR = ({worst_min:.7f}, {best_max:.7f})")
    print()

    threshold_min, threshold_max, worst_min, best_max = threshold_band_from_component_ranges(
        p_gr=0.62,
        p_n=0.08,
        p_sys=0.19,
        u=0.11,
        likes_gr_band=likes_gr_band,
        likes_n_band=likes_n_band,
        likes_sys_band=likes_sys_band,
    )
    print_threshold_band("Envelope B representative point", threshold_min=threshold_min, threshold_max=threshold_max, u=0.11)
    print(f"  posterior interval band for GR = ({worst_min:.7f}, {best_max:.7f})")
    print()

    print("Envelope-level box scan")
    print("-----------------------")
    u_band, threshold_band, q_band, posterior_band = scan_envelope_box(
        p_gr_values=[0.48, 0.52, 0.56],
        p_n_values=[0.07, 0.10, 0.12],
        p_sys_values=[0.22, 0.26, 0.30],
        u_range=(0.10, 0.14),
        likes_gr_band=likes_gr_band,
        likes_n_band=likes_n_band,
        likes_sys_band=likes_sys_band,
    )
    print("Envelope A full box")
    print(f"  u in ({u_band[0]:.7f}, {u_band[1]:.7f})")
    print(f"  u-threshold in ({threshold_band[0]:.7f}, {threshold_band[1]:.7f})")
    print(f"  q-threshold in ({q_band[0]:.7f}, {q_band[1]:.7f})")
    print(f"  posterior interval for GR in ({posterior_band[0]:.7f}, {posterior_band[1]:.7f})")
    print()

    u_band, threshold_band, q_band, posterior_band = scan_envelope_box(
        p_gr_values=[0.58, 0.62, 0.66],
        p_n_values=[0.05, 0.08, 0.10],
        p_sys_values=[0.15, 0.19, 0.22],
        u_range=(0.09, 0.12),
        likes_gr_band=likes_gr_band,
        likes_n_band=likes_n_band,
        likes_sys_band=likes_sys_band,
    )
    print("Envelope B full box")
    print(f"  u in ({u_band[0]:.7f}, {u_band[1]:.7f})")
    print(f"  u-threshold in ({threshold_band[0]:.7f}, {threshold_band[1]:.7f})")
    print(f"  q-threshold in ({q_band[0]:.7f}, {q_band[1]:.7f})")
    print(f"  posterior interval for GR in ({posterior_band[0]:.7f}, {posterior_band[1]:.7f})")
    print()


if __name__ == "__main__":
    main()
