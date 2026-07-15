"""
Independent check (E7 audit) — the exact Sherman-Morrison inverse identity
for H-bar^(s)_n at genuinely complex s:

    (H-bar^(s)_n)^{-1} = A(g_s) - (1/m_s(n)) g_s w^T

where g_s = (mu(k)k^{-s})_{k<=n} and
      w_j = m_s(floor(n/j)) - delta_{j,1}, j=1..n.

We check the identity two ways, independently of any author code:
  (a) H @ Hinv_formula == I  and  Hinv_formula @ H == I  (residual -> 0)
  (b) Hinv_formula matches numpy.linalg.inv(H) (a completely independent
      inversion route)

Self-contained: only numpy + stdlib. Deterministic. Target residual
~1e-13 for well-conditioned cases (|m_s(n)| not small); s=1 is included
as a harder case where m(n) (Mertens' function) is numerically small,
so the matrix is closer to singular and residuals are correspondingly
larger but still required to be tiny.
"""
import numpy as np


def linear_sieve_mobius(n):
    mu = [0] * (n + 1)
    mu[1] = 1
    primes = []
    comp = [False] * (n + 1)
    for i in range(2, n + 1):
        if not comp[i]:
            primes.append(i)
            mu[i] = -1
        for p in primes:
            if i * p > n:
                break
            comp[i * p] = True
            if i % p == 0:
                mu[i * p] = 0
                break
            else:
                mu[i * p] = -mu[i]
    return np.array(mu, dtype=np.int64)


def build_all(n, s, mu):
    i = np.arange(1, n + 1).reshape(-1, 1)
    j = np.arange(1, n + 1).reshape(1, -1)
    divides = (i % j == 0)
    ratio = np.where(divides, i // j, 1)
    ratio_c = ratio.astype(np.complex128)

    Af = np.zeros((n, n), dtype=np.complex128)
    Af[divides] = ratio_c[divides] ** (-s)

    Ag = np.zeros((n, n), dtype=np.complex128)
    mu_ratio = mu[ratio]
    Ag[divides] = mu_ratio[divides] * (ratio_c[divides] ** (-s))

    H = Af.copy()
    v = np.ones(n, dtype=np.complex128)
    v[0] = 0.0
    H[0, :] += v

    k = np.arange(1, n + 1)
    g = mu[1:n + 1].astype(np.complex128) * (k.astype(np.complex128) ** (-s))
    cum = np.cumsum(g)

    w = np.zeros(n, dtype=np.complex128)
    for jj in range(1, n + 1):
        t = n // jj
        val = cum[t - 1] if t >= 1 else 0.0
        w[jj - 1] = val - (1.0 if jj == 1 else 0.0)

    m_s_n = cum[n - 1]
    return H, Ag, g, w, m_s_n


def main():
    N_MAX = 5000
    mu = linear_sieve_mobius(N_MAX)

    n_list = [50, 200, 800]
    s_list = [0.7 + 3j, 1 + 2j, 1.0 + 0j]

    THRESH = 1e-8  # generous vs. observed ~1e-13..2e-11 (s=1 is the near-singular case)

    all_pass = True
    print("=" * 100)
    print("E7 independent check: Sherman-Morrison inverse identity, complex s")
    print(f"{'n':>5} {'s':>12} {'|m_s(n)|':>12} {'max|H@Hinv-I|':>16} {'max|formula-npinv|':>20}  status")
    print("=" * 100)

    for n in n_list:
        for s in s_list:
            H, Ag, g, w, m_s_n = build_all(n, s, mu)
            if abs(m_s_n) == 0.0:
                print(f"{n:5d} {str(s):>12}   m_s(n)=0 exactly -- skip (singular case, see Lemma E7.1)")
                continue
            Hinv_formula = Ag - (1.0 / m_s_n) * np.outer(g, w)

            R1 = H @ Hinv_formula - np.eye(n)
            R2 = Hinv_formula @ H - np.eye(n)
            res = max(np.max(np.abs(R1)), np.max(np.abs(R2)))

            Hinv_np = np.linalg.inv(H)
            diff_np = np.max(np.abs(Hinv_formula - Hinv_np))

            ok = (res < THRESH) and (diff_np < THRESH)
            all_pass = all_pass and ok
            status = "PASS" if ok else "FAIL"
            print(f"{n:5d} {str(s):>12} {abs(m_s_n):12.4e} {res:16.3e} {diff_np:20.3e}  {status}")

    print("=" * 100)
    print(f"OVERALL: {'PASS' if all_pass else 'FAIL'}  (threshold {THRESH:.0e})")
    print("=" * 100)
    return 0 if all_pass else 1


if __name__ == "__main__":
    raise SystemExit(main())
