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
