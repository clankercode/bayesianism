#!/usr/bin/env python3

"""Numerical check for the branch-D overlapping residual embedding note."""

from __future__ import annotations


def posterior_x(x: float, delta: float) -> float:
    return x / (x + delta * (1.0 - x))


def main() -> None:
    delta_values = [1e-1, 5e-2, 1e-2]
    embeddings = {
        "A": 0.10,
        "B": 0.02,
    }

    print("Two global embeddings with identical local posteriors")
    print("  Embedding A: X = 0.10")
    print("  Embedding B: X = 0.02")
    print()
    print("Posterior of X after evidence h with P(h|X)=1, P(h|others)=delta")
    print()
    print("delta      P_A(X|h)   P_B(X|h)")
    for delta in delta_values:
        pa = posterior_x(embeddings["A"], delta)
        pb = posterior_x(embeddings["B"], delta)
        print(f"{delta:<10.2e}{pa:>11.6f}{pb:>12.6f}")


if __name__ == "__main__":
    main()
