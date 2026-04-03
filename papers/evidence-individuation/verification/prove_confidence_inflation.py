"""
Numerical verification of the Confidence Inflation Conjecture proof.

CONJECTURE: When p + q >= 1, p > q > 0, delta in (0, 0.5), and all observations
are positive, Bob's log-likelihood ratio is at least as large as Alice's
for all n >= 1.

PROOF STRUCTURE:
  (A) f(1) = 0 (equality at n=1).          [Algebraic]
  (B) f'(n) is increasing for n >= 1.      [Algebraic: c_p * c_q * t^{2n} < 1]
  (C) f'(1) >= 0.                          [Reduced to Phi(x) >= R*h(R)]

This script verifies all three parts and the sub-lemmas.
"""

import numpy as np
import sys


# ---------------------------------------------------------------------------
# Core computations
# ---------------------------------------------------------------------------

def compute_f(p, q, delta, n_values):
    """Compute f(n) = LLR_Bob(n) - LLR_Alice(n) for given parameters."""
    a = 1.0 - delta
    b = delta
    n = np.asarray(n_values, dtype=float)

    r_H = p * a + (1 - p) * b
    r_nH = q * a + (1 - q) * b
    C = np.log(r_H / r_nH)

    llr_bob = n * C
    alice_num = p * a**n + (1 - p) * b**n
    alice_den = q * a**n + (1 - q) * b**n
    llr_alice = np.log(alice_num / alice_den)

    return llr_bob - llr_alice


def compute_f_prime(p, q, delta, n_values):
    """Compute f'(n) = C - [w(n,p) - w(n,q)] * ln(a/b)."""
    a = 1.0 - delta
    b = delta
    n = np.asarray(n_values, dtype=float)

    r_H = p * a + (1 - p) * b
    r_nH = q * a + (1 - q) * b
    C = np.log(r_H / r_nH)

    def w(n_arr, s):
        return s * a**n_arr / (s * a**n_arr + (1 - s) * b**n_arr)

    return C - (w(n, p) - w(n, q)) * np.log(a / b)


def h(x):
    """h(x) = ln(x)/(x-1), extended by h(1) = 1."""
    x = np.asarray(x, dtype=float)
    result = np.where(np.abs(x - 1) < 1e-12, 1.0, np.log(np.maximum(x, 1e-300)) / np.where(np.abs(x-1) < 1e-300, 1.0, x - 1))
    return result


# ---------------------------------------------------------------------------
# Part A: f(1) = 0
# ---------------------------------------------------------------------------

def verify_part_A():
    """Verify f(1) = 0 for many parameter combinations."""
    print("=" * 70)
    print("PART A: f(1) = 0")
    print("=" * 70)

    max_err = 0.0
    total = 0

    for p in np.arange(0.51, 1.00, 0.05):
        for q in np.arange(0.01, p, 0.05):
            for delta in np.arange(0.01, 0.50, 0.05):
                total += 1
                val = compute_f(p, q, delta, [1.0])[0]
                max_err = max(max_err, abs(val))

    print(f"  Tested {total} configs. Max |f(1)|: {max_err:.2e}")
    ok = max_err < 1e-14
    print(f"  RESULT: {'PASS' if ok else 'FAIL'}\n")
    return ok


# ---------------------------------------------------------------------------
# Part B: f'(n) is increasing when p + q >= 1
# ---------------------------------------------------------------------------

