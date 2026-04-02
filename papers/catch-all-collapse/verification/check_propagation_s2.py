"""Numerical verification for the Alice/Bob example in Section 2 (The Catch-All Trilemma).

Alice and Bob agree on all priors and named likelihoods but disagree only on
P(E | Hc), the catch-all likelihood.

Section 2 (Horn A) states:
    Priors:     P(H1)=0.30, P(H2)=0.25, P(H3)=0.15, P(Hc)=0.30
    Likelihoods: P(E|H1)=0.7, P(E|H2)=0.4, P(E|H3)=0.6
    Alice: P(E|Hc) = 0.1
    Bob:   P(E|Hc) = 0.9

Expected posteriors from the text:
    Alice: P(H1|E)=0.49, P(H2|E)=0.23, P(H3|E)=0.21, P(Hc|E)=0.07
    Bob:   P(H1|E)=0.31, P(H2|E)=0.15, P(H3|E)=0.13, P(Hc|E)=0.40
"""

import sys


def bayesian_update_with_catchall(priors, named_likelihoods, catchall_prior, catchall_likelihood):
    """Compute posteriors for named hypotheses plus a catch-all.

    Parameters
    ----------
    priors : list of float
        Prior probabilities for named hypotheses H1..Hn.
    named_likelihoods : list of float
        Likelihoods P(E|Hi) for named hypotheses.
    catchall_prior : float
        Prior probability P(Hc).
    catchall_likelihood : float
        Likelihood P(E|Hc).

    Returns
    -------
    dict with keys 'named_posteriors' (list) and 'catchall_posterior' (float)
    """
    assert abs(sum(priors) + catchall_prior - 1.0) < 1e-9, (
        f"Priors must sum to 1: named={sum(priors)}, catchall={catchall_prior}"
    )
    assert len(priors) == len(named_likelihoods)

    # Total evidence P(E)
    pe_named = sum(p * l for p, l in zip(priors, named_likelihoods))
    pe_catchall = catchall_prior * catchall_likelihood
    pe = pe_named + pe_catchall

    named_posteriors = [(p * l) / pe for p, l in zip(priors, named_likelihoods)]
    catchall_posterior = pe_catchall / pe

    return {
        'named_posteriors': named_posteriors,
        'catchall_posterior': catchall_posterior,
        'pe': pe,
    }


def check_alice_bob():
    """Verify the Alice/Bob numerical example in Section 2, Horn A."""
    priors = [0.30, 0.25, 0.15]
    catchall_prior = 0.30
    likelihoods = [0.7, 0.4, 0.6]

    # Alice: P(E|Hc) = 0.1
    alice_catchall_lik = 0.1
    alice = bayesian_update_with_catchall(priors, likelihoods, catchall_prior, alice_catchall_lik)

    # Bob: P(E|Hc) = 0.9
    bob_catchall_lik = 0.9
    bob = bayesian_update_with_catchall(priors, likelihoods, catchall_prior, bob_catchall_lik)

    print("=== Alice/Bob Catch-All Example (Section 2, Horn A) ===")
    print()
    print("Setup:")
    print(f"  Priors: P(H1)={priors[0]}, P(H2)={priors[1]}, P(H3)={priors[2]}, P(Hc)={catchall_prior}")
    print(f"  Likelihoods: P(E|H1)={likelihoods[0]}, P(E|H2)={likelihoods[1]}, P(E|H3)={likelihoods[2]}")
    print(f"  Alice: P(E|Hc) = {alice_catchall_lik}")
    print(f"  Bob:   P(E|Hc) = {bob_catchall_lik}")
    print()

    # Text claims (from Section 2 table):
    # Alice: P(H1|E)=0.49, P(H2|E)=0.23, P(H3|E)=0.21, P(Hc|E)=0.07
    # Bob:   P(H1|E)=0.31, P(H2|E)=0.15, P(H3|E)=0.13, P(Hc|E)=0.40
    alice_claimed = [0.49, 0.23, 0.21, 0.07]
    bob_claimed   = [0.31, 0.15, 0.13, 0.40]

    alice_computed = alice['named_posteriors'] + [alice['catchall_posterior']]
    bob_computed   = bob['named_posteriors']   + [bob['catchall_posterior']]

    labels = ['P(H1|E)', 'P(H2|E)', 'P(H3|E)', 'P(Hc|E)']

    print(f"{'':12s} {'Alice (claimed)':>16s} {'Alice (computed)':>16s} {'Bob (claimed)':>14s} {'Bob (computed)':>15s}")
    print("-" * 75)

    tolerance = 0.005  # allow rounding to 2 decimal places
    all_ok = True
    for label, ac, acomp, bc, bcomp in zip(labels, alice_claimed, alice_computed, bob_claimed, bob_computed):
        a_ok = abs(ac - acomp) <= tolerance
        b_ok = abs(bc - bcomp) <= tolerance
        flag = '' if (a_ok and b_ok) else ' <-- MISMATCH'
        if not (a_ok and b_ok):
            all_ok = False
        print(f"  {label:10s} {ac:>16.2f} {acomp:>16.4f} {bc:>14.2f} {bcomp:>15.4f}{flag}")

    print()
    print(f"Alice P(E): {alice['pe']:.6f}")
    print(f"Bob   P(E): {bob['pe']:.6f}")
    print()

    # Also verify the broader claim: as P(E|Hc) ranges from 0 to 1,
    # P(H1|E) for Alice/Bob spans from ~0.30 to ~0.53 (per Section 3 forward reference).
    print("=== Posterior range for H1 as P(E|Hc) varies over [0, 1] ===")
    lambda_vals = [0.0, 0.1, 0.2, 0.3, 0.4, 0.5, 0.6, 0.7, 0.8, 0.9, 1.0]
    h1_posteriors = []
    for lam in lambda_vals:
        result = bayesian_update_with_catchall(priors, likelihoods, catchall_prior, lam)
        h1_posteriors.append(result['named_posteriors'][0])
    print(f"  P(E|Hc)=0.0 -> P(H1|E)={h1_posteriors[0]:.4f}")
    print(f"  P(E|Hc)=1.0 -> P(H1|E)={h1_posteriors[-1]:.4f}")
    print(f"  Range: [{min(h1_posteriors):.4f}, {max(h1_posteriors):.4f}]  "
          f"(spread: {max(h1_posteriors) - min(h1_posteriors):.4f})")
    print()
    # Section 2 claims: "posteriors for H1 can range from 0.30 to 0.53"
    claimed_min, claimed_max = 0.30, 0.53
    range_ok = (abs(min(h1_posteriors) - claimed_min) <= 0.02 and
                abs(max(h1_posteriors) - claimed_max) <= 0.02)
    print(f"  Section 2 claims range ~[{claimed_min}, {claimed_max}]: {'OK' if range_ok else 'MISMATCH'}")
    if not range_ok:
        all_ok = False

    print()
    if all_ok:
        print("RESULT: All checks PASSED")
    else:
        print("RESULT: Some checks FAILED -- review mismatches above")
        sys.exit(1)


if __name__ == '__main__':
    check_alice_bob()
