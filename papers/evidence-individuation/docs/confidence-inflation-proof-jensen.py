"""
Numerical verification and exploration of the Jensen's inequality approach
to proving the Confidence Inflation Conjecture.

The conjecture: LR_Bob >= LR_Alice, i.e.
    (r_H / r_{~H})^n >= [p*a^n + (1-p)*b^n] / [q*a^n + (1-q)*b^n]

where a = 1-delta, b = delta, r_H = p*a + (1-p)*b, r_{~H} = q*a + (1-q)*b.

Jensen's inequality tells us:
  - Alice's numerator = p*a^n + (1-p)*b^n >= (p*a + (1-p)*b)^n = r_H^n = Bob's numerator
  - Alice's denominator = q*a^n + (1-q)*b^n >= (q*a + (1-q)*b)^n = r_{~H}^n = Bob's denominator

So both Alice's num and denom are >= Bob's. We need to show the RATIO is <=.

Key insight to explore: define t = (b/a)^n = (delta/(1-delta))^n.
Then:
  Alice's LR = [p + (1-p)*t] / [q + (1-q)*t] * (a^n / a^n)  -- after factoring a^n
             = [p + (1-p)*t] / [q + (1-q)*t]

  Bob's LR = (r_H/r_{~H})^n

We need: (r_H/r_{~H})^n >= [p + (1-p)*t] / [q + (1-q)*t]

As n -> inf, t -> 0, so Alice's LR -> p/q, and Bob's LR -> inf.
At n=1, both LRs equal [p*a + (1-p)*b] / [q*a + (1-q)*b] = r_H/r_{~H} -- same!
  Actually, let me check: at n=1, Alice's LR = [p*a + (1-p)*b]/[q*a + (1-q)*b] = r_H/r_{~H} = Bob's LR.
  So at n=1 they are equal. For n >= 2 we need strict inequality.
"""

import numpy as np
from fractions import Fraction
import sys


def alice_lr(p, q, delta, n):
    """Alice's likelihood ratio: [p*a^n + (1-p)*b^n] / [q*a^n + (1-q)*b^n]"""
    a = 1 - delta
    b = delta
    num = p * a**n + (1 - p) * b**n
    denom = q * a**n + (1 - q) * b**n
    return num / denom


def bob_lr(p, q, delta, n):
    """Bob's likelihood ratio: (r_H / r_{~H})^n"""
    a = 1 - delta
    b = delta
    r_H = p * a + (1 - p) * b
    r_nH = q * a + (1 - q) * b
    return (r_H / r_nH) ** n


def alice_lr_normalized(p, q, delta, n):
    """Alice's LR after factoring out a^n: [p + (1-p)*t] / [q + (1-q)*t]
    where t = (delta/(1-delta))^n"""
    t = (delta / (1 - delta)) ** n
    return (p + (1 - p) * t) / (q + (1 - q) * t)


def test_basic_equality():
    """Verify that at n=1, Alice and Bob have the same LR."""
    print("=== Test: n=1 equality ===")
    configs = [
        (0.7, 0.3, 0.05),
        (0.8, 0.2, 0.10),
        (0.9, 0.1, 0.20),
        (0.6, 0.4, 0.15),
    ]
    for p, q, delta in configs:
        alr = alice_lr(p, q, delta, 1)
        blr = bob_lr(p, q, delta, 1)
        print(f"  p={p}, q={q}, delta={delta}: Alice LR={alr:.10f}, Bob LR={blr:.10f}, diff={abs(alr-blr):.2e}")
    print()


def test_jensen_components():
    """Show that Alice's num >= Bob's num and Alice's denom >= Bob's denom (Jensen)."""
    print("=== Test: Jensen's inequality on components ===")
    p, q, delta = 0.7, 0.3, 0.05
    a, b = 1 - delta, delta

    for n in [2, 5, 10, 20, 50]:
        alice_num = p * a**n + (1 - p) * b**n
        bob_num = (p * a + (1 - p) * b) ** n
        alice_denom = q * a**n + (1 - q) * b**n
        bob_denom = (q * a + (1 - q) * b) ** n

        print(f"  n={n}:")
        print(f"    Alice num = {alice_num:.6e}, Bob num = {bob_num:.6e}, ratio = {alice_num/bob_num:.6f}")
        print(f"    Alice den = {alice_denom:.6e}, Bob den = {bob_denom:.6e}, ratio = {alice_denom/bob_denom:.6f}")
        print(f"    Alice LR  = {alice_num/alice_denom:.6f}")
        print(f"    Bob LR    = {bob_num/bob_denom:.6f}")
        print(f"    Bob/Alice = {(bob_num/bob_denom) / (alice_num/alice_denom):.6f}")
    print()


def explore_ratio_structure():
    """Explore why denominator inflation dominates numerator inflation.

    Key insight: Define g(w) = w*a^n + (1-w)*b^n for the mixture.
    Alice LR = g(p)/g(q), Bob LR = (h(p)/h(q))^n where h(w) = w*a + (1-w)*b.

    Jensen says g(w) >= h(w)^n. But the question is: does g(p)/g(q) <= (h(p)/h(q))^n?

    Equivalent: does g(p) * h(q)^n <= g(q) * h(p)^n ?
    i.e. [p*a^n + (1-p)*b^n] * [q*a + (1-q)*b]^n <= [q*a^n + (1-q)*b^n] * [p*a + (1-p)*b]^n
    """
    print("=== Explore: ratio structure ===")
    p, q, delta = 0.7, 0.3, 0.05
    a, b = 1 - delta, delta

    for n in [2, 3, 5, 10, 20]:
        lhs = (p * a**n + (1 - p) * b**n) * (q * a + (1 - q) * b)**n
        rhs = (q * a**n + (1 - q) * b**n) * (p * a + (1 - p) * b)**n
        print(f"  n={n}: LHS={lhs:.6e}, RHS={rhs:.6e}, LHS<=RHS: {lhs <= rhs + 1e-15}, ratio={lhs/rhs:.10f}")
    print()