def verify_part_B():
    """Verify c_p * c_q * t^{2n} < 1 for all n >= 1 when p + q >= 1."""
    print("=" * 70)
    print("PART B: c_p * c_q * t^{2n} < 1 (=> f'(n) increasing)")
    print("=" * 70)

    # Analytic argument:
    # c_p*c_q = (1-p)(1-q)/(pq) <= 1 when p+q >= 1.
    # t^{2n} = (b/a)^{2n} < 1 since b < a and n >= 1.
    # Product < 1.

    violations = 0
    total = 0
    max_product = 0.0

    for p in np.arange(0.51, 1.00, 0.02):
        for q in np.arange(0.01, p, 0.02):
            if p + q < 1.0 - 1e-10:
                continue
            for delta in np.arange(0.01, 0.50, 0.02):
                total += 1
                cp = (1 - p) / p
                cq = (1 - q) / q
                t = delta / (1 - delta)
                # Check at n=1 (worst case since t^{2n} is largest)
                product = cp * cq * t * t
                max_product = max(max_product, product)
                if product >= 1.0 - 1e-12:
                    violations += 1

    print(f"  Tested {total} configs at n=1 (worst case).")
    print(f"  Max c_p*c_q*t^2: {max_product:.10f}")
    print(f"  Violations: {violations}")

    # Also verify (1-p)(1-q) <= pq when p+q >= 1
    max_ratio = 0.0
    for p in np.arange(0.505, 1.00, 0.005):
        for q in np.arange(0.005, p, 0.005):
            if p + q < 1.0 - 1e-10:
                continue
            ratio = (1 - p) * (1 - q) / (p * q)
            max_ratio = max(max_ratio, ratio)
    print(f"  Max (1-p)(1-q)/(pq) when p+q>=1: {max_ratio:.10f} (should be <= 1)")

    ok = violations == 0 and max_ratio <= 1.0 + 1e-10
    print(f"  RESULT: {'PASS' if ok else 'FAIL'}\n")
    return ok


# ---------------------------------------------------------------------------
# Part C: f'(1) >= 0
# ---------------------------------------------------------------------------

def verify_part_C_direct():
    """Direct numerical verification that f'(1) >= 0 when p + q >= 1."""
    print("=" * 70)
    print("PART C (numerical): f'(1) >= 0")
    print("=" * 70)

    violations = 0
    total = 0
    min_val = float('inf')
    min_params = None

    for p in np.arange(0.505, 1.000, 0.005):
        for q in np.arange(0.005, p, 0.005):
            if p + q < 1.0 - 1e-10:
                continue
            for delta in np.arange(0.005, 0.500, 0.005):
                total += 1
                val = compute_f_prime(p, q, delta, [1.0])[0]
                if val < min_val:
                    min_val = val
                    min_params = (p, q, delta)
                if val < -1e-10:
                    violations += 1

    print(f"  Tested {total} configs.")
    print(f"  Min f'(1): {min_val:.6e}")
    if min_params:
        print(f"  At p={min_params[0]:.3f}, q={min_params[1]:.3f}, delta={min_params[2]:.3f}")
    print(f"  Violations: {violations}")
    ok = violations == 0
    print(f"  RESULT: {'PASS' if ok else 'FAIL'}\n")
    return ok


def verify_part_C_key_inequality():
    """Verify the key inequality A*h(A/B) >= R*h(R).

    Where A = 1+p(R-1), B = 1+q(R-1), R = a/b, p > q, p+q >= 1.
    """
    print("=" * 70)
    print("PART C (key inequality): A*h(A/B) >= R*h(R)")
    print("=" * 70)

    violations = 0
    total = 0
    min_ratio = float('inf')

    for p in np.arange(0.505, 1.000, 0.005):
        for q in np.arange(0.005, p, 0.005):
            if p + q < 1.0 - 1e-10:
                continue
            for R in np.concatenate([np.arange(1.01, 5.0, 0.1), np.arange(5.0, 100.0, 1.0)]):
                total += 1
                A = 1 + p * (R - 1)
                B = 1 + q * (R - 1)
                x = A / B
                lhs_val = A * float(h(x))
                rhs_val = R * float(h(R))
                ratio = lhs_val / rhs_val
                if ratio < min_ratio:
                    min_ratio = ratio
                if lhs_val < rhs_val - 1e-10:
                    violations += 1

    print(f"  Tested {total} configs.")
    print(f"  Min ratio A*h(A/B) / [R*h(R)]: {min_ratio:.10f}")
    print(f"  Violations: {violations}")
    ok = violations == 0
    print(f"  RESULT: {'PASS' if ok else 'FAIL'}\n")
    return ok


