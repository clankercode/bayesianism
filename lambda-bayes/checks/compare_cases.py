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
    print("Mercury, Eddington, and Galaxy comparison")
    print("=========================================")
    print("Representative points only; see case-specific scripts for bands, sourced boxes, and exploratory variants.")
    print()

    print_case(
        "Mercury: Envelope B representative point",
        target_mass=0.3960,
        conceived_mass=0.5480,
        catch_all_mass=0.10,
        note="Late-1915 tightened GR-led transition baseline favorite",
    )

    print_case(
        "Eddington: Envelope A source-constrained point",
        target_mass=0.08264256,
        conceived_mass=0.10217536,
        catch_all_mass=0.12,
        note="Cautious acceptance with explicit systematics still heavy",
    )

    print_case(
        "Eddington: Envelope B source-constrained point",
        target_mass=0.1044576,
        conceived_mass=0.11358656,
        catch_all_mass=0.11,
        note="Accepted reduction trusted, but not treated as overwhelming",
    )

    print("Galaxy rotation: representative longitudinal baseline")
    print("  note: sourced stage structure with one prior state plus catch-all")
    print("  stage0: H_STD=0.6500, H_SYS=0.2000, H_c=0.1500")
    print("  final:  H_DM=0.4629, H_MG=0.0800, H_SYS=0.2194, H_c=0.1188")
    print("  sourced box final_H_DM range = [0.3328, 0.6562]")
    print("  sourced box final_H_MG range = [0.0067, 0.1133]")
    print("  sourced box acceptable dm_split = [0.3333, 0.6961]")
    print("  sourced steelman derived dm_split = [0.2770, 0.6293]")
    print("  result: end-to-end trace is stable and the steelmanned split model overlaps the acceptable range")
    print()

    print("Summary")
    print("-------")
    print("Mercury representative baseline is robust above 0.5.")
    print("Both current Eddington source-constrained representative scenarios are non-robust above 0.5.")
    print("Galaxy rotation is dynamically tractable from pre-anomaly background to later explicit competition.")
    print("The structural differences are:")
    print("  Mercury: open-world alternatives dominate the pressure.")
    print("  Eddington: explicit systematics dominate the pressure.")
    print("  Galaxy rotation: the main question is whether a historically evolved catch-all can")
    print("  feed later explicit dark-matter and modified-gravity buckets without inconsistency.")


if __name__ == "__main__":
    main()