def explore_f_monotonicity():
    """The hint suggests defining f(w) = [w*a^n + (1-w)*b^n] as a function of w.
    Then Alice's LR = f(p)/f(q) where f depends on n.
    Bob's LR = (h(p)/h(q))^n where h(w) = w*a + (1-w)*b = w*(a-b) + b.

    Note f(w) = w*a^n + (1-w)*b^n = w*(a^n - b^n) + b^n. So f is linear in w!

    This means Alice's LR = [p*(a^n - b^n) + b^n] / [q*(a^n - b^n) + b^n].
    This is of the form (alpha*p + beta) / (alpha*q + beta) where alpha = a^n - b^n > 0
    and beta = b^n > 0.

    For a linear-fractional function phi(w) = (alpha*w + beta)/(alpha*w_0 + beta) evaluated
    at w=p vs w=q, we are asking about (alpha*p + beta)/(alpha*q + beta) vs (h(p)/h(q))^n.

    Let's explore this more carefully.
    """
    print("=== Explore: f(w) = w*a^n + (1-w)*b^n is LINEAR in w ===")
    print("  So Alice's LR = (p*A + B) / (q*A + B) where A = a^n - b^n, B = b^n")
    print("  And Bob's LR = ((p*C + D) / (q*C + D))^n where C = a - b, D = b")
    print()

    p, q, delta = 0.7, 0.3, 0.05
    a, b = 1 - delta, delta

    for n in [1, 2, 3, 5, 10, 20, 50]:
        A = a**n - b**n
        B = b**n
        C = a - b
        D = b

        alice = (p * A + B) / (q * A + B)
        bob = ((p * C + D) / (q * C + D)) ** n

        # Also write as: alice = (p*A/B + 1) / (q*A/B + 1) when dividing by B
        # And bob = ((p*C/D + 1) / (q*C/D + 1))^n
        # Let u = A/B = (a^n - b^n)/b^n = (a/b)^n - 1
        # Let v = C/D = (a - b)/b = a/b - 1
        # Then alice = (p*u + 1)/(q*u + 1)
        # And bob = ((p*v + 1)/(q*v + 1))^n

        u = A / B
        v = C / D

        alice2 = (p * u + 1) / (q * u + 1)
        bob2 = ((p * v + 1) / (q * v + 1)) ** n

        print(f"  n={n}: u=(a/b)^n - 1 = {u:.4f}, v=a/b - 1 = {v:.4f}")
        print(f"    Alice = (p*u+1)/(q*u+1) = {alice2:.6f}")
        print(f"    Bob   = ((p*v+1)/(q*v+1))^n = {bob2:.6f}")
        print(f"    Bob >= Alice: {bob2 >= alice2 - 1e-12}")

    print()
    print("  KEY OBSERVATION: Let R = a/b = (1-delta)/delta. Then u = R^n - 1, v = R - 1.")
    print("  Alice LR = (p*(R^n - 1) + 1) / (q*(R^n - 1) + 1)")
    print("  Bob LR   = ((p*(R - 1) + 1) / (q*(R - 1) + 1))^n")
    print()
    print("  Define phi(s) = (p*s + 1)/(q*s + 1) for s >= 0. (Note phi(0) = 1.)")
    print("  Then Alice LR = phi(R^n - 1) and Bob LR = phi(R - 1)^n.")
    print("  The conjecture is: phi(R - 1)^n >= phi(R^n - 1) for all n >= 1.")
    print()


