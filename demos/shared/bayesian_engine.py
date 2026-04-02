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
