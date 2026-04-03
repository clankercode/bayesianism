"""
Verification script for the Confidence Inflation Conjecture proof.

The conjecture (reduced to likelihood ratios, all-positive observations):

    LR_Bob >= LR_Alice  for all n >= 2

where:
    LR_Alice = [p*(1-d)^n + (1-p)*d^n] / [q*(1-d)^n + (1-q)*d^n]
    LR_Bob   = [p*(1-d) + (1-p)*d]^n / [q*(1-d) + (1-q)*d]^n

Key reformulation: Let a = 1-d, b = d (so a > b > 0, a+b = 1), r = a/b > 1.
Define f(t) = [p*t + (1-p)] / [q*t + (1-q)]   (a Moebius transform)

Then: LR_Alice = f(r^n), and LR_Bob = [f(r)]^n.

So the conjecture is: [f(r)]^n >= f(r^n) for all n >= 2, r > 1, p+q >= 1, p > q.

Equivalently, defining h(s) = log f(e^s) for s > 0:
  n * h(u) >= h(n*u)  where u = log r > 0.

This says h is "super-linear" or equivalently that h(s)/s is non-increasing.

We verify:
1. The reformulation f(r^n) = LR_Alice and [f(r)]^n = LR_Bob
2. That g(n) = n*log(f(r)) - log(f(r^n)) >= 0 for n >= 2
3. The derivative g'(n) >= 0 approach
4. The concavity of h(s) = log f(e^s)
5. Extensive numerical sweeps
"""

import numpy as np
from itertools import product


def f(t, p, q):
    """Moebius transform: f(t) = [p*t + (1-p)] / [q*t + (1-q)]"""
    return (p * t + (1 - p)) / (q * t + (1 - q))


def lr_alice(n, p, q, delta):
    """Alice's likelihood ratio for all-positive observations."""
    a = 1 - delta
    b = delta
    num = p * a**n + (1 - p) * b**n
    den = q * a**n + (1 - q) * b**n
    return num / den


def lr_bob(n, p, q, delta):
    """Bob's likelihood ratio for all-positive observations."""
    a = 1 - delta
    b = delta
    rH = p * a + (1 - p) * b
    rNH = q * a + (1 - q) * b
    return (rH / rNH) ** n


def h(s, p, q):
    """h(s) = log f(e^s) where f is the Moebius transform.

    f(t) = (p*t + 1-p) / (q*t + 1-q)

    For large s (t -> inf): f(t) -> p/q, so h(s) -> log(p/q).
    We can rewrite: f(t) = p/q * (1 + (1-p)/(p*t)) / (1 + (1-q)/(q*t))
    So h(s) = log(p/q) + log(1 + (1-p)/(p*t)) - log(1 + (1-q)/(q*t))

    For numerical stability with large s, use this asymptotic form.
    """
    if s > 500:  # t = e^s would overflow; use asymptotic form
        # h(s) -> log(p/q) with exponentially small corrections
        return np.log(p / q)
    t = np.exp(s)
    return np.log(f(t, p, q))


def h_prime(s, p, q):
    """Derivative of h(s) = log f(e^s).

    f(t) = (p*t + (1-p)) / (q*t + (1-q))
    f'(t) = (p*(q*t + 1-q) - q*(p*t + 1-p)) / (q*t + 1-q)^2
          = (p*(1-q) - q*(1-p)) / (q*t + 1-q)^2
          = (p - q) / (q*t + 1-q)^2

    h(s) = log f(e^s)
    h'(s) = f'(e^s) * e^s / f(e^s)
           = (p - q) * e^s / [(q*e^s + 1-q)^2] * [(q*e^s + 1-q) / (p*e^s + 1-p)]
           = (p - q) * e^s / [(q*e^s + 1-q) * (p*e^s + 1-p)]
    """
    t = np.exp(s)
    return (p - q) * t / ((q * t + (1 - q)) * (p * t + (1 - p)))


def h_double_prime(s, p, q):
    """Second derivative of h(s) by numerical differentiation."""
    eps = 1e-7
    return (h_prime(s + eps, p, q) - h_prime(s - eps, p, q)) / (2 * eps)


