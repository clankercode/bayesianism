#!/usr/bin/env python3

from __future__ import annotations


def posterior_interval(target_mass: float, conceived_mass: float, catch_all_mass: float) -> tuple[float, float]:
    best = target_mass / conceived_mass
    worst = target_mass / (conceived_mass + catch_all_mass)
    return worst, best


def robust_threshold_half(target_mass: float, conceived_mass: float) -> float:
    return 2 * target_mass - conceived_mass


def check_scenario(name: str, *, p_gr: float, p_n: float, p_v: float, u: float, ell_gr: float, ell_n: float, ell_v: float) -> None:
    target_mass = ell_gr * p_gr
    conceived_mass = target_mass + ell_n * p_n + ell_v * p_v
    threshold = robust_threshold_half(target_mass, conceived_mass)
    worst, best = posterior_interval(target_mass, conceived_mass, u)

    print(name)
    print(f"  ell_GR * p_GR = {target_mass:.7f}")
    print(f"  D = {conceived_mass:.7f}")
    print(f"  robust u threshold at 0.5 = {threshold:.7f}")
    print(f"  posterior interval = ({worst:.7f}, {best:.7f})")
    print(f"  robust above 0.5 with this u? {'yes' if worst > 0.5 else 'no'}")
    print()


def main() -> None:
    check_scenario(
        "Scenario A: prior-work example",
        p_gr=0.2,
        p_n=0.3,
        p_v=0.1,
        u=0.4,
        ell_gr=0.99,
        ell_n=0.01,
        ell_v=0.5,
    )

    check_scenario(
        "Scenario B: lower catch-all mass",
        p_gr=0.2,
        p_n=0.65,
        p_v=0.05,
        u=0.1,
        ell_gr=0.99,
        ell_n=0.01,
        ell_v=0.5,
    )


if __name__ == "__main__":
    main()
