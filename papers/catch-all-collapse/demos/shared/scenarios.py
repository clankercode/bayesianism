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
