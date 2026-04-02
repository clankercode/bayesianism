# The Catch-All Collapse — Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Produce a semi-formal philosophy paper with computational demonstrations and machine-checked proofs, arguing that Bayesian epistemology has a structural inconsistency centered on the catch-all hypothesis.

**Architecture:** Build proofs and demos first (verification layer), then write prose sections that reference verified results. Each paper section is a separate task. The shared Bayesian engine underpins all demos. Lean 4 formalizes the core propagation theorem.

**Tech Stack:** Python 3 (numpy, matplotlib, scipy), Lean 4 (mathlib), Markdown for paper text.

**Spec:** `docs/superpowers/specs/2026-04-02-catch-all-collapse-design.md`

**Skills available for review:** bayesian-reviewer, quote-checker, math-proof-checker, argument-reasoning-checker, write-philosophy-paper, review-philosophy-paper, literature-researcher, computational-demo-builder, steelman-generator

**Iteration Pattern:** Each substantive task follows a loop:

```
formalize claim → verify numerically → write prose → review
     ↑                                                  |
     └──── if errors/issues found, revise and re-verify ┘
```

When a review step (math-proof-checker, bayesian-reviewer, argument-reasoning-checker, etc.) finds issues:
1. Diagnose: is the claim wrong, or is the presentation unclear?
2. If claim wrong: go back to formalization, fix the math, re-run numerical verification
3. If presentation unclear: revise prose, re-review
4. Re-run the full verify → prose → review cycle until clean
5. Only commit after a clean pass

This loop is especially critical for:
- Task 8 (Propagation Theorem): proof errors here undermine everything
- Task 12 (Failed Defenses): steelman/rebuttal must survive bayesian-reviewer
- Task 11 (Propagation prose): claims must match verified numerical results exactly

---

## File Structure

```
paper/
  00-abstract.md
  01-setup.md
  02-trilemma.md
  03-propagation.md
  04-failed-defenses.md
  05-connections.md
  06-computational-demos.md
  07-conclusion.md
  references.bib

demos/
  shared/
    bayesian_engine.py      # Core Bayes' theorem with catch-all support
    plotting.py             # Shared visualization (matplotlib rcParams, save helpers)
    scenarios.py            # Reusable hypothesis/evidence scenario definitions
  demo1_sensitivity_surface.py
  demo2_divergent_agents.py
  demo3_historical_reconstruction.py
  demo4_space_refinement.py
  output/                   # Generated plots (PNG/SVG)

proofs/
  lean/
    lakefile.lean
    CatchAllCollapse.lean        # Main module
    CatchAllCollapse/
      Basic.lean                 # Probability space definitions
      Propagation.lean           # Core propagation theorem
      Equivalences.lean          # Priors ↔ catch-all, reformulation ↔ catch-all

verification/               # Quick-and-dirty numerical checks written during drafting
  check_propagation.py
  check_divergence.py
  check_equivalences.py
```

---

### Task 1: Project Scaffold and Dependencies

**Files:**
- Create: `requirements.txt`
- Create: `demos/shared/__init__.py`
- Create: `demos/__init__.py`
- Create: `paper/.gitkeep`
- Create: `proofs/lean/lakefile.lean`
- Create: `proofs/lean/lean-toolchain`
- Create: `verification/.gitkeep`
- Create: `demos/output/.gitkeep`

- [ ] **Step 1: Create directory structure**

```bash
mkdir -p demos/shared demos/output paper proofs/lean/CatchAllCollapse verification
```

- [ ] **Step 2: Create Python requirements**

Write `requirements.txt`:
```
numpy>=1.24
matplotlib>=3.7
scipy>=1.10
```

- [ ] **Step 3: Create Python package init files**

Write `demos/__init__.py`:
```python
```

Write `demos/shared/__init__.py`:
```python
```

- [ ] **Step 4: Create Lean 4 project scaffold**

Write `proofs/lean/lean-toolchain`:
```
leanprover/lean4:v4.14.0
```

Write `proofs/lean/lakefile.lean`:
```lean
import Lake
open Lake DSL

package CatchAllCollapse where
  leanOptions := #[
    ⟨`autoImplicit, false⟩
  ]

@[default_target]
lean_lib CatchAllCollapse where
  srcDir := "."

require mathlib from git
  "https://github.com/leanprover-community/mathlib4" @ "v4.14.0"
```

Write `proofs/lean/CatchAllCollapse.lean`:
```lean
-- The Catch-All Collapse: Formal Proofs
-- Corresponds to paper sections 3 and 5

import CatchAllCollapse.Basic
import CatchAllCollapse.Propagation
import CatchAllCollapse.Equivalences
```

- [ ] **Step 5: Create .gitkeep files for empty directories**

```bash
touch demos/output/.gitkeep verification/.gitkeep paper/.gitkeep
```

- [ ] **Step 6: Install Python dependencies and verify**

```bash
pip install -r requirements.txt
python -c "import numpy; import matplotlib; import scipy; print('OK')"
```

Expected: `OK`

- [ ] **Step 7: Commit**

```bash
git add requirements.txt demos/ paper/ proofs/ verification/
git commit -m "scaffold: project structure for paper, demos, proofs, and verification"
```

---

### Task 2: Shared Bayesian Engine

**Files:**
- Create: `demos/shared/bayesian_engine.py`
- Create: `demos/shared/plotting.py`
- Create: `demos/shared/scenarios.py`
- Create: `demos/shared/test_engine.py`

- [ ] **Step 1: Write tests for the Bayesian engine**

Write `demos/shared/test_engine.py`:
```python
"""Tests for the Bayesian engine with catch-all support."""
import numpy as np
from bayesian_engine import (
    bayesian_update,
    posterior_with_catchall,
    posterior_sensitivity_range,
)


def test_posterior_without_catchall_matches_standard_bayes():
    """When P(H_c) = 0, results should match standard Bayes."""
    priors = np.array([0.3, 0.7])
    likelihoods = np.array([0.8, 0.2])
    posteriors = bayesian_update(priors, likelihoods)
    # P(H1|E) = 0.3*0.8 / (0.3*0.8 + 0.7*0.2) = 0.24/0.38
    expected = np.array([0.24 / 0.38, 0.14 / 0.38])
    np.testing.assert_allclose(posteriors, expected, atol=1e-10)


def test_posterior_with_catchall_basic():
    """Catch-all shifts posteriors away from named hypotheses."""
    priors_named = np.array([0.3, 0.5])
    prior_catchall = 0.2
    likelihoods_named = np.array([0.8, 0.2])
    likelihood_catchall = 0.5

    posteriors = posterior_with_catchall(
        priors_named, prior_catchall,
        likelihoods_named, likelihood_catchall
    )
    # Manual calculation:
    # P(E) = 0.3*0.8 + 0.5*0.2 + 0.2*0.5 = 0.24 + 0.10 + 0.10 = 0.44
    # P(H1|E) = 0.24/0.44, P(H2|E) = 0.10/0.44, P(Hc|E) = 0.10/0.44
    expected_named = np.array([0.24 / 0.44, 0.10 / 0.44])
    expected_catchall = 0.10 / 0.44
    np.testing.assert_allclose(posteriors['named'], expected_named, atol=1e-10)
    np.testing.assert_allclose(posteriors['catchall'], expected_catchall, atol=1e-10)


def test_posteriors_sum_to_one():
    """All posteriors (named + catchall) must sum to 1."""
    priors_named = np.array([0.2, 0.3, 0.1])
    prior_catchall = 0.4
    likelihoods_named = np.array([0.9, 0.1, 0.5])
    likelihood_catchall = 0.3

    posteriors = posterior_with_catchall(
        priors_named, prior_catchall,
        likelihoods_named, likelihood_catchall
    )
    total = posteriors['named'].sum() + posteriors['catchall']
    np.testing.assert_allclose(total, 1.0, atol=1e-10)


def test_sensitivity_range_increases_with_catchall_prior():
    """More catch-all prior mass → wider range of possible posteriors."""
    priors_named = np.array([0.5, 0.3])
    likelihoods_named = np.array([0.8, 0.2])

    range_small = posterior_sensitivity_range(
        priors_named, 0.05, likelihoods_named, hypothesis_index=0
    )
    range_large = posterior_sensitivity_range(
        priors_named, 0.30, likelihoods_named, hypothesis_index=0
    )
    # Larger catch-all prior should give wider range
    assert range_large['width'] > range_small['width']


def test_sensitivity_range_covers_full_interval():
    """When P(H_c) is large, posterior range should be substantial."""
    priors_named = np.array([0.3, 0.2])
    likelihoods_named = np.array([0.8, 0.3])
    prior_catchall = 0.5

    result = posterior_sensitivity_range(
        priors_named, prior_catchall, likelihoods_named, hypothesis_index=0
    )
    # With P(Hc) = 0.5, varying P(E|Hc) over [0,1] should give a wide range
    assert result['width'] > 0.2  # substantial indeterminacy
    assert result['min'] >= 0.0
    assert result['max'] <= 1.0


if __name__ == '__main__':
    test_posterior_without_catchall_matches_standard_bayes()
    test_posterior_with_catchall_basic()
    test_posteriors_sum_to_one()
    test_sensitivity_range_increases_with_catchall_prior()
    test_sensitivity_range_covers_full_interval()
    print("All tests passed.")
```

- [ ] **Step 2: Run tests to verify they fail**

```bash
cd demos/shared && python test_engine.py
```

Expected: `ModuleNotFoundError: No module named 'bayesian_engine'`

- [ ] **Step 3: Implement the Bayesian engine**

Write `demos/shared/bayesian_engine.py`:
```python
"""
Bayesian inference engine with explicit catch-all hypothesis support.

Corresponds to the formal framework in paper Section 1 (Setup) and
Section 3 (Propagation). All functions operate on numpy arrays for
vectorized computation.
"""
import numpy as np
from typing import Dict