def explore_phi_function():
    """Deep analysis of phi(s) = (p*s + 1)/(q*s + 1).

    phi is a Mobius (linear fractional) transformation.
    phi(0) = 1
    phi'(s) = (p - q) / (q*s + 1)^2 > 0 since p > q
    phi''(s) = -2q(p-q)/(q*s+1)^3 < 0 (concave for q > 0)

    So phi is increasing and concave.

    The conjecture becomes: phi(R-1)^n >= phi(R^n - 1) for n >= 1.

    At n=1: phi(R-1)^1 = phi(R^1 - 1). Equality.

    For n >= 2 we need phi(R-1)^n >= phi(R^n - 1).

    Take log: n * log(phi(R-1)) >= log(phi(R^n - 1)).

    Define psi(n) = log(phi(R^n - 1)). We need n * log(phi(R-1)) >= psi(n).
    Equivalently, psi(n)/n <= log(phi(R-1)) = psi(1)/1.

    So the conjecture is: psi(n)/n is non-increasing in n.
    Or: psi is sub-additive, or grows sub-linearly.

    Since phi is concave, and R^n grows exponentially, phi(R^n - 1) grows
    sub-linearly in R^n - 1. In log space, this should translate to psi(n)
    being sub-linear in n.
    """
    print("=== Explore: phi(s) = (p*s+1)/(q*s+1) properties ===")
    print()

    for (p, q, delta) in [(0.7, 0.3, 0.05), (0.8, 0.2, 0.10), (0.9, 0.1, 0.01), (0.6, 0.5, 0.20)]:
        R = (1 - delta) / delta
        print(f"  p={p}, q={q}, delta={delta}, R={R:.4f}")
        print(f"  phi(s) = ({p}*s+1)/({q}*s+1)")
        print(f"  phi is increasing, concave (since q={q} > 0)")
        print()

        # Check psi(n)/n is non-increasing
        psi_vals = []
        for n in range(1, 51):
            s_n = R**n - 1
            phi_val = (p * s_n + 1) / (q * s_n + 1)
            psi_n = np.log(phi_val)
            psi_vals.append(psi_n)

        print(f"    {'n':>4} {'R^n-1':>14} {'phi(R^n-1)':>14} {'psi(n)':>12} {'psi(n)/n':>12} {'decreasing':>10}")
        for n in [1, 2, 3, 5, 10, 20, 50]:
            idx = n - 1
            mono = "---" if n == 1 else ("YES" if psi_vals[idx]/n <= psi_vals[idx-1]/(n-1) + 1e-12 else "NO")
            print(f"    {n:>4} {R**n - 1:>14.4f} {np.exp(psi_vals[idx]):>14.6f} {psi_vals[idx]:>12.6f} {psi_vals[idx]/n:>12.6f} {mono:>10}")

        print()


def prove_psi_n_over_n_decreasing():
    """Attempt to prove psi(n)/n is non-increasing, where psi(n) = log(phi(R^n - 1)).

    phi(s) = (p*s + 1)/(q*s + 1), which is concave and increasing.

    We want to show psi(n)/n is non-increasing in n (treating n as continuous).

    d/dn [psi(n)/n] = [n*psi'(n) - psi(n)] / n^2

    So we need n*psi'(n) <= psi(n), i.e., psi'(n) <= psi(n)/n.

    psi(n) = log(phi(R^n - 1))
    psi'(n) = phi'(R^n - 1) / phi(R^n - 1) * R^n * log(R)

    phi'(s) = (p-q)/(q*s+1)^2

    So psi'(n) = [(p-q)/(q*(R^n-1)+1)^2] / [(p*(R^n-1)+1)/(q*(R^n-1)+1)] * R^n * log(R)
               = (p-q) / [(q*(R^n-1)+1) * (p*(R^n-1)+1)] * R^n * log(R)

    Let u = R^n - 1. Then:
    psi'(n) = (p-q) * R^n * log(R) / [(q*u+1)(p*u+1)]
            = (p-q) * (u+1) * log(R) / [(q*u+1)(p*u+1)]

    And psi(n) = log((p*u+1)/(q*u+1))

    We need: (p-q)*(u+1)*log(R) / [(q*u+1)(p*u+1)] <= log((p*u+1)/(q*u+1)) / n

    This is getting complicated. Let's verify numerically and check if there's a cleaner approach.
    """
    print("=== Numerical check: d/dn [psi(n)/n] <= 0 ===")
    print()

    configs = [
        (0.7, 0.3, 0.05),
        (0.8, 0.2, 0.10),
        (0.9, 0.1, 0.01),
        (0.6, 0.5, 0.20),
        (0.55, 0.45, 0.10),
        (0.99, 0.01, 0.49),  # extreme
    ]

    for p, q, delta in configs:
        R = (1 - delta) / delta
        all_decreasing = True

        prev_ratio = None
        for n in range(1, 201):
            # Use log-space to avoid overflow: phi(R^n - 1) ~ p/q for large R^n
            log_Rn = n * np.log(R)
            if log_Rn > 500:
                # For very large R^n, phi(R^n - 1) -> p/q, so psi -> log(p/q)
                psi_n = np.log(p / q)
            else:
                u = R**n - 1
                phi_val = (p * u + 1) / (q * u + 1)
                if phi_val <= 0:
                    break
                psi_n = np.log(phi_val)
            ratio = psi_n / n

            if prev_ratio is not None and ratio > prev_ratio + 1e-14:
                all_decreasing = False
                print(f"  VIOLATION at p={p}, q={q}, delta={delta}, n={n}: psi(n)/n = {ratio:.10f} > {prev_ratio:.10f}")
                break
            prev_ratio = ratio

        if all_decreasing:
            print(f"  p={p}, q={q}, delta={delta}: psi(n)/n non-increasing for n=1..200: PASS")

    print()


def exhaustive_sweep():
    """Sweep over parameter space to verify the conjecture and the psi/n monotonicity."""
    print("=== Exhaustive sweep: Bob LR >= Alice LR under p+q >= 1 ===")

    violations = 0
    total = 0

    for p_int in range(51, 100):
        p = p_int / 100.0
        for q_int in range(1, p_int):
            q = q_int / 100.0
            if p + q < 1.0:
                continue
            for delta_int in range(1, 50):
                delta = delta_int / 100.0
                for n in [2, 3, 5, 10, 20, 50, 100]:
                    total += 1
                    alr = alice_lr(p, q, delta, n)
                    blr = bob_lr(p, q, delta, n)
                    if blr < alr - 1e-10:
                        violations += 1
                        if violations <= 5:
                            print(f"  VIOLATION: p={p}, q={q}, delta={delta}, n={n}: Bob={blr:.6f}, Alice={alr:.6f}")

    print(f"  Total configs: {total}, Violations: {violations}")
    print()


