#!/usr/bin/env python3
"""
Demo 2: individuation opacity under logical equivalence.

Illustrates Section 6 ("Evidence Individuation as Logical Omniscience Failure")
by generating logically equivalent Boolean formulas, verifying their equivalence
with a self-contained SAT solver, and then comparing posterior updates for an
agent who recognizes the equivalence against a naive agent who double-counts the
same evidence under two opaque descriptions.
"""

from __future__ import annotations

import time
from collections import Counter
from dataclasses import dataclass
from pathlib import Path

import matplotlib

matplotlib.use("Agg")

import matplotlib.pyplot as plt
import numpy as np


OUTPUT_DIR = Path(__file__).resolve().parent / "plots"
OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

VARIABLE_COUNTS = [5, 10, 15, 20, 25]
TRIALS_PER_SIZE = 2
MONTE_CARLO_SAMPLES = 30_000

STYLE = {
    "figure.figsize": (9.4, 5.8),
    "font.family": "serif",
    "font.serif": ["STIX Two Text", "Times New Roman", "DejaVu Serif", "STIXGeneral"],
    "mathtext.fontset": "stix",
    "axes.grid": False,
    "axes.spines.top": False,
    "axes.spines.right": False,
    "axes.titlesize": 15,
    "axes.labelsize": 12,
    "font.size": 11,
    "legend.fontsize": 10,
    "xtick.labelsize": 10,
    "ytick.labelsize": 10,
    "lines.linewidth": 2.2,
    "savefig.dpi": 300,
    "savefig.bbox": "tight",
}


@dataclass(frozen=True)
class Expr:
    """Simple Boolean-expression AST for the SAT and evidence demos."""

    op: str
    args: tuple[object, ...]


def Var(index: int) -> Expr:
    return Expr("var", (index,))


def Not(expr: Expr) -> Expr:
    return Expr("not", (expr,))


def And(left: Expr, right: Expr) -> Expr:
    return Expr("and", (left, right))


def Or(left: Expr, right: Expr) -> Expr:
    return Expr("or", (left, right))


def setup_style() -> None:
    plt.rcParams.update(STYLE)


def save_figure(fig: plt.Figure, stem: str) -> None:
    fig.savefig(OUTPUT_DIR / f"{stem}.png", dpi=300)
    fig.savefig(OUTPUT_DIR / f"{stem}.pdf")


def expr_size(expr: Expr) -> int:
    """Return the number of AST nodes in an expression."""

    if expr.op == "var":
        return 1
    if expr.op == "not":
        return 1 + expr_size(expr.args[0])
    return 1 + expr_size(expr.args[0]) + expr_size(expr.args[1])


def random_literal(num_vars: int, rng: np.random.Generator) -> Expr:
    """Sample a literal for formula construction."""

    literal = Var(int(rng.integers(0, num_vars)))
    return Not(literal) if rng.random() < 0.35 else literal


