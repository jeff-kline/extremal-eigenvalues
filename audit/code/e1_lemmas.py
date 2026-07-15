"""E1 check D: exact identities underlying Lemmas 2, 3, 4, 4'.

  L2 (constant term / i=0 aggregate):  sum_{k>=1} (-1)^k d_nk = m(n) - 1   (exact)
  L3 (trivial bound):  |M_i(n)| <= sum_{j<=n} d_i(j)/j <= prod_{p<=n}(1-1/p)^{-i}
  L4 (hyperbola):  M2(n) = 2 sum_{a<=floor(sqrt n)} (mu(a)/a) m(n/a) - m(floor(sqrt n))^2  (exact)
  L4' (g-function): g = nu * d2 with nu = |mu|(mu*mu); g squarefull-supported,
       g(p)=0, g(p^a)=1-a, |g|<=d2; and (mu*mu)*g = |mu|(mu*mu);
       reduction  Mt2(n) = sum_{a<=n} (g(a)/a) M2(n/a)   (exact)
"""

from fractions import Fraction
from math import log2, floor, isqrt, log, exp, prod
import e1_common as C


def d_nk_exact(n, tilde=False):
    Kmax = max(1, floor(log2(n)) + 1)
    T = C.T_arrays(n, Kmax)
    mu = C.mobius(n)
    d = [Fraction(0)] * (Kmax + 1)
    for k in range(1, Kmax + 1):
        for j in range(2, n + 1):
            t = T[k][j]
            if t and not (tilde and mu[j] == 0):
                d[k] += Fraction(t, j)
    return d, Kmax


def M_i_exact(n, imax):
    ms = C.mu_star(n, imax)
    out = []
    for i in range(imax + 1):
        s = Fraction(0)
        for j in range(1, n + 1):
            if ms[i][j]:
                s += Fraction(ms[i][j], j)
        out.append(s)
    return out


def sum_di_over_j(n, i):
    d = C.d_divisor(n, i)[i]
    s = 0.0
    for j in range(1, n + 1):
        if d[j]:
            s += d[j] / j
    return s


def prime_list(n):
    mu = C.mobius(n)  # not primes; do simple sieve
    sieve = [True] * (n + 1)
    sieve[0] = sieve[1] = False
    for p in range(2, isqrt(n) + 1):
        if sieve[p]:
            for q in range(p * p, n + 1, p):
                sieve[q] = False
    return [p for p in range(2, n + 1) if sieve[p]]