def h_double_prime_exact(s, p, q):
    """Exact second derivative of h(s).

    h'(s) = (p-q)*t / [(q*t + 1-q)*(p*t + 1-p)]  where t = e^s

    Let A = q*t + 1-q, B = p*t + 1-p.
    h'(s) = (p-q)*t / (A*B)

    d/ds [t] = t
    d/ds [A] = q*t
    d/ds [B] = p*t

    h''(s) = d/ds [(p-q)*t / (A*B)]
           = (p-q) * [t*(A*B) - t*(q*t*B + p*t*A)] / (A*B)^2
           = (p-q)*t * [A*B - t*(q*B + p*A)] / (A*B)^2

    Numerator factor: A*B - t*(q*B + p*A)
    = (q*t + 1-q)*(p*t + 1-p) - t*[q*(p*t + 1-p) + p*(q*t + 1-q)]
    = (q*t + 1-q)*(p*t + 1-p) - t*[2pq*t + q(1-p) + p(1-q)]

    Let's expand (q*t + 1-q)*(p*t + 1-p):
    = pq*t^2 + (1-p)*q*t + p*(1-q)*t + (1-p)*(1-q)
    = pq*t^2 + [q - pq + p - pq]*t + (1-p)(1-q)
    = pq*t^2 + [p + q - 2pq]*t + (1-p)(1-q)

    And t*[2pq*t + q(1-p) + p(1-q)]:
    = 2pq*t^2 + [q - pq + p - pq]*t
    = 2pq*t^2 + [p + q - 2pq]*t

    Difference: pq*t^2 - 2pq*t^2 + (1-p)(1-q)
    = -pq*t^2 + (1-p)(1-q)

    So h''(s) = (p-q)*t * [(1-p)(1-q) - pq*t^2] / (A*B)^2
    """
    t = np.exp(s)
    A = q * t + (1 - q)
    B = p * t + (1 - p)
    numerator_factor = (1 - p) * (1 - q) - p * q * t**2
    return (p - q) * t * numerator_factor / (A * B)**2


# ============================================================
# Test 1: Verify the reformulation
# ============================================================
def test_reformulation():
    """Check that f(r^n) = LR_Alice and [f(r)]^n = LR_Bob."""
    print("=" * 60)
    print("TEST 1: Verify reformulation")
    print("=" * 60)

    configs = [
        (0.7, 0.3, 0.05),
        (0.8, 0.2, 0.10),
        (0.6, 0.4, 0.01),
        (0.9, 0.1, 0.20),
    ]

    all_ok = True
    for p, q, delta in configs:
        a = 1 - delta
        b = delta
        r = a / b
        for n in [1, 2, 5, 10, 50]:
            # Alice
            alice = lr_alice(n, p, q, delta)
            alice_via_f = f(r**n, p, q)

            # Bob
            bob = lr_bob(n, p, q, delta)
            bob_via_f = f(r, p, q)**n

            ok_a = abs(alice - alice_via_f) / max(abs(alice), 1e-15) < 1e-10
            ok_b = abs(bob - bob_via_f) / max(abs(bob), 1e-15) < 1e-10

            if not (ok_a and ok_b):
                print(f"  FAIL: p={p}, q={q}, d={delta}, n={n}")
                print(f"    Alice: {alice} vs f(r^n)={alice_via_f}")
                print(f"    Bob:   {bob} vs f(r)^n={bob_via_f}")
                all_ok = False

    print(f"  Reformulation correct: {'PASS' if all_ok else 'FAIL'}")
    print()
    return all_ok


# ============================================================
# Test 2: Verify h is concave (h'' <= 0) for s >= s0 where s0 = log(r)
# ============================================================
def test_h_concavity():
    """Check that h''(s) <= 0 for s >= 0 when p + q >= 1.

    From the exact formula:
    h''(s) = (p-q)*t * [(1-p)(1-q) - pq*t^2] / (A*B)^2

    Since p > q, (p-q) > 0, t > 0, (A*B)^2 > 0.
    Sign of h'' is determined by: (1-p)(1-q) - pq*t^2

    This is <= 0 when t^2 >= (1-p)(1-q)/(pq)
    i.e., t >= sqrt((1-p)(1-q)/(pq))

    At s = 0 (t = 1): (1-p)(1-q) - pq
    = 1 - p - q + pq - pq = 1 - p - q

    When p + q >= 1, this is <= 0, so h''(0) <= 0.
    Since (1-p)(1-q) - pq*t^2 is decreasing in t for t > 0,
    h''(s) <= 0 for all s >= 0 when p + q >= 1.
    """
    print("=" * 60)
    print("TEST 2: Verify h is concave on [0, inf) when p+q >= 1")
    print("=" * 60)

    configs = [
        (0.7, 0.3),  # p+q = 1.0
        (0.8, 0.2),  # p+q = 1.0
        (0.9, 0.1),  # p+q = 1.0
        (0.6, 0.4),  # p+q = 1.0
        (0.8, 0.3),  # p+q = 1.1
        (0.9, 0.5),  # p+q = 1.4
        (0.7, 0.5),  # p+q = 1.2
        (0.55, 0.45),  # p+q = 1.0
        (0.99, 0.01),  # p+q = 1.0
        (0.51, 0.50),  # p+q = 1.01
    ]

    all_ok = True
    for p, q in configs:
        # Check analytic condition: at t=1 (s=0), sign is 1 - p - q
        sign_at_0 = 1 - p - q

        # Check numerically at many points
        ss = np.linspace(0, 20, 10000)
        max_h2 = -np.inf
        for s in ss:
            h2 = h_double_prime_exact(s, p, q)
            if h2 > max_h2:
                max_h2 = h2

        ok = max_h2 <= 1e-12
        if not ok:
            print(f"  FAIL: p={p}, q={q}, p+q={p+q:.2f}, max h''={max_h2:.6e}")
            all_ok = False
        else:
            print(f"  p={p}, q={q}, p+q={p+q:.2f}: h'' <= {max_h2:.2e} -- OK")

    print(f"\n  Concavity verified: {'PASS' if all_ok else 'FAIL'}")
    print()
    return all_ok


