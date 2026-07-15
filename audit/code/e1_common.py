"""Shared exact arithmetic helpers for the E1 independent checks.

Self-contained: standard library plus numpy only. Imports nothing from code/.
Every function here is re-derived from first principles for the audit.
"""

from fractions import Fraction
import numpy as np


# ---------------------------------------------------------------------------
# Basic multiplicative-function machinery (index 1..N, position 0 unused).
# ---------------------------------------------------------------------------

def mobius(N):
    """mu(1..N) via linear sieve.  Returns list, mu[0] unused (set 0)."""
    mu = [0] * (N + 1)
    mu[1] = 1
    is_comp = [False] * (N + 1)
    primes = []
    for i in range(2, N + 1):
        if not is_comp[i]:
            primes.append(i)
            mu[i] = -1
        for p in primes:
            if i * p > N:
                break
            is_comp[i * p] = True
            if i % p == 0:
                mu[i * p] = 0
                break
            else:
                mu[i * p] = -mu[i]
    return mu


def dirichlet_conv(f, g, N):
    """Dirichlet convolution (f*g)(n) = sum_{d|n} f(d) g(n/d), n=1..N.
    f, g are length-(N+1) sequences (index 0 unused)."""
    h = [0] * (N + 1)
    for d in range(1, N + 1):
        fd = f[d]
        if fd == 0:
            continue
        for m in range(d, N + 1, d):
            gg = g[m // d]
            if gg:
                h[m] += fd * gg
    return h


def E_series(N):
    """Coefficients of E = zeta - 1: E(1)=0, E(j)=1 for j>=2."""
    e = [1] * (N + 1)
    e[0] = 0
    e[1] = 0
    return e


def T_arrays(N, Kmax):
    """T[k][j] = # ordered factorizations of j into exactly k factors each >=2,
    computed as the j-th Dirichlet coefficient of (zeta-1)^k.  Exact integers.
    Returns list T with T[0] = delta (T[0][1]=1), T[1]..T[Kmax]."""
    E = E_series(N)
    T = [None] * (Kmax + 1)
    delta = [0] * (N + 1)
    delta[1] = 1
    T[0] = delta
    cur = delta
    for k in range(1, Kmax + 1):
        cur = dirichlet_conv(cur, E, N)
        T[k] = cur
    return T


def mu_star(N, imax):
    """mu^{*i} = coefficients of zeta^{-i}, i=0..imax.  Exact integers.
    mu^{*0}=delta, mu^{*1}=mu.  Returns list indexed by i."""
    mu = mobius(N)
    out = [None] * (imax + 1)
    delta = [0] * (N + 1)
    delta[1] = 1
    out[0] = delta
    if imax >= 1:
        out[1] = mu
    cur = mu
    for i in range(2, imax + 1):
        cur = dirichlet_conv(cur, mu, N)
        out[i] = cur
    return out


def d_divisor(N, imax):
    """d_i = coefficients of zeta^i (i-fold divisor fn), i=0..imax."""
    one = [1] * (N + 1)
    one[0] = 0
    out = [None] * (imax + 1)
    delta = [0] * (N + 1)
    delta[1] = 1
    out[0] = delta
    if imax >= 1:
        out[1] = one
    cur = one
    for i in range(2, imax + 1):
        cur = dirichlet_conv(cur, one, N)
        out[i] = cur
    return out


def m_exact(n):
    """m(n) = sum_{k<=n} mu(k)/k as an exact Fraction."""
    mu = mobius(n)
    s = Fraction(0)
    for k in range(1, n + 1):
        if mu[k]:
            s += Fraction(mu[k], k)
    return s


def M_i_float(N, imax):
    """M_i(n=N) = sum_{j<=N} mu^{*i}(j)/j as float, for i=0..imax."""
    ms = mu_star(N, imax)
    out = []
    for i in range(imax + 1):
        seq = ms[i]
        acc = 0.0
        for j in range(1, N + 1):
            if seq[j]:
                acc += seq[j] / j
        out.append(acc)
    return out


# ---------------------------------------------------------------------------
# Matrix builders.  H(i,j) = j/i when j|i, else 0 (lower-triangular).
# Bar: row 1 -> all ones.  Tilde: row 1 -> |mu(j)|.
# ---------------------------------------------------------------------------

def Hbar_frac(n):
    """H-bar_n over exact Fractions."""
    A = [[Fraction(0) for _ in range(n)] for _ in range(n)]
    for i in range(1, n + 1):
        for j in range(1, n + 1):
            if i % j == 0:
                A[i - 1][j - 1] = Fraction(j, i)
    for j in range(1, n + 1):
        A[0][j - 1] = Fraction(1)
    return A


def Htil_frac(n):
    """H-tilde_n over exact Fractions (row 1 = |mu(j)|)."""
    mu = mobius(n)
    A = [[Fraction(0) for _ in range(n)] for _ in range(n)]
    for i in range(1, n + 1):
        for j in range(1, n + 1):
            if i % j == 0:
                A[i - 1][j - 1] = Fraction(j, i)
    for j in range(1, n + 1):
        A[0][j - 1] = Fraction(1 if mu[j] != 0 else 0)
    return A


def _H_core_float(n):
    """Lower-triangular H(i,j)=j/i for j|i, built column by column (vectorized)."""
    A = np.zeros((n, n))
    for j in range(1, n + 1):
        rows = np.arange(j, n + 1, j)          # multiples of j
        A[rows - 1, j - 1] = j / rows          # value j/i
    return A


def Hbar_float(n):
    A = _H_core_float(n)
    A[0, :] = 1.0
    return A


def Htil_float(n):
    mu = mobius(n)
    A = _H_core_float(n)
    A[0, :] = np.array([1.0 if mu[j] != 0 else 0.0 for j in range(1, n + 1)])
    return A


# ---------------------------------------------------------------------------
# Exact linear algebra over Fraction.
# ---------------------------------------------------------------------------

def charpoly_faddeev(A):
    """Faddeev-LeVerrier: returns coefficients [1, c1, ..., cn] of
    det(sI - A) = s^n + c1 s^{n-1} + ... + cn, exact over Fractions.
    Also returns det(A) = (-1)^n * cn."""
    n = len(A)
    A = [row[:] for row in A]
    # M starts as A; identity helper
    def matmul(P, Q):
        R = [[Fraction(0)] * n for _ in range(n)]
        for i in range(n):
            Pi = P[i]
            Ri = R[i]
            for k in range(n):
                a = Pi[k]
                if a == 0:
                    continue
                Qk = Q[k]
                for j in range(n):
                    b = Qk[j]
                    if b:
                        Ri[j] += a * b
        return R

    def trace(P):
        return sum(P[i][i] for i in range(n))

    coeffs = [Fraction(1)]
    M = [[A[i][j] for j in range(n)] for i in range(n)]  # M_1 = A
    c = -trace(M)  # c1
    coeffs.append(c)
    for k in range(2, n + 1):
        # M_k = A (M_{k-1} + c_{k-1} I)
        Mp = [row[:] for row in M]
        for i in range(n):
            Mp[i][i] += coeffs[-1]
        M = matmul(A, Mp)
        ck = -trace(M) / k
        coeffs.append(ck)
    det = ((-1) ** n) * coeffs[-1]
    return coeffs, det


def det_bareiss(A):
    """Bareiss fraction-free determinant over Fractions."""
    n = len(A)
    M = [[A[i][j] for j in range(n)] for i in range(n)]
    sign = 1
    prev = Fraction(1)
    for k in range(n - 1):
        if M[k][k] == 0:
            # find pivot
            swap = None
            for r in range(k + 1, n):
                if M[r][k] != 0:
                    swap = r
                    break
            if swap is None:
                return Fraction(0)
            M[k], M[swap] = M[swap], M[k]
            sign = -sign
        for i in range(k + 1, n):
            for j in range(k + 1, n):
                M[i][j] = (M[i][j] * M[k][k] - M[i][k] * M[k][j]) / prev
            M[i][k] = Fraction(0)
        prev = M[k][k]
    return sign * M[n - 1][n - 1]


def poly_from_formula(n, d_nk, m_ceil):
    """Build monomial coefficients of
        p(s) = (s-1)^n - sum_{k=1}^{m_ceil-1} d_nk[k] (s-1)^{n-k-1}
    as [coeff of s^n, s^{n-1}, ..., s^0] (length n+1), exact Fractions.
    d_nk is a dict/list with d_nk[k] for k=1..m_ceil-1."""
    from math import comb
    coeff = [Fraction(0)] * (n + 1)  # index p -> coeff of s^{n-p}

    def add_power_of_sm1(power, scalar):
        # (s-1)^power = sum_{t=0}^{power} C(power,t) s^t (-1)^{power-t}
        for t in range(power + 1):
            c = comb(power, t) * ((-1) ** (power - t))
            # s^t -> position n - t
            coeff[n - t] += scalar * c

    add_power_of_sm1(n, Fraction(1))
    for k in range(1, m_ceil):
        dk = d_nk[k]
        if dk == 0:
            continue
        add_power_of_sm1(n - k - 1, -dk)
    return coeff
