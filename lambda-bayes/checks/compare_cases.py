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
    target_mass: float,
    conceived_mass: float,
    catch_all_mass: float,
    note: str,
) -> None:
    threshold = robust_threshold_half(target_mass, conceived_mass)
    worst, best = posterior_interval(target_mass, conceived_mass, catch_all_mass)
    q_threshold = threshold / catch_all_mass

    print(name)
    print(f"  note: {note}")
    print(f"  ell_target * p_target = {target_mass:.7f}")
    print(f"  D = {conceived_mass:.7f}")
    print(f"  posterior interval = ({worst:.7f}, {best:.7f})")
    print(f"  u-threshold at 0.5 = {threshold:.7f}")
    print(f"  q-threshold at 0.5 = {q_threshold:.7f}")
    print(f"  robust above 0.5 with this u? {'yes' if worst > 0.5 else 'no'}")
    print()


def main() -> None:
    print("Mercury vs Eddington comparison")
    print("===============================")
    print("Representative points only; see case-specific scripts for bands and exploratory variants.")
    print()

    print_case(
        "Mercury: Envelope B representative point",
        target_mass=0.3762,
        conceived_mass=0.5272,
        catch_all_mass=0.12,
        note="Late-1915 GR-led transition baseline favorite",
    )

    print_case(
        "Eddington: Envelope A exploratory point",
        target_mass=0.0980,
        conceived_mass=0.12918125,
        catch_all_mass=0.13,
        note="Systematics-heavy acceptance",
    )

    print_case(
        "Eddington: Envelope B exploratory point",
        target_mass=0.1230528,
        conceived_mass=0.1391744,
        catch_all_mass=0.12,
        note="Greater trust in accepted reduction",
    )

    print("Summary")
    print("-------")
    print("Mercury representative baseline is robust above 0.5.")
    print("Both current Eddington representative scenarios are non-robust above 0.5.")
    print("The structural difference is that Mercury's pressure comes mainly from open-world alternatives,")
    print("whereas Eddington's pressure comes heavily from an explicit systematics bucket.")


if __name__ == "__main__":
    main()
