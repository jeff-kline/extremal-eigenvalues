"""probe9: fixed-character transfer for quadratic characters of prime conductor.

For the first ten odd primes p, with chi_p the Legendre character, checks:
  C1  det(Hbar_chi) = sum_{k<=n} mu(k) chi_p(k)/k;
  C2  the exact Sherman--Morrison inverse;
  C3  s_min against the finite-n rank-one prediction
      |m_chi(n)| / (||g_chi|| ||w_chi||).

It independently validates the prime/Legendre inputs and also checks a
genuinely complex primitive quartic character modulo 5, including sigma_max,
the left/right singular-vector orientations, and C10. A deliberately
untwisted inverse is included as a negative control.

Run: python3 probe9.py
"""
import os
import time

import numpy as np


PRIMES = [3, 5, 7, 11, 13, 17, 19, 23, 29, 31]
DENSE = [120, 240]
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "out", "probe9.txt")

t0 = time.time()
lines = []


def emit(message=""):
    print(message, flush=True)
    lines.append(message)


def legendre(a, p):
    """Legendre symbol (a/p), for p an odd prime."""
    a %= p
    if a == 0:
        return 0
    return 1 if pow(a, (p - 1) // 2, p) == 1 else -1


def is_prime(n):
    if n < 2:
        return False
    return all(n % d for d in range(2, int(n ** 0.5) + 1))


def validate_legendre_inputs():
    """Independent semantic guard against a structurally valid wrong character."""
    if PRIMES != [3, 5, 7, 11, 13, 17, 19, 23, 29, 31]:
        return False
    for p in PRIMES:
        if p % 2 == 0 or not is_prime(p):
            return False
        residues = {a * a % p for a in range(1, p)}
        values = [legendre(a, p) for a in range(p)]
        expected = [0] + [1 if a in residues else -1 for a in range(1, p)]
        if values != expected or sum(values) != 0:
            return False
    return True


def quartic_mod5(a):
    """Primitive order-four character modulo 5, normalized by chi(2)=i."""
    return (0.0, 1.0, 1.0j, -1.0j, -1.0)[a % 5]


def validate_quartic_mod5():
    """Semantic guard: nonreal, order four, nonprincipal, and multiplicative."""
    values = [quartic_mod5(a) for a in range(5)]
    if values[0] != 0 or sum(values) != 0 or quartic_mod5(2) != 1.0j:
        return False
    if quartic_mod5(2) ** 2 != -1 or quartic_mod5(2) ** 4 != 1:
        return False
    return all(
        quartic_mod5(a * b) == quartic_mod5(a) * quartic_mod5(b)
        for a in range(5) for b in range(5)
    )


def mobius_upto(n):
    mu = np.ones(n + 1, dtype=np.int64)
    composite = np.zeros(n + 1, dtype=bool)
    mu[0] = 0
    for p in range(2, n + 1):
        if not composite[p]:
            composite[p * p::p] = True
            mu[p::p] *= -1
            mu[p * p::p * p] = 0
    return mu


def character_matrices(character, n, mu, dtype=float):
    f = np.zeros(n + 1, dtype=dtype)
    g = np.zeros(n + 1, dtype=dtype)
    for k in range(1, n + 1):
        f[k] = character(k) / k
        g[k] = mu[k] * f[k]

    divisor = np.zeros((n, n), dtype=dtype)
    inverse_divisor = np.zeros((n, n), dtype=dtype)
    for j in range(1, n + 1):
        multiples = np.arange(j, n + 1, j)
        ratios = multiples // j
        divisor[multiples - 1, j - 1] = f[ratios]
        inverse_divisor[multiples - 1, j - 1] = g[ratios]

    hbar = divisor.copy()
    hbar[0, :] = 1.0
    prefix = np.cumsum(g)
    m = prefix[n]
    w = np.array([
        prefix[n // j] - (1.0 if j == 1 else 0.0)
        for j in range(1, n + 1)
    ])
    predicted_inverse = inverse_divisor - np.outer(g[1:], w) / m
    return hbar, g[1:], w, m, predicted_inverse


def matrices(p, n, mu):
    return character_matrices(lambda k: legendre(k, p), n, mu)


emit("Dirichlet-character transfer: first ten quadratic prime conductors")
emit(" p    n       m_chi(n)       det_rel       inverse_res      s_min/pred")

semantic_ok = validate_legendre_inputs()
worst_identity = 0.0
ratios_at_240 = []
for n in DENSE:
    mu = mobius_upto(n)
    for p in PRIMES:
        hbar, g, w, m, predicted_inverse = matrices(p, n, mu)
        sign, logabsdet = np.linalg.slogdet(hbar)
        determinant = sign * np.exp(logabsdet)
        det_rel = abs(determinant - m) / max(1.0, abs(m))
        inverse_res = np.linalg.norm(hbar @ predicted_inverse - np.eye(n), ord=np.inf)
        s_min = np.linalg.svd(hbar, compute_uv=False)[-1]
        predicted_s_min = abs(m) / (np.linalg.norm(g) * np.linalg.norm(w))
        ratio = s_min / predicted_s_min
        worst_identity = max(worst_identity, det_rel, inverse_res)
        if n == 240:
            ratios_at_240.append(ratio)
        emit(f"{p:2d}  {n:3d}  {m:+.8e}  {det_rel:.3e}  "
             f"{inverse_res:.3e}      {ratio:.7f}")

# Negative control: use the untwisted Mobius inverse for p=3, n=120.
n = 120
p = 3
mu = mobius_upto(n)
hbar, _, w, m, _ = matrices(p, n, mu)
bad_g = np.zeros(n + 1)
bad_g[1:] = mu[1:] / np.arange(1, n + 1)
bad_inverse_divisor = np.zeros((n, n))
for j in range(1, n + 1):
    multiples = np.arange(j, n + 1, j)
    bad_inverse_divisor[multiples - 1, j - 1] = bad_g[multiples // j]
bad_inverse = bad_inverse_divisor - np.outer(bad_g[1:], w) / m
negative_res = np.linalg.norm(hbar @ bad_inverse - np.eye(n), ord=np.inf)

# Complex-character control: primitive quartic character modulo 5.
n = 240
mu = mobius_upto(n)
hbar_c, g_c, w_c, m_c, inverse_c = character_matrices(
    quartic_mod5, n, mu, dtype=np.complex128
)
quartic_semantic_ok = validate_quartic_mod5()
sign_c, logabsdet_c = np.linalg.slogdet(hbar_c)
det_c = sign_c * np.exp(logabsdet_c)
det_c_res = abs(det_c - m_c)
e1 = np.zeros(n, dtype=np.complex128)
e1[0] = 1.0
row_c_res = np.linalg.norm(hbar_c @ g_c - m_c * e1, ord=np.inf)
inverse_c_res = np.linalg.norm(hbar_c @ inverse_c - np.eye(n), ord=np.inf)
u_c, singular_c, vh_c = np.linalg.svd(hbar_c, full_matrices=False)
v_c = vh_c.conj().T
predicted_c = abs(m_c) / (np.linalg.norm(g_c) * np.linalg.norm(w_c))
smin_c_ratio = singular_c[-1] / predicted_c
smax_c_ratio = singular_c[0] / np.sqrt(n - 1)
right_c_cos = abs(np.vdot(g_c, v_c[:, -1])) / np.linalg.norm(g_c)
left_c_cos = abs(np.vdot(np.conjugate(w_c), u_c[:, -1])) / np.linalg.norm(w_c)
wrong_left_c_cos = abs(np.vdot(w_c, u_c[:, -1])) / np.linalg.norm(w_c)
prefix_c = np.concatenate(([0.0j], np.cumsum(g_c)))
m2_c = sum(g_c[a - 1] * prefix_c[n // a] for a in range(1, n + 1))
c10_res = abs(np.dot(g_c, w_c) - (m2_c - 1.0))

ratio_min = min(ratios_at_240)
ratio_max = max(ratios_at_240)
identity_ok = worst_identity < 1e-10
asymptotic_ok = max(abs(ratio_min - 1.0), abs(ratio_max - 1.0)) < 0.02
negative_ok = negative_res > 1.0
complex_ok = (
    max(det_c_res, row_c_res, inverse_c_res, c10_res) < 1e-10
    and abs(smin_c_ratio - 1.0) < 0.02
    and abs(smax_c_ratio - 1.0) < 0.02
    and min(right_c_cos, left_c_cos) > 0.99
    and left_c_cos - wrong_left_c_cos > 0.03
)

emit()
emit(f"Legendre semantic checks = {'PASS' if semantic_ok else 'FAIL'}")
emit(f"worst exact-identity residual = {worst_identity:.3e}: "
     f"{'PASS' if identity_ok else 'FAIL'}")
emit(f"n=240 s_min/pred range = [{ratio_min:.7f}, {ratio_max:.7f}]: "
     f"{'PASS' if asymptotic_ok else 'FAIL'}")
emit(f"negative-control residual = {negative_res:.6f}: "
     f"{'PASS' if negative_ok else 'FAIL'}")
emit(f"quartic mod 5 semantic checks = "
     f"{'PASS' if quartic_semantic_ok else 'FAIL'}")
emit("quartic mod 5 exact residuals "
     f"(det,row,inverse,C10) = ({det_c_res:.3e},{row_c_res:.3e},"
     f"{inverse_c_res:.3e},{c10_res:.3e})")
emit("quartic mod 5 spectral checks "
     f"(s_min/pred,s_max/root,cos_right,cos_left,cos_wrong_left) = "
     f"({smin_c_ratio:.7f},{smax_c_ratio:.7f},{right_c_cos:.7f},"
     f"{left_c_cos:.7f},{wrong_left_c_cos:.7f}): "
     f"{'PASS' if complex_ok else 'FAIL'}")
overall_ok = (
    semantic_ok and quartic_semantic_ok and identity_ok
    and asymptotic_ok and negative_ok and complex_ok
)
emit(f"OVERALL: {'PASS' if overall_ok else 'FAIL'}")
emit(f"[{time.time() - t0:6.1f}s] total")

os.makedirs(os.path.dirname(OUT), exist_ok=True)
with open(OUT, "w") as output:
    output.write("\n".join(lines) + "\n")
