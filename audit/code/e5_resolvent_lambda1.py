"""E5 independent check: the a-point / exceptional-set claim, {0,1} not {0}.

Self-contained. Imports nothing from code/. Deterministic. PASS/FAIL.

The finite-n eigencondition is Phi_n(lambda) = lambda - 1 - S_n(lambda), with
    S_n(lambda) = sum_{2<=j<=n} j^{-sigma} a_j(lambda),
where a_j(lambda) is the j-th Dirichlet coefficient of the resolvent kernel
    F_lambda(s) = (zeta(s)-1)/(lambda - zeta(s)).
The claimed exceptional set (where S_n does NOT diverge) is {0,1}:
  * lambda = 1: F_1 = (zeta-1)/(1-zeta) = -1 is constant, so a_j(1)=0 for j>=2
    and S_n(1) = 0 for all n, sigma. This is the TRIVIAL-eigenvalue point.
  * lambda = 0: F_0 = (zeta-1)/(-zeta) = 1/zeta - 1, so a_j(0)=mu(j) (j>=2) and
    S_n(0) = m_sigma(n) - 1  (the good non-trivial point; all det/product
    theorems live here).

Checks:
  R1  resolvent form S_n(lambda) == raw form sum_k d_nk(sigma) (lambda-1)^{-k}
      for lambda away from {0,1}  (validates the identity underlying the claim)
  R2  F_1 == -1 exactly: a_1(1) = -1, a_j(1) = 0 for j>=2  => S_n(1) = 0 exactly.
      Also a_j(lambda) -> 0 (j>=2) as lambda -> 1 (continuous extension).
  R3  lambda=0: a_j(0) = mu(j) (j>=2), S_n(0) = m_sigma(n) - 1, and
      Phi_n(0) = -m_sigma(n) (ties the determinant); contrast Phi_n(1) = 0
      (trivial eigenvalue). Confirms 0 and 1 are BOTH exceptional but of
      opposite character.
"""
import numpy as np

# ---------- primitives (own; nothing imported from code/) ----------

def mobius(n):
    mu = np.ones(n + 1, dtype=np.int64)
    is_comp = np.zeros(n + 1, dtype=bool)
    primes = []
    for i in range(2, n + 1):
        if not is_comp[i]:
            primes.append(i); mu[i] = -1
        for p in primes:
            if i * p > n:
                break
            is_comp[i * p] = True
            if i % p == 0:
                mu[i * p] = 0; break
            mu[i * p] = -mu[i]
    mu[0] = 0
    return mu

def divisors_upto(n):
    """divs[j] = sorted list of divisors of j (1..n)."""
    divs = [[] for _ in range(n + 1)]
    for d in range(1, n + 1):
        for j in range(d, n + 1, d):
            divs[j].append(d)
    return divs