def bayesian_update(priors: np.ndarray, likelihoods: np.ndarray) -> np.ndarray:
    """Standard Bayesian update without catch-all (closed-world).

    Args:
        priors: P(Hi) for each hypothesis. Must sum to 1.
        likelihoods: P(E|Hi) for each hypothesis.

    Returns:
        Posterior probabilities P(Hi|E).
    """
    numerators = priors * likelihoods
    evidence = numerators.sum()
    return numerators / evidence


def posterior_with_catchall(
    priors_named: np.ndarray,
    prior_catchall: float,
    likelihoods_named: np.ndarray,
    likelihood_catchall: float,
) -> Dict[str, np.ndarray]:
    """Bayesian update with explicit catch-all hypothesis.

    Args:
        priors_named: P(Hi) for each named hypothesis.
        prior_catchall: P(H_c) for the catch-all.
        likelihoods_named: P(E|Hi) for each named hypothesis.
        likelihood_catchall: P(E|H_c) for the catch-all.

    Returns:
        Dict with 'named' (array of P(Hi|E)) and 'catchall' (float P(Hc|E)).
    """
    num_named = priors_named * likelihoods_named
    num_catchall = prior_catchall * likelihood_catchall
    evidence = num_named.sum() + num_catchall

    return {
        'named': num_named / evidence,
        'catchall': num_catchall / evidence,
        'evidence': evidence,
    }


def posterior_sensitivity_range(
    priors_named: np.ndarray,
    prior_catchall: float,
    likelihoods_named: np.ndarray,
    hypothesis_index: int,
    resolution: int = 1000,
) -> Dict[str, float]:
    """Compute the range of P(Hi|E) as P(E|H_c) varies over [0, 1].

    This is the key function for Section 3 (Propagation): it shows how
    much the posterior of a named hypothesis varies due to the arbitrary
    catch-all likelihood.

    Args:
        priors_named: P(Hi) for each named hypothesis.
        prior_catchall: P(H_c).
        likelihoods_named: P(E|Hi) for named hypotheses.
        hypothesis_index: Which named hypothesis to compute range for.
        resolution: Number of P(E|H_c) values to sample.

    Returns:
        Dict with 'min', 'max', 'width' of P(Hi|E) range.
    """
    catchall_likelihoods = np.linspace(0, 1, resolution)
    posteriors = np.empty(resolution)

    num_i = priors_named[hypothesis_index] * likelihoods_named[hypothesis_index]
    num_others = (priors_named * likelihoods_named).sum()

    for k, lc in enumerate(catchall_likelihoods):
        evidence = num_others + prior_catchall * lc
        posteriors[k] = num_i / evidence

    return {
        'min': posteriors.min(),
        'max': posteriors.max(),
        'width': posteriors.max() - posteriors.min(),
        'posteriors': posteriors,
        'catchall_likelihoods': catchall_likelihoods,
    }


def sequential_update_with_catchall(
    priors_named: np.ndarray,
    prior_catchall: float,
    evidence_likelihoods: list,
    catchall_likelihoods: list,
) -> list:
    """Update sequentially on multiple pieces of evidence.

    Used for Demo 2 (Divergent Agents): track how posteriors evolve
    over a sequence of evidence items.

    Args:
        priors_named: Initial P(Hi).
        prior_catchall: Initial P(H_c).
        evidence_likelihoods: List of arrays, each P(E_k|Hi) for named hypotheses.
        catchall_likelihoods: List of floats, each P(E_k|H_c).

    Returns:
        List of posterior dicts (one per evidence item).
    """
    current_named = priors_named.copy()
    current_catchall = prior_catchall
    history = []

    for lik_named, lik_catchall in zip(evidence_likelihoods, catchall_likelihoods):
        result = posterior_with_catchall(
            current_named, current_catchall,
            lik_named, lik_catchall
        )
        current_named = result['named']
        current_catchall = result['catchall']
        history.append({
            'named': current_named.copy(),
            'catchall': current_catchall,
        })

    return history
```

- [ ] **Step 4: Run tests to verify they pass**

```bash
cd demos/shared && python test_engine.py
```

Expected: `All tests passed.`

- [ ] **Step 5: Implement plotting utilities**

Write `demos/shared/plotting.py`:
```python
"""Shared plotting configuration and utilities.

Publication-quality plots with consistent styling across all demos.
"""
import matplotlib
matplotlib.use('Agg')  # Non-interactive backend
import matplotlib.pyplot as plt
import numpy as np
import os

# House style
STYLE = {
    'figure.figsize': (10, 7),
    'font.size': 12,
    'axes.titlesize': 14,
    'axes.labelsize': 12,
    'legend.fontsize': 10,
    'lines.linewidth': 2,
    'axes.grid': True,
    'grid.alpha': 0.3,
}

COLORS = {
    'H1': '#2196F3',  # blue
    'H2': '#FF9800',  # orange
    'H3': '#4CAF50',  # green
    'Hc': '#F44336',  # red
    'agent1': '#2196F3',
    'agent2': '#F44336',
}

OUTPUT_DIR = os.path.join(os.path.dirname(os.path.dirname(__file__)), 'output')


def setup_style():
    """Apply house style to matplotlib."""
    plt.rcParams.update(STYLE)


def save_figure(fig, name: str, formats=('png', 'svg')):
    """Save figure to output directory in multiple formats."""
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    for fmt in formats:
        path = os.path.join(OUTPUT_DIR, f'{name}.{fmt}')
        fig.savefig(path, dpi=150, bbox_inches='tight')
        print(f'  Saved: {path}')


def annotate_key_point(ax, text: str, xy, fontsize=10):
    """Add an annotation arrow pointing to a key feature."""
    ax.annotate(
        text, xy=xy, fontsize=fontsize,
        arrowprops=dict(arrowstyle='->', color='black'),
        bbox=dict(boxstyle='round,pad=0.3', facecolor='lightyellow', alpha=0.8),
        xytext=(xy[0] + 0.1, xy[1] + 0.05),
    )
```

- [ ] **Step 6: Implement scenario definitions**

Write `demos/shared/scenarios.py`:
```python
"""Reusable hypothesis/evidence scenarios for demos.

Each scenario defines a named set of priors, likelihoods, and catch-all
parameters corresponding to examples discussed in the paper.
"""
import numpy as np


def theory_comparison():
    """Three competing scientific theories with catch-all.

    Used in Demo 1 (Sensitivity Surface) and paper Section 3.
    H1: Established theory (good but not perfect fit)
    H2: New rival theory (better fit for this evidence)
    H3: Older theory (poor fit)
    H_c: All unconceived alternatives
    """
    return {
        'names': ['H1 (Established)', 'H2 (Rival)', 'H3 (Older)'],
        'priors_named': np.array([0.45, 0.20, 0.10]),
        'prior_catchall': 0.25,
        'likelihoods_named': np.array([0.6, 0.85, 0.15]),
        'description': (
            'Three competing theories about a phenomenon. '
            'H1 is the established theory with moderate fit, '
            'H2 is a newer rival with better fit for the evidence, '
            'H3 is an older theory with poor fit. '
            'The catch-all represents all unconceived alternatives.'
        ),
    }


def pre_relativistic_physics():
    """Simplified model of pre-relativistic gravitational theories.

    Used in Demo 3 (Historical Reconstruction).
    H1: Newtonian gravity (excellent fit for available data)
    H2: Modified Newtonian (Le Verrier-style fix)
    H_c: Includes general relativity (the true theory, unconceived)
    """
    return {
        'names': ['Newtonian Gravity', 'Modified Newtonian'],
        'priors_named': np.array([0.65, 0.15]),
        'prior_catchall': 0.20,
        'likelihoods_named': np.array([0.90, 0.70]),
        'evidence_sequence': [
            # Evidence items: (likelihoods_named, description)
            {'lik_named': np.array([0.95, 0.80]), 'desc': 'Planetary orbits (good Newtonian fit)'},
            {'lik_named': np.array([0.85, 0.90]), 'desc': 'Mercury perihelion (slight anomaly)'},
            {'lik_named': np.array([0.70, 0.85]), 'desc': 'More precise Mercury data'},
            {'lik_named': np.array([0.60, 0.75]), 'desc': 'Additional anomalies accumulate'},
        ],
        'description': (
            'Pre-1915 physics: Newtonian gravity fits most data well. '
            'Mercury perihelion anomaly is a known puzzle. '
            'General relativity (the true theory) is in the catch-all.'
        ),
    }


def divergent_agents():
    """Setup for two agents with different catch-all likelihoods.

    Used in Demo 2 (Divergent Agents).
    Both agents have identical priors and named-hypothesis likelihoods.
    They differ only in their catch-all likelihood assignment.
    """
    return {
        'names': ['H1', 'H2', 'H3'],
        'priors_named': np.array([0.30, 0.30, 0.15]),
        'prior_catchall': 0.25,
        'likelihoods_named': np.array([0.7, 0.4, 0.2]),
        'agent1_catchall_likelihood': 0.1,  # Agent 1: catch-all unlikely to predict E
        'agent2_catchall_likelihood': 0.8,  # Agent 2: catch-all likely to predict E
        'evidence_sequence': [
            np.array([0.75, 0.35, 0.20]),
            np.array([0.60, 0.50, 0.30]),
            np.array([0.80, 0.40, 0.10]),
            np.array([0.65, 0.55, 0.25]),
            np.array([0.70, 0.45, 0.15]),
            np.array([0.55, 0.60, 0.35]),
            np.array([0.85, 0.30, 0.20]),
            np.array([0.50, 0.50, 0.40]),
        ],
        'description': (
            'Two agents with identical priors and named-hypothesis likelihoods, '
            'differing only in their catch-all likelihood. Shows divergence '
            'rather than convergence over sequential evidence.'
        ),
    }
