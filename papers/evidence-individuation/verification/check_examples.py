"""Numerical verification of the specific examples used in the paper.

Claims to verify:
1. Medical diagnosis: 3 correlated symptoms. Dr. Alice (~60%) vs Dr. Bob (~90%+).
2. News cascade: 1 AP report echoed by n outlets. Naive agent at ~99% vs informed ~75%.
3. Correlated studies: Meta-analysis with overlapping cohorts overstates effect sizes.
"""

import numpy as np


# ---------------------------------------------------------------------------
# Helpers
# ---------------------------------------------------------------------------

def bayes_update(prior, lik_h, lik_nh):
    """Return posterior P(H|E) given prior, P(E|H), P(E|~H)."""
    num = prior * lik_h
    denom = num + (1 - prior) * lik_nh
    if denom == 0:
        return 0.5
    return num / denom


# ---------------------------------------------------------------------------
# Example 1: Medical Diagnosis
# ---------------------------------------------------------------------------

def verify_medical_diagnosis():
    """Three correlated symptoms (fever, rash, joint pain) for lupus.

    The symptoms are driven by a common inflammatory process.  Under lupus,
    the inflammatory marker is active with probability 0.90; under no-lupus
    it is active with probability 0.10.  Each symptom appears with high
    probability (0.90) when the marker is active and low probability (0.10)
    when it is not.

    Alice knows about the common inflammatory marker and marginalises over it.
    Bob treats the three symptoms as conditionally independent given lupus.
    """
    print("=== Example 1: Medical Diagnosis (Lupus) ===")

    prior_lupus = 0.15  # base rate (lupus prevalence in rheumatology referrals)

    # Latent inflammatory marker
    p_marker_lupus = 0.90     # P(marker active | lupus)
    p_marker_no_lupus = 0.10  # P(marker active | no lupus)

    # P(symptom present | marker active) and P(symptom present | marker inactive)
    p_sym_active = 0.90
    p_sym_inactive = 0.10

    # All three symptoms are present
    symptoms = [1, 1, 1]
    n = len(symptoms)

    # --- Alice: correct joint likelihood marginalising over marker ---
    def joint_lik_alice(p_marker):
        lik = 0.0
        for m in [0, 1]:
            p_m = p_marker if m == 1 else (1 - p_marker)
            p_s = p_sym_active if m == 1 else p_sym_inactive
            # All n symptoms present
            lik += p_m * (p_s ** n)
        return lik

    lik_alice_lupus = joint_lik_alice(p_marker_lupus)
    lik_alice_no = joint_lik_alice(p_marker_no_lupus)

    post_alice = bayes_update(prior_lupus, lik_alice_lupus, lik_alice_no)

    # --- Bob: treats symptoms as independent ---
    # Marginal P(symptom | H) = P(marker|H)*P(sym|active) + P(~marker|H)*P(sym|inactive)
    def marginal_sym(p_marker):
        return p_marker * p_sym_active + (1 - p_marker) * p_sym_inactive

    marg_lupus = marginal_sym(p_marker_lupus)
    marg_no = marginal_sym(p_marker_no_lupus)

    lik_bob_lupus = marg_lupus ** n
    lik_bob_no = marg_no ** n

    post_bob = bayes_update(prior_lupus, lik_bob_lupus, lik_bob_no)

    print(f"  Prior P(lupus) = {prior_lupus}")
    print(f"  Alice's joint likelihood (lupus):    {lik_alice_lupus:.6f}")
    print(f"  Alice's joint likelihood (no lupus): {lik_alice_no:.6f}")
    print(f"  Bob's factored likelihood (lupus):   {lik_bob_lupus:.6f}")
    print(f"  Bob's factored likelihood (no lupus):{lik_bob_no:.6f}")
    print(f"  Alice posterior P(lupus|symptoms) = {post_alice:.4f}")
    print(f"  Bob posterior P(lupus|symptoms)   = {post_bob:.4f}")

    # Check: Alice ~60%, Bob ~90%+
    alice_ok = 0.45 < post_alice < 0.75
    bob_ok = post_bob > 0.90
    divergence_ok = post_bob - post_alice > 0.25

    print(f"  Alice in [0.45, 0.75]: {alice_ok}  (actual: {post_alice:.4f})")
    print(f"  Bob > 0.90:           {bob_ok}  (actual: {post_bob:.4f})")
    print(f"  Divergence > 0.25:    {divergence_ok}  (actual: {post_bob - post_alice:.4f})")

    ok = alice_ok and bob_ok and divergence_ok
    print(f"  RESULT: {'PASS' if ok else 'FAIL'}")
    print()
    return ok


