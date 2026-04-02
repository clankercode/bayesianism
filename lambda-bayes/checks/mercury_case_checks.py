#!/usr/bin/env python3

from __future__ import annotations

from itertools import product as cartesian_product


def posterior_interval(target_mass: float, conceived_mass: float, catch_all_mass: float) -> tuple[float, float]:
    best = target_mass / conceived_mass
    worst = target_mass / (conceived_mass + catch_all_mass)
    return worst, best


def robust_threshold_half(target_mass: float, conceived_mass: float) -> float:
    return 2 * target_mass - conceived_mass


def print_result(name: str, *, target_mass: float, conceived_mass: float, catch_all_mass: float) -> None:
    threshold = robust_threshold_half(target_mass, conceived_mass)
    worst, best = posterior_interval(target_mass, conceived_mass, catch_all_mass)

    print(name)
    print(f"  ell_GR * p_GR = {target_mass:.7f}")
    print(f"  D = {conceived_mass:.7f}")
    print(f"  robust u threshold at 0.5 = {threshold:.7f}")
    print(f"  posterior interval = ({worst:.7f}, {best:.7f})")
    print(f"  robust above 0.5 with this u? {'yes' if worst > 0.5 else 'no'}")
    print()


def print_threshold_band(name: str, *, threshold_min: float, threshold_max: float) -> None:
    print(name)
    print(f"  u-threshold band at 0.5 = ({threshold_min:.7f}, {threshold_max:.7f})")
    print()


def print_q_threshold(name: str, *, q_threshold: float) -> None:
    print(name)
    print(f"  q-threshold at 0.5 = {q_threshold:.7f}")
    print()


def print_q_threshold_band(name: str, *, q_threshold_min: float, q_threshold_max: float) -> None:
    print(name)
    print(f"  q-threshold band at 0.5 = ({q_threshold_min:.7f}, {q_threshold_max:.7f})")
    print()


def check_toy_scenario(name: str, *, p_gr: float, p_n: float, p_v: float, u: float, ell_gr: float, ell_n: float, ell_v: float) -> None:
    target_mass = ell_gr * p_gr
    conceived_mass = target_mass + ell_n * p_n + ell_v * p_v
    print_result(name, target_mass=target_mass, conceived_mass=conceived_mass, catch_all_mass=u)


def check_envelope_probe(
    name: str,
    *,
    p_gr: float,
    p_nm: float,
    p_il: float,
    p_nr: float,
    u: float,
    ell_gr: float,
    ell_nm: float,
    ell_il: float,
    ell_nr: float,
) -> None:
    target_mass = ell_gr * p_gr
    conceived_mass = target_mass + ell_nm * p_nm + ell_il * p_il + ell_nr * p_nr
    print_result(name, target_mass=target_mass, conceived_mass=conceived_mass, catch_all_mass=u)


def check_threshold_band(
    name: str,
    *,
    p_gr: float,
    p_nm: float,
    p_il: float,
    p_nr: float,
    ell_gr_low: float,
    ell_gr_high: float,
    ell_nm_low: float,
    ell_nm_high: float,
    ell_il_low: float,
    ell_il_high: float,
    ell_nr_low: float,
    ell_nr_high: float,
) -> None:
    threshold_min = (
        ell_gr_low * p_gr
        - ell_nm_high * p_nm
        - ell_il_high * p_il
        - ell_nr_high * p_nr
    )
    threshold_max = (
        ell_gr_high * p_gr
        - ell_nm_low * p_nm
        - ell_il_low * p_il
        - ell_nr_low * p_nr
    )
    print_threshold_band(name, threshold_min=threshold_min, threshold_max=threshold_max)


def check_q_threshold(name: str, *, target_mass: float, conceived_mass: float, catch_all_mass: float) -> None:
    q_threshold = robust_threshold_half(target_mass, conceived_mass) / catch_all_mass
    print_q_threshold(name, q_threshold=q_threshold)


def check_q_threshold_band(name: str, *, threshold_min: float, threshold_max: float, catch_all_mass: float) -> None:
    q_threshold_min = threshold_min / catch_all_mass
    q_threshold_max = threshold_max / catch_all_mass
    print_q_threshold_band(name, q_threshold_min=q_threshold_min, q_threshold_max=q_threshold_max)