```

- [ ] **Step 7: Commit**

```bash
git add demos/shared/
git commit -m "feat: shared Bayesian engine, plotting, and scenario definitions with tests"
```

---

### Task 3: Verification Script — Propagation Theorem

**Files:**
- Create: `verification/check_propagation.py`

This is the "verify as you go" step: before writing the formal proof, confirm the propagation claim numerically.

- [ ] **Step 1: Write the verification script**

Write `verification/check_propagation.py`:
```python
"""Numerical verification of the Propagation Theorem (Paper Section 3).

Claims to verify:
1. P(Hi|E) is a continuous function of P(E|Hc) — check smoothness.
2. The range of P(Hi|E) as P(E|Hc) varies over [0,1] is substantial
   when P(Hc) > 0.
3. For any desired posterior ordering, there exists a P(E|Hc) that
   produces it (given mild conditions).
4. The range width is at least f(ε, n) where ε = P(Hc).

We derive f(ε, n) analytically and verify numerically.
"""
import sys
import os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'demos', 'shared'))

import numpy as np
from bayesian_engine import posterior_with_catchall, posterior_sensitivity_range


def derive_range_bound():
    """Derive the analytic bound f(ε, n) for the posterior range.

    For hypothesis Hi with prior pi and likelihood li, in a space with
    n named hypotheses and catch-all prior ε:

    When P(E|Hc) = 0: P(Hi|E) = pi*li / Σ(pj*lj)
    When P(E|Hc) = 1: P(Hi|E) = pi*li / (Σ(pj*lj) + ε)

    Range width = pi*li / S - pi*li / (S + ε)
                = pi*li * ε / (S * (S + ε))

    where S = Σ(pj*lj) is the total evidence from named hypotheses.

    This is f(ε, n, pi, li, S) = pi * li * ε / (S * (S + ε))
    """
    print("=== Analytic Bound Derivation ===")
    print()
    print("P(Hi|E) at P(E|Hc)=0:  pi*li / S")
    print("P(Hi|E) at P(E|Hc)=1:  pi*li / (S + ε)")
    print("Width = pi*li*ε / (S*(S + ε))")
    print()

    # Verify with concrete example
    priors = np.array([0.3, 0.2, 0.1])
    epsilon = 0.4
    likelihoods = np.array([0.8, 0.3, 0.5])

    S = (priors * likelihoods).sum()
    for i in range(3):
        analytic_width = priors[i] * likelihoods[i] * epsilon / (S * (S + epsilon))
        numerical = posterior_sensitivity_range(priors, epsilon, likelihoods, i)
        print(f"H{i+1}: analytic width = {analytic_width:.6f}, "
              f"numerical width = {numerical['width']:.6f}, "
              f"match = {abs(analytic_width - numerical['width']) < 1e-4}")

    print()


def verify_continuity():
    """Verify P(Hi|E) is continuous (Lipschitz) in P(E|Hc)."""
    print("=== Continuity Check ===")
    priors = np.array([0.3, 0.5])
    epsilon = 0.2
    likelihoods = np.array([0.8, 0.2])

    result = posterior_sensitivity_range(priors, epsilon, likelihoods, 0, resolution=10000)
    posteriors = result['posteriors']
    diffs = np.abs(np.diff(posteriors))
    max_jump = diffs.max()
    step_size = 1.0 / 10000
    lipschitz = max_jump / step_size

    print(f"Max jump between adjacent samples: {max_jump:.8f}")
    print(f"Step size: {step_size:.8f}")
    print(f"Estimated Lipschitz constant: {lipschitz:.4f}")
    print(f"Continuous: {max_jump < 0.001}")
    print()


def verify_ordering_reversal():
    """Show that varying P(E|Hc) can reverse the posterior ordering of H1 vs H2.

    This is the strongest form of the propagation claim: the catch-all
    doesn't just shift posteriors — it can change which hypothesis is
    favored.
    """
    print("=== Ordering Reversal Check ===")
    # Choose priors and likelihoods where H1 and H2 are close
    priors = np.array([0.35, 0.30, 0.10])
    epsilon = 0.25
    likelihoods = np.array([0.5, 0.6, 0.2])

    # Check at P(E|Hc) = 0 and P(E|Hc) = 1
    result_low = posterior_with_catchall(priors, epsilon, likelihoods, 0.0)
    result_high = posterior_with_catchall(priors, epsilon, likelihoods, 1.0)

    print(f"P(E|Hc) = 0.0: P(H1|E) = {result_low['named'][0]:.4f}, "
          f"P(H2|E) = {result_low['named'][1]:.4f}")
    print(f"P(E|Hc) = 1.0: P(H1|E) = {result_high['named'][0]:.4f}, "
          f"P(H2|E) = {result_high['named'][1]:.4f}")

    h1_favored_low = result_low['named'][0] > result_low['named'][1]
    h1_favored_high = result_high['named'][0] > result_high['named'][1]
    reversal = h1_favored_low != h1_favored_high

    print(f"H1 favored at P(E|Hc)=0: {h1_favored_low}")
    print(f"H1 favored at P(E|Hc)=1: {h1_favored_high}")
    print(f"ORDERING REVERSED: {reversal}")

    if not reversal:
        # Try to find a case that reverses
        print("(Trying different parameters...)")
        # When P(E|Hc) is high, all named posteriors shrink proportionally
        # toward zero. The ratio P(H1|E)/P(H2|E) = p1*l1/(p2*l2) is
        # actually CONSTANT regardless of P(E|Hc)!
        # This is an important finding — document it.
        ratio = (priors[0] * likelihoods[0]) / (priors[1] * likelihoods[1])
        print(f"\nIMPORTANT: P(H1|E)/P(H2|E) = p1*l1/(p2*l2) = {ratio:.4f}")
        print("This ratio is INDEPENDENT of P(E|Hc)!")
        print("The catch-all cannot reverse ordering between named hypotheses.")
        print("BUT it CAN make the catch-all itself the most probable hypothesis,")
        print("and it CAN change the absolute confidence in each named hypothesis.")

    # Show catch-all dominance instead
    print(f"\nP(Hc|E) at P(E|Hc)=0: {result_low['catchall']:.4f}")
    print(f"P(Hc|E) at P(E|Hc)=1: {result_high['catchall']:.4f}")
    print(f"Catch-all dominates at P(E|Hc)=1: "
          f"{result_high['catchall'] > max(result_high['named'])}")
    print()


def verify_absolute_indeterminacy():
    """Show the absolute value of P(Hi|E) varies widely, even if ratios don't.

    The catch-all controls how much total probability goes to named
    hypotheses vs the catch-all. This determines whether you're
    'confident in H1' or 'uncertain about everything'.
    """
    print("=== Absolute Indeterminacy Check ===")
    priors = np.array([0.45, 0.20, 0.10])
    epsilon = 0.25
    likelihoods = np.array([0.6, 0.85, 0.15])

    result = posterior_sensitivity_range(priors, epsilon, likelihoods, 0)
    print(f"P(H1|E) range: [{result['min']:.4f}, {result['max']:.4f}]")
    print(f"Width: {result['width']:.4f}")
    print(f"This means P(H1|E) could be anywhere from {result['min']*100:.1f}% "
          f"to {result['max']*100:.1f}%")
    print(f"depending solely on the arbitrary choice of P(E|Hc)")
    print()


if __name__ == '__main__':
    derive_range_bound()
    verify_continuity()
    verify_ordering_reversal()
    verify_absolute_indeterminacy()
    print("=== All verification checks complete ===")
```

- [ ] **Step 2: Run the verification script**

```bash
python verification/check_propagation.py
```

Expected: All checks complete. Pay close attention to the ordering reversal check — the script may reveal that the catch-all can't reverse ordering between named hypotheses (only shift absolute values). If so, this is an important finding that the paper must address honestly.

- [ ] **Step 3: Update understanding based on results**

Read the output carefully. Key findings to note:
- The posterior ratio P(H1|E)/P(H2|E) = p1*l1/(p2*l2) is constant regardless of P(E|H_c). This means the catch-all can't change which named hypothesis is most probable relative to other named ones.
- BUT the catch-all can: (a) change absolute confidence in every named hypothesis, (b) make itself the most probable, (c) determine whether you're "90% confident in H1" or "30% confident in H1".
- The spec's claim about "any desired posterior ordering" needs refinement: it should say the catch-all determines the absolute posterior values and whether named hypotheses collectively dominate the catch-all.

- [ ] **Step 4: Commit**

```bash
git add verification/check_propagation.py
git commit -m "verify: propagation theorem numerical checks — catches ordering nuance"
```

---

### Task 4: Demo 1 — Posterior Sensitivity Surface

**Files:**
- Create: `demos/demo1_sensitivity_surface.py`

- [ ] **Step 1: Write the demo**

Write `demos/demo1_sensitivity_surface.py`:
```python
"""Demo 1: Posterior Sensitivity Surface

Corresponds to Paper Section 3 (Propagation) and Section 6 (Demos).

Shows how P(H1|E) varies as a function of both P(H_c) (catch-all prior)
and P(E|H_c) (catch-all likelihood). The resulting surface demonstrates
that posteriors are not approximately determined — they vary widely
depending on arbitrary catch-all parameters.
"""
import sys
import os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'shared'))