def key_algebraic_reformulation():
    """Explore the key reformulation:

    The conjecture phi(R-1)^n >= phi(R^n - 1) where phi(s) = (ps+1)/(qs+1)

    can be rewritten. Let r = R - 1 = (1-2*delta)/delta > 0 (since delta < 0.5).
    Then R = r + 1. And R^n - 1 = (r+1)^n - 1.

    So the conjecture is: phi(r)^n >= phi((r+1)^n - 1).

    Note that (r+1)^n - 1 = sum_{k=1}^{n} C(n,k) r^k >= n*r for r > 0.
    So (r+1)^n - 1 >= n*r, and since phi is concave and increasing,
    phi((r+1)^n - 1) <= phi(n*r) would follow IF (r+1)^n - 1 >= n*r, BUT we'd
    need the OPPOSITE direction since phi is increasing. phi of a bigger argument
    gives a bigger value, not smaller.

    Actually the concavity of phi helps differently. Let me think again...

    Log-concavity approach:
    log(phi(s)) = log(p*s + 1) - log(q*s + 1)
    d/ds log(phi(s)) = p/(ps+1) - q/(qs+1)
    d^2/ds^2 log(phi(s)) = -p^2/(ps+1)^2 + q^2/(qs+1)^2

    For log(phi) to be concave, we'd need -p^2/(ps+1)^2 + q^2/(qs+1)^2 <= 0,
    i.e. q^2/(qs+1)^2 <= p^2/(ps+1)^2, i.e. q/(qs+1) <= p/(ps+1).

    q*(ps+1) <= p*(qs+1)
    qps + q <= pqs + p
    q <= p.

    YES! So log(phi(s)) is concave when p >= q, which is always the case!

    This is HUGE. If log(phi(s)) is concave, then by the concavity of log(phi):

    log(phi(s)) = concave function g(s), where g(0) = 0.

    The conjecture is: n * g(R-1) >= g(R^n - 1).

    Since g is concave with g(0) = 0, by the property of concave functions through the origin:
    g(lambda * s) >= lambda * g(s) for lambda in [0, 1]  (super-additivity from origin)
    g(lambda * s) <= lambda * g(s) for lambda >= 1  (sub-additivity)

    We need: n * g(r) >= g((1+r)^n - 1) where r = R - 1.

    Note: (1+r)^n - 1 is NOT simply n*r. But (1+r)^n - 1 >= n*r by Bernoulli.

    Let S = (1+r)^n - 1. We need n * g(r) >= g(S) where S >= n*r.

    Since g is concave with g(0) = 0, we have g(S)/S <= g(r)/r for S >= r (for S > r > 0).
    So g(S) <= S * g(r)/r.

    Therefore it suffices to show: n * g(r) >= S * g(r) / r, i.e., n*r >= S = (1+r)^n - 1.

    BUT this is the WRONG direction! We have S >= n*r (Bernoulli), so n*r <= S.

    So the bound g(S) <= S * g(r)/r gives g(S) <= S * g(r)/r, and we need n*g(r) >= g(S).
    This requires n >= S/r = ((1+r)^n - 1)/r. But (1+r)^n - 1 >= n*r, so S/r >= n.
    The bound goes the wrong way!

    Wait... let me reconsider. The concavity bound g(S)/S <= g(r)/r when S >= r
    gives us g(S) <= (S/r) * g(r). We need n * g(r) >= g(S), so we need
    n >= S/r, i.e., n*r >= S = (1+r)^n - 1. But (1+r)^n >= 1 + n*r, so
    S >= n*r, meaning n*r <= S, meaning n <= S/r. WRONG direction.

    So this simple concavity bound is not tight enough. We need a sharper approach.

    BUT WAIT. Let me reconsider the sub-additivity property more carefully.

    For a concave function g with g(0) = 0:
      g(s1 + s2) <= g(s1) + g(s2) for s1, s2 >= 0.

    By induction: g(s1 + ... + sn) <= g(s1) + ... + g(sn).

    Now, (1+r)^n - 1 = sum of terms from binomial expansion minus 1.
    But that's not directly helpful.

    DIFFERENT APPROACH: We can write (1+r)^n = product of n copies of (1+r).
    In log space: n*log(1+r). And R^n = (1+r)^n, so R^n - 1 = exp(n*log(1+r)) - 1.

    Let c = log(1+r) = log(R). Then R^n - 1 = exp(nc) - 1.

    Define h(t) = g(exp(t) - 1) = log(phi(exp(t) - 1)).

    The conjecture becomes: n * h(c) >= h(nc), i.e., h(nc)/n <= h(c).

    This is: h is sub-linear, or equivalently h(t)/t is non-increasing for t > 0.

    h(0) = g(0) = 0. So h(t)/t = [h(t) - h(0)] / (t - 0).

    If h is concave, then h(t)/t is non-increasing. So the question reduces to:
    IS h(t) = log(phi(exp(t) - 1)) CONCAVE IN t?
    """
    print("=== Key algebraic reformulation ===")
    print()
    print("  Define g(s) = log(phi(s)) = log((p*s+1)/(q*s+1)). g is concave, g(0)=0.")
    print("  Define h(t) = g(exp(t) - 1). The conjecture is h(nc) <= n*h(c) for c = log(R).")
    print("  This follows if h is concave in t (since h(0) = 0).")
    print()
    print("  Let's check h''(t) numerically...")
    print()

    configs = [
        (0.7, 0.3, 0.05),
        (0.8, 0.2, 0.10),
        (0.9, 0.1, 0.01),
        (0.6, 0.5, 0.20),
        (0.55, 0.45, 0.10),
        (0.51, 0.49, 0.40),
    ]

    dt = 1e-7
    for p, q, delta in configs:
        R = (1 - delta) / delta
        c = np.log(R)
        max_h2 = -np.inf
        concave = True

        # Check h''(t) at many points
        ts = np.linspace(0.01, 10 * c, 1000)
        h_vals = []
        for t in ts:
            s = np.exp(t) - 1
            phi_val = (p * s + 1) / (q * s + 1)
            h_vals.append(np.log(phi_val))
        h_vals = np.array(h_vals)

        # Numerical second derivative
        h2 = np.diff(h_vals, 2) / (ts[1] - ts[0])**2
        max_h2_val = np.max(h2)

        if max_h2_val > 1e-8:
            concave = False
            print(f"  p={p}, q={q}, delta={delta}: h''(t) max = {max_h2_val:.6e} -- NOT CONCAVE")
        else:
            print(f"  p={p}, q={q}, delta={delta}: h''(t) max = {max_h2_val:.6e} -- concave: YES")

    print()