def scan_envelope_box(
    *,
    p_gr_values: list[float],
    p_nm_values: list[float],
    p_il_values: list[float],
    p_nr_values: list[float],
    u_range: tuple[float, float],
    nm_il_range: tuple[float, float],
    require_nm_ge_il: bool,
    ell_gr_values: list[float],
    ell_nm_values: list[float],
    ell_il_values: list[float],
    ell_nr_values: list[float],
) -> tuple[tuple[float, float], tuple[float, float], tuple[float, float]]:
    u_values = []
    thresholds = []
    worsts = []
    bests = []

    for p_gr, p_nm, p_il, p_nr in cartesian_product(p_gr_values, p_nm_values, p_il_values, p_nr_values):
        if require_nm_ge_il and p_nm < p_il:
            continue
        if not (nm_il_range[0] <= p_nm + p_il <= nm_il_range[1]):
            continue
        u = 1.0 - p_gr - p_nm - p_il - p_nr
        if not (u_range[0] - 1e-12 <= u <= u_range[1] + 1e-12):
            continue
        u_values.append(u)
        for ell_gr, ell_nm, ell_il, ell_nr in cartesian_product(ell_gr_values, ell_nm_values, ell_il_values, ell_nr_values):
            target_mass = ell_gr * p_gr
            conceived_mass = target_mass + ell_nm * p_nm + ell_il * p_il + ell_nr * p_nr
            thresholds.append(robust_threshold_half(target_mass, conceived_mass))
            worst, best = posterior_interval(target_mass, conceived_mass, u)
            worsts.append(worst)
            bests.append(best)

    return (min(u_values), max(u_values)), (min(thresholds), max(thresholds)), (min(worsts), max(bests))


