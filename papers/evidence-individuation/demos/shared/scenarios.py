"""Reusable scenario configurations for evidence individuation demos.

Each scenario defines priors, likelihoods or model parameters, and
narrative context for a concrete instance of the individuation problem.
"""
import numpy as np
from typing import Dict


def medical_diagnosis() -> Dict:
    """Lupus diagnosis: 3 correlated symptoms (fever, rash, joint pain).

    The symptoms share a common latent cause (systemic inflammation in lupus),
    so they are positively correlated under H (lupus) and less so under ~H
    (no lupus, symptoms from independent causes).

    Treating each symptom as independent evidence for lupus double-counts
    the information carried by the shared inflammatory process.

    Returns:
        Dict with:
            'prior_h': base rate of lupus
            'model_params': kwargs for correlated_evidence_model
            'labels': observation labels
            'description': narrative description
    """
    return {
        'prior_h': 0.05,
        'model_params': {
            'n': 3,
            'signal_strength_h': 0.8,      # P(inflammation | lupus) high
            'signal_strength_not_h': 0.15,  # P(inflammation | no lupus) low
            'noise': 0.10,                  # some symptom variability
        },
        'labels': ['Fever', 'Rash', 'Joint pain'],
        'description': (
            'Lupus diagnosis from 3 correlated symptoms. Fever, rash, and '
            'joint pain are all driven by a shared latent process (systemic '
            'inflammation). Treating them as independent evidence overstates '
            'diagnostic confidence.'
        ),
    }


def news_cascade(n_outlets: int = 10) -> Dict:
    """AP wire report echoed by n outlets.

    A single AP wire story (latent signal Z) is reprinted by n outlets.
    Under H (the story is accurate), the AP report is very likely positive.
    Under ~H (the story is inaccurate), a positive AP report is less likely
    but still possible (editorial failure).

    Each outlet's report is nearly a copy of the AP story, adding only
    small independent noise. Treating n outlets as n independent
    confirmations wildly overstates the evidence.

    Args:
        n_outlets: Number of news outlets reprinting the story.

    Returns:
        Dict with prior, model params, description.
    """
    return {
        'prior_h': 0.5,
        'model_params': {
            'n': n_outlets,
            'signal_strength_h': 0.9,      # P(AP positive | story true) high
            'signal_strength_not_h': 0.2,   # P(AP positive | story false) low
            'noise': 0.02,                  # outlets almost always copy AP verbatim
        },
        'labels': [f'Outlet {i+1}' for i in range(n_outlets)],
        'description': (
            f'{n_outlets} news outlets all reporting the same story. Each outlet '
            'is reprinting an AP wire report with minimal independent verification. '
            'The shared latent source (the AP story) means these are not '
            'independent pieces of evidence.'
        ),
    }


def correlated_studies(n_studies: int = 5, overlap: float = 0.7) -> Dict:
    """Meta-analysis with overlapping patient cohorts.

    Multiple clinical studies draw from overlapping patient populations.
    The shared patients create a latent common factor (overlap acts like
    the signal strength, since the shared cohort dominates results).

    Under H (drug is effective), the shared cohort produces positive results.
    Under ~H (drug is ineffective), only noise drives positive findings.

    The overlap parameter controls how much of the evidence is shared vs
    truly independent. Higher overlap -> more double-counting.

    Args:
        n_studies: Number of studies in the meta-analysis.
        overlap: Fraction of patients shared across studies (0 to 1).

    Returns:
        Dict with prior, model params, description.
    """
    # Map overlap to signal strength: when overlap is high, the shared
    # cohort dominates, so signal_strength reflects the shared component.
    # noise reflects the independent component of each study.
    noise = 0.10 * (1 - overlap) + 0.01 * overlap  # less noise when more overlap

    return {
        'prior_h': 0.5,
        'model_params': {
            'n': n_studies,
            'signal_strength_h': 0.75,      # P(shared cohort positive | drug works)
            'signal_strength_not_h': 0.25,   # P(shared cohort positive | drug doesn't work)
            'noise': noise,
        },
        'labels': [f'Study {i+1}' for i in range(n_studies)],
        'overlap': overlap,
        'description': (
            f'Meta-analysis of {n_studies} studies with ~{int(overlap*100)}% patient '
            'overlap. The shared cohort creates strong correlation between study '
            'outcomes. Treating each study as independent evidence for drug '
            'efficacy inflates confidence beyond what the data supports.'
        ),
    }


def electromagnetic_unification() -> Dict:
    """Pre-Maxwell: electric and magnetic evidence treated independently.

    Before Maxwell, electric and magnetic phenomena were studied separately.
    Under H (electromagnetism is unified), both sets of phenomena share a
    common latent structure (the electromagnetic field). Under ~H (they
    are separate forces), observations would be independent.

    Faraday's experiments revealed the correlation. Someone who counted
    electric experiments and magnetic experiments as independent confirmations
    of "field theory" would have been double-counting the evidence from the
    shared underlying field.

    Returns:
        Dict with prior, model params, description.
    """
    return {
        'prior_h': 0.3,
        'model_params': {
            'n': 6,
            'signal_strength_h': 0.85,      # P(shared field active | unified)
            'signal_strength_not_h': 0.10,   # P(coincidental correlation | separate)
            'noise': 0.08,                   # some experimental noise
        },
        'labels': [
            'Faraday induction',
            'Electromagnetic rotation',
            'Magnetic field from current',
            'Electric field from magnet',
            'Lenz\'s law',
            'Self-induction',
        ],
        'description': (
            'Six electromagnetic experiments pre-Maxwell. Under the unified '
            'field hypothesis (H), these share a common latent structure. '
            'Treating each experiment as independent evidence for unification '
            'double-counts the information from the shared field. The correct '
            'joint update recognises that once the shared field is established, '
            'additional experiments add diminishing information.'
        ),
    }