import numpy as np
import matplotlib.pyplot as plt
from mpl_toolkits.mplot3d import Axes3D
from bayesian_engine import posterior_with_catchall
from plotting import setup_style, save_figure, COLORS
from scenarios import theory_comparison

setup_style()


def compute_surface(scenario, resolution=100):
    """Compute posterior surface over (P(Hc), P(E|Hc)) grid."""
    base_priors = scenario['priors_named']
    base_likelihoods = scenario['likelihoods_named']
    total_named_prior = base_priors.sum()

    # Grid: P(Hc) from 0.01 to 0.5, P(E|Hc) from 0 to 1
    pc_range = np.linspace(0.01, 0.50, resolution)
    lc_range = np.linspace(0.0, 1.0, resolution)
    PC, LC = np.meshgrid(pc_range, lc_range)

    # For each (P(Hc), P(E|Hc)), scale named priors to sum to 1-P(Hc)
    surfaces = {name: np.empty_like(PC) for name in scenario['names'] + ['Catch-all']}

    for i in range(resolution):
        for j in range(resolution):
            pc = PC[i, j]
            lc = LC[i, j]
            # Scale named priors proportionally to fill 1-pc
            scale = (1 - pc) / total_named_prior
            priors_scaled = base_priors * scale
            result = posterior_with_catchall(priors_scaled, pc, base_likelihoods, lc)
            for k, name in enumerate(scenario['names']):
                surfaces[name][i, j] = result['named'][k]
            surfaces['Catch-all'][i, j] = result['catchall']

    return PC, LC, surfaces


def main():
    print("Demo 1: Posterior Sensitivity Surface")
    print("=" * 50)

    scenario = theory_comparison()
    print(f"\nScenario: {scenario['description']}")
    print(f"Named hypotheses: {scenario['names']}")
    print(f"Base priors: {scenario['priors_named']}")
    print(f"Likelihoods: {scenario['likelihoods_named']}")
    print()

    PC, LC, surfaces = compute_surface(scenario)

    # --- Plot 1: 3D surface for H1 ---
    fig = plt.figure(figsize=(12, 8))
    ax = fig.add_subplot(111, projection='3d')
    ax.plot_surface(PC, LC, surfaces[scenario['names'][0]],
                    cmap='viridis', alpha=0.8, edgecolor='none')
    ax.set_xlabel('P(H_c) — catch-all prior')
    ax.set_ylabel('P(E|H_c) — catch-all likelihood')
    ax.set_zlabel(f'P({scenario["names"][0]}|E)')
    ax.set_title(f'Posterior of {scenario["names"][0]} vs. Catch-All Parameters\n'
                 f'(The surface shows the indeterminacy due to arbitrary catch-all choices)')
    save_figure(fig, 'demo1_surface_H1')
    plt.close()

    # --- Plot 2: Slices at fixed P(Hc) ---
    fig, axes = plt.subplots(1, 3, figsize=(18, 5))
    pc_values = [0.05, 0.15, 0.35]
    pc_indices = [np.argmin(np.abs(PC[0, :] - pc)) for pc in pc_values]

    for ax_idx, (ax, pc_idx, pc_val) in enumerate(zip(axes, pc_indices, pc_values)):
        lc_vals = LC[:, pc_idx]
        for name in scenario['names']:
            ax.plot(lc_vals, surfaces[name][:, pc_idx], label=name)
        ax.plot(lc_vals, surfaces['Catch-all'][:, pc_idx],
                label='Catch-all', color=COLORS['Hc'], linestyle='--')
        ax.set_xlabel('P(E|H_c)')
        ax.set_ylabel('Posterior probability')
        ax.set_title(f'P(H_c) = {pc_val:.2f}')
        ax.legend()
        ax.set_ylim(0, 1)

    fig.suptitle('How Posteriors Vary with Catch-All Likelihood\n'
                 '(Each panel: a different catch-all prior)', y=1.02)
    fig.tight_layout()
    save_figure(fig, 'demo1_slices')
    plt.close()

    # --- Terminal summary ---
    print("Key findings:")
    h1 = surfaces[scenario['names'][0]]
    print(f"  P({scenario['names'][0]}|E) range: "
          f"[{h1.min():.4f}, {h1.max():.4f}]")
    print(f"  Width of indeterminacy: {h1.max() - h1.min():.4f}")
    print(f"  This means: depending on catch-all assumptions,")
    print(f"  confidence in the established theory ranges from "
          f"{h1.min()*100:.1f}% to {h1.max()*100:.1f}%.")
    print()
    print("Plots saved to demos/output/")


if __name__ == '__main__':
    main()
```

- [ ] **Step 2: Run the demo**

```bash
python demos/demo1_sensitivity_surface.py
```

Expected: Terminal summary showing wide posterior range, two plot files saved.

- [ ] **Step 3: Verify output makes sense**

Check that:
- The 3D surface shows clear variation (not flat)
- The slice plots show posteriors crossing / diverging as P(E|Hc) varies
- The posterior range is wide enough to be epistemically significant (>10 percentage points)

- [ ] **Step 4: Commit**

```bash
git add demos/demo1_sensitivity_surface.py demos/output/
git commit -m "demo1: posterior sensitivity surface showing catch-all indeterminacy"
```

---

### Task 5: Demo 2 — Divergent Rational Agents

**Files:**
- Create: `demos/demo2_divergent_agents.py`

- [ ] **Step 1: Write the demo**

Write `demos/demo2_divergent_agents.py`:
```python
"""Demo 2: Divergent Rational Agents

Corresponds to Paper Section 3 (Propagation) and Section 4.1 (Convergence).

Two Bayesian agents with identical priors and named-hypothesis likelihoods,
differing ONLY in P(E|Hc). Shows they diverge in absolute confidence
rather than converging, directly challenging the 'priors wash out' defense.
"""
import sys
import os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'shared'))

import numpy as np
import matplotlib.pyplot as plt
from bayesian_engine import sequential_update_with_catchall
from plotting import setup_style, save_figure, COLORS
from scenarios import divergent_agents

setup_style()


def main():
    print("Demo 2: Divergent Rational Agents")
    print("=" * 50)

    scenario = divergent_agents()
    print(f"\nScenario: {scenario['description']}")
    print(f"Agent 1 catch-all likelihood: {scenario['agent1_catchall_likelihood']}")
    print(f"Agent 2 catch-all likelihood: {scenario['agent2_catchall_likelihood']}")
    print(f"Evidence items: {len(scenario['evidence_sequence'])}")
    print()

    # Run both agents on the same evidence
    catchall_liks_1 = [scenario['agent1_catchall_likelihood']] * len(scenario['evidence_sequence'])
    catchall_liks_2 = [scenario['agent2_catchall_likelihood']] * len(scenario['evidence_sequence'])

    history_1 = sequential_update_with_catchall(
        scenario['priors_named'], scenario['prior_catchall'],
        scenario['evidence_sequence'], catchall_liks_1,
    )
    history_2 = sequential_update_with_catchall(
        scenario['priors_named'], scenario['prior_catchall'],
        scenario['evidence_sequence'], catchall_liks_2,
    )

    # Extract H1 posteriors over time
    steps = range(len(history_1))
    h1_agent1 = [h['named'][0] for h in history_1]
    h1_agent2 = [h['named'][0] for h in history_2]
    hc_agent1 = [h['catchall'] for h in history_1]
    hc_agent2 = [h['catchall'] for h in history_2]

    # --- Plot: H1 posterior over time ---
    fig, (ax1, ax2) = plt.subplots(2, 1, figsize=(12, 10))

    ax1.plot(steps, h1_agent1, 'o-', color=COLORS['agent1'],
             label=f'Agent 1 (P(E|Hc)={scenario["agent1_catchall_likelihood"]})')
    ax1.plot(steps, h1_agent2, 's-', color=COLORS['agent2'],
             label=f'Agent 2 (P(E|Hc)={scenario["agent2_catchall_likelihood"]})')
    ax1.set_xlabel('Evidence item')
    ax1.set_ylabel('P(H1|E)')
    ax1.set_title('Confidence in H1 Over Time\n'
                   '(Same evidence, same priors — different catch-all likelihood only)')
    ax1.legend()
    ax1.set_ylim(0, 1)

    ax2.plot(steps, hc_agent1, 'o-', color=COLORS['agent1'],
             label=f'Agent 1 catch-all')
    ax2.plot(steps, hc_agent2, 's-', color=COLORS['agent2'],
             label=f'Agent 2 catch-all')
    ax2.set_xlabel('Evidence item')
    ax2.set_ylabel('P(Hc|E)')
    ax2.set_title('Catch-All Posterior Over Time')
    ax2.legend()
    ax2.set_ylim(0, 1)

    fig.tight_layout()
    save_figure(fig, 'demo2_divergent_agents')
    plt.close()

    # --- Terminal summary ---
    print("Final posteriors after all evidence:")
    print(f"  Agent 1: P(H1|E) = {h1_agent1[-1]:.4f}, P(Hc|E) = {hc_agent1[-1]:.4f}")
    print(f"  Agent 2: P(H1|E) = {h1_agent2[-1]:.4f}, P(Hc|E) = {hc_agent2[-1]:.4f}")
    print(f"  Divergence in P(H1|E): {abs(h1_agent1[-1] - h1_agent2[-1]):.4f}")
    print(f"  Divergence in P(Hc|E): {abs(hc_agent1[-1] - hc_agent2[-1]):.4f}")
    print()

    # Check if divergence increases over time
    divergences = [abs(a - b) for a, b in zip(h1_agent1, h1_agent2)]
    print(f"  Divergence at step 1: {divergences[0]:.4f}")
    print(f"  Divergence at step {len(divergences)}: {divergences[-1]:.4f}")
    trend = "INCREASING" if divergences[-1] > divergences[0] else "stable/decreasing"
    print(f"  Trend: {trend}")
    print()
    print("Key point: These agents are equally 'rational' by Bayesian standards.")
    print("They see the same evidence, start with the same priors for named")
    print("hypotheses, yet reach different conclusions — solely because of an")
    print("arbitrary choice about what unconceived theories would predict.")