# ============================================================
# Test 3: Verify the key inequality [f(r)]^n >= f(r^n) via g(n)
# ============================================================
def test_g_nonneg():
    """Check g(n) = n*log(f(r)) - log(f(r^n)) >= 0 for n >= 2."""
    print("=" * 60)
    print("TEST 3: Verify g(n) >= 0 for n >= 2")
    print("=" * 60)

    configs = [
        (0.7, 0.3, 0.05),
        (0.8, 0.2, 0.10),
        (0.6, 0.4, 0.01),
        (0.9, 0.1, 0.20),
        (0.55, 0.45, 0.05),
        (0.99, 0.01, 0.40),
        (0.8, 0.3, 0.15),
        (0.51, 0.50, 0.01),
    ]

    all_ok = True
    for p, q, delta in configs:
        a = 1 - delta
        b = delta
        r = a / b
        u = np.log(r)  # Work in log space to avoid overflow

        min_g = np.inf
        for n_val in range(2, 201):
            # g(n) = n*h(u) - h(n*u) where h(s) = log f(e^s)
            h_u = h(u, p, q)
            h_nu = h(n_val * u, p, q)
            g_val = n_val * h_u - h_nu

            if g_val < min_g:
                min_g = g_val

        ok = min_g >= -1e-12
        if not ok:
            print(f"  FAIL: p={p}, q={q}, d={delta}, min g={min_g:.6e}")
            all_ok = False
        else:
            print(f"  p={p}, q={q}, d={delta}: min g(n)={min_g:.6e} -- OK")

    print(f"\n  g(n) >= 0 verified: {'PASS' if all_ok else 'FAIL'}")
    print()
    return all_ok


# ============================================================
# Test 4: Verify h(s)/s is non-increasing for s > 0
# ============================================================
def test_h_over_s():
    """Check that h(s)/s is non-increasing for s > 0.

    Since h(0) = log f(1) = log 1 = 0 and h is concave on [0, inf),
    by a standard result, h(s)/s is non-increasing for s > 0.

    This gives: h(nu)/nu <= h(u)/u for nu >= u > 0,
    i.e., h(nu) <= (nu/u)*h(u) = n*h(u).
    So n*h(u) >= h(nu), which is exactly g(n) >= 0.
    """
    print("=" * 60)
    print("TEST 4: Verify h(s)/s is non-increasing")
    print("=" * 60)

    configs = [
        (0.7, 0.3),
        (0.8, 0.2),
        (0.6, 0.4),
        (0.9, 0.1),
        (0.55, 0.45),
        (0.8, 0.3),
    ]

    all_ok = True
    for p, q in configs:
        ss = np.linspace(0.01, 30, 5000)
        ratios = [h(s, p, q) / s for s in ss]

        # Check monotonically non-increasing
        violations = 0
        max_increase = 0
        for i in range(len(ratios) - 1):
            increase = ratios[i + 1] - ratios[i]
            if increase > 1e-12:
                violations += 1
                max_increase = max(max_increase, increase)

        ok = violations == 0
        if not ok:
            print(f"  FAIL: p={p}, q={q}: {violations} violations, max increase={max_increase:.2e}")
            all_ok = False
        else:
            print(f"  p={p}, q={q}: h(s)/s non-increasing -- OK (range [{ratios[0]:.6f}, {ratios[-1]:.6f}])")

    print(f"\n  h(s)/s non-increasing: {'PASS' if all_ok else 'FAIL'}")
    print()
    return all_ok