def main():
    ok = True

    # ---- L2 constant term (exact) ----
    print("== L2 constant term:  sum_k (-1)^k d_nk = m(n)-1  (exact Fraction) ==")
    for n in (100, 500, 1000, 3000):
        d, Kmax = d_nk_exact(n, tilde=False)
        lhs = sum((-1) ** k * d[k] for k in range(1, Kmax + 1))
        rhs = C.m_exact(n) - 1
        s = "PASS" if lhs == rhs else "FAIL"
        if s != "PASS":
            ok = False
        print(f"  bar   n={n:5d}: {s}")
        dt, Kt = d_nk_exact(n, tilde=True)
        lhs2 = sum((-1) ** k * dt[k] for k in range(1, Kt + 1))
        s2 = "PASS" if lhs2 == rhs else "FAIL"
        if s2 != "PASS":
            ok = False
        print(f"  tilde n={n:5d}: {s2}")

    # ---- L3 trivial bound (numeric inequality) ----
    print("== L3:  |M_i| <= sum d_i(j)/j <= prod_{p<=n}(1-1/p)^{-i} ==")
    for n in (200, 1000, 3000):
        primes = prime_list(n)
        for i in (1, 2, 3):
            Mi = float(M_i_exact(n, i)[i])
            S = sum_di_over_j(n, i)
            euler = prod((1.0 - 1.0 / p) ** (-i) for p in primes)
            L = 2.0 * exp(0.5772156649015329) * log(n)
            chain = (abs(Mi) <= S + 1e-9) and (S <= euler + 1e-6) and (euler <= L ** i * (1 + 1e-9))
            s = "PASS" if chain else "FAIL"
            if s != "PASS":
                ok = False
            print(f"  n={n:5d} i={i}: |M_i|={abs(Mi):.4f} <= sum d_i/j={S:.4f} "
                  f"<= Euler={euler:.4f} <= L^i={L**i:.4f}  {s}")

    # ---- L4 hyperbola identity (exact) ----
    print("== L4 hyperbola:  M2(n) = 2 sum_{a<=s}(mu(a)/a)m(n/a) - m(s)^2, s=floor(sqrt n) ==")
    for n in (100, 500, 1000, 2000, 5000):
        M2 = M_i_exact(n, 2)[2]
        mu = C.mobius(n)
        s = isqrt(n)
        acc = Fraction(0)
        for a in range(1, s + 1):
            if mu[a]:
                acc += Fraction(mu[a], a) * C.m_exact(n // a)
        rhs = 2 * acc - C.m_exact(s) ** 2
        st = "PASS" if M2 == rhs else "FAIL"
        if st != "PASS":
            ok = False
        print(f"  n={n:5d}: M2={float(M2):+.6f}  rhs={float(rhs):+.6f}  {st}")

    # ---- L4' g-function properties (exact) ----
    print("== L4' g-function: nu=|mu|(mu*mu), g=nu*d2 ==")
    N = 4000
    mu = C.mobius(N)
    one = [1] * (N + 1); one[0] = 0
    mu2 = C.dirichlet_conv(mu, mu, N)           # mu*mu
    nu = [0] * (N + 1)
    for j in range(1, N + 1):
        nu[j] = (1 if mu[j] != 0 else 0) * mu2[j]  # |mu(j)|*(mu*mu)(j)
    d2 = C.dirichlet_conv(one, one, N)          # divisor function
    # g = nu * d2  (since d2 = (mu*mu)^{-1}); verify (mu*mu)*g == nu
    g = C.dirichlet_conv(nu, d2, N)
    check_conv = C.dirichlet_conv(mu2, g, N)
    conv_ok = all(check_conv[j] == nu[j] for j in range(1, N + 1))
    # squarefull support of g: g(j) != 0 => j squarefull (or j=1)
    def squarefull(j):
        x = j
        p = 2
        while p * p <= x:
            if x % p == 0:
                cnt = 0
                while x % p == 0:
                    x //= p; cnt += 1
                if cnt == 1:
                    return False
            p += 1
        return x == 1  # leftover prime factor => not squarefull
    supp_ok = all((g[j] == 0) or (j == 1) or squarefull(j) for j in range(1, N + 1))
    # g(p)=0, g(p^a)=1-a, |g|<=d2
    primes = prime_list(N)
    gp_ok = all(g[p] == 0 for p in primes)
    gpa_ok = True
    for p in primes[:60]:
        a = 2
        while p ** a <= N:
            if g[p ** a] != 1 - a:
                gpa_ok = False
            a += 1
    bound_ok = all(abs(g[j]) <= d2[j] for j in range(1, N + 1))
    for label, cond in [("(mu*mu)*g==nu", conv_ok), ("g squarefull-supported", supp_ok),
                        ("g(p)=0", gp_ok), ("g(p^a)=1-a", gpa_ok), ("|g|<=d2", bound_ok)]:
        s = "PASS" if cond else "FAIL"
        if not cond:
            ok = False
        print(f"  {label}: {s}")

    # reduction Mt2(n) = sum_{a<=n} (g(a)/a) M2(n/a)  (exact)
    print("== L4' reduction:  Mt2(n) = sum_{a<=n} (g(a)/a) M2(n/a) ==")
    for n in (200, 1000, 3000):
        Mt2 = float(M_i_exact_tilde2(n))
        acc = Fraction(0)
        for a in range(1, n + 1):
            if g[a] if a <= N else 0:
                acc += Fraction(g[a], a) * M2_exact(n // a)
        s = "PASS" if abs(Mt2 - float(acc)) < 1e-12 else "FAIL"
        if s != "PASS":
            ok = False
        print(f"  n={n:5d}: Mt2={Mt2:+.6f}  sum={float(acc):+.6f}  {s}")

    print(f"OVERALL e1_lemmas: {'PASS' if ok else 'FAIL'}")


def M2_exact(n):
    if n < 1:
        return Fraction(0)
    mu = C.mobius(n)
    mu2 = C.dirichlet_conv(mu, mu, n)
    s = Fraction(0)
    for j in range(1, n + 1):
        if mu2[j]:
            s += Fraction(mu2[j], j)
    return s


def M_i_exact_tilde2(n):
    """Mt2(n) = sum_{j<=n} |mu(j)| (mu*mu)(j) / j."""
    mu = C.mobius(n)
    mu2 = C.dirichlet_conv(mu, mu, n)
    s = Fraction(0)
    for j in range(1, n + 1):
        if mu[j] != 0 and mu2[j]:
            s += Fraction(mu2[j], j)
    return s


if __name__ == "__main__":
    main()
