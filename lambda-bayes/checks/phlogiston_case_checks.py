#!/usr/bin/env python3

from __future__ import annotations

from itertools import product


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


def frange(start: float, stop: float, step: float) -> list[float]:
    values: list[float] = []
    current = start
    while current <= stop + 1e-9:
        values.append(round(current, 10))
        current += step
    return values


def scan_envelope(
    *,
    p_phl_range: tuple[float, float],
    p_mod_range: tuple[float, float],
    u_range: tuple[float, float],
    p_sys_range: tuple[float, float],
    ell_phl_range: tuple[float, float],
    ell_mod_range: tuple[float, float],
    ell_sys_range: tuple[float, float],
    prior_step: float = 0.02,
    ell_step: float = 0.02,
) -> dict[str, float]:
    prior_points = {
        "p_phl": frange(*p_phl_range, prior_step),
        "p_mod": frange(*p_mod_range, prior_step),
        "u": frange(*u_range, prior_step),
    }
    ell_points = {
        "ell_phl": frange(*ell_phl_range, ell_step),
        "ell_mod": frange(*ell_mod_range, ell_step),
        "ell_sys": frange(*ell_sys_range, ell_step),
    }

    posterior_low_min = float("inf")
    posterior_high_max = float("-inf")
    threshold_min = float("inf")
    threshold_max = float("-inf")
    q_threshold_min = float("inf")
    q_threshold_max = float("-inf")
    feasible = 0

    for p_phl, p_mod, u in product(
        prior_points["p_phl"], prior_points["p_mod"], prior_points["u"]
    ):
        p_sys = round(1.0 - p_phl - p_mod - u, 10)
        if p_sys < p_sys_range[0] - 1e-9 or p_sys > p_sys_range[1] + 1e-9:
            continue
        if p_sys <= 0:
            continue

        for ell_phl, ell_mod, ell_sys in product(
            ell_points["ell_phl"], ell_points["ell_mod"], ell_points["ell_sys"]
        ):
            target_mass = ell_phl * p_phl
            conceived_mass = target_mass + ell_mod * p_mod + ell_sys * p_sys
            threshold = robust_threshold_half(target_mass, conceived_mass)
            worst, best = posterior_interval(target_mass, conceived_mass, u)
            q_threshold = threshold / u

            posterior_low_min = min(posterior_low_min, worst)
            posterior_high_max = max(posterior_high_max, best)
            threshold_min = min(threshold_min, threshold)
            threshold_max = max(threshold_max, threshold)
            q_threshold_min = min(q_threshold_min, q_threshold)
            q_threshold_max = max(q_threshold_max, q_threshold)
            feasible += 1

    if feasible == 0:
        raise ValueError("no feasible envelope points found")

    return {
        "posterior_low_min": posterior_low_min,
        "posterior_high_max": posterior_high_max,
        "threshold_min": threshold_min,
        "threshold_max": threshold_max,
        "q_threshold_min": q_threshold_min,
        "q_threshold_max": q_threshold_max,
        "feasible": float(feasible),
    }


def print_envelope(name: str, *, result: dict[str, float], u_range: tuple[float, float]) -> None:
    print(name)
    print(f"  u in ({u_range[0]:.7f}, {u_range[1]:.7f})")
    print(
        "  u-threshold band at 0.5 = "
        f"({result['threshold_min']:.7f}, {result['threshold_max']:.7f})"
    )
    print(
        "  q-threshold band at 0.5 = "
        f"({result['q_threshold_min']:.7f}, {result['q_threshold_max']:.7f})"
    )
    print(
        "  posterior interval band for H_PHL = "
        f"({result['posterior_low_min']:.7f}, {result['posterior_high_max']:.7f})"
    )
    print(f"  feasible grid points = {int(result['feasible'])}")
    print()


def main() -> None:
    print("Phlogiston retrospective-failure scaffold")
    print("=========================================")
    print("Representative scenarios plus first constrained-envelope scans.")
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

    envelope_a = scan_envelope(
        p_phl_range=(0.42, 0.50),
        p_mod_range=(0.18, 0.24),
        u_range=(0.18, 0.24),
        p_sys_range=(0.08, 0.16),
        ell_phl_range=(0.64, 0.70),
        ell_mod_range=(0.56, 0.62),
        ell_sys_range=(0.28, 0.38),
    )
    print_envelope(
        "Envelope A: cautious strict-1773 slice",
        result=envelope_a,
        u_range=(0.18, 0.24),
    )

    envelope_b = scan_envelope(
        p_phl_range=(0.52, 0.62),
        p_mod_range=(0.14, 0.20),
        u_range=(0.12, 0.18),
        p_sys_range=(0.08, 0.14),
        ell_phl_range=(0.70, 0.76),
        ell_mod_range=(0.52, 0.58),
        ell_sys_range=(0.24, 0.34),
    )
    print_envelope(
        "Envelope B: framework-confident 1772-to-early-1774 slice",
        result=envelope_b,
        u_range=(0.12, 0.18),
    )

    print("Interpretation")
    print("--------------")
    print("This is the first lambda-bayes case where the later winning theory plausibly sits in H_c.")
    print("The current constrained-envelope pass still spans both sides.")
    print("The stricter 1773 envelope remains much more fragile, while the broader framework-confident")
    print("window can make phlogiston confirmation look robust.")
    print("That keeps phlogiston useful as a source-constrained truth-in-the-catch-all diagnostic.")


if __name__ == "__main__":
    main()