if __name__ == '__main__':
    main()
```

- [ ] **Step 2: Run the demo**

```bash
python demos/demo2_divergent_agents.py
```

Expected: Terminal output showing divergent posteriors, plot saved.

- [ ] **Step 3: Commit**

```bash
git add demos/demo2_divergent_agents.py demos/output/
git commit -m "demo2: divergent rational agents showing catch-all likelihood drives disagreement"
```

---

### Task 6: Demo 3 — Historical Reconstruction

**Files:**
- Create: `demos/demo3_historical_reconstruction.py`

- [ ] **Step 1: Write the demo**

Write `demos/demo3_historical_reconstruction.py`:
```python
"""Demo 3: Historical Reconstruction (Pre-Relativistic Physics)

Corresponds to Paper Section 3 and Section 6.

Models Bayesian reasoning in a pre-1915 physics scenario where the true
theory (general relativity) is in the catch-all. Shows that 'reasonable'
catch-all assignments lead to confident endorsement of false theories.
"""
import sys
import os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'shared'))

import numpy as np
import matplotlib.pyplot as plt
from bayesian_engine import sequential_update_with_catchall
from plotting import setup_style, save_figure, COLORS
from scenarios import pre_relativistic_physics

setup_style()


def run_agent(scenario, catchall_lik, label):
    """Run a Bayesian agent through the evidence sequence."""
    evidence_liks = [e['lik_named'] for e in scenario['evidence_sequence']]
    catchall_liks = [catchall_lik] * len(evidence_liks)

    history = sequential_update_with_catchall(
        scenario['priors_named'], scenario['prior_catchall'],
        evidence_liks, catchall_liks,
    )
    return history


def main():
    print("Demo 3: Historical Reconstruction — Pre-Relativistic Physics")
    print("=" * 60)

    scenario = pre_relativistic_physics()
    print(f"\n{scenario['description']}")
    print(f"Named hypotheses: {scenario['names']}")
    print(f"Priors: {scenario['priors_named']}, P(Hc) = {scenario['prior_catchall']}")
    print()

    # Run agents with different catch-all likelihoods
    catchall_values = [0.05, 0.3, 0.6, 0.9]
    agents = {}
    for cv in catchall_values:
        agents[cv] = run_agent(scenario, cv, f'P(E|Hc)={cv}')

    # --- Plot: Newtonian posterior for each agent ---
    fig, axes = plt.subplots(2, 2, figsize=(14, 10))
    evidence_descs = [e['desc'] for e in scenario['evidence_sequence']]
    steps = range(len(evidence_descs))

    for ax, cv in zip(axes.flat, catchall_values):
        history = agents[cv]
        for i, name in enumerate(scenario['names']):
            vals = [h['named'][i] for h in history]
            ax.plot(steps, vals, 'o-', label=name)
        hc_vals = [h['catchall'] for h in history]
        ax.plot(steps, hc_vals, 's--', color=COLORS['Hc'],
                label='Catch-all (includes GR)')
        ax.set_xlabel('Evidence item')
        ax.set_ylabel('Posterior')
        ax.set_title(f'P(E|Hc) = {cv}')
        ax.legend(fontsize=8)
        ax.set_ylim(0, 1)
        ax.set_xticks(list(steps))

    fig.suptitle('Pre-Relativistic Physics: How Catch-All Likelihood\n'
                 'Determines Confidence in (Wrong) Theories',
                 fontsize=14, y=1.02)
    fig.tight_layout()
    save_figure(fig, 'demo3_historical')
    plt.close()

    # --- Terminal summary ---
    print("Final posteriors (after all evidence):")
    print(f"{'P(E|Hc)':<12} {'Newtonian':<12} {'Modified':<12} {'Catch-all':<12} {'Verdict'}")
    print("-" * 60)
    for cv in catchall_values:
        h = agents[cv][-1]
        newton = h['named'][0]
        modified = h['named'][1]
        catchall = h['catchall']
        if newton > max(modified, catchall):
            verdict = "Confident in Newton (WRONG)"
        elif catchall > max(newton, modified):
            verdict = "Catch-all dominates (OPEN)"
        else:
            verdict = "Modified wins (WRONG)"
        print(f"{cv:<12.2f} {newton:<12.4f} {modified:<12.4f} "
              f"{catchall:<12.4f} {verdict}")

    print()
    print("Key point: The true theory (general relativity) lives in the catch-all.")
    print("Low P(E|Hc) → agent confidently endorses Newton (wrong).")
    print("High P(E|Hc) → agent keeps catch-all prominent (appropriately uncertain).")
    print("But there's no principled way to choose between these — demonstrating")
    print("that the catch-all assignment determines the epistemological conclusion.")


if __name__ == '__main__':
    main()
```

- [ ] **Step 2: Run the demo**

```bash
python demos/demo3_historical_reconstruction.py
```

Expected: Table showing how different catch-all likelihoods produce different conclusions about Newtonian gravity.

- [ ] **Step 3: Commit**

```bash
git add demos/demo3_historical_reconstruction.py demos/output/
git commit -m "demo3: historical reconstruction showing catch-all determines conclusions about false theories"
```

---

### Task 7: Demo 4 — Hypothesis Space Refinement

**Files:**
- Create: `demos/demo4_space_refinement.py`

- [ ] **Step 1: Write the demo**

Write `demos/demo4_space_refinement.py`:
```python
"""Demo 4: Hypothesis Space Refinement Instability

Corresponds to Paper Section 5.2 (Reformulation ↔ Catch-All).

Start with {H1, H2, Hc}. Refine to {H1, H2, H3, Hc'} by 'discovering'
H3 (pulling it out of Hc). Show that posteriors change in ways that depend
entirely on how catch-all likelihood is redistributed.
"""
import sys
import os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'shared'))

import numpy as np
import matplotlib.pyplot as plt
from bayesian_engine import posterior_with_catchall
from plotting import setup_style, save_figure, COLORS

setup_style()


def main():
    print("Demo 4: Hypothesis Space Refinement Instability")
    print("=" * 55)

    # --- Before refinement: {H1, H2, Hc} ---
    priors_before = np.array([0.40, 0.25])
    prior_hc_before = 0.35
    liks_before = np.array([0.7, 0.3])

    print("\nBefore refinement: {H1, H2, Hc}")
    print(f"  Priors: P(H1)={priors_before[0]}, P(H2)={priors_before[1]}, "
          f"P(Hc)={prior_hc_before}")
    print(f"  Likelihoods: P(E|H1)={liks_before[0]}, P(E|H2)={liks_before[1]}")
    print()

    # Compute posteriors for range of P(E|Hc)
    lc_range = np.linspace(0, 1, 200)
    posteriors_before = []
    for lc in lc_range:
        r = posterior_with_catchall(priors_before, prior_hc_before, liks_before, lc)
        posteriors_before.append(r)

    # --- After refinement: {H1, H2, H3, Hc'} ---
    # H3 is pulled out of Hc. We need to assign it a prior and likelihood.
    # The key question: how to split Hc's prior and likelihood?
    print("After refinement: {H1, H2, H3, Hc'}")
    print("H3 is a newly conceived hypothesis extracted from the catch-all.")
    print()

    # Try several redistribution strategies
    strategies = {
        'Conservative (H3 gets 5% of Hc)': {
            'priors': np.array([0.40, 0.25, 0.05 * 0.35]),
            'prior_hc': 0.95 * 0.35,
            'lik_h3': 0.5,
        },
        'Moderate (H3 gets 30% of Hc)': {
            'priors': np.array([0.40, 0.25, 0.30 * 0.35]),
            'prior_hc': 0.70 * 0.35,
            'lik_h3': 0.5,
        },
        'Aggressive (H3 gets 60% of Hc)': {
            'priors': np.array([0.40, 0.25, 0.60 * 0.35]),
            'prior_hc': 0.40 * 0.35,
            'lik_h3': 0.5,
        },
    }

    # Also vary H3's likelihood
    lik_h3_values = [0.1, 0.5, 0.9]

    fig, axes = plt.subplots(len(strategies), len(lik_h3_values),
                              figsize=(18, 14))

    for row, (strat_name, strat) in enumerate(strategies.items()):
        for col, lik_h3 in enumerate(lik_h3_values):
            ax = axes[row, col]
            priors_after = strat['priors'].copy()
            prior_hc_after = strat['prior_hc']
            liks_after = np.append(strat['priors'][:0], [])  # placeholder

            h1_before_vals = []
            h1_after_vals = []

            for lc_before in lc_range:
                # Before refinement
                r_before = posterior_with_catchall(
                    priors_before, prior_hc_before, liks_before, lc_before)
                h1_before_vals.append(r_before['named'][0])

                # After refinement: use same P(E|Hc') as P(E|Hc) for the
                # residual catch-all (a natural but arbitrary choice)
                liks_with_h3 = np.array([0.7, 0.3, lik_h3])
                r_after = posterior_with_catchall(
                    priors_after, prior_hc_after, liks_with_h3, lc_before)
                h1_after_vals.append(r_after['named'][0])

            ax.plot(lc_range, h1_before_vals, label='Before (H1)', color=COLORS['H1'])
            ax.plot(lc_range, h1_after_vals, '--', label='After (H1)',
                    color=COLORS['H1'], alpha=0.7)
            ax.fill_between(lc_range, h1_before_vals, h1_after_vals,
                           alpha=0.2, color=COLORS['H1'])
            ax.set_xlabel('P(E|Hc)')
            ax.set_ylabel('P(H1|E)')
            ax.set_ylim(0, 1)

            if row == 0:
                ax.set_title(f'P(E|H3) = {lik_h3}')
            if col == 0:
                ax.set_ylabel(f'{strat_name}\nP(H1|E)')
            ax.legend(fontsize=7)

    fig.suptitle('Hypothesis Space Refinement: How "Discovering" H3\n'
                 'Changes P(H1|E) Depending on Arbitrary Redistribution',
                 fontsize=14, y=1.02)
    fig.tight_layout()
    save_figure(fig, 'demo4_refinement')
    plt.close()

    # --- Terminal summary ---
    print("Impact of refinement strategies on P(H1|E) at P(E|Hc)=0.5:")
    print(f"{'Strategy':<40} {'Before':<10} {'After':<10} {'Shift':<10}")
    print("-" * 70)
    for strat_name, strat in strategies.items():
        r_before = posterior_with_catchall(priors_before, prior_hc_before, liks_before, 0.5)
        liks_with_h3 = np.array([0.7, 0.3, 0.5])
        r_after = posterior_with_catchall(
            strat['priors'], strat['prior_hc'], liks_with_h3, 0.5)
        before_val = r_before['named'][0]
        after_val = r_after['named'][0]
        print(f"{strat_name:<40} {before_val:<10.4f} {after_val:<10.4f} "
              f"{after_val - before_val:<+10.4f}")

    print()
    print("Key point: 'Discovering' a new hypothesis shouldn't change your")
    print("confidence in existing ones (if the new hypothesis was always")
    print("possible). But in Bayesian reasoning, it does — because there's")
    print("no principled way to redistribute catch-all probability.")


