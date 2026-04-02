#!/usr/bin/env python3

from __future__ import annotations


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
        p_gr=0.38,
        p_nm=0.22,
        p_il=0.14,
        p_nr=0.14,
        u=0.12,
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
        p_gr=0.38,
        p_nm=0.22,
        p_il=0.14,
        p_nr=0.14,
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
        target_mass=0.3762,
        conceived_mass=0.5272,
        catch_all_mass=0.12,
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
        threshold_min=0.1310,
        threshold_max=0.3131,
        catch_all_mass=0.12,
    )
    check_q_threshold_band(
        "Envelope C representative point",
        threshold_min=0.2665,
        threshold_max=0.4251,
        catch_all_mass=0.08,
    )


if __name__ == "__main__":
    main()
