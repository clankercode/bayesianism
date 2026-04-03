#!/usr/bin/env python3

from __future__ import annotations


def posterior_interval(target_mass: float, conceived_mass: float, catch_all_mass: float) -> tuple[float, float]:
    best = target_mass / conceived_mass
    worst = target_mass / (conceived_mass + catch_all_mass)
    return worst, best


def robust_threshold_half(target_mass: float, conceived_mass: float) -> float:
    return 2 * target_mass - conceived_mass


def print_case(
    name: str,
    *,
    p_phl: float,
    p_mod: float,
    p_sys: float,
    u: float,
    ell_phl: float,
    ell_mod: float,
    ell_sys: float,
) -> None:
    target_mass = ell_phl * p_phl
    conceived_mass = target_mass + ell_mod * p_mod + ell_sys * p_sys
    threshold = robust_threshold_half(target_mass, conceived_mass)
    worst, best = posterior_interval(target_mass, conceived_mass, u)
    q_threshold = threshold / u

    print(name)
    print(f"  ell_PHL * p_PHL = {target_mass:.7f}")
    print(f"  D = {conceived_mass:.7f}")
    print(f"  posterior interval for H_PHL = ({worst:.7f}, {best:.7f})")
    print(f"  u-threshold at 0.5 = {threshold:.7f}")
    print(f"  q-threshold at 0.5 = {q_threshold:.7f}")
    print(f"  robust above 0.5 with this u? {'yes' if worst > 0.5 else 'no'}")
    print()


def main() -> None:
    print("Phlogiston retrospective-failure scaffold")
    print("=========================================")
    print("Representative scenarios only; this script is a first diagnostic check, not a final historical fit.")
    print()

    print_case(
        "Scenario A: cautious open-world reconstruction",
        p_phl=0.48,
        p_mod=0.20,
        p_sys=0.12,
        u=0.20,
        ell_phl=0.68,
        ell_mod=0.60,
        ell_sys=0.35,
    )

    print_case(
        "Scenario B: higher-confidence phlogiston reconstruction",
        p_phl=0.58,
        p_mod=0.16,
        p_sys=0.10,
        u=0.16,
        ell_phl=0.74,
        ell_mod=0.56,
        ell_sys=0.30,
    )

    print("Interpretation")
    print("--------------")
    print("This is the first lambda-bayes case where the later winning theory plausibly sits in H_c.")
    print("The current scaffold already shows that the verdict can flip between fragile and robust")
    print("depending on how much open-world caution and framework confidence we assign.")
    print("That makes phlogiston a good diagnostic retrospective-failure case for the project.")


if __name__ == "__main__":
    main()