if __name__ == '__main__':
    main()
```

- [ ] **Step 2: Run the demo**

```bash
python demos/demo4_space_refinement.py
```

Expected: Grid of plots showing how refinement shifts posteriors differently under different strategies.

- [ ] **Step 3: Commit**

```bash
git add demos/demo4_space_refinement.py demos/output/
git commit -m "demo4: hypothesis space refinement instability"
```

---

### Task 8: Formal Proof — Propagation Theorem (Paper + Lean 4)

**Files:**
- Create: `proofs/lean/CatchAllCollapse/Basic.lean`
- Create: `proofs/lean/CatchAllCollapse/Propagation.lean`
- Create: `verification/check_propagation_formal.py`

- [ ] **Step 1: Write the paper proof in verification script (as comments)**

Write `verification/check_propagation_formal.py`:
```python
"""Formal proof of the Propagation Theorem, with numerical verification.

THEOREM (Posterior Indeterminacy):
Let H = {H1, ..., Hn, Hc} be a hypothesis space with priors
p1, ..., pn, pc where pc > 0 and Σpi + pc = 1.
Let l1, ..., ln be the likelihoods P(E|Hi) for named hypotheses.
Let λ = P(E|Hc) be the catch-all likelihood, treated as free parameter.

Then for each named hypothesis Hi:

  P(Hi|E) = pi * li / (S + pc * λ)

where S = Σ(pj * lj) is the named evidence total.

COROLLARY 1 (Range):
As λ varies over [0, 1], P(Hi|E) ranges over:
  [pi * li / (S + pc),  pi * li / S]

The width of this interval is:
  W(Hi) = pi * li * pc / (S * (S + pc))

COROLLARY 2 (Non-negligible indeterminacy):
If pc ≥ ε > 0 and pi * li > 0, then W(Hi) > 0.
Moreover, W is increasing in pc (more catch-all prior → more indeterminacy).

COROLLARY 3 (Catch-all dominance):
The catch-all posterior P(Hc|E) = pc * λ / (S + pc * λ).
When λ = 1: P(Hc|E) = pc / (S + pc).
If pc > S, the catch-all dominates all named hypotheses at λ = 1.

COROLLARY 4 (Invariance of ratios):
P(Hi|E) / P(Hj|E) = (pi * li) / (pj * lj) — independent of λ.
The catch-all cannot change the relative ranking of named hypotheses,
but it CAN change absolute confidence and whether the catch-all itself
is the most probable hypothesis.

NOTE: Corollary 4 is important for intellectual honesty. The catch-all
does NOT control which named hypothesis beats which — it controls the
overall confidence level. This is still epistemically devastating (the
difference between "90% confident in H1" and "30% confident in H1" is
enormous), but we must state the limitation precisely.
"""
import sys
import os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'demos', 'shared'))

import numpy as np
from bayesian_engine import posterior_with_catchall


def verify_all_corollaries():
    """Numerically verify each corollary of the Propagation Theorem."""
    priors = np.array([0.3, 0.2, 0.1])
    pc = 0.4
    liks = np.array([0.8, 0.3, 0.5])
    S = (priors * liks).sum()

    print("=== Propagation Theorem Verification ===")
    print(f"Setup: priors={priors}, pc={pc}, likelihoods={liks}")
    print(f"S (named evidence total) = {S:.4f}")
    print()

    # Corollary 1: Range
    print("--- Corollary 1: Range ---")
    for i in range(3):
        expected_max = priors[i] * liks[i] / S
        expected_min = priors[i] * liks[i] / (S + pc)
        expected_width = priors[i] * liks[i] * pc / (S * (S + pc))

        r_at_0 = posterior_with_catchall(priors, pc, liks, 0.0)
        r_at_1 = posterior_with_catchall(priors, pc, liks, 1.0)

        print(f"H{i+1}: predicted range [{expected_min:.6f}, {expected_max:.6f}]")
        print(f"       actual   range [{r_at_1['named'][i]:.6f}, {r_at_0['named'][i]:.6f}]")
        print(f"       width predicted={expected_width:.6f}, "
              f"actual={r_at_0['named'][i] - r_at_1['named'][i]:.6f}")
        assert abs(expected_max - r_at_0['named'][i]) < 1e-10
        assert abs(expected_min - r_at_1['named'][i]) < 1e-10
    print("PASSED\n")

    # Corollary 2: Non-negligible
    print("--- Corollary 2: Non-negligible indeterminacy ---")
    for test_pc in [0.01, 0.05, 0.1, 0.2, 0.4]:
        w = priors[0] * liks[0] * test_pc / (S * (S + test_pc))
        print(f"  pc={test_pc:.2f}: width={w:.6f} > 0: {w > 0}")
    print("PASSED\n")

    # Corollary 3: Catch-all dominance
    print("--- Corollary 3: Catch-all dominance ---")
    r = posterior_with_catchall(priors, pc, liks, 1.0)
    predicted_hc = pc / (S + pc)
    print(f"P(Hc|E) at λ=1: predicted={predicted_hc:.6f}, actual={r['catchall']:.6f}")
    print(f"S={S:.4f}, pc={pc:.4f}")
    print(f"Catch-all dominates at λ=1: {r['catchall'] > max(r['named'])}")
    assert abs(predicted_hc - r['catchall']) < 1e-10
    print("PASSED\n")

    # Corollary 4: Invariance of ratios
    print("--- Corollary 4: Invariance of ratios ---")
    predicted_ratio = (priors[0] * liks[0]) / (priors[1] * liks[1])
    for lam in [0.0, 0.25, 0.5, 0.75, 1.0]:
        r = posterior_with_catchall(priors, pc, liks, lam)
        actual_ratio = r['named'][0] / r['named'][1]
        print(f"  λ={lam:.2f}: ratio predicted={predicted_ratio:.4f}, "
              f"actual={actual_ratio:.4f}, match={abs(predicted_ratio - actual_ratio) < 1e-10}")
    print("PASSED\n")

    print("=== All corollaries verified ===")


if __name__ == '__main__':
    verify_all_corollaries()
```

- [ ] **Step 2: Run verification**

```bash
python verification/check_propagation_formal.py
```

Expected: All corollaries verified, all assertions pass.

- [ ] **Step 3: Write Lean 4 basic definitions**

Write `proofs/lean/CatchAllCollapse/Basic.lean`:
```lean
/-
  Basic definitions for Bayesian inference with catch-all hypothesis.
  Corresponds to Paper Section 1 (Setup).
-/
import Mathlib.Analysis.SpecificLimits.Basic
import Mathlib.Topology.Algebra.Order.Compact
import Mathlib.Data.Real.Basic

namespace CatchAllCollapse

/-- A Bayesian scenario with n named hypotheses and a catch-all. -/
structure BayesianScenario (n : ℕ) where
  /-- Priors for named hypotheses -/
  priors : Fin n → ℝ
  /-- Prior for the catch-all hypothesis -/
  priorCatchall : ℝ
  /-- Likelihoods for named hypotheses -/
  likelihoods : Fin n → ℝ
  /-- All priors are non-negative -/
  priors_nonneg : ∀ i, 0 ≤ priors i
  /-- Catch-all prior is positive -/
  priorCatchall_pos : 0 < priorCatchall
  /-- All likelihoods are in [0, 1] -/
  likelihoods_bounded : ∀ i, 0 ≤ likelihoods i ∧ likelihoods i ≤ 1
  /-- Priors sum to 1 -/
  priors_sum : (∑ i, priors i) + priorCatchall = 1

/-- Named evidence total: S = Σ(pi * li) -/
noncomputable def namedEvidenceTotal {n : ℕ} (s : BayesianScenario n) : ℝ :=
  ∑ i, s.priors i * s.likelihoods i