# ---------------------------------------------------------------------------
# Example 2: News Cascade
# ---------------------------------------------------------------------------

def verify_news_cascade():
    """1 AP report echoed by n outlets.

    The AP report is the original observation.  Each outlet independently
    decides to republish with high probability if AP published, and low
    probability otherwise (editorial judgment adds a tiny bit of independence).

    Informed agent: Knows all outlets sourced from AP.  Effectively treats
    the n echoes as providing no new information beyond the original report.

    Naive agent: Treats each outlet as an independent source.
    """
    print("=== Example 2: News Cascade ===")

    prior = 0.50  # prior on the reported event being true

    # Original AP report quality
    p_ap_true = 0.85   # P(AP reports | event true)
    p_ap_false = 0.20   # P(AP reports | event false)

    # Echo probability: each outlet republishes if AP published
    p_echo_given_ap = 0.95   # P(outlet publishes | AP published)
    p_echo_no_ap = 0.02      # P(outlet publishes | AP didn't publish)

    n_echoes = 10

    # --- Informed agent (Alice) ---
    # All outlets echoed = AP published.  She conditions on AP having published.
    # P(all echoes | event true) = P(AP|true) * P(echoes|AP)^n + P(~AP|true) * P(echoes|~AP)^n
    # Since all echoed, AP must have published (or a tiny chance they didn't).
    def lik_informed(p_ap):
        # Marginalise over whether AP published
        p_ap_pub = p_ap
        p_echoes_given_ap = p_echo_given_ap ** n_echoes
        p_echoes_no_ap = p_echo_no_ap ** n_echoes
        return p_ap_pub * p_echoes_given_ap + (1 - p_ap_pub) * p_echoes_no_ap

    lik_informed_true = lik_informed(p_ap_true)
    lik_informed_false = lik_informed(p_ap_false)
    post_informed = bayes_update(prior, lik_informed_true, lik_informed_false)

    # --- Naive agent (Bob) ---
    # Treats each outlet as independent.
    # Marginal P(outlet publishes | event true)
    #   = P(AP|true)*P(echo|AP) + P(~AP|true)*P(echo|~AP)
    def marginal_outlet(p_ap):
        return p_ap * p_echo_given_ap + (1 - p_ap) * p_echo_no_ap

    marg_true = marginal_outlet(p_ap_true)
    marg_false = marginal_outlet(p_ap_false)

    # Bob also sees the AP report itself + n echoes.  For the original report:
    lik_bob_true = p_ap_true * (marg_true ** n_echoes)
    lik_bob_false = p_ap_false * (marg_false ** n_echoes)

    post_bob = bayes_update(prior, lik_bob_true, lik_bob_false)

    print(f"  Prior P(event) = {prior}")
    print(f"  Number of echo outlets: {n_echoes}")
    print(f"  Informed posterior: {post_informed:.4f}")
    print(f"  Naive posterior:    {post_bob:.4f}")

    # Check: informed ~75%, naive ~99%
    informed_ok = 0.60 < post_informed < 0.90
    naive_ok = post_bob > 0.95
    divergence_ok = post_bob - post_informed > 0.15

    print(f"  Informed in [0.60, 0.90]: {informed_ok}  (actual: {post_informed:.4f})")
    print(f"  Naive > 0.95:            {naive_ok}  (actual: {post_bob:.4f})")
    print(f"  Divergence > 0.15:       {divergence_ok}  (actual: {post_bob - post_informed:.4f})")

    ok = informed_ok and naive_ok and divergence_ok
    print(f"  RESULT: {'PASS' if ok else 'FAIL'}")
    print()
    return ok


# ---------------------------------------------------------------------------
# Example 3: Correlated Studies (Meta-analysis)
# ---------------------------------------------------------------------------