# ============================================================
# Test 5: Verify h(0) = 0
# ============================================================
def test_h_at_zero():
    """Check h(0) = log f(1) = 0."""
    print("=" * 60)
    print("TEST 5: Verify h(0) = 0")
    print("=" * 60)

    configs = [(0.7, 0.3), (0.8, 0.2), (0.9, 0.1), (0.6, 0.4)]
    all_ok = True
    for p, q in configs:
        val = f(1.0, p, q)
        ok = abs(val - 1.0) < 1e-15
        print(f"  p={p}, q={q}: f(1)={val:.15f}, h(0)=log(f(1))={np.log(val):.2e} -- {'OK' if ok else 'FAIL'}")
        if not ok:
            all_ok = False

    print(f"\n  h(0) = 0: {'PASS' if all_ok else 'FAIL'}")
    print()
    return all_ok


# ============================================================
# Test 6: Verify the proof's key lemma via analytic h'' formula
# ============================================================
def test_analytic_h_double_prime():
    """Verify the exact h'' formula against numerical differentiation."""
    print("=" * 60)
    print("TEST 6: Verify exact h'' formula")
    print("=" * 60)

    configs = [(0.7, 0.3), (0.8, 0.2), (0.9, 0.1)]
    all_ok = True

    for p, q in configs:
        ss = np.linspace(0.1, 10, 100)
        max_err = 0
        for s in ss:
            exact = h_double_prime_exact(s, p, q)
            numer = h_double_prime(s, p, q)
            err = abs(exact - numer) / max(abs(exact), 1e-15)
            max_err = max(max_err, err)

        ok = max_err < 1e-4
        print(f"  p={p}, q={q}: max relative error = {max_err:.2e} -- {'OK' if ok else 'FAIL'}")
        if not ok:
            all_ok = False

    print(f"\n  Formula verified: {'PASS' if all_ok else 'FAIL'}")
    print()
    return all_ok


# ============================================================
# Test 7: Extensive parameter sweep
# ============================================================
def test_extensive_sweep():
    """Sweep over many (p, q, delta, n) configurations."""
    print("=" * 60)
    print("TEST 7: Extensive parameter sweep")
    print("=" * 60)

    ps = np.arange(0.51, 1.0, 0.02)
    qs_offsets = np.arange(0.01, 0.50, 0.02)
    deltas = np.arange(0.01, 0.50, 0.02)
    ns = list(range(2, 51)) + [100, 200, 500]

    violations = 0
    total = 0

    for p in ps:
        for q_off in qs_offsets:
            q = p - q_off
            if q <= 0 or q >= p:
                continue
            if p + q < 1.0 - 1e-12:
                continue  # Only test p + q >= 1

            for delta in deltas:
                a = 1 - delta
                b = delta
                r = a / b
                u = np.log(r)

                for n in ns:
                    total += 1
                    # Work in log space: g(n) = n*h(u) - h(n*u) >= 0
                    h_u = h(u, p, q)
                    h_nu = h(n * u, p, q)
                    g_val = n * h_u - h_nu

                    if g_val < -1e-10:
                        violations += 1
                        if violations <= 5:
                            print(f"  VIOLATION: p={p:.2f}, q={q:.2f}, d={delta:.2f}, n={n}: "
                                  f"g(n)={g_val:.6e}")

    print(f"\n  Total configurations: {total}")
    print(f"  Violations: {violations}")
    print(f"  RESULT: {'PASS' if violations == 0 else 'FAIL'}")
    print()
    return violations == 0


