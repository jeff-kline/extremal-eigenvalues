"""Shared, self-contained helpers for the E3 (Redheffer small-eigenvalue
product) independent checks.

Standard library + numpy only. Imports nothing from code/ or from the other
E-target audit modules — everything needed is re-derived here from scratch.

Matrix convention used throughout: the *classical* Redheffer matrix
    A_cl(i,j) = 1  if  j == 1  or  i | j        (1-indexed, i,j = 1..n)
This is what proofs/E3-redheffer-product.md calls A_cl, and it observes
R_n = A_cl^T (same characteristic polynomial, same spectrum, same
determinant). We build A_cl directly (it is the matrix most sources call
"the Redheffer matrix") and separately provide the literal R_n of the proof
text so the transpose claim itself can be checked (see e3_determinant.py).
"""

from fractions import Fraction
from math import comb, floor, log2
import numpy as np


# ---------------------------------------------------------------------------
# Mobius / Mertens
# ---------------------------------------------------------------------------

def mobius_sieve(N):
    """mu(1..N) via a linear sieve, pure Python ints. mu[0] unused."""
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


def mobius_sieve_np(N):
    """Same sieve, returned as an int64 numpy array (for large N)."""
    return np.array(mobius_sieve(N), dtype=np.int64)


def mertens_table(N):
    """M(1..N) as a Python list, M(k) = sum_{j<=k} mu(j). M[0] unused."""
    mu = mobius_sieve(N)
    M = [0] * (N + 1)
    s = 0
    for k in range(1, N + 1):
        s += mu[k]
        M[k] = s
    return M


def mertens_at(N):
    """M(N) only, via numpy cumulative sum (fast for large N)."""
    mu = mobius_sieve_np(N)
    return int(np.cumsum(mu)[N])


# ---------------------------------------------------------------------------
# Matrix builders
# ---------------------------------------------------------------------------

def build_Acl_int(n):
    """Classical Redheffer matrix: Acl(i,j) = 1 if j==1 or i|j. Python ints."""
    A = [[0] * n for _ in range(n)]
    for i in range(1, n + 1):
        Ai = A[i - 1]
        for j in range(1, n + 1):
            if j == 1 or j % i == 0:
                Ai[j - 1] = 1
    return A


def build_Rn_int(n):
    """Literal R_n of the proof text: R(i,j) = 1 if j|i, plus row 1 all ones."""
    A = [[0] * n for _ in range(n)]
    for i in range(1, n + 1):
        Ai = A[i - 1]
        for j in range(1, n + 1):
            if i % j == 0:
                Ai[j - 1] = 1
    for j in range(1, n + 1):
        A[0][j - 1] = 1
    return A


# ---------------------------------------------------------------------------
# Exact integer linear algebra
# ---------------------------------------------------------------------------

def det_bareiss_int(A):
    """Fraction-free (Bareiss) exact integer determinant. A: list of list
    of Python ints. O(n^3) integer arithmetic, no Fraction overhead."""
    n = len(A)
    M = [row[:] for row in A]
    sign = 1
    prev = 1
    for k in range(n - 1):
        if M[k][k] == 0:
            swap = None
            for r in range(k + 1, n):
                if M[r][k] != 0:
                    swap = r
                    break
            if swap is None:
                return 0
            M[k], M[swap] = M[swap], M[k]
            sign = -sign
        Mk = M[k]
        Mkk = Mk[k]
        for i in range(k + 1, n):
            Mi = M[i]
            Mik = Mi[k]
            for j in range(k + 1, n):
                Mi[j] = (Mi[j] * Mkk - Mik * Mk[j]) // prev
            Mi[k] = 0
        prev = Mkk
    return sign * M[n - 1][n - 1]


def charpoly_fl_exact(A):
    """Faddeev-LeVerrier: exact coefficients [1, c1, ..., cn] of
    det(sI - A) = s^n + c1 s^{n-1} + ... + cn, for an integer matrix A
    (list of list of Python ints). Returns Python ints (division by k is
    always exact for a genuine characteristic polynomial; asserted)."""
    n = len(A)

    def matmul(P, Q):
        R = [[0] * n for _ in range(n)]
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

    coeffs = [1]
    M = [row[:] for row in A]
    c1 = -sum(M[i][i] for i in range(n))
    coeffs.append(c1)
    for k in range(2, n + 1):
        Mp = [row[:] for row in M]
        for i in range(n):
            Mp[i][i] += coeffs[-1]
        M = matmul(A, Mp)
        tr = sum(M[i][i] for i in range(n))
        frac = Fraction(-tr, k)
        assert frac.denominator == 1, "Faddeev-LeVerrier: non-integer coefficient"
        coeffs.append(int(frac))
    return coeffs


def multiplicity_at_root(coeffs_high_to_low, root=1):
    """Exact algebraic multiplicity of `root` as a root of the polynomial
    with coefficients [1, c1, ..., cn] (s^n + c1 s^{n-1} + ... + cn), via
    repeated synthetic division. Works over Python ints or Fractions."""
    cur = list(coeffs_high_to_low)
    mult = 0
    while len(cur) > 1:
        b = [cur[0]]
        for k in range(1, len(cur)):
            b.append(cur[k] + root * b[-1])
        remainder = b[-1]
        if remainder == 0:
            mult += 1
            cur = b[:-1]
        else:
            break
    return mult