def analytic_h_second_derivative():
    """Compute h''(t) analytically.

    h(t) = log(phi(exp(t) - 1)) where phi(s) = (ps+1)/(qs+1).

    Let s = e^t - 1. Then ds/dt = e^t = s + 1.

    h(t) = log((p*s+1)/(q*s+1)) = log(p*s+1) - log(q*s+1)

    h'(t) = [p/(p*s+1) - q/(q*s+1)] * (s+1)

    For h''(t), use the chain rule and product rule:
    h'(t) = (s+1) * [p/(ps+1) - q/(qs+1)]

    Let A = p/(ps+1), B = q/(qs+1). Then h'(t) = (s+1)(A - B).

    h''(t) = (s+1)'*(A-B) + (s+1)*(A-B)'
           = (s+1)*(A-B) + (s+1)*[(A'-B')*(s+1)]    since (A-B)' w.r.t. t = dA/ds * ds/dt - dB/ds * ds/dt
           = (s+1)(A-B) + (s+1)^2 * (A' - B')

    where A' = dA/ds = -p^2/(ps+1)^2, B' = dB/ds = -q^2/(qs+1)^2.

    So h''(t) = (s+1)(A-B) + (s+1)^2 * [-p^2/(ps+1)^2 + q^2/(qs+1)^2]

    = (s+1) * { [p/(ps+1) - q/(qs+1)] + (s+1)*[-p^2/(ps+1)^2 + q^2/(qs+1)^2] }

    = (s+1) * { p/(ps+1) - q/(qs+1) - (s+1)*p^2/(ps+1)^2 + (s+1)*q^2/(qs+1)^2 }

    = (s+1) * { p/(ps+1) * [1 - (s+1)*p/(ps+1)] - q/(qs+1) * [1 - (s+1)*q/(qs+1)] }

    = (s+1) * { p/(ps+1) * [(ps+1 - ps - p)/(ps+1)] - q/(qs+1) * [(qs+1 - qs - q)/(qs+1)] }

    = (s+1) * { p(1-p)/(ps+1)^2 - q(1-q)/(qs+1)^2 }

    So h''(t) = (s+1) * [ p(1-p)/(ps+1)^2 - q(1-q)/(qs+1)^2 ]

    where s = e^t - 1 >= 0.

    For h to be concave we need h''(t) <= 0 for all t >= 0, i.e.,
    p(1-p)/(ps+1)^2 <= q(1-q)/(qs+1)^2  for all s >= 0.

    At s = 0: p(1-p) <= q(1-q). Since p > q, and x(1-x) is increasing on [0, 0.5]
    and decreasing on [0.5, 1], this holds iff... let me check.

    Actually, p(1-p) vs q(1-q): if both are <= 0.5, then p(1-p) > q(1-q) since p > q.
    That would make h''(0) > 0, meaning h is NOT concave near t = 0!

    Let me verify this.
    """
    print("=== Analytic h''(t) ===")
    print()
    print("  h''(t) = (s+1) * [ p(1-p)/(ps+1)^2 - q(1-q)/(qs+1)^2 ]  where s = e^t - 1")
    print()

    # Check sign at s=0 (t=0)
    configs = [
        (0.7, 0.3, 0.05),
        (0.8, 0.2, 0.10),
        (0.3, 0.1, 0.05),  # both below 0.5
        (0.4, 0.2, 0.10),
    ]

    for p, q, delta in configs:
        val_at_0 = p * (1 - p) - q * (1 - q)
        print(f"  p={p}, q={q}: p(1-p)={p*(1-p):.4f}, q(1-q)={q*(1-q):.4f}, diff={val_at_0:.4f}")
        if val_at_0 > 0:
            print(f"    h''(0) > 0, so h is NOT concave at t=0!")
        else:
            print(f"    h''(0) <= 0 at t=0")

        # Check where h'' changes sign
        R = (1 - delta) / delta
        print(f"    Checking h'' sign for s in [0, R^50 - 1]...")
        ss = np.logspace(-2, min(50 * np.log10(R), 10), 1000)
        h2_vals = (ss + 1) * (p * (1 - p) / (p * ss + 1)**2 - q * (1 - q) / (q * ss + 1)**2)
        sign_changes = np.sum(np.diff(np.sign(h2_vals)) != 0)
        print(f"    Sign changes in h'': {sign_changes}")
        print(f"    h'' at s=0: {val_at_0:.6f}")
        print(f"    h'' at s={ss[-1]:.2e}: {h2_vals[-1]:.6e}")
        print()

    print()
    print("  CONCLUSION: h(t) is NOT concave in general! The simple concavity argument fails.")
    print("  h''(t) can be positive near t=0 when p(1-p) > q(1-q).")
    print("  We need a different approach.")
    print()