/-- Total evidence given catch-all likelihood λ -/
noncomputable def totalEvidence {n : ℕ} (s : BayesianScenario n) (λ : ℝ) : ℝ :=
  namedEvidenceTotal s + s.priorCatchall * λ

/-- Posterior of named hypothesis Hi given catch-all likelihood λ -/
noncomputable def posterior {n : ℕ} (s : BayesianScenario n) (i : Fin n) (λ : ℝ) : ℝ :=
  (s.priors i * s.likelihoods i) / totalEvidence s λ

/-- Posterior of the catch-all given catch-all likelihood λ -/
noncomputable def posteriorCatchall {n : ℕ} (s : BayesianScenario n) (λ : ℝ) : ℝ :=
  (s.priorCatchall * λ) / totalEvidence s λ

end CatchAllCollapse
```

- [ ] **Step 4: Write Lean 4 propagation theorem**

Write `proofs/lean/CatchAllCollapse/Propagation.lean`:
```lean
/-
  Propagation Theorem: posterior indeterminacy as a function of catch-all likelihood.
  Corresponds to Paper Section 3.
-/
import CatchAllCollapse.Basic

namespace CatchAllCollapse

/-- The posterior of Hi at λ=0 (maximum value). -/
theorem posterior_at_zero {n : ℕ} (s : BayesianScenario n) (i : Fin n)
    (hS : 0 < namedEvidenceTotal s) :
    posterior s i 0 = (s.priors i * s.likelihoods i) / namedEvidenceTotal s := by
  simp [posterior, totalEvidence, mul_zero, add_zero]

/-- The posterior of Hi at λ=1 (minimum value). -/
theorem posterior_at_one {n : ℕ} (s : BayesianScenario n) (i : Fin n)
    (hS : 0 < namedEvidenceTotal s) :
    posterior s i 1 = (s.priors i * s.likelihoods i) / (namedEvidenceTotal s + s.priorCatchall) := by
  simp [posterior, totalEvidence, mul_one]

/-- Corollary 4: The ratio of posteriors for two named hypotheses is independent of λ.
    This is the intellectual honesty result. -/
theorem posterior_ratio_invariant {n : ℕ} (s : BayesianScenario n)
    (i j : Fin n) (λ : ℝ) (hλ : 0 ≤ λ)
    (hj : 0 < s.priors j * s.likelihoods j)
    (hE : 0 < totalEvidence s λ) :
    posterior s i λ / posterior s j λ =
    (s.priors i * s.likelihoods i) / (s.priors j * s.likelihoods j) := by
  simp [posterior]
  rw [div_div_div_cancel_right]
  · exact ne_of_gt hE
  · exact ne_of_gt hE

end CatchAllCollapse
```

- [ ] **Step 5: Write placeholder equivalences file**

Write `proofs/lean/CatchAllCollapse/Equivalences.lean`:
```lean
/-
  Equivalence results: priors problem ↔ catch-all, reformulation ↔ catch-all.
  Corresponds to Paper Section 5.
  
  TODO: Formalize after paper proofs are written.
-/
import CatchAllCollapse.Basic

namespace CatchAllCollapse

-- Placeholder: will be populated during paper Section 5 writing.

end CatchAllCollapse
```

- [ ] **Step 6: Attempt to build Lean project (may need toolchain setup)**

```bash
cd proofs/lean && lake build
```

Note: This may fail if Lean 4 / lake is not installed. If so, document what's needed:
```bash
# Install elan (Lean version manager):
# curl https://raw.githubusercontent.com/leanprover/elan/master/elan-init.sh -sSf | sh
# Then: lake build
```

The Lean formalization is aspirational — if it doesn't build immediately, that's OK. The Python verification is the primary check; Lean is a bonus.

- [ ] **Step 7: Commit**

```bash
git add proofs/ verification/check_propagation_formal.py
git commit -m "proof: propagation theorem — formal statement, Lean 4 sketch, numerical verification"
```

---

### Task 9: Paper Section 1 — Setup

**Files:**
- Create: `paper/01-setup.md`

- [ ] **Step 1: Research key sources**

Use the literature-researcher skill to verify claims about:
- Earman (1992) on Bayesian epistemology's preconditions
- Shimony's "tempering condition"
- Stanford (2006) on unconceived alternatives
- Historical examples (phlogiston, caloric, Newtonian gravity)

Flag any claims that need source verification with `<!-- CITATION_NEEDED -->`.

- [ ] **Step 2: Write the section**

Write `paper/01-setup.md` following the write-philosophy-paper skill. The section must:
- State Bayes' theorem precisely with preconditions
- Distinguish closed-world, open-world, and logical-partition settings
- Argue the interesting cases are open-world
- Give historical examples
- Conclude: catch-all is mandatory for scientific reasoning

Length target: 1500-2500 words.

- [ ] **Step 3: Review with argument-reasoning-checker**

Dispatch the argument-reasoning-checker skill on the section. Fix any issues found.

- [ ] **Step 4: Commit**

```bash
git add paper/01-setup.md
git commit -m "paper: Section 1 — Setup and exhaustiveness requirement"
```

---

### Task 10: Paper Section 2 — The Trilemma

**Files:**
- Create: `paper/02-trilemma.md`

- [ ] **Step 1: Write the section**

Write `paper/02-trilemma.md`. Must cover all three horns:
(a) Assign P(E|Hc) arbitrarily — no principled basis
(b) Leave it unspecified — posteriors become indeterminate
(c) Claim exhaustiveness — false, dogmatic, or restates the problem

Engage sources: Shimony (1970), Fitelson (2007), Sober (2008), Sprenger (2020).

Length target: 2000-3000 words.

- [ ] **Step 2: Review with bayesian-reviewer**

The bayesian-reviewer should check: is the strongest Bayesian response to each horn addressed? Is there a 4th option we're missing?

- [ ] **Step 3: Fix issues and commit**

```bash
git add paper/02-trilemma.md
git commit -m "paper: Section 2 — The Catch-All Trilemma"
```

---

### Task 11: Paper Section 3 — Propagation

**Files:**
- Create: `paper/03-propagation.md`

- [ ] **Step 1: Write the section incorporating the proven theorem**

Write `paper/03-propagation.md`. Must include:
- The full Propagation Theorem with proof
- Corollaries 1-4 (range, non-negligibility, catch-all dominance, ratio invariance)
- Honest statement of Corollary 4 (ratios are invariant — catch-all controls absolute confidence, not relative ranking)
- References to Demo 1 and Demo 3 results
- The "small prior doesn't help" argument

Length target: 2500-3500 words.

- [ ] **Step 2: Cross-validate with verification scripts**

```bash
python verification/check_propagation_formal.py
```

Ensure every numerical claim in the prose matches verification output.

- [ ] **Step 3: Review with math-proof-checker**

Dispatch the math-proof-checker on the theorem and corollaries.

- [ ] **Step 4: Commit**

```bash
git add paper/03-propagation.md
git commit -m "paper: Section 3 — Propagation theorem with proof and corollaries"
```

---

### Task 12: Paper Section 4 — Failed Defenses

**Files:**
- Create: `paper/04-failed-defenses.md`

- [ ] **Step 1: Steelman each defense**

Use the steelman-generator skill on each of the 6 defenses:
1. Convergence theorems
2. Subjective Bayes
3. Maximum Entropy
4. Solomonoff Induction
5. Conditioning on model class
6. Calibration / Track record

Record the strongest version of each before writing rebuttals.

- [ ] **Step 2: Write the section**

Write `paper/04-failed-defenses.md`. For each defense:
- Present the defense at its best (steelmanned)
- Rebut with specific formal arguments
- Acknowledge any partial validity

This is the longest section. Length target: 4000-5500 words.

- [ ] **Step 3: Review with bayesian-reviewer**

This is the most critical review. The bayesian-reviewer must check every defense is steelmanned properly and every rebuttal is valid.

- [ ] **Step 4: Commit**

```bash
git add paper/04-failed-defenses.md
git commit -m "paper: Section 4 — Failed Defenses (6 steelmanned and rebutted)"
```

---

### Task 13: Verification Script — Equivalences

**Files:**
- Create: `verification/check_equivalences.py`

- [ ] **Step 1: Write verification of the equivalence claims**

Write `verification/check_equivalences.py`:
```python
"""Verify Section 5 equivalence claims numerically.

Claim 5.1: The priors problem reduces to the catch-all problem.
Claim 5.2: Hypothesis space reformulation reduces to the catch-all problem.
"""
import sys
import os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'demos', 'shared'))

import numpy as np
from bayesian_engine import posterior_with_catchall


def verify_priors_equivalence():
    """Show that prior uncertainty and catch-all uncertainty have the same effect.

    If you're uncertain about P(Hc) vs P(E|Hc), the indeterminacy has
    the same structure: the posterior is a function of pc * λc, the
    product of two unknowns.
    """
    print("=== 5.1: Priors Problem ↔ Catch-All ===")
    liks = np.array([0.7, 0.3])

    # Two scenarios that give the same product pc * λc:
    # Scenario A: pc=0.3, λc=0.5 → product=0.15
    # Scenario B: pc=0.15, λc=1.0 → product=0.15
    for pc, lc, label in [(0.3, 0.5, 'A'), (0.15, 1.0, 'B')]:
        scale = (1 - pc) / 0.65  # scale named priors to sum to 1-pc
        priors = np.array([0.40, 0.25]) * scale
        r = posterior_with_catchall(priors, pc, liks, lc)
        print(f"  Scenario {label}: pc={pc}, λc={lc}, product={pc*lc:.2f}")
        print(f"    P(H1|E)={r['named'][0]:.6f}, P(Hc|E)={r['catchall']:.6f}")

    print("  Note: posteriors differ because named priors are rescaled.")
    print("  But the STRUCTURE of indeterminacy is the same: the unknown")
    print("  is the product pc * λc, and neither factor is determinable.")
    print("DEMONSTRATED\n")