# ---------------------------------------------------------------------------
# T(j,k) = # ordered factorizations of j into k factors >= 2, and
# c_{nk} = sum_{2<=j<=n} T(j,k), computed from scratch (own re-derivation of
# the combinatorial object used in Fact R1 -- NOT imported from anywhere).
# ---------------------------------------------------------------------------

def T_arrays_exact(N, Kmax):
    """Pure-Python exact Dirichlet convolution by E = zeta-1.
    T[0] = delta_1, T[k] = E^{*k}. Suitable for small/medium N (exact ints).
    """
    E = [1] * (N + 1)
    E[0] = 0
    E[1] = 0
    delta = [0] * (N + 1)
    delta[1] = 1
    T = [delta]
    cur = delta
    for k in range(1, Kmax + 1):
        nxt = [0] * (N + 1)
        for d in range(1, N + 1):
            fd = cur[d]
            if fd == 0:
                continue
            for mlt in range(d, N + 1, d):
                nxt[mlt] += fd * E[mlt // d]
        T.append(nxt)
        cur = nxt
    return T


def _divisor_sieve_transform_np(f, N):
    """g(j) = sum_{d|j} f(d), j=1..N, via a vectorized numpy sieve.
    f: int64 numpy array of length N+1 (index 0 unused)."""
    g = np.zeros(N + 1, dtype=np.int64)
    for d in range(1, N + 1):
        fd = f[d]
        if fd == 0:
            continue
        g[d::d] += fd
    return g


def T_arrays_np(N, Kmax):
    """Vectorized (numpy) version of T_arrays_exact, for large N.
    T[k](j) = (T[k-1] * zeta)(j) - T[k-1](j), since convolving by E=zeta-1
    is convolving by zeta and subtracting the original sequence."""
    delta = np.zeros(N + 1, dtype=np.int64)
    delta[1] = 1
    T = [delta]
    cur = delta
    for k in range(1, Kmax + 1):
        conv_zeta = _divisor_sieve_transform_np(cur, N)
        nxt = conv_zeta - cur
        T.append(nxt)
        cur = nxt
    return T


def c_nk_from_T(N, Kmax, T):
    """c[k] = sum_{2<=j<=N} T[k][j], for k=1..Kmax. Works for either the
    pure-Python-list or numpy-array flavor of T."""
    c = [0] * (Kmax + 1)
    for k in range(1, Kmax + 1):
        Tk = T[k]
        c[k] = int(sum(Tk[2:N + 1]))
    return c


# ---------------------------------------------------------------------------
# Q_R(s) construction from c_{nk}, and combination with (s-1)^{n-m}.
# ---------------------------------------------------------------------------

def _sm1_power_lowhigh(power):
    """Coefficients of (s-1)^power, index t = coeff of s^t, t=0..power."""
    return [comb(power, t) * ((-1) ** (power - t)) for t in range(power + 1)]


def QR_monomial_lowhigh(m, c):
    """Exact integer monomial coefficients of
        Q_R(s) = (s-1)^m - sum_{k=1}^{m-1} c[k] (s-1)^{m-k-1}
    as a list indexed s^0 .. s^m (length m+1)."""
    QR = [0] * (m + 1)
    for t, v in enumerate(_sm1_power_lowhigh(m)):
        QR[t] += v
    for k in range(1, m):
        power = m - k - 1
        for t, v in enumerate(_sm1_power_lowhigh(power)):
            QR[t] -= c[k] * v
    return QR


def full_charpoly_from_QR_hightolow(n, m, c):
    """Exact integer monomial coefficients of (s-1)^{n-m} * Q_R(s), as
    [coeff s^n, ..., coeff s^0] (length n+1) -- to compare directly against
    charpoly_fl_exact's output convention."""
    QRlh = QR_monomial_lowhigh(m, c)
    pw = _sm1_power_lowhigh(n - m)
    res = [0] * (n + 1)
    for i, a in enumerate(QRlh):
        if a == 0:
            continue
        for j, b in enumerate(pw):
            if b == 0:
                continue
            res[i + j] += a * b
    return list(reversed(res))


def QR_u_coeffs_float_hightolow(m, c):
    """Q_R expressed in the shifted variable u = s-1 (NOT re-expanded into
    monomials of s -- this avoids the binomial-expansion ill-conditioning
    that would come from converting (s-1)^m to powers of s for large m).
    Q_R(1+u) = u^m - sum_{k=1}^{m-1} c[k] u^{m-k-1}.
    Returns float64 array [coeff u^m, ..., coeff u^0], numpy.roots order."""
    coeff = np.zeros(m + 1, dtype=np.float64)
    coeff[0] = 1.0  # u^m
    for k in range(1, m):
        deg = m - k - 1
        coeff[m - deg] -= c[k]
    return coeff