def explore_direct_inequality():
    """Direct approach to the inequality.

    The conjecture: phi(R-1)^n >= phi(R^n - 1) where phi(s) = (ps+1)/(qs+1), R > 1.

    Equivalently (taking logs):
    n * log((p*r+1)/(q*r+1)) >= log((p*S+1)/(q*S+1))

    where r = R - 1, S = R^n - 1 = (1+r)^n - 1.

    Let's try a different substitution. Let x = a^n, y = b^n where a = 1-delta, b = delta.
    Then:
    Alice LR = (p*x + (1-p)*y) / (q*x + (1-q)*y)
    Bob LR = ((p*a + (1-p)*b)/(q*a + (1-q)*b))^n

    Dividing num and denom by y:
    Alice LR = (p*(x/y) + (1-p)) / (q*(x/y) + (1-q))

    Let T = x/y = (a/b)^n = R^n.
    Alice LR = (p*T + 1-p) / (q*T + 1-q)

    Bob LR = ((p*R + 1-p) / (q*R + 1-q))^n

    Define Phi(T) = (p*T + 1-p) / (q*T + 1-q). (This is different from phi!)
    Note Phi(1) = 1 (both hypotheses give same LR when T=1, trivially).
    Phi(R^n) = Alice LR.
    Phi(R)^n = Bob LR.

    The conjecture is: Phi(R)^n >= Phi(R^n) for R > 1, n >= 1.

    Let's define Psi(t) = log(Phi(R^t)) for t >= 0.
    Psi(0) = log(Phi(1)) = log(1) = 0.
    Psi(1) = log(Phi(R)).

    The conjecture is: n * Psi(1) >= Psi(n), i.e., Psi(n)/n <= Psi(1).
    Since Psi(0) = 0, this is: Psi(n)/n is non-increasing, i.e., Psi is sub-linear.
    This follows if Psi is concave.

    Psi(t) = log(Phi(R^t)) = log(p*R^t + 1 - p) - log(q*R^t + 1 - q)

    Psi'(t) = p*R^t*log(R) / (p*R^t + 1-p) - q*R^t*log(R) / (q*R^t + 1-q)
            = R^t * log(R) * [p/(p*R^t + 1-p) - q/(q*R^t + 1-q)]

    Psi''(t) = ... let me compute this.

    Let U = R^t. Then dU/dt = U*log(R).

    Psi(t) = log(pU + 1-p) - log(qU + 1-q)

    Psi'(t) = [p*U*log(R)/(pU+1-p)] - [q*U*log(R)/(qU+1-q)]
            = U*log(R) * [p/(pU+1-p) - q/(qU+1-q)]

    Let F = p/(pU+1-p), G = q/(qU+1-q).
    Then Psi'(t) = U * log(R) * (F - G).

    Psi''(t) = d/dt [U*log(R)*(F-G)]
             = U*(log R)^2 * (F-G) + U*log(R) * d/dt(F-G)

    d/dt F = d/dt [p/(pU+1-p)] = -p^2 * U * log(R) / (pU+1-p)^2
    d/dt G = -q^2 * U * log(R) / (qU+1-q)^2

    So d/dt(F-G) = U*log(R) * [-p^2/(pU+1-p)^2 + q^2/(qU+1-q)^2]

    Psi''(t) = U*(log R)^2 * (F - G) + U^2 * (log R)^2 * [-p^2/(pU+1-p)^2 + q^2/(qU+1-q)^2]
             = U*(log R)^2 * { (F-G) + U*[-p^2/(pU+1-p)^2 + q^2/(qU+1-q)^2] }
             = U*(log R)^2 * { p/(pU+1-p) - q/(qU+1-q) - U*p^2/(pU+1-p)^2 + U*q^2/(qU+1-q)^2 }
             = U*(log R)^2 * { p(1-p)/(pU+1-p)^2 - q(1-q)/(qU+1-q)^2 }

    (using p/(pU+1-p) - Up^2/(pU+1-p)^2 = p[(pU+1-p) - Up]/(pU+1-p)^2 = p(1-p)/(pU+1-p)^2)

    So: Psi''(t) = U * (log R)^2 * [ p(1-p)/(pU+1-p)^2 - q(1-q)/(qU+1-q)^2 ]

    where U = R^t.

    For concavity we need: p(1-p)/(pU+1-p)^2 <= q(1-q)/(qU+1-q)^2 for all U >= 1.

    Cross multiply (both sides positive):
    p(1-p) * (qU+1-q)^2 <= q(1-q) * (pU+1-p)^2

    This is a polynomial inequality in U. Let's analyze it.
    """
    print("=== Direct inequality: Psi''(t) <= 0 ? ===")
    print()
    print("  Psi''(t) = U*(log R)^2 * [p(1-p)/(pU+1-p)^2 - q(1-q)/(qU+1-q)^2]")
    print("  where U = R^t >= 1.")
    print()
    print("  Need: p(1-p)*(qU+1-q)^2 <= q(1-q)*(pU+1-p)^2 for all U >= 1.")
    print()

    # Check this inequality
    configs = [
        (0.7, 0.3, 0.05),
        (0.8, 0.2, 0.10),
        (0.55, 0.45, 0.10),
        (0.9, 0.1, 0.01),
        (0.6, 0.5, 0.20),
    ]

    for p, q, delta in configs:
        R = (1 - delta) / delta

        # Check at U = 1 first
        lhs_1 = p * (1 - p) * (q + 1 - q)**2  # = p(1-p)
        rhs_1 = q * (1 - q) * (p + 1 - p)**2  # = q(1-q)
        print(f"  p={p}, q={q}: at U=1: LHS=p(1-p)={lhs_1:.4f}, RHS=q(1-q)={rhs_1:.4f}, LHS<=RHS: {lhs_1 <= rhs_1 + 1e-12}")

        # Check for various U
        Us = np.logspace(0, 10, 10000)
        lhs_arr = p * (1 - p) * (q * Us + 1 - q)**2
        rhs_arr = q * (1 - q) * (p * Us + 1 - p)**2
        violations = np.sum(lhs_arr > rhs_arr + 1e-10)
        if violations > 0:
            idx = np.argmax(lhs_arr - rhs_arr)
            print(f"    Violations: {violations} out of {len(Us)}")
            print(f"    Worst at U={Us[idx]:.4f}: LHS={lhs_arr[idx]:.6e}, RHS={rhs_arr[idx]:.6e}")
        else:
            print(f"    No violations for U in [1, 10^10]: Psi concave")
        print()

    print("  IMPORTANT: At U=1, we need p(1-p) <= q(1-q).")
    print("  Since p > q and both in (0,1), we have p(1-p) vs q(1-q).")
    print("  x(1-x) is maximized at x=0.5. If p > 0.5 > q, then it depends.")
    print("  If both < 0.5 or both > 0.5, the one closer to 0.5 has higher x(1-x).")
    print()
    print("  Specifically, p(1-p) <= q(1-q) iff p+q >= 1 (when p > q)!")
    print("  Because p(1-p) - q(1-q) = (q-p)(1-p-q) = -(p-q)(1-p-q).")
    print("  Since p > q, this is <= 0 iff 1-p-q <= 0, i.e., p+q >= 1.")
    print()
    print("  So p+q >= 1 gives us the right sign AT U=1. But we need it for ALL U >= 1.")
    print()