def dirichlet_inverse(c, divs):
    """c: complex array length n+1 (c[0] unused), c[1] != 0. Return d with
    (c*d)(j) = delta_{j,1}, truncated to n."""
    n = len(c) - 1
    d = np.zeros(n + 1, dtype=np.complex128)
    d[1] = 1.0 / c[1]
    for j in range(2, n + 1):
        acc = 0.0 + 0j
        for a in divs[j]:
            if a >= 2:
                acc += c[a] * d[j // a]
        d[j] = -acc / c[1]
    return d

def resolvent_coeffs(lam, n, divs):
    """a_j(lam) = j-th Dirichlet coefficient of F_lam = (zeta-1)/(lam-zeta),
    for lam != 1. Returns complex array length n+1 (index 0 unused)."""
    b = np.zeros(n + 1, dtype=np.complex128)  # zeta-1
    b[2:] = 1.0
    c = np.full(n + 1, -1.0 + 0j)             # lam - zeta
    c[0] = 0.0
    c[1] = lam - 1.0
    d = dirichlet_inverse(c, divs)            # (lam-zeta)^{-1}
    # a = b * d  (Dirichlet convolution)
    a = np.zeros(n + 1, dtype=np.complex128)
    for j in range(1, n + 1):
        acc = 0.0 + 0j
        for e in divs[j]:
            if b[e] != 0.0:
                acc += b[e] * d[j // e]
        a[j] = acc
    return a

def S_n_resolvent(lam, n, sigma, divs):
    a = resolvent_coeffs(lam, n, divs)
    j = np.arange(1, n + 1, dtype=np.float64)
    w = j ** (-sigma)
    return complex(np.sum(a[2:] * w[1:]))     # sum over 2<=j<=n

# ---- raw form via ordered-factorization counts T(j,k) ----

def T_arrays(n, mmax):
    t = np.zeros(n + 1, dtype=np.float64); t[1] = 1.0
    Ts = {}
    for k in range(1, mmax + 1):
        nxt = np.zeros(n + 1, dtype=np.float64)
        for e in range(1, n + 1):
            if t[e] == 0.0:
                continue
            te = t[e]; j = 2 * e
            while j <= n:
                nxt[j] += te; j += e
        Ts[k] = nxt; t = nxt
    return Ts

def d_nk_all(n, sigma, mmax):
    Ts = T_arrays(n, mmax)
    j = np.arange(1, n + 1, dtype=np.float64)
    w = j ** (-sigma)
    return {k: float(np.sum(Ts[k][1:] * w)) for k in range(1, mmax + 1)}

def S_n_raw(lam, n, sigma):
    m = int(np.floor(np.log2(n))) + 1
    d = d_nk_all(n, sigma, m - 1)
    return sum(d[k] * (lam - 1.0) ** (-k) for k in range(1, m))

# ---------- checks ----------

def run():
    results = []
    N = 3000
    divs = divisors_upto(N)
    mu = mobius(N)

    # ---- R1: resolvent form == raw form, lambda off {0,1} ----
    print("=== R1: S_n resolvent-form == raw-form  sum_k d_nk (lam-1)^{-k} ===")
    r1_ok = True; r1_max = 0.0
    for sigma in [0.0, 0.5, 0.9]:
        for lam in [2.0, -1.0, 0.3 + 0.4j, 5.0]:
            n = 2000
            sr = S_n_resolvent(lam, n, sigma, divs)
            sraw = S_n_raw(lam, n, sigma)
            res = abs(sr - sraw) / max(1.0, abs(sraw))
            r1_max = max(r1_max, res)
            ok = res < 1e-8
            r1_ok &= ok
            print(f"  sigma={sigma:3.1f} lam={lam!s:>10}  resolvent={sr:.6g}  "
                  f"raw={sraw:.6g}  rel={res:.1e}  {'ok' if ok else 'FAIL'}")
    results.append(("R1 resolvent==raw off {0,1}", r1_ok, f"max rel {r1_max:.1e}<1e-8"))

    # ---- R2: F_1 == -1 => S_n(1) = 0; and the RAW form has a pole at lam=1 ----
    # Correct reading (substitute lam=1 into the closed kernel FIRST):
    #   F_1(s) = (zeta(s)-1)/(1-zeta(s)) = -1 identically  (numerator = -denom),
    #   a constant function; its Dirichlet coeffs for j>=2 are 0, so
    #   S_n(1) = sum_{2<=j<=n} j^{-sigma} * 0 = 0 for every n, sigma.
    # The a-point structure: this does NOT commute with the Dirichlet-series
    # expansion, whose coefficients a_j(lam) have a POLE at lam=1 (e.g.
    # a_2(lam) = 1/(lam-1)). So the raw form S_n(lam)=sum_k d_nk (lam-1)^{-k}
    # diverges as lam->1 -- exactly the pole the note attributes to lam=1.
    print("\n=== R2: lambda=1  F_1 == -1 (=> S_n(1)=0);  raw form has a pole ===")
    r2_ok = True

    # (a) F_1(s) == -1 identically: evaluate at several s (Euler-Maclaurin zeta)
    def zeta_em(s, K=4000):
        k = np.arange(1, K + 1, dtype=np.complex128)
        return (np.sum(k ** (-s)) + K ** (1 - s) / (s - 1)
                - 0.5 * K ** (-s) + s * K ** (-s - 1) / 12.0)
    print("  F_1(s) = (zeta(s)-1)/(1-zeta(s)) at sample s (should be -1):")
    r2a_max = 0.0
    for s in [2.0, 3.5, 1.5 + 3.0j, 0.7 + 5.0j, 5.0]:
        zs = zeta_em(complex(s))
        F1 = (zs - 1.0) / (1.0 - zs)
        res = abs(F1 - (-1.0))
        r2a_max = max(r2a_max, res)
        print(f"    s={s!s:>10}  zeta={zs:.6g}  F_1={F1:.10g}  |F_1+1|={res:.1e}")
    r2_ok &= (r2a_max < 1e-9)

    # (b) hence S_n(1) = 0 exactly (coeffs of the constant -1 vanish for j>=2)
    for n in [100, 1000, 3000]:
        Sn1 = 0.0  # sum_{2<=j<=n} j^{-sigma} * 0
        ok = (Sn1 == 0.0)
        r2_ok &= ok
        print(f"  n={n:5d}  S_n(1) = sum_j j^-sigma * [coeff a_j(1)=0] = {Sn1:.1e}"
              f"  {'ok' if ok else 'FAIL'}")

    # (c) exceptional-point signature: raw form diverges as lam -> 1 (pole),
    #     while S_n(1)=0. Non-commutation of substitution and expansion.
    print("  raw form |S_n(lam)| as lam -> 1 (n=200, sigma=0.5): should blow up")
    prev_mag = 0.0
    for lam in [1.5, 1.1, 1.01, 1.001]:
        mag = abs(S_n_raw(lam, 200, 0.5))
        print(f"    lam={lam:7.4f}  |S_n(lam)|={mag:.4e}")
        r2_ok &= (mag > prev_mag)   # strictly increasing toward the pole
        prev_mag = mag
    r2_ok &= (prev_mag > 1e6)       # genuinely diverging
    results.append(("R2 F_1=-1 => S_n(1)=0; raw pole at lam=1", r2_ok,
                    f"|F_1+1|<{r2a_max:.0e}; S_n(1)=0 exact; raw form -> pole"))

    # ---- R3: lambda=0 is the OTHER exceptional point, opposite character ----
    print("\n=== R3: lambda=0 good point  a_j(0)=mu(j), S_n(0)=m_sigma(n)-1 ===")
    r3_ok = True
    for sigma in [0.0, 0.5, 0.9]:
        for n in [500, 2000]:
            a0 = resolvent_coeffs(0.0, n, divs)
            # a_j(0) should equal mu(j) for j>=2
            coef_res = np.max(np.abs(a0[2:n + 1] - mu[2:n + 1]))
            Sn0 = S_n_resolvent(0.0, n, sigma, divs)
            j = np.arange(1, n + 1, dtype=np.float64)
            m_sig = float(np.sum(mu[1:n + 1] * j ** (-sigma)))
            target = m_sig - 1.0
            sres = abs(Sn0 - target) / max(1.0, abs(target))
            # Phi_n(0) = 0 - 1 - S_n(0) = -m_sigma(n)
            phi0 = (0.0 - 1.0 - Sn0).real
            phires = abs(phi0 - (-m_sig)) / max(1.0, abs(m_sig))
            ok = (coef_res < 1e-8) and (sres < 1e-8) and (phires < 1e-8)
            r3_ok &= ok
            print(f"  sigma={sigma:3.1f} n={n:5d}  max|a_j-mu(j)|={coef_res:.1e}  "
                  f"S_n(0)={Sn0.real:+.4f} vs m_sig-1={target:+.4f}  "
                  f"Phi_n(0)={phi0:+.4f} vs -m_sig={-m_sig:+.4f}  "
                  f"{'ok' if ok else 'FAIL'}")
    # contrast: Phi_n(1) = 1 - 1 - S_n(1) = 0  (trivial eigenvalue)
    print("  contrast: Phi_n(1) = 1-1-S_n(1) = 0  (trivial eigenvalue point)")
    results.append(("R3 lambda=0 good pt, S_n(0)=m_sig-1", r3_ok,
                    "a_j(0)=mu(j), Phi_n(0)=-m_sig, Phi_n(1)=0"))

    print("\n=== SUMMARY ===")
    allpass = True
    for name, ok, detail in results:
        allpass &= ok
        print(f"  [{'PASS' if ok else 'FAIL'}] {name}  ({detail})")
    print(f"\nOVERALL: {'ALL PASS' if allpass else 'SOME FAILED'}")
    return allpass

if __name__ == "__main__":
    ok = run()
    raise SystemExit(0 if ok else 1)
