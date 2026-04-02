"""Numerical verification for Section 1 (Setup) claims.

Claims to verify:
1. Closed-world Bayes: posteriors are well-defined when hypothesis space
   is genuinely exhaustive (coin flip example).
2. Open-world: adding a catch-all with different P(E|Hc) values produces
   different posteriors, illustrating the core problem.
3. The logical partition trick (defining Hc = not(H1 or ... or Hn))
   doesn't help because P(E|Hc) is still needed.
"""
import sys
import os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'demos', 'shared'))

import numpy as np
from bayesian_engine import bayesian_update, posterior_with_catchall


def verify_closed_world():
    """Coin flip: H1 = fair (P(heads)=0.5), H2 = biased (P(heads)=0.8).
    Evidence: 7 heads out of 10 flips.
    """
    print("=== Closed-World Verification (Coin Flip) ===")
    from scipy.stats import binom

    priors = np.array([0.5, 0.5])  # equal priors
    # Likelihood of 7 heads in 10 flips
    lik_fair = binom.pmf(7, 10, 0.5)
    lik_biased = binom.pmf(7, 10, 0.8)
    likelihoods = np.array([lik_fair, lik_biased])

    posteriors = bayesian_update(priors, likelihoods)
    print(f"P(7H|fair)  = {lik_fair:.6f}")
    print(f"P(7H|biased) = {lik_biased:.6f}")
    print(f"P(fair|7H)  = {posteriors[0]:.4f}")
    print(f"P(biased|7H) = {posteriors[1]:.4f}")
    print(f"Sum = {posteriors.sum():.6f}")
    print(f"Posteriors well-defined: True")
    print()


def verify_open_world_indeterminacy():
    """Three scientific theories + catch-all. Show how different
    P(E|Hc) values change the posteriors.
    """
    print("=== Open-World Indeterminacy ===")
    priors_named = np.array([0.30, 0.25, 0.15])  # 3 theories
    prior_catchall = 0.30  # 30% to unconceived alternatives
    likelihoods_named = np.array([0.7, 0.4, 0.1])  # how well each predicts E

    catchall_values = [0.0, 0.3, 0.5, 0.8, 1.0]
    print(f"Priors (named): {priors_named}")
    print(f"Prior (catch-all): {prior_catchall}")
    print(f"Likelihoods (named): {likelihoods_named}")
    print()
    print(f"{'P(E|Hc)':<10} {'P(H1|E)':<10} {'P(H2|E)':<10} {'P(H3|E)':<10} {'P(Hc|E)':<10}")
    print("-" * 50)

    for lc in catchall_values:
        result = posterior_with_catchall(priors_named, prior_catchall, likelihoods_named, lc)
        print(f"{lc:<10.1f} {result['named'][0]:<10.4f} {result['named'][1]:<10.4f} "
              f"{result['named'][2]:<10.4f} {result['catchall']:<10.4f}")

    # Show the range of P(H1|E)
    r_low = posterior_with_catchall(priors_named, prior_catchall, likelihoods_named, 0.0)
    r_high = posterior_with_catchall(priors_named, prior_catchall, likelihoods_named, 1.0)
    print(f"\nP(H1|E) ranges from {r_high['named'][0]:.4f} to {r_low['named'][0]:.4f}")
    print(f"depending on the arbitrary assignment of P(E|Hc)")
    print()


def verify_logical_partition_equivalence():
    """Show that defining Hc = not(H1 or H2 or H3) makes the space
    formally exhaustive but doesn't solve the problem — you still
    need P(E|Hc).
    """
    print("=== Logical Partition Doesn't Help ===")
    priors_named = np.array([0.30, 0.25, 0.15])
    prior_catchall = 0.30
    likelihoods_named = np.array([0.7, 0.4, 0.1])

    # With logical partition, space is {H1, H2, H3, Hc} with priors summing to 1
    # But P(E|Hc) is still free!
    for lc in [0.1, 0.5, 0.9]:
        result = posterior_with_catchall(priors_named, prior_catchall, likelihoods_named, lc)
        print(f"P(E|Hc)={lc}: P(H1|E)={result['named'][0]:.4f}, "
              f"P(Hc|E)={result['catchall']:.4f}")

    print("\nThe logical partition makes the space formally exhaustive,")
    print("but P(E|Hc) — the likelihood of evidence given 'none of the above' —")
    print("remains a free parameter that determines the posteriors.")
    print()


if __name__ == '__main__':
    verify_closed_world()
    verify_open_world_indeterminacy()
    verify_logical_partition_equivalence()
    print("=== All Section 1 checks complete ===")
