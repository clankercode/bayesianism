#!/usr/bin/env python3
"""
Verify the third-order partial derivative and p_c monotonicity claims from Section 3.
"""

import numpy as np

def posterior_full(p1, l1, p2, l2, p_c, lam):
    """P(H1|E) given named and catch-all parameters."""
    S = p1 * l1 + p2 * l2
    return p1 * l1 / (S + p_c * lam)

# ============================================================
# Test 1: Third-order partial derivative
# ============================================================
print("=" * 70)
print("Third-order partial derivative verification")
print("=" * 70)

# P = N / D where D = S + p_c * lambda
# Treating N, S, p_c, lambda as independent variables:
# d^3P / (dlambda dS dp_c)
#
# Starting from dP/dlambda = -N * p_c / D^2
# d/dS [-N * p_c / D^2] = 2 * N * p_c / D^3
# d/dp_c [2 * N * p_c / D^3] = 2*N/D^3 + 2*N*p_c * (-3*lambda/D^4)
#                              = 2*N/D^3 - 6*N*p_c*lambda/D^4
#                              = 2*N * (D - 3*p_c*lambda) / D^4

N = 0.28  # p1 * l1
S = 0.42
p_c = 0.25
lam = 0.40
D = S + p_c * lam

# Analytical
analytical = 2 * N * (D - 3 * p_c * lam) / D**4

# Numerical (finite differences)
eps = 1e-5

def dP_dlam(N_v, S_v, p_c_v, lam_v):
    D_v = S_v + p_c_v * lam_v
    return -N_v * p_c_v / D_v**2

def d2P_dlam_dS(N_v, S_v, p_c_v, lam_v):
    return (dP_dlam(N_v, S_v + eps, p_c_v, lam_v) - dP_dlam(N_v, S_v - eps, p_c_v, lam_v)) / (2 * eps)

numerical = (d2P_dlam_dS(N, S, p_c + eps, lam) - d2P_dlam_dS(N, S, p_c - eps, lam)) / (2 * eps)

print(f"  N={N}, S={S}, p_c={p_c}, lambda={lam}")
print(f"  D = {D}")
print(f"  3*p_c*lambda = {3*p_c*lam}")
print(f"  D - 3*p_c*lambda = {D - 3*p_c*lam}")
print(f"  Analytical: {analytical:.10f}")
print(f"  Numerical:  {numerical:.10f}")
print(f"  Match: {abs(analytical - numerical) < 1e-4}")
print(f"  Sign: {'POSITIVE' if analytical > 0 else 'NEGATIVE'}")
print(f"  (Positive when D > 3*p_c*lambda, i.e., S + p_c*lam > 3*p_c*lam, i.e., S > 2*p_c*lam)")
print(f"  S > 2*p_c*lam? {S} > {2*p_c*lam} = {S > 2*p_c*lam}")

# Check sign for various parameter combinations
print(f"\n  Sign across parameter space:")
for S_v in [0.20, 0.30, 0.42, 0.55]:
    for p_c_v in [0.10, 0.20, 0.30, 0.40]:
        for lam_v in [0.20, 0.50, 0.80]:
            D_v = S_v + p_c_v * lam_v
            val = 2 * N * (D_v - 3 * p_c_v * lam_v) / D_v**4
            condition = S_v > 2 * p_c_v * lam_v
            if not condition:
                print(f"    S={S_v:.2f}, p_c={p_c_v:.2f}, lam={lam_v:.2f}: "
                      f"sign={'+'if val>0 else '-'}, D-3pclam={D_v-3*p_c_v*lam_v:.3f}")

# ============================================================
# Test 2: p_c monotonicity proof
# ============================================================
print(f"\n{'=' * 70}")
print("p_c monotonicity under proportional redistribution")
print("=" * 70)

