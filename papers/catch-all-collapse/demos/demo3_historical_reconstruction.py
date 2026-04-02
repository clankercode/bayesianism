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