def prove_polynomial_inequality():
    """Prove: p(1-p)*(qU+1-q)^2 <= q(1-q)*(pU+1-p)^2 for all U >= 1,
    given p > q > 0 and p + q >= 1.

    Expand both sides:
    LHS = p(1-p) * [q^2*U^2 + 2q(1-q)*U + (1-q)^2]
    RHS = q(1-q) * [p^2*U^2 + 2p(1-p)*U + (1-p)^2]

    RHS - LHS = [q(1-q)*p^2 - p(1-p)*q^2]*U^2
              + [2q(1-q)*p(1-p) - 2p(1-p)*q(1-q)]*U    (this is 0!)
              + [q(1-q)*(1-p)^2 - p(1-p)*(1-q)^2]

    Coefficient of U^2:
    pq * [q(1-q)*p - p(1-p)*q] / (pq)  -- let me just compute directly
    = q(1-q)*p^2 - p(1-p)*q^2
    = pq * [p(1-q) - q(1-p)]
    = pq * [p - pq - q + pq]
    = pq * (p - q)

    Coefficient of U:
    2q(1-q)*p(1-p) - 2p(1-p)*q(1-q) = 0. Confirmed!

    Constant term:
    q(1-q)*(1-p)^2 - p(1-p)*(1-q)^2
    = (1-p)(1-q) * [q(1-p) - p(1-q)]
    = (1-p)(1-q) * [q - pq - p + pq]
    = (1-p)(1-q) * (q - p)
    = -(p-q)(1-p)(1-q)

    So: RHS - LHS = pq(p-q)*U^2 - (p-q)(1-p)(1-q)
                   = (p-q) * [pq*U^2 - (1-p)(1-q)]

    For RHS >= LHS we need: pq*U^2 >= (1-p)(1-q) for all U >= 1.

    At U = 1: pq >= (1-p)(1-q) iff pq >= 1 - p - q + pq iff p + q >= 1.

    THAT'S THE CONDITION! And for U >= 1, pq*U^2 >= pq >= (1-p)(1-q) when p+q >= 1.

    So the inequality holds for all U >= 1 when p + q >= 1.

    THIS COMPLETES THE PROOF!
    """
    print("=== PROOF OF POLYNOMIAL INEQUALITY ===")
    print()
    print("  Need: p(1-p)(qU+1-q)^2 <= q(1-q)(pU+1-p)^2 for U >= 1, p+q >= 1.")
    print()
    print("  RHS - LHS = (p-q) * [pq*U^2 - (1-p)(1-q)]")
    print()
    print("  Since p > q, (p-q) > 0. So need: pq*U^2 >= (1-p)(1-q).")
    print("  At U=1: pq >= (1-p)(1-q) iff p+q >= 1. CHECK!")
    print("  For U >= 1: pq*U^2 >= pq >= (1-p)(1-q). CHECK!")
    print()
    print("  QED. The polynomial inequality holds for all U >= 1 when p+q >= 1.")
    print()

    # Numerical verification
    print("  Numerical verification:")
    count = 0
    violations = 0
    for p_pct in range(51, 100, 2):
        p = p_pct / 100.0
        for q_pct in range(1, p_pct, 2):
            q = q_pct / 100.0
            if p + q < 1.0:
                continue
            for U_exp in np.linspace(0, 10, 50):
                U = 10**U_exp
                lhs = p * (1 - p) * (q * U + 1 - q)**2
                rhs = q * (1 - q) * (p * U + 1 - p)**2
                count += 1
                if lhs > rhs + 1e-8:
                    violations += 1
                    print(f"  VIOLATION: p={p}, q={q}, U={U}: LHS={lhs}, RHS={rhs}")

    print(f"  Checked {count} configs, {violations} violations.")
    print()