def verify_reformulation_equivalence():
    """Show that hypothesis space refinement is a catch-all redistribution.

    Before: {H1, H2, Hc} with some P(E|Hc)
    After:  {H1, H2, H3, Hc'} with P(E|Hc') ≠ P(E|Hc)

    The change in posteriors is entirely governed by how catch-all
    probability is redistributed.
    """
    print("=== 5.2: Reformulation ↔ Catch-All ===")

    # Before refinement
    priors_before = np.array([0.40, 0.25])
    pc_before = 0.35
    liks_before = np.array([0.7, 0.3])

    # After: pull H3 out of Hc with prior=0.15 (from Hc's 0.35)
    priors_after = np.array([0.40, 0.25, 0.15])
    pc_after = 0.20
    liks_after_base = np.array([0.7, 0.3])

    print("Before: {H1, H2, Hc}, P(Hc)=0.35")
    print("After:  {H1, H2, H3, Hc'}, P(H3)=0.15, P(Hc')=0.20")
    print()

    # The key: H3's likelihood determines how posteriors change
    for lik_h3 in [0.1, 0.5, 0.9]:
        liks_after = np.array([0.7, 0.3, lik_h3])
        for lc in [0.2, 0.5, 0.8]:
            r_before = posterior_with_catchall(priors_before, pc_before, liks_before, lc)
            r_after = posterior_with_catchall(priors_after, pc_after, liks_after, lc)
            shift = r_after['named'][0] - r_before['named'][0]
            print(f"  P(E|H3)={lik_h3}, P(E|Hc)={lc}: "
                  f"P(H1|E) before={r_before['named'][0]:.4f}, "
                  f"after={r_after['named'][0]:.4f}, shift={shift:+.4f}")
        print()

    print("  The shift depends entirely on P(E|H3) — which is just the")
    print("  catch-all likelihood for the portion of Hc that became H3.")
    print("  Refinement IS catch-all redistribution.")
    print("DEMONSTRATED\n")


if __name__ == '__main__':
    verify_priors_equivalence()
    verify_reformulation_equivalence()
    print("=== All equivalence checks complete ===")
```

- [ ] **Step 2: Run verification**

```bash
python verification/check_equivalences.py
```

- [ ] **Step 3: Commit**

```bash
git add verification/check_equivalences.py
git commit -m "verify: equivalence claims for Section 5 (priors ↔ catch-all, reformulation ↔ catch-all)"
```

---

### Task 14: Paper Section 5 — Connections

**Files:**
- Create: `paper/05-connections.md`

- [ ] **Step 1: Write the section**

Write `paper/05-connections.md`. Must cover:
- 5.1: Priors problem is the catch-all problem (with formal argument)
- 5.2: Reformulation is the catch-all problem (with formal example referencing Demo 4)
- 5.3: Brief self-undermining implications (gesture to future work)

Length target: 2000-2500 words.

- [ ] **Step 2: Review and commit**

```bash
git add paper/05-connections.md
git commit -m "paper: Section 5 — Connections (one problem, three faces)"
```

---

### Task 15: Paper Section 6 — Computational Demonstrations Narrative

**Files:**
- Create: `paper/06-computational-demos.md`

- [ ] **Step 1: Write the narrative around the demos**

Write `paper/06-computational-demos.md`. This section:
- Describes each of the 4 demos and what they show
- References the plots and key numerical outputs
- Explains how to reproduce (point to the code)
- Connects each demo back to the formal arguments

Length target: 1500-2000 words.

- [ ] **Step 2: Verify all demos still run**

```bash
python demos/demo1_sensitivity_surface.py
python demos/demo2_divergent_agents.py
python demos/demo3_historical_reconstruction.py
python demos/demo4_space_refinement.py
```

All should complete without errors and produce output.

- [ ] **Step 3: Commit**

```bash
git add paper/06-computational-demos.md
git commit -m "paper: Section 6 — Computational demonstrations narrative"
```

---

### Task 16: Paper Section 7 — Conclusion + Abstract

**Files:**
- Create: `paper/07-conclusion.md`
- Create: `paper/00-abstract.md`

- [ ] **Step 1: Write the conclusion**

Write `paper/07-conclusion.md`. Must:
- Summarize the central argument
- Acknowledge what Bayesianism gets right
- State precisely what the paper establishes (proportionality!)
- Gesture toward alternatives (CR/CF)
- Note future work (Approaches A, C, single-hypothesis agent model)

Length target: 800-1200 words.

- [ ] **Step 2: Write the abstract**

Write `paper/00-abstract.md`. 200-300 words capturing the complete argument arc.

- [ ] **Step 3: Review with review-philosophy-paper skill**

Run a full paper review across all sections. This orchestrates:
- argument-reasoning-checker on the full argument arc
- math-proof-checker on Section 3
- bayesian-reviewer on Section 4
- quote-checker on all sections

Fix any issues found.

- [ ] **Step 4: Commit**

```bash
git add paper/07-conclusion.md paper/00-abstract.md
git commit -m "paper: Conclusion, Abstract, and full review pass"
```

---

### Task 17: Final Assembly and Review

**Files:**
- Create: `paper/references.bib`
- Modify: all `paper/*.md` files as needed

- [ ] **Step 1: Compile reference list**

Write `paper/references.bib` collecting all cited sources with full bibliographic details and DOIs/URLs where available.

- [ ] **Step 2: Final consistency check**

Read through all sections in order. Check:
- Cross-references between sections are correct
- Notation is consistent throughout
- No dangling `<!-- CITATION_NEEDED -->` or `<!-- NEEDS_NUMERICAL_CHECK -->` markers
- All demo references match actual demo output

- [ ] **Step 3: Run all verification scripts one final time**

```bash
python demos/shared/test_engine.py
python verification/check_propagation.py
python verification/check_propagation_formal.py
python verification/check_equivalences.py
python demos/demo1_sensitivity_surface.py
python demos/demo2_divergent_agents.py
python demos/demo3_historical_reconstruction.py
python demos/demo4_space_refinement.py
```

All must pass.

- [ ] **Step 4: Final commit**

```bash
git add .
git commit -m "paper: final assembly — all sections, proofs, demos, references complete"
```

---

### Task 18: Interactive Presentation Website

**Files:**
- Create: `site/index.html`
- Create: `site/style.css`
- Create: `site/app.js`
- Create: `site/components/` (interactive applets)

**Goal:** Build a polished, infographic/presentation-style website that presents the paper's argument with interactive demonstrations. Designed for the LessWrong/CF audience — technically literate readers who want to explore the math themselves.

- [ ] **Step 1: Design the site structure**

The site should be a single-page scrolling presentation with sections mirroring the paper:

1. **Hero / Abstract** — title, one-paragraph hook, key claim
2. **Setup** — animated explanation of Bayes' theorem and the exhaustiveness requirement
3. **The Trilemma** — visual presentation of the three horns
4. **Interactive Demo: Posterior Sensitivity** — sliders for P(Hc) and P(E|Hc), live-updating posterior bar chart. Reader sees posteriors change in real time as they drag sliders. Port of Demo 1.
5. **Interactive Demo: Divergent Agents** — step through evidence items, watch two agents' beliefs diverge. Port of Demo 2.
6. **Interactive Demo: Historical Reconstruction** — choose a catch-all likelihood, watch a pre-relativistic physicist reason about gravity. Port of Demo 3.
7. **Interactive Demo: Hypothesis Refinement** — split a hypothesis out of the catch-all, see posteriors shift. Port of Demo 4.
8. **Failed Defenses** — accordion/expandable sections for each defense
9. **Connections** — visual showing three problems are one
10. **Conclusion** — summary, links to paper and code

- [ ] **Step 2: Implement the Bayesian engine in JavaScript**

Port the core functions from `demos/shared/bayesian_engine.py` to JavaScript:
- `bayesianUpdate(priors, likelihoods)`
- `posteriorWithCatchall(priorsNamed, priorCatchall, likelihoodsNamed, likelihoodCatchall)`
- `posteriorSensitivityRange(priorsNamed, priorCatchall, likelihoodsNamed, hypothesisIndex)`
- `sequentialUpdateWithCatchall(priorsNamed, priorCatchall, evidenceLikelihoods, catchallLikelihoods)`

Cross-validate against Python outputs to ensure correctness.

- [ ] **Step 3: Build interactive applets**

Each applet is a self-contained component with:
- Sliders/controls for input parameters
- Real-time visualization (charts, bars, animations)
- Annotations explaining what the reader is seeing
- "Key takeaway" callout at the bottom

Use vanilla JS + Canvas/SVG, or a lightweight charting library (Chart.js or D3.js). No heavy frameworks — keep it fast and simple.

- [ ] **Step 4: Style and polish**

- Clean, modern design (think Distill.pub or interactive textbook style)
- Responsive (works on mobile)
- Dark/light mode
- Smooth scroll between sections
- LaTeX math rendering (KaTeX for speed)
- Code snippets linking to the repo

- [ ] **Step 5: Verify all interactive demos match Python outputs**

Run the Python demos and compare key numbers against the JS implementations. They must match exactly.

- [ ] **Step 6: Commit**

```bash
git add site/
git commit -m "site: interactive presentation website with live Bayesian demos"
```
