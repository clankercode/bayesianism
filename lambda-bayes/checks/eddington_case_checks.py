#!/usr/bin/env python3

from __future__ import annotations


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
    print("Exploratory Eddington scenarios")
    print("-------------------------------")
    print("Evidence components:")
    print("  E_P  = sparse but supportive Principe result")
    print("  E_S4 = stronger Sobral 4-inch supportive result")
    print("  E_S16 = unreliable Sobral 16-inch result")
    print()

    check_exploratory_scenario(
        "Scenario A: systematics-heavy but pro-GR data package",
        p_gr=0.50,
        p_n=0.12,
        p_sys=0.25,
        u=0.13,
        likes_gr=[0.70, 0.80, 0.35],
        likes_n=[0.25, 0.10, 0.55],
        likes_sys=[0.45, 0.35, 0.75],
    )

    check_exploratory_scenario(
        "Scenario B: stronger trust in accepted reduction",
        p_gr=0.58,
        p_n=0.10,
        p_sys=0.20,
        u=0.12,
        likes_gr=[0.78, 0.85, 0.32],
        likes_n=[0.20, 0.08, 0.50],
        likes_sys=[0.38, 0.28, 0.72],
    )

    print("First Eddington threshold bands")
    print("-------------------------------")
    print("Likelihood component bands:")
    print("  H_GR : E_P in [0.65, 0.85], E_S4 in [0.75, 0.90], E_S16 in [0.20, 0.45]")
    print("  H_N  : E_P in [0.15, 0.35], E_S4 in [0.05, 0.20], E_S16 in [0.40, 0.65]")
    print("  H_SYS: E_P in [0.30, 0.55], E_S4 in [0.20, 0.45], E_S16 in [0.65, 0.85]")
    print()

    print_threshold_band(
        "Envelope A representative point",
        threshold_min=-0.0093044,
        threshold_max=0.1620150,
        u=0.13,
    )
    print_threshold_band(
        "Envelope B representative point",
        threshold_min=0.0099250,
        threshold_max=0.1915650,
        u=0.12,
    )


if __name__ == "__main__":
    main()