def verify_part_C_monotonicity_in_M():
    """Verify that A*h(A/B) is increasing in M = 1 + m(R-1), where m = (p+q)/2.

    Uses the identity: d/dM [(M^2 - w^2) ln((M+w)/(M-w)) / (2w)] = M/w * ln((M+w)/(M-w)) - 1 >= 1 > 0.
    """
    print("=" * 70)
    print("PART C (Step 1): d/dM [A*h(A/B)] > 0 (minimum at p+q=1)")
    print("=" * 70)

    violations = 0
    total = 0
    min_deriv = float('inf')

    for R in np.concatenate([np.arange(1.01, 5.0, 0.1), np.arange(5.0, 50.0, 1.0)]):
        for s in np.arange(0.01, 1.0, 0.01):  # s = p - q
            w = s * (R - 1) / 2
            for M in np.arange(1 + (R-1)/2 + 0.01, R * 5, 0.5):  # M >= (R+1)/2
                if M <= w:
                    continue
                total += 1
                deriv = M / w * np.log((M + w) / (M - w)) - 1
                if deriv < min_deriv:
                    min_deriv = deriv
                if deriv < -1e-10:
                    violations += 1

    print(f"  Tested {total} configs.")
    print(f"  Min derivative: {min_deriv:.10f} (should be >= 1)")
    print(f"  Violations: {violations}")
    ok = violations == 0
    print(f"  RESULT: {'PASS' if ok else 'FAIL'}\n")
    return ok


def verify_part_C_Phi_decreasing():
    """Verify Phi(x) = (R+1)*x*ln(x)/((x+1)(x-1)) is decreasing on (1, R).

    Equivalently: psi(x) = (x^2 - 1) - (x^2 + 1)*ln(x) < 0 for x > 1.
    """
    print("=" * 70)
    print("PART C (Step 2): Phi(x) is decreasing on (1, R)")
    print("=" * 70)

    # Verify psi(x) < 0 for x > 1
    x_vals = np.linspace(1.001, 100.0, 100000)
    psi_vals = (x_vals**2 - 1) - (x_vals**2 + 1) * np.log(x_vals)

    max_psi = np.max(psi_vals)
    print(f"  Max psi(x) for x in (1, 100]: {max_psi:.10f} (should be < 0)")

    # Verify the chain of derivatives:
    # psi(1) = 0, psi'(x) = mu(x) = x - 1/x - 2x*ln(x)
    # mu(1) = 0, mu'(x) = -1 + 1/x^2 - 2*ln(x)
    # mu'(1) = 0, mu''(x) = -2/x^3 - 2/x < 0

    mu_double_prime = lambda x: -2.0 / x**3 - 2.0 / x
    mu_dp_vals = mu_double_prime(x_vals)
    all_negative = np.all(mu_dp_vals < 0)
    print(f"  mu''(x) < 0 for all x > 1: {all_negative}")

    mu_prime = lambda x: -1 + 1.0 / x**2 - 2 * np.log(x)
    mp_vals = mu_prime(x_vals)
    all_neg_mp = np.all(mp_vals < 0)
    print(f"  mu'(x) < 0 for all x > 1: {all_neg_mp}")

    mu = lambda x: x - 1.0 / x - 2 * x * np.log(x)
    mu_vals = mu(x_vals)
    all_neg_mu = np.all(mu_vals < 0)
    print(f"  mu(x) < 0 for all x > 1: {all_neg_mu}")

    all_neg_psi = np.all(psi_vals < 0)
    print(f"  psi(x) < 0 for all x > 1: {all_neg_psi}")

    # Verify Phi is decreasing for various R
    R_vals = [1.5, 2.0, 3.0, 5.0, 10.0, 50.0]
    all_decreasing = True
    for R in R_vals:
        x_range = np.linspace(1.001, R - 0.001, 10000)
        Phi_vals = (R + 1) * x_range * np.log(x_range) / ((x_range + 1) * (x_range - 1))
        diffs = np.diff(Phi_vals)
        if not np.all(diffs <= 1e-12):
            print(f"  Phi NOT decreasing for R={R}!")
            all_decreasing = False
    print(f"  Phi(x) decreasing on (1, R) for tested R values: {all_decreasing}")

    # Verify the AM-GM inequality (R+1)/2 >= R*ln(R)/(R-1) for R >= 1
    R_test = np.linspace(1.001, 100.0, 100000)
    lhs = (R_test + 1) / 2
    rhs = R_test * np.log(R_test) / (R_test - 1)
    am_gm_ok = np.all(lhs >= rhs - 1e-10)
    print(f"  (R+1)/2 >= R*ln(R)/(R-1) for R >= 1: {am_gm_ok}")

    ok = all_neg_psi and all_decreasing and am_gm_ok and all_negative and all_neg_mp and all_neg_mu
    print(f"  RESULT: {'PASS' if ok else 'FAIL'}\n")
    return ok