def generate_base_formula(
    num_vars: int,
    rng: np.random.Generator,
    depth: int = 0,
    max_depth: int | None = None,
) -> Expr:
    """Generate a random balanced Boolean formula."""

    if max_depth is None:
        max_depth = max(3, min(6, num_vars // 4 + 2))

    if depth >= max_depth or (depth >= 2 and rng.random() < 0.28):
        return random_literal(num_vars, rng)

    left = generate_base_formula(num_vars, rng, depth + 1, max_depth)
    right = generate_base_formula(num_vars, rng, depth + 1, max_depth)
    return And(left, right) if rng.random() < 0.5 else Or(left, right)


def inflate_equivalent(expr: Expr, num_vars: int, rng: np.random.Generator, budget: int) -> Expr:
    """Create a larger equivalent formula using standard logical rewrites.

    Supports Section 6 by simulating the sort of syntactic opacity that makes
    evidence individuation hard for bounded agents: the content stays fixed,
    but the representation gets more complex via double negation, De Morgan,
    and distribution against tautologies/contradictions.
    """

    transformed = expr

    for _ in range(budget):
        mode = rng.choice(["double-negation", "demorgan", "distribution-left", "distribution-right"])
        alpha = random_literal(num_vars, rng)

        if mode == "double-negation":
            transformed = Not(Not(transformed))
        elif mode == "demorgan":
            if transformed.op == "and":
                left, right = transformed.args
                transformed = Not(Or(Not(left), Not(right)))
            elif transformed.op == "or":
                left, right = transformed.args
                transformed = Not(And(Not(left), Not(right)))
            else:
                transformed = Not(Not(transformed))
        elif mode == "distribution-left":
            transformed = And(Or(transformed, alpha), Or(transformed, Not(alpha)))
        else:
            transformed = Or(And(transformed, alpha), And(transformed, Not(alpha)))

    return transformed


def evaluate_expr_vectorized(expr: Expr, samples: np.ndarray) -> np.ndarray:
    """Evaluate a Boolean formula on many assignments at once."""

    if expr.op == "var":
        return samples[:, int(expr.args[0])]
    if expr.op == "not":
        return ~evaluate_expr_vectorized(expr.args[0], samples)
    if expr.op == "and":
        return evaluate_expr_vectorized(expr.args[0], samples) & evaluate_expr_vectorized(expr.args[1], samples)
    return evaluate_expr_vectorized(expr.args[0], samples) | evaluate_expr_vectorized(expr.args[1], samples)


def monte_carlo_truth_probability(
    expr: Expr,
    bernoulli_probs: np.ndarray,
    sample_count: int,
    rng: np.random.Generator,
) -> float:
    """Estimate P(expr is true) under an i.i.d. Bernoulli product measure."""

    samples = rng.random((sample_count, len(bernoulli_probs))) < bernoulli_probs
    return float(evaluate_expr_vectorized(expr, samples).mean())


def bayes_update(prior_h: float, likelihood_h: float, likelihood_not_h: float) -> float:
    """Standard one-shot Bayesian update."""

    numerator = prior_h * likelihood_h
    denominator = numerator + (1.0 - prior_h) * likelihood_not_h
    return numerator / denominator


def choose_informative_formula(num_vars: int, seed: int) -> tuple[Expr, np.ndarray, np.ndarray]:
    """Search for a formula whose truth is neither trivial nor negligible."""

    rng = np.random.default_rng(seed)
    probs_h = rng.uniform(0.56, 0.78, size=num_vars)
    probs_not_h = rng.uniform(0.22, 0.44, size=num_vars)

    for attempt in range(60):
        candidate = generate_base_formula(num_vars=num_vars, rng=rng)
        check_rng = np.random.default_rng(seed + 1_000 + attempt)
        p_h = monte_carlo_truth_probability(candidate, probs_h, 8_000, check_rng)
        p_not_h = monte_carlo_truth_probability(candidate, probs_not_h, 8_000, check_rng)
        likelihood_ratio = p_h / max(p_not_h, 1e-6)

        if 0.10 < p_h < 0.90 and 0.05 < p_not_h < 0.80 and 1.4 < likelihood_ratio < 5.5:
            return candidate, probs_h, probs_not_h

    raise RuntimeError(f"Could not find an informative formula for {num_vars} variables.")


def to_cnf_tseitin(expr: Expr, num_vars: int) -> tuple[list[tuple[int, ...]], int]:
    """Convert a Boolean formula to CNF with Tseitin variables."""

    clauses: list[tuple[int, ...]] = []
    next_var = num_vars + 1
    memo: dict[Expr, int] = {}

    def encode(node: Expr) -> int:
        nonlocal next_var

        if node in memo:
            return memo[node]

        if node.op == "var":
            memo[node] = int(node.args[0]) + 1
            return memo[node]

        if node.op == "not":
            child = encode(node.args[0])
            label = next_var
            next_var += 1
            clauses.append((-label, -child))
            clauses.append((label, child))
            memo[node] = label
            return label

        left = encode(node.args[0])
        right = encode(node.args[1])
        label = next_var
        next_var += 1

        if node.op == "and":
            clauses.append((-label, left))
            clauses.append((-label, right))
            clauses.append((label, -left, -right))
        else:
            clauses.append((label, -left))
            clauses.append((label, -right))
            clauses.append((-label, left, right))

        memo[node] = label
        return label

    root = encode(expr)
    clauses.append((root,))
    return clauses, next_var - 1


def simplify_clauses(clauses: list[tuple[int, ...]], literal: int) -> list[tuple[int, ...]] | None:
    """Apply a literal assignment to a CNF formula."""

    simplified: list[tuple[int, ...]] = []

    for clause in clauses:
        if literal in clause:
            continue
        if -literal in clause:
            reduced = tuple(entry for entry in clause if entry != -literal)
            if not reduced:
                return None
            simplified.append(reduced)
        else:
            simplified.append(clause)

    return simplified


def dpll_sat(clauses: list[tuple[int, ...]]) -> bool:
    """A small self-contained SAT solver with unit propagation."""

    while True:
        if not clauses:
            return True
        if any(len(clause) == 0 for clause in clauses):
            return False

        unit_literals = [clause[0] for clause in clauses if len(clause) == 1]
        if unit_literals:
            for literal in unit_literals:
                clauses = simplify_clauses(clauses, literal)
                if clauses is None:
                    return False
            continue

        all_literals = {literal for clause in clauses for literal in clause}
        variable_counts = Counter(abs(literal) for clause in clauses for literal in clause)
        pure_literals = [
            variable if variable in all_literals else -variable
            for variable in variable_counts
            if (variable in all_literals) != (-variable in all_literals)
        ]
        if pure_literals:
            for literal in pure_literals:
                clauses = simplify_clauses(clauses, literal)
                if clauses is None:
                    return False
            continue

        break

    split_variable = max(variable_counts, key=variable_counts.get)
    true_branch = simplify_clauses(clauses, split_variable)
    if true_branch is not None and dpll_sat(true_branch):
        return True

    false_branch = simplify_clauses(clauses, -split_variable)
    if false_branch is None:
        return False
    return dpll_sat(false_branch)


def entails(left: Expr, right: Expr, num_vars: int) -> bool:
    """Check entailment by asking whether left AND NOT right is satisfiable."""

    clauses, _ = to_cnf_tseitin(And(left, Not(right)), num_vars)
    return not dpll_sat(clauses)


def verify_equivalence(phi: Expr, psi: Expr, num_vars: int) -> tuple[bool, float]:
    """Check both directions of entailment and return total solve time."""

    start = time.perf_counter()
    forward = entails(phi, psi, num_vars)
    backward = entails(psi, phi, num_vars)
    elapsed = time.perf_counter() - start
    return forward and backward, elapsed


def random_assignment_crosscheck(phi: Expr, psi: Expr, num_vars: int, seed: int) -> None:
    """Guard against accidental rewrite bugs with randomized testing."""

    rng = np.random.default_rng(seed)
    samples = rng.random((512, num_vars)) < 0.5
    phi_values = evaluate_expr_vectorized(phi, samples)
    psi_values = evaluate_expr_vectorized(psi, samples)
    if not np.array_equal(phi_values, psi_values):
        raise AssertionError("Equivalent-formula construction failed randomized cross-check.")


def run_trial(num_vars: int, seed: int) -> dict[str, float]:
    """Run one complete formula-opacity trial."""

    phi, probs_h, probs_not_h = choose_informative_formula(num_vars, seed)
    rng = np.random.default_rng(seed + 77)
    psi = inflate_equivalent(phi, num_vars=num_vars, rng=rng, budget=max(4, num_vars // 6 + 2))
    random_assignment_crosscheck(phi, psi, num_vars, seed + 3_000)

    equivalent, verification_time = verify_equivalence(phi, psi, num_vars)
    if not equivalent:
        raise AssertionError("SAT-based equivalence check unexpectedly failed.")

    measure_rng = np.random.default_rng(seed + 9_000)
    likelihood_h = monte_carlo_truth_probability(phi, probs_h, MONTE_CARLO_SAMPLES, measure_rng)
    likelihood_not_h = monte_carlo_truth_probability(phi, probs_not_h, MONTE_CARLO_SAMPLES, measure_rng)

    prior_h = 0.35
    posterior_ideal = bayes_update(prior_h, likelihood_h, likelihood_not_h)
    posterior_naive = bayes_update(prior_h, likelihood_h ** 2, likelihood_not_h ** 2)
    divergence = abs(posterior_naive - posterior_ideal)

    return {
        "num_vars": float(num_vars),
        "phi_size": float(expr_size(phi)),
        "psi_size": float(expr_size(psi)),
        "verification_time": verification_time,
        "likelihood_h": float(likelihood_h),
        "likelihood_not_h": float(likelihood_not_h),
        "posterior_ideal": float(posterior_ideal),
        "posterior_naive": float(posterior_naive),
        "divergence": float(divergence),
    }


def plot_results(results: list[dict[str, float]]) -> None:
    """Create the two-panel figure for Demo 2."""

    sizes = np.array([row["num_vars"] for row in results], dtype=float)
    verification_times = np.array([row["verification_time"] for row in results], dtype=float)
    divergences = np.array([row["divergence"] for row in results], dtype=float)

    fig, (ax_time, ax_divergence) = plt.subplots(1, 2, figsize=(11.0, 4.8))

    ax_time.plot(sizes, verification_times, color="#1f4e79", marker="o")
    ax_time.set_yscale("log")
    ax_time.set_xlabel("Formula size (variables)")
    ax_time.set_ylabel("Equivalence-check time (seconds)")
    ax_time.set_title("Logical opacity makes evidence equivalence hard to verify")
    ax_time.text(
        0.04,
        0.95,
        "SAT check: verify\n$\\varphi \\models \\psi$ and $\\psi \\models \\varphi$",
        transform=ax_time.transAxes,
        ha="left",
        va="top",
        fontsize=9.8,
        bbox={"boxstyle": "round,pad=0.35", "facecolor": "white", "edgecolor": "#b7b7b7"},
    )

    ax_divergence.plot(sizes, divergences, color="#8c2d04", marker="o")
    ax_divergence.fill_between(sizes, 0.0, divergences, color="#f1a340", alpha=0.25)
    ax_divergence.set_xlabel("Formula size (variables)")
    ax_divergence.set_ylabel(r"Posterior divergence $|P_{\mathrm{naive}} - P_{\mathrm{ideal}}|$")
    ax_divergence.set_title("Missing equivalence induces different posteriors")

    final = results[-1]
    ax_divergence.annotate(
        (
            f"{int(final['num_vars'])} variables\n"
            f"Ideal: {final['posterior_ideal']:.3f}\n"
            f"Naive: {final['posterior_naive']:.3f}"
        ),
        xy=(final["num_vars"], final["divergence"]),
        xytext=(-94, 18),
        textcoords="offset points",
        fontsize=9.7,
        bbox={"boxstyle": "round,pad=0.35", "facecolor": "white", "edgecolor": "#b7b7b7"},
        arrowprops={"arrowstyle": "->", "color": "#555555"},
    )

    for axis in (ax_time, ax_divergence):
        axis.set_xticks(sizes)

    save_figure(fig, "demo_individuation_opacity")
    plt.close(fig)


def main() -> None:
    """Run Demo 2 and print its main quantitative lessons."""

    setup_style()

    print("=" * 78)
    print("Demo 2: Individuation Opacity")
    print("Section supported: Section 6 - Evidence Individuation as Logical Omniscience Failure")
    print("=" * 78)

    aggregated_results: list[dict[str, float]] = []

    for num_vars in VARIABLE_COUNTS:
        trials = [run_trial(num_vars, seed=5_000 + 211 * num_vars + trial) for trial in range(TRIALS_PER_SIZE)]
        summary = {
            "num_vars": float(num_vars),
            "phi_size": float(np.mean([trial["phi_size"] for trial in trials])),
            "psi_size": float(np.mean([trial["psi_size"] for trial in trials])),
            "verification_time": float(np.mean([trial["verification_time"] for trial in trials])),
            "likelihood_h": float(np.mean([trial["likelihood_h"] for trial in trials])),
            "likelihood_not_h": float(np.mean([trial["likelihood_not_h"] for trial in trials])),
            "posterior_ideal": float(np.mean([trial["posterior_ideal"] for trial in trials])),
            "posterior_naive": float(np.mean([trial["posterior_naive"] for trial in trials])),
            "divergence": float(np.mean([trial["divergence"] for trial in trials])),
        }
        aggregated_results.append(summary)

        print(
            f"vars={num_vars:2d}  phi_size~{summary['phi_size']:.0f}  psi_size~{summary['psi_size']:.0f}  "
            f"verify={summary['verification_time']:.4f}s  "
            f"P(E|H)~{summary['likelihood_h']:.3f}  P(E|~H)~{summary['likelihood_not_h']:.3f}  "
            f"ideal={summary['posterior_ideal']:.3f}  naive={summary['posterior_naive']:.3f}"
        )

    plot_results(aggregated_results)

    slowest = max(aggregated_results, key=lambda row: row["verification_time"])
    largest_divergence = max(aggregated_results, key=lambda row: row["divergence"])

    print()
    print("Key results:")
    print(
        f"  The SAT-based equivalence check reached {slowest['verification_time']:.4f}s by "
        f"{int(slowest['num_vars'])} variables as formula opacity increased."
    )
    print(
        f"  The largest posterior gap from missing an equivalence was {largest_divergence['divergence']:.3f}, "
        f"between ideal posterior {largest_divergence['posterior_ideal']:.3f} and naive posterior "
        f"{largest_divergence['posterior_naive']:.3f}."
    )
    print("  The content is unchanged; only the agent's failure to recognize equivalence changes the update.")
    print(f"Plots saved to: {OUTPUT_DIR}")


if __name__ == "__main__":
    main()
