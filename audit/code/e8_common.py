"""e8_common: self-contained helpers shared by the E8 independent checks.

No imports from code/ or proofs/ -- everything here is re-derived from the
definitions stated in proofs/E8-singular-vectors.md and the matching
sections of paper/extremal-eigenvalues.tex (Section "Singular vectors" /
"The exact inverse" / "Norm estimates"). This module is deterministic and
uses only numpy + stdlib.

Conventions (must match proofs/E8-singular-vectors.md Section 0 / the
paper's Section "Setup and quoted facts"):
  A(f)(i,j) = f(i/j) if j | i else 0        (1-indexed, n x n)
  Hbar^{(s)}_n = A(f_s) + e_1 v^T,  v = 1 - e_1   (row 1 forced to all ones)
  f_s(k) = k^{-s},  g_s(k) = mu(k) k^{-s}   (Dirichlet inverse of f_s)
  m_s(x) = sum_{k<=x} mu(k) k^{-s}
  w_j = m_s(floor(n/j)) - delta_{j,1}
  ghat = g_s / ||g_s||,  what = conj(w) / ||w||,  that = t/sqrt(n-1), t=1-e_1
"""
import numpy as np


def mobius_sieve(N):
    """mu[0..N], mu[0] unused (set 0). Standard linear-ish sieve."""
    mu = np.ones(N + 1, dtype=np.int64)
    is_comp = np.zeros(N + 1, dtype=bool)
    for p in range(2, N + 1):
        if not is_comp[p]:
            is_comp[p * p:: p] = True
            mu[p:: p] *= -1
            mu[p * p:: p * p] = 0
    mu[0] = 0
    return mu


def A_matrix(vals, n):
    """Build A(f)_n from vals = f(1..n) (1-indexed values, vals[k-1]=f(k)).
    A(f)(i,j) = f(i/j) if j|i else 0.
    """
    M = np.zeros((n, n), dtype=np.complex128)
    for j in range(1, n + 1):
        mult = np.arange(j, n + 1, j)          # i = j, 2j, 3j, ...
        M[mult - 1, j - 1] = vals[mult // j - 1]
    return M


def f_s_vals(s, n):
    k = np.arange(1, n + 1, dtype=np.float64)
    return k ** (-s)


def g_s_vals(mu, s, n):
    k = np.arange(1, n + 1, dtype=np.float64)
    return mu[1:n + 1].astype(np.complex128) * k ** (-s)


def m_s_partial(mu, s, N):
    """m_s(x) for x = 0..N as an array indexed by x (m_s(0):=0)."""
    k = np.arange(0, N + 1, dtype=np.float64)
    k[0] = 1.0
    terms = mu[0:N + 1].astype(np.complex128) * k ** (-s)
    terms[0] = 0.0
    return np.cumsum(terms)


def w_vals(mu, s, n):
    """w_j = m_s(floor(n/j)) - delta_{j,1}, j=1..n."""
    msig = m_s_partial(mu, s, n)
    j = np.arange(1, n + 1)
    idx = n // j
    w = msig[idx]
    w[0] -= 1.0
    return w


def build_Hbar(s, n, mu=None):
    if mu is None:
        mu = mobius_sieve(n)
    fs = f_s_vals(s, n)
    H = A_matrix(fs, n)
    H[0, :] = 1.0
    return H


def build_A_fs(s, n):
    fs = f_s_vals(s, n)
    return A_matrix(fs, n)


def build_A_gs(mu, s, n):
    gs = g_s_vals(mu, s, n)
    return A_matrix(gs, n)


def sin_angle(a, b):
    """sin of the angle between complex vectors a,b (phase-invariant)."""
    na = np.linalg.norm(a)
    nb = np.linalg.norm(b)
    cos_abs = abs(np.vdot(a, b)) / (na * nb)
    cos_abs = min(cos_abs, 1.0)
    return np.sqrt(max(0.0, 1.0 - cos_abs ** 2))


def spectral_norm(M):
    return np.linalg.svd(M, compute_uv=False)[0]
