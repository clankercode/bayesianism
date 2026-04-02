"""
Evidence individuation engine: joint vs independent Bayesian updates.

Corresponds to the paper's core argument that Bayesianism is silent on
what counts as "one piece of evidence." When correlated observations
are treated as independent, posteriors diverge arbitrarily from the
correct joint update.

Alice: updates on the joint observation (correct).
Bob:   updates sequentially treating observations as independent (double-counts).
"""
import numpy as np
from typing import Dict, List, Optional


def joint_update(
    prior_h: float,
    joint_likelihood_h: float,
    joint_likelihood_not_h: float,
) -> float:
    """Alice's update: single update on the joint observation.

    Computes P(H | X1,...,Xn) using the correct joint likelihoods
    that account for the correlation structure among observations.

    Args:
        prior_h: Prior probability P(H).
        joint_likelihood_h: P(X1,...,Xn | H), computed from the full model.
        joint_likelihood_not_h: P(X1,...,Xn | ~H), computed from the full model.

    Returns:
        Posterior P(H | X1,...,Xn).
    """
    num_h = prior_h * joint_likelihood_h
    num_not_h = (1 - prior_h) * joint_likelihood_not_h
    evidence = num_h + num_not_h
    return num_h / evidence


def sequential_independent_update(
    prior_h: float,
    marginal_likelihoods_h: List[float],
    marginal_likelihoods_not_h: List[float],
) -> float:
    """Bob's update: sequential updates treating observations as independent.

    Feeds each observation through Bayes' rule one at a time, using the
    marginal likelihood P(Xi|H) as though the observations were independent.
    This is mathematically equivalent to updating on the product of marginals:
      P(X1,...,Xn|H) ~ prod_i P(Xi|H)
    which double-counts the shared latent signal when observations are correlated.

    Args:
        prior_h: Prior probability P(H).
        marginal_likelihoods_h: [P(Xi|H) for each observation i].
        marginal_likelihoods_not_h: [P(Xi|~H) for each observation i].

    Returns:
        Posterior P(H | X1,...,Xn) under the (incorrect) independence assumption.
    """
    current = prior_h
    for lik_h, lik_not_h in zip(marginal_likelihoods_h, marginal_likelihoods_not_h):
        num_h = current * lik_h
        num_not_h = (1 - current) * lik_not_h
        current = num_h / (num_h + num_not_h)
    return current


def correlated_evidence_model(
    n: int,
    signal_strength_h: float = 0.7,
    signal_strength_not_h: float = 0.3,
    noise: float = 0.05,
    observation: Optional[str] = None,
) -> Dict:
    """Generate joint and marginal likelihoods for n correlated observations.

    Model:
      Binary hypothesis H.
      Latent signal Z ~ Bernoulli(signal_strength_h)   under H,
                        Bernoulli(signal_strength_not_h) under ~H.
      Each observation X_i = Z XOR Bernoulli(noise).
        i.e. P(X_i = 1 | Z = 1) = 1 - noise
             P(X_i = 1 | Z = 0) = noise

    Given Z, the X_i are conditionally independent, but marginally they
    are correlated — the shared latent Z is the source of correlation.
    The effective correlation between any pair X_i, X_j increases as
    noise -> 0.

    By default, we condition on all observations being 1 (the "all positive"
    pattern), which is the most dramatic case for double-counting.

    Args:
        n: Number of observations.
        signal_strength_h: P(Z=1 | H).
        signal_strength_not_h: P(Z=1 | ~H).
        noise: Bit-flip probability.
        observation: Pattern of observations. 'all_positive' (default) means
            all X_i = 1. Can also be 'all_negative' for all X_i = 0.

    Returns:
        Dict with keys:
            'joint_likelihood_h': P(X1,...,Xn | H)
            'joint_likelihood_not_h': P(X1,...,Xn | ~H)
            'marginal_likelihoods_h': [P(Xi | H)] for i in 1..n
            'marginal_likelihoods_not_h': [P(Xi | ~H)] for i in 1..n
            'params': dict of model parameters
    """
    if observation is None or observation == 'all_positive':
        # P(X_i = 1 | Z = 1) and P(X_i = 1 | Z = 0)
        p_xi_given_z1 = 1.0 - noise
        p_xi_given_z0 = noise
    elif observation == 'all_negative':
        # P(X_i = 0 | Z = 1) and P(X_i = 0 | Z = 0)
        p_xi_given_z1 = noise
        p_xi_given_z0 = 1.0 - noise
    else:
        raise ValueError(f"Unknown observation pattern: {observation}")

    # --- Joint likelihoods (marginalizing over Z) ---
    # P(X1,...,Xn | H) = P(Z=1|H) * prod_i P(Xi|Z=1) + P(Z=0|H) * prod_i P(Xi|Z=0)
    #                   = P(Z=1|H) * p_xi_given_z1^n  + P(Z=0|H) * p_xi_given_z0^n
    joint_likelihood_h = (
        signal_strength_h * (p_xi_given_z1 ** n)
        + (1 - signal_strength_h) * (p_xi_given_z0 ** n)
    )
    joint_likelihood_not_h = (
        signal_strength_not_h * (p_xi_given_z1 ** n)
        + (1 - signal_strength_not_h) * (p_xi_given_z0 ** n)
    )

    # --- Marginal likelihoods (each Xi separately, ignoring Z) ---
    # P(Xi = 1 | H) = P(Z=1|H) * P(Xi=1|Z=1) + P(Z=0|H) * P(Xi=1|Z=0)
    marginal_h = signal_strength_h * p_xi_given_z1 + (1 - signal_strength_h) * p_xi_given_z0
    marginal_not_h = signal_strength_not_h * p_xi_given_z1 + (1 - signal_strength_not_h) * p_xi_given_z0

    # All marginals are identical (exchangeable model)
    marginal_likelihoods_h = [marginal_h] * n
    marginal_likelihoods_not_h = [marginal_not_h] * n

    return {
        'joint_likelihood_h': joint_likelihood_h,
        'joint_likelihood_not_h': joint_likelihood_not_h,
        'marginal_likelihoods_h': marginal_likelihoods_h,
        'marginal_likelihoods_not_h': marginal_likelihoods_not_h,
        'params': {
            'n': n,
            'signal_strength_h': signal_strength_h,
            'signal_strength_not_h': signal_strength_not_h,
            'noise': noise,
            'observation': observation or 'all_positive',
        },
    }