def main() -> None:
    print("Inherited toy scenarios")
    print("----------------------")
    check_toy_scenario(
        "Scenario A: prior-work example",
        p_gr=0.2,
        p_n=0.3,
        p_v=0.1,
        u=0.4,
        ell_gr=0.99,
        ell_n=0.01,
        ell_v=0.5,
    )

    check_toy_scenario(
        "Scenario B: lower catch-all mass",
        p_gr=0.2,
        p_n=0.65,
        p_v=0.05,
        u=0.1,
        ell_gr=0.99,
        ell_n=0.01,
        ell_v=0.5,
    )

    print("Late-1915 prior-envelope probes")
    print("------------------------------")
    print("Placeholder likelihood profile P1:")
    print("  ell_GR = 0.99, ell_NM = 0.40, ell_IL = 0.25, ell_NR = 0.20")
    print()

    check_envelope_probe(
        "Envelope A representative point",
        p_gr=0.25,
        p_nm=0.28,
        p_il=0.22,
        p_nr=0.13,
        u=0.12,
        ell_gr=0.99,
        ell_nm=0.40,
        ell_il=0.25,
        ell_nr=0.20,
    )

    check_envelope_probe(
        "Envelope B representative point",
        p_gr=0.40,
        p_nm=0.22,
        p_il=0.16,
        p_nr=0.12,
        u=0.10,
        ell_gr=0.99,
        ell_nm=0.40,
        ell_il=0.25,
        ell_nr=0.20,
    )

    check_envelope_probe(
        "Envelope C representative point",
        p_gr=0.48,
        p_nm=0.17,
        p_il=0.10,
        p_nr=0.17,
        u=0.08,
        ell_gr=0.99,
        ell_nm=0.40,
        ell_il=0.25,
        ell_nr=0.20,
    )

    print("Late-1915 threshold bands from first likelihood bands")
    print("-----------------------------------------------------")
    print("Likelihood bands:")
    print("  ell_GR in [0.95, 0.995]")
    print("  ell_NM in [0.20, 0.60]")
    print("  ell_IL in [0.10, 0.45]")
    print("  ell_NR in [0.05, 0.25]")
    print()

    check_threshold_band(
        "Envelope A representative point",
        p_gr=0.25,
        p_nm=0.28,
        p_il=0.22,
        p_nr=0.13,
        ell_gr_low=0.95,
        ell_gr_high=0.995,
        ell_nm_low=0.20,
        ell_nm_high=0.60,
        ell_il_low=0.10,
        ell_il_high=0.45,
        ell_nr_low=0.05,
        ell_nr_high=0.25,
    )

    check_threshold_band(
        "Envelope B representative point",
        p_gr=0.40,
        p_nm=0.22,
        p_il=0.16,
        p_nr=0.12,
        ell_gr_low=0.95,
        ell_gr_high=0.995,
        ell_nm_low=0.20,
        ell_nm_high=0.60,
        ell_il_low=0.10,
        ell_il_high=0.45,
        ell_nr_low=0.05,
        ell_nr_high=0.25,
    )

    check_threshold_band(
        "Envelope C representative point",
        p_gr=0.48,
        p_nm=0.17,
        p_il=0.10,
        p_nr=0.17,
        ell_gr_low=0.95,
        ell_gr_high=0.995,
        ell_nm_low=0.20,
        ell_nm_high=0.60,
        ell_il_low=0.10,
        ell_il_high=0.45,
        ell_nr_low=0.05,
        ell_nr_high=0.25,
    )

    print("Late-1915 q-thresholds")
    print("----------------------")
    check_q_threshold(
        "Envelope A representative point",
        target_mass=0.2475,
        conceived_mass=0.4405,
        catch_all_mass=0.12,
    )
    check_q_threshold(
        "Envelope B representative point",
        target_mass=0.3960,
        conceived_mass=0.5480,
        catch_all_mass=0.10,
    )
    check_q_threshold(
        "Envelope C representative point",
        target_mass=0.4752,
        conceived_mass=0.6022,
        catch_all_mass=0.08,
    )

    print("Late-1915 q-threshold bands from first likelihood bands")
    print("-------------------------------------------------------")
    check_q_threshold_band(
        "Envelope A representative point",
        threshold_min=-0.0620,
        threshold_max=0.16425,
        catch_all_mass=0.12,
    )
    check_q_threshold_band(
        "Envelope B representative point",
        threshold_min=0.1460,
        threshold_max=0.3320,
        catch_all_mass=0.10,
    )
    check_q_threshold_band(
        "Envelope C representative point",
        threshold_min=0.2665,
        threshold_max=0.4251,
        catch_all_mass=0.08,
    )

    print("Late-1915 full-envelope scans")
    print("-----------------------------")
    u_band, threshold_band, posterior_band = scan_envelope_box(
        p_gr_values=[0.20, 0.25, 0.30],
        p_nm_values=[0.22, 0.28, 0.36, 0.40],
        p_il_values=[0.10, 0.16, 0.22],
        p_nr_values=[0.10, 0.13, 0.18],
        u_range=(0.08, 0.15),
        nm_il_range=(0.42, 0.62),
        require_nm_ge_il=True,
        ell_gr_values=[0.95, 0.995],
        ell_nm_values=[0.20, 0.60],
        ell_il_values=[0.10, 0.45],
        ell_nr_values=[0.05, 0.25],
    )
    print("Envelope A full box")
    print(f"  u in ({u_band[0]:.7f}, {u_band[1]:.7f})")
    print(f"  u-threshold in ({threshold_band[0]:.7f}, {threshold_band[1]:.7f})")
    print(f"  posterior interval for GR in ({posterior_band[0]:.7f}, {posterior_band[1]:.7f})")
    print()

    u_band, threshold_band, posterior_band = scan_envelope_box(
        p_gr_values=[0.33, 0.40, 0.45],
        p_nm_values=[0.16, 0.22, 0.28, 0.34, 0.40],
        p_il_values=[0.08, 0.12, 0.16, 0.20],
        p_nr_values=[0.08, 0.12, 0.14],
        u_range=(0.05, 0.10),
        nm_il_range=(0.30, 0.55),
        require_nm_ge_il=True,
        ell_gr_values=[0.95, 0.995],
        ell_nm_values=[0.20, 0.60],
        ell_il_values=[0.10, 0.45],
        ell_nr_values=[0.05, 0.25],
    )
    print("Envelope B full box")
    print(f"  u in ({u_band[0]:.7f}, {u_band[1]:.7f})")
    print(f"  u-threshold in ({threshold_band[0]:.7f}, {threshold_band[1]:.7f})")
    print(f"  posterior interval for GR in ({posterior_band[0]:.7f}, {posterior_band[1]:.7f})")
    print()


if __name__ == "__main__":
    main()