# ---------------------------------------------------------------------------
# Full conjecture: f(n) >= 0 for all n >= 1
# ---------------------------------------------------------------------------

def verify_full_conjecture():
    """Exhaustive verification of f(n) >= 0 for integer n in [1, 200]."""
    print("=" * 70)
    print("FULL CONJECTURE: f(n) >= 0 for n in [1, 200]")
    print("=" * 70)

    violations = 0
    total = 0
    min_f = float('inf')
    min_params = None
    n_ints = np.arange(1, 201, dtype=float)

    for p in np.arange(0.51, 1.00, 0.01):
        for q in np.arange(0.01, p, 0.01):
            if p + q < 1.0 - 1e-10:
                continue
            for delta in np.arange(0.01, 0.50, 0.01):
                total += 1
                f_vals = compute_f(p, q, delta, n_ints)
                mn = np.min(f_vals)
                if mn < min_f:
                    min_f = mn
                    idx = np.argmin(f_vals)
                    min_params = (p, q, delta, n_ints[idx])
                if mn < -1e-10:
                    violations += 1

    print(f"  Tested {total} parameter combos, n from 1 to 200.")
    print(f"  Min f(n): {min_f:.6e}")
    if min_params:
        print(f"  At p={min_params[0]:.2f}, q={min_params[1]:.2f}, delta={min_params[2]:.2f}, n={min_params[3]:.0f}")
    print(f"  Violations: {violations}")
    ok = violations == 0
    print(f"  RESULT: {'PASS' if ok else 'FAIL'}\n")
    return ok


# ---------------------------------------------------------------------------
# Main
# ---------------------------------------------------------------------------

def main():
    print("=" * 70)
    print("CONFIDENCE INFLATION CONJECTURE: PROOF VERIFICATION")
    print("=" * 70)
    print()
    print("Proof structure:")
    print("  (A) f(1) = 0")
    print("  (B) f'(n) increasing when p+q >= 1")
    print("  (C) f'(1) >= 0 when p+q >= 1")
    print("  => f(n) >= 0 for all n >= 1")
    print()

    results = []
    results.append(("Part A: f(1)=0", verify_part_A()))
    results.append(("Part B: f'(n) increasing", verify_part_B()))
    results.append(("Part C (numerical): f'(1)>=0", verify_part_C_direct()))
    results.append(("Part C (key ineq): A*h(A/B)>=R*h(R)", verify_part_C_key_inequality()))
    results.append(("Part C (Step 1): monotone in M", verify_part_C_monotonicity_in_M()))
    results.append(("Part C (Step 2): Phi decreasing", verify_part_C_Phi_decreasing()))
    results.append(("Full conjecture: f(n)>=0", verify_full_conjecture()))

    print("=" * 70)
    print("SUMMARY")
    print("=" * 70)
    all_pass = True
    for name, ok in results:
        status = "PASS" if ok else "FAIL"
        print(f"  {name}: {status}")
        if not ok:
            all_pass = False

    print()
    if all_pass:
        print("ALL CHECKS PASSED. The proof is numerically verified.")
    else:
        print("SOME CHECKS FAILED.")

    return 0 if all_pass else 1


if __name__ == "__main__":
    raise SystemExit(main())