def posterior_divergence(
    alice_posterior: float,
    bob_posterior: float,
) -> Dict[str, float]:
    """Compute divergence metrics between Alice's and Bob's posteriors.

    Args:
        alice_posterior: P(H|E) from joint update (correct).
        bob_posterior: P(H|E) from sequential independent update (double-counted).

    Returns:
        Dict with:
            'absolute_diff': |alice - bob|
            'ratio': bob / alice (> 1 means Bob is more confident)
            'log_ratio': log10(bob / alice)
    """
    abs_diff = abs(alice_posterior - bob_posterior)

    # Handle edge cases for ratio computation
    if alice_posterior == 0:
        ratio = float('inf') if bob_posterior > 0 else 1.0
    else:
        ratio = bob_posterior / alice_posterior

    if ratio <= 0 or np.isinf(ratio):
        log_ratio = float('inf') if ratio > 1 else float('-inf')
    else:
        log_ratio = np.log10(ratio)

    return {
        'absolute_diff': abs_diff,
        'ratio': ratio,
        'log_ratio': log_ratio,
    }


def compute_divergence_curve(
    n_range: range,
    prior_h: float = 0.5,
    **model_kwargs,
) -> Dict:
    """Compute Alice vs Bob posteriors for a range of observation counts.

    Sweeps the number of observations n and tracks how the gap between
    the joint update (Alice) and the independent update (Bob) grows.

    Args:
        n_range: Range of n values to compute.
        prior_h: Prior P(H).
        **model_kwargs: Passed to correlated_evidence_model (signal_strength_h,
            signal_strength_not_h, noise, observation).

    Returns:
        Dict with:
            'n_values': list of n
            'alice_posteriors': list of Alice's posteriors
            'bob_posteriors': list of Bob's posteriors
            'divergences': list of divergence dicts (from posterior_divergence)
    """
    n_values = list(n_range)
    alice_posteriors = []
    bob_posteriors = []
    divergences = []

    for n in n_values:
        model = correlated_evidence_model(n, **model_kwargs)

        alice = joint_update(prior_h, model['joint_likelihood_h'],
                             model['joint_likelihood_not_h'])
        bob = sequential_independent_update(prior_h, model['marginal_likelihoods_h'],
                                            model['marginal_likelihoods_not_h'])

        alice_posteriors.append(alice)
        bob_posteriors.append(bob)
        divergences.append(posterior_divergence(alice, bob))

    return {
        'n_values': n_values,
        'alice_posteriors': alice_posteriors,
        'bob_posteriors': bob_posteriors,
        'divergences': divergences,
    }