def full_proof_chain_verification():
    """Verify the complete proof chain:

    1. Psi(t) = log(Phi(R^t)) where Phi(T) = (pT + 1-p)/(qT + 1-q)
    2. Psi''(t) = U*(log R)^2 * [p(1-p)/(pU+1-p)^2 - q(1-q)/(qU+1-q)^2]
    3. Under p+q >= 1: Psi''(t) <= 0 for all t >= 0 (U = R^t >= 1)
    4. Psi(0) = 0 and Psi concave => Psi(n)/n non-increasing => n*Psi(1) >= Psi(n)
    5. exp(n*Psi(1)) >= exp(Psi(n)) => Phi(R)^n >= Phi(R^n) => Bob LR >= Alice LR
    """
    print("=== FULL PROOF CHAIN VERIFICATION ===")
    print()

    configs = [
        (0.7, 0.3, 0.05),
        (0.8, 0.2, 0.10),
        (0.9, 0.1, 0.01),
        (0.6, 0.4, 0.15),
        (0.55, 0.45, 0.10),
        (0.99, 0.01, 0.01),
        (0.51, 0.49, 0.40),
        (0.75, 0.25, 0.25),
    ]

    all_pass = True
    for p, q, delta in configs:
        if p + q < 1.0 - 1e-12:
            continue

        R = (1 - delta) / delta

        # Check Psi concavity numerically
        ts = np.linspace(0.001, 50, 5000)
        psi_vals = []
        for t in ts:
            U = R**t
            Phi_val = (p * U + 1 - p) / (q * U + 1 - q)
            psi_vals.append(np.log(Phi_val))
        psi_vals = np.array(psi_vals)

        # Check concavity via second finite difference
        dt = ts[1] - ts[0]
        psi_dd = np.diff(psi_vals, 2) / dt**2
        max_psi_dd = np.max(psi_dd)

        # Check the main inequality for n = 2, 3, ..., 100
        ok = True
        for n in range(2, 101):
            alr = alice_lr(p, q, delta, n)
            blr = bob_lr(p, q, delta, n)
            if blr < alr - 1e-10:
                ok = False
                print(f"  FAIL at p={p}, q={q}, delta={delta}, n={n}: Bob={blr:.10f}, Alice={alr:.10f}")
                break

        status = "PASS" if ok else "FAIL"
        concave_status = "concave" if max_psi_dd < 1e-6 else f"NOT concave (max h''={max_psi_dd:.2e})"
        print(f"  p={p}, q={q}, delta={delta}: {status}, Psi: {concave_status}")

        if not ok:
            all_pass = False

    print()
    print(f"  Overall: {'ALL PASS' if all_pass else 'SOME FAIL'}")
    print()


def verify_boundary_case():
    """Verify the proof at the boundary p + q = 1 (equality case)."""
    print("=== Boundary case p + q = 1 ===")
    print()

    # At p + q = 1, the polynomial inequality becomes pq*U^2 >= pq for U >= 1, which is trivially true.
    # But at U = 1, we have pq*1 = pq = (1-p)(1-q) = (1-p)p since q = 1-p.
    # Indeed (1-p)(1-q) = (1-p)(1-(1-p)) = (1-p)p = pq. So equality at U=1.

    # This means Psi''(0) = 0 (inflection, not strict concavity at t=0).
    # But for t > 0, U > 1, so pq*U^2 > pq = (1-p)(1-q), giving strict concavity.
    # So Psi is still concave (weakly at t=0, strictly for t > 0).

    for p in [0.6, 0.7, 0.8, 0.9]:
        q = 1 - p
        delta = 0.1
        print(f"  p={p}, q={q} (p+q=1), delta={delta}")
        for n in [2, 5, 10, 50]:
            alr = alice_lr(p, q, delta, n)
            blr = bob_lr(p, q, delta, n)
            print(f"    n={n}: Alice LR={alr:.6f}, Bob LR={blr:.6f}, Bob>=Alice: {blr >= alr - 1e-12}")
    print()


def main():
    print("=" * 70)
    print("CONFIDENCE INFLATION CONJECTURE: JENSEN / CONCAVITY PROOF EXPLORATION")
    print("=" * 70)
    print()

    test_basic_equality()
    test_jensen_components()
    explore_ratio_structure()
    explore_f_monotonicity()
    explore_phi_function()
    prove_psi_n_over_n_decreasing()
    key_algebraic_reformulation()
    analytic_h_second_derivative()
    explore_direct_inequality()
    prove_polynomial_inequality()
    verify_boundary_case()
    full_proof_chain_verification()


if __name__ == "__main__":
    main()