def verify_correlated_studies():
    """Meta-analysis with overlapping cohorts.

    k studies each examine a treatment effect.  The studies share a
    fraction rho of their subjects (overlapping cohort).

    True effect: normal(mu_true, sigma^2/N) per study if independent.
    But with overlap, the effective sample size is less than k*N.

    We show the naive meta-analytic estimate (treating studies as independent)
    overstates precision compared to the correct estimate that accounts
    for overlap.
    """
    print("=== Example 3: Correlated Studies (Meta-analysis) ===")

    k = 5            # number of studies
    n_per_study = 100  # subjects per study
    rho = 0.60       # fraction of subjects shared across studies
    mu_true = 0.3    # true effect size
    sigma = 1.0      # per-observation noise

    # Variance of a single study mean: sigma^2 / n
    var_single = sigma ** 2 / n_per_study

    # --- Naive meta-analysis: treat studies as independent ---
    # Combined variance = var_single / k
    var_naive = var_single / k

    # --- Correct meta-analysis: account for correlation ---
    # Correlation between study means due to shared subjects:
    #   Cor(X_bar_i, X_bar_j) = rho  (fraction of shared subjects)
    # Var of average of k correlated studies:
    #   Var = (var_single / k) * [1 + (k-1)*rho]
    var_correct = (var_single / k) * (1 + (k - 1) * rho)

    # Precision (inverse variance) — used as weight in Bayesian updating
    precision_naive = 1.0 / var_naive
    precision_correct = 1.0 / var_correct

    # Bayesian posterior with flat (diffuse) prior:
    # Posterior precision = prior_precision + data_precision
    # With very diffuse prior, posterior precision ≈ data precision
    # So posterior width ~ sqrt(1/precision)
    width_naive = np.sqrt(var_naive)
    width_correct = np.sqrt(var_correct)

    overconfidence_ratio = width_correct / width_naive

    # Simulate one realisation to show point estimate divergence
    rng = np.random.default_rng(42)
    # Generate shared subjects
    n_shared = int(rho * n_per_study)
    n_unique = n_per_study - n_shared
    shared_data = rng.normal(mu_true, sigma, size=n_shared)

    study_means = []
    for _ in range(k):
        unique_data = rng.normal(mu_true, sigma, size=n_unique)
        full_data = np.concatenate([shared_data, unique_data])
        study_means.append(np.mean(full_data))

    study_means = np.array(study_means)
    naive_combined = np.mean(study_means)  # point estimate is same either way

    print(f"  Number of studies: {k}")
    print(f"  Subjects per study: {n_per_study}")
    print(f"  Overlap fraction: {rho}")
    print(f"  True effect: {mu_true}")
    print()
    print(f"  Single study SE:   {np.sqrt(var_single):.4f}")
    print(f"  Naive combined SE: {width_naive:.4f}")
    print(f"  Correct combined SE: {width_correct:.4f}")
    print(f"  Overconfidence ratio (correct/naive): {overconfidence_ratio:.2f}x")
    print(f"  Naive precision inflation: {precision_naive/precision_correct:.2f}x")
    print()

    # Study means (simulated)
    print(f"  Simulated study means: {study_means.round(4)}")
    print(f"  Combined estimate: {naive_combined:.4f}")
    print()

    # 95% CI comparison
    ci_naive = (naive_combined - 1.96 * width_naive, naive_combined + 1.96 * width_naive)
    ci_correct = (naive_combined - 1.96 * width_correct, naive_combined + 1.96 * width_correct)
    print(f"  Naive 95% CI:   [{ci_naive[0]:.4f}, {ci_naive[1]:.4f}] (width {ci_naive[1]-ci_naive[0]:.4f})")
    print(f"  Correct 95% CI: [{ci_correct[0]:.4f}, {ci_correct[1]:.4f}] (width {ci_correct[1]-ci_correct[0]:.4f})")

    # Checks
    wider = width_correct > width_naive
    ratio_big = overconfidence_ratio > 1.5
    precision_inflation = precision_naive / precision_correct > 2.0

    print(f"\n  Correct CI wider:      {wider}")
    print(f"  Ratio > 1.5x:         {ratio_big}  (actual: {overconfidence_ratio:.2f})")
    print(f"  Precision inflated >2x: {precision_inflation}  (actual: {precision_naive/precision_correct:.2f})")

    ok = wider and ratio_big and precision_inflation
    print(f"  RESULT: {'PASS' if ok else 'FAIL'}")
    print()
    return ok


# ---------------------------------------------------------------------------
# Main
# ---------------------------------------------------------------------------

def main():
    print("Evidence Individuation: Paper Examples Verification")
    print("=" * 60)
    print()

    results = []
    results.append(("medical_diagnosis", verify_medical_diagnosis()))
    results.append(("news_cascade", verify_news_cascade()))
    results.append(("correlated_studies", verify_correlated_studies()))

    print("=" * 60)
    print("SUMMARY")
    print("=" * 60)
    all_pass = True
    for name, ok in results:
        status = "PASS" if ok else "FAIL"
        print(f"  {name}: {status}")
        if not ok:
            all_pass = False

    print()
    if all_pass:
        print("All example checks PASSED.")
    else:
        print("Some example checks FAILED.")

    return 0 if all_pass else 1


if __name__ == "__main__":
    raise SystemExit(main())