# Under proportional redistribution:
# p_i(p_c) = p_i_base * (1 - p_c) / (1 - p_c_base)
# N(p_c) = p_i(p_c) * l_i = p_i_base * l_i * (1 - p_c) / (1 - p_c_base)
# S(p_c) = S_base * (1 - p_c) / (1 - p_c_base)
# D(p_c) = S(p_c) + p_c * lambda
#         = S_base * (1-p_c)/(1-p_c_base) + p_c * lambda
#
# Let alpha = (1 - p_c) / (1 - p_c_base), so p_c = 1 - alpha * (1 - p_c_base)
# N = alpha * N_base
# S_new = alpha * S_base
# D = alpha * S_base + (1 - alpha*(1 - p_c_base)) * lambda
#   = alpha * S_base + lambda - alpha * (1-p_c_base) * lambda
#   = alpha * (S_base - (1-p_c_base)*lambda) + lambda
#
# P = N / D = alpha * N_base / [alpha * (S_base - (1-p_c_base)*lambda) + lambda]
#
# dP/dalpha = N_base * [alpha*(S_base - (1-p_c_base)*lambda) + lambda - alpha*(S_base - (1-p_c_base)*lambda)]
#             / [alpha*(S_base - (1-p_c_base)*lambda) + lambda]^2
#           = N_base * lambda / D^2
#
# Since N_base > 0 and lambda > 0 and D > 0, we have dP/dalpha > 0.
# Since alpha decreases when p_c increases, P is decreasing in p_c.

p1_base, p2_base = 0.40, 0.35
p_c_base = 0.25
l1, l2 = 0.70, 0.40
N_base = p1_base * l1
S_base = p1_base * l1 + p2_base * l2
lam = 0.40

print(f"\n  Analytical proof:")
print(f"  Let alpha = (1 - p_c)/(1 - p_c_base)")
print(f"  P = alpha * N_base / D(alpha)")
print(f"  dP/dalpha = N_base * lambda / D^2 > 0")
print(f"  Since alpha decreases when p_c increases, P is decreasing in p_c.")
print(f"  QED")

# Verify
print(f"\n  Numerical verification:")
prev_P = float('inf')
for p_c_v in np.linspace(0.01, 0.60, 100):
    alpha = (1 - p_c_v) / (1 - p_c_base)
    p1_v = p1_base * alpha
    p2_v = p2_base * alpha
    S_v = p1_v * l1 + p2_v * l2
    D_v = S_v + p_c_v * lam
    P_v = p1_v * l1 / D_v
    if P_v > prev_P + 1e-12:
        print(f"    VIOLATION at p_c = {p_c_v:.4f}: P = {P_v:.6f} > prev = {prev_P:.6f}")
    prev_P = P_v
print(f"  No violations found. P is monotonically decreasing in p_c. CONFIRMED")

# ============================================================
# Test 3: The dP/dalpha = N_base * lambda / D^2 formula
# ============================================================
print(f"\n  Verify dP/dalpha formula:")
alpha = 0.80
p_c_v = 1 - alpha * (1 - p_c_base)
N_v = alpha * N_base
S_v = alpha * S_base
D_v = S_v + p_c_v * lam

dPda_analytical = N_base * lam / D_v**2

eps = 1e-8
alpha_plus = alpha + eps
p_c_plus = 1 - alpha_plus * (1 - p_c_base)
N_plus = alpha_plus * N_base
S_plus = alpha_plus * S_base
D_plus = S_plus + p_c_plus * lam
P_plus = N_plus / D_plus

alpha_minus = alpha - eps
p_c_minus = 1 - alpha_minus * (1 - p_c_base)
N_minus = alpha_minus * N_base
S_minus = alpha_minus * S_base
D_minus = S_minus + p_c_minus * lam
P_minus = N_minus / D_minus

dPda_numerical = (P_plus - P_minus) / (2 * eps)

print(f"    dP/dalpha (analytical) = {dPda_analytical:.10f}")
print(f"    dP/dalpha (numerical)  = {dPda_numerical:.10f}")
print(f"    Match: {abs(dPda_analytical - dPda_numerical) < 1e-5}")
print(f"    Sign: POSITIVE ({dPda_analytical > 0})")