# ============================================================
# Test 8: Check that g'(n) >= 0 (derivative approach)
# ============================================================
def test_g_prime():
    """Check g'(n) = log(f(r)) - h'(n*u)*u >= 0 where u = log(r).

    g(n) = n*log(f(r)) - log(f(r^n)) = n*h(u) - h(n*u) where u = log(r).
    g'(n) = h(u) - h'(n*u)*u

    Since h is concave and h(0) = 0:
    h(u) >= h(nu) + h'(nu)*(u - nu) = h(nu) - (n-1)*u*h'(nu)

    But we need: h(u) >= u*h'(nu).

    By concavity of h and h(0)=0:
    h(u)/u >= h'(u) >= h'(nu)  (since h' is decreasing by h'' <= 0)

    Wait, that gives h(u) >= u*h'(u) >= u*h'(nu), which is exactly g'(n) >= 0!

    Let's verify this chain numerically.
    """
    print("=" * 60)
    print("TEST 8: Verify g'(n) >= 0")
    print("=" * 60)

    configs = [
        (0.7, 0.3, 0.05),
        (0.8, 0.2, 0.10),
        (0.6, 0.4, 0.01),
        (0.9, 0.1, 0.20),
        (0.55, 0.45, 0.05),
    ]

    all_ok = True
    for p, q, delta in configs:
        r = (1 - delta) / delta
        u = np.log(r)
        h_u = h(u, p, q)

        min_gp = np.inf
        for n_val in np.linspace(1, 200, 1000):
            gp = h_u - h_prime(n_val * u, p, q) * u
            if gp < min_gp:
                min_gp = gp

        ok = min_gp >= -1e-12
        if not ok:
            print(f"  FAIL: p={p}, q={q}, d={delta}: min g'={min_gp:.6e}")
            all_ok = False
        else:
            print(f"  p={p}, q={q}, d={delta}: min g'(n)={min_gp:.6e} -- OK")

    # Also verify the chain: h(u)/u >= h'(u) >= h'(nu) for n >= 1
    print("\n  Verifying chain: h(u)/u >= h'(u) >= h'(nu):")
    for p, q, delta in configs:
        r = (1 - delta) / delta
        u = np.log(r)

        ratio = h(u, p, q) / u
        hp_u = h_prime(u, p, q)

        # h(u)/u >= h'(u) by concavity + h(0)=0
        ok1 = ratio >= hp_u - 1e-12

        # h'(u) >= h'(nu) for n >= 1 by h'' <= 0
        hp_nu_max = max(h_prime(n * u, p, q) for n in np.linspace(1, 100, 500))
        ok2 = hp_u >= hp_nu_max - 1e-12

        print(f"    p={p}, q={q}, d={delta}: h(u)/u={ratio:.6f} >= h'(u)={hp_u:.6f}: {ok1}, "
              f"h'(u) >= max h'(nu)={hp_nu_max:.6f}: {ok2}")
        if not (ok1 and ok2):
            all_ok = False

    print(f"\n  g'(n) >= 0 verified: {'PASS' if all_ok else 'FAIL'}")
    print()
    return all_ok


# ============================================================
# Test 9: Verify n=2 base case directly
# ============================================================
def test_n2_base_case():
    """For n=2, verify [f(r)]^2 >= f(r^2) algebraically.

    [f(r)]^2 = [(p*r + 1-p)/(q*r + 1-q)]^2
    f(r^2) = (p*r^2 + 1-p)/(q*r^2 + 1-q)

    Need: (p*r + 1-p)^2 * (q*r^2 + 1-q) >= (p*r^2 + 1-p) * (q*r + 1-q)^2
    """
    print("=" * 60)
    print("TEST 9: Direct n=2 base case verification")
    print("=" * 60)

    all_ok = True
    ps = np.arange(0.51, 1.0, 0.01)

    for p in ps:
        for q in np.arange(max(0.01, 1 - p), p, 0.01):
            if p + q < 1.0 - 1e-12:
                continue
            for r in np.exp(np.linspace(0.01, 5, 200)):
                lhs = (p * r + (1 - p))**2 * (q * r**2 + (1 - q))
                rhs = (p * r**2 + (1 - p)) * (q * r + (1 - q))**2

                if lhs < rhs - 1e-8 * max(abs(rhs), 1):
                    print(f"  VIOLATION: p={p:.2f}, q={q:.2f}, r={r:.4f}: lhs-rhs={lhs-rhs:.6e}")
                    all_ok = False

    print(f"  n=2 base case: {'PASS' if all_ok else 'FAIL'}")
    print()
    return all_ok


# ============================================================
# Main
# ============================================================
def main():
    print("Confidence Inflation Conjecture -- Proof Verification")
    print("=" * 60)
    print()

    results = []
    results.append(("reformulation", test_reformulation()))
    results.append(("h_concavity", test_h_concavity()))
    results.append(("g_nonneg", test_g_nonneg()))
    results.append(("h_over_s", test_h_over_s()))
    results.append(("h_at_zero", test_h_at_zero()))
    results.append(("analytic_h_pp", test_analytic_h_double_prime()))
    results.append(("g_prime", test_g_prime()))
    results.append(("n2_base_case", test_n2_base_case()))
    results.append(("extensive_sweep", test_extensive_sweep()))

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
        print("ALL CHECKS PASSED -- proof structure verified numerically.")
    else:
        print("SOME CHECKS FAILED.")

    return 0 if all_pass else 1


if __name__ == "__main__":
    raise SystemExit(main())
