#!/usr/bin/env python3

"""Numerical check for the branch-B toy expansion model."""

from __future__ import annotations


def refined_update(
    p_m1: float,
    p_m2: float,
    p_c: float,
    alpha: float,
    delta: float,
) -> dict[str, float]:
    p_e = alpha * p_c
    p_r = (1.0 - alpha) * p_c

    weights = {
        "M1": p_m1 * delta,
        "M2": p_m2 * delta,
        "E": p_e,
        "R": p_r * delta,
    }
    z = sum(weights.values())
    return {key: value / z for key, value in weights.items()}


def main() -> None:
    p_m1 = 0.35
    p_m2 = 0.25
    p_c = 0.40
    alpha = 0.50

    print("Base posterior after cough evidence c")
    print(f"  M1={p_m1:.3f}, M2={p_m2:.3f}, C={p_c:.3f}")
    print()
    print("Refine C into E + R with alpha = 0.5")
    print(f"  E={alpha * p_c:.3f}, R={(1.0 - alpha) * p_c:.3f}")
    print()
    print("Update on new environmental evidence h with:")
    print("  P(h|E)=1, P(h|M1)=P(h|M2)=P(h|R)=delta")
    print()
    print("delta      P(M1|c,h)  P(M2|c,h)  P(E|c,h)   old-mass")

    for delta in [1e-1, 5e-2, 1e-2, 1e-3, 1e-4, 1e-6]:
        post = refined_update(p_m1, p_m2, p_c, alpha, delta)
        old_mass = post["M1"] + post["M2"]
        print(
            f"{delta:<10.1e}"
            f"{post['M1']:>11.6f}"
            f"{post['M2']:>12.6f}"
            f"{post['E']:>11.6f}"
            f"{old_mass:>11.6f}"
        )


if __name__ == "__main__":
    main()
