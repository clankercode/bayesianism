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
