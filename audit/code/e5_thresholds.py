"""E5 independent check: geometric-mean identity and the family thresholds.

Self-contained. Imports nothing from code/. Deterministic. PASS/FAIL.

  T1  geometric-mean identity (Thm F4):
        log2 G_n = -(1-sigma) + log|m_sigma(n)|/log n + o(1),
      G_n = |Pi_small|^{1/(m-2)}. Check via the exact identity
      log|Pi_small| = log|m_sigma(n)| - log D + O(1), reproducing probe5's G.
  T2  threshold sigma* = zeta^{-1}(-3) = 0.718814... : verify zeta(sigma*) = -3,
      and that sigma* != 1/sqrt(2) (zeta(1/sqrt2) = -2.8587 != -3).
  T3  palindromic quadratic z l^2-(1+z)l+z=0, z=1/zeta(sigma):
      inside root lambda_c(0.9) = -0.120340 (matches doc/probe5), discriminant
      (1+3z)(1-z) changes sign at z=-1/3 i.e. sigma=sigma* (real<->complex).
"""
import numpy as np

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

def zeta_em(s, K=8000):
    k = np.arange(1, K + 1, dtype=np.complex128)
    return complex(np.sum(k ** (-s)) + K ** (1 - s) / (s - 1)
                   - 0.5 * K ** (-s) + s * K ** (-s - 1) / 12.0)

def m_sigma(n, sigma, mu):
    j = np.arange(1, n + 1, dtype=np.float64)
    return float(np.sum(mu[1:n + 1] * j ** (-sigma)))

# reuse the T/d_nk machinery to get D and Pi_small for T1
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

def small_product_and_D(n, sigma):
    m = int(np.floor(np.log2(n))) + 1
    Ts = T_arrays(n, m - 1)
    j = np.arange(1, n + 1, dtype=np.float64); w = j ** (-sigma)
    d = {k: float(np.sum(Ts[k][1:] * w)) for k in range(1, m)}
    c = np.zeros(m + 1); c[0] = 1.0
    for k in range(1, m):
        c[1 + k] = -d[k]
    s = 1.0 + np.roots(c)
    u = s - 1.0
    idx = np.argsort(-np.abs(u))
    small = s[idx[2:]]
    Pi_small = np.prod(small)
    D = d[1]
    return Pi_small, D, m

def run():
    results = []

    # ---- T1: geometric-mean identity, reproduce probe5 G values ----
    print("=== T1: geometric mean G_n and identity log2 G = -(1-s)+log|m|/log n ===")
    mu = mobius(100000)
    t1_ok = True
    print("  sigma   n       G_n(direct)  G_n(identity)  probe5(1e6 ref)")
    probe5_G = {0.0: 0.6250, 0.25: 0.6081, 0.5: 0.6306}  # from probe5.txt n=1e6
    for sigma in [0.0, 0.25, 0.5]:
        n = 100000
        Pi_small, D, m = small_product_and_D(n, sigma)
        G_direct = abs(Pi_small) ** (1.0 / (m - 2))
        ms = m_sigma(n, sigma, mu)
        # identity: log2 G = (log|Pi_small|)/((m-2) log2)
        # and log|Pi_small| = log|m_sigma| - log D  (+O(1))
        log2G_identity = (np.log(abs(ms)) - np.log(D)) / ((m - 2) * np.log(2))
        G_identity = 2.0 ** log2G_identity
        res = abs(G_direct - G_identity)
        t1_ok &= (res < 0.05)   # O(1)/(m-2) slack; m~17 at 1e5
        print(f"  {sigma:4.2f}  {n:6d}  {G_direct:.4f}       {G_identity:.4f}"
              f"        {probe5_G[sigma]:.4f}   res={res:.3f}")
    results.append(("T1 geom-mean identity", t1_ok,
                    "|G_direct-G_identity|<0.05 (O(1)/(m-2) slack)"))

    # ---- T2: threshold sigma* = zeta^{-1}(-3) ----
    print("\n=== T2: sigma* = zeta^{-1}(-3) = 0.718814...,  != 1/sqrt(2) ===")
    sigma_star = 0.718814
    z_at_star = zeta_em(sigma_star).real
    r_star = abs(z_at_star - (-3.0))
    z_at_isqrt2 = zeta_em(1.0 / np.sqrt(2)).real
    print(f"  zeta(0.718814)   = {z_at_star:.6f}   (target -3)   |res|={r_star:.2e}")
    print(f"  zeta(1/sqrt2)    = {z_at_isqrt2:.6f}   (doc says -2.8587, != -3)")
    t2_ok = (r_star < 5e-4) and (abs(z_at_isqrt2 - (-2.8587)) < 1e-3) \
            and (abs(z_at_isqrt2 + 3.0) > 0.1)
    results.append(("T2 sigma*=zeta^{-1}(-3), != 1/sqrt2", t2_ok,
                    f"zeta(s*)={z_at_star:.4f}, zeta(1/sqrt2)={z_at_isqrt2:.4f}"))

    # ---- T3: palindromic quadratic root lambda_c(0.9) ----
    print("\n=== T3: palindromic quadratic  z l^2-(1+z)l+z=0,  lambda_c(0.9) ===")
    t3_ok = True
    z = 1.0 / zeta_em(0.9).real
    disc = (1.0 + 3.0 * z) * (1.0 - z)
    lam_c = ((1.0 + z) - np.sqrt(disc)) / (2.0 * z)  # inside root
    res_lamc = abs(lam_c - (-0.120340))
    print(f"  sigma=0.9: z=1/zeta={z:.6f}  disc={disc:.6f}  "
          f"lambda_c={lam_c:.6f}  (doc -0.120340)  res={res_lamc:.2e}")
    t3_ok &= (res_lamc < 1e-5) and (disc > 0)   # real roots for sigma>sigma*
    # discriminant sign at threshold: z=-1/3 <=> zeta=-3 <=> sigma=sigma*
    z_star = 1.0 / zeta_em(sigma_star).real
    disc_star = (1.0 + 3.0 * z_star) * (1.0 - z_star)
    print(f"  at sigma*: z={z_star:.6f} (~ -1/3), discriminant={disc_star:.4f} (~0)")
    t3_ok &= (abs(disc_star) < 1e-2)
    # below threshold (sigma=0.6): complex roots (disc<0)
    z6 = 1.0 / zeta_em(0.6).real
    disc6 = (1.0 + 3.0 * z6) * (1.0 - z6)
    roots6 = np.roots([z6, -(1.0 + z6), z6])
    print(f"  sigma=0.6: z={z6:.4f}  disc={disc6:.4f} (<0 => complex), "
          f"|roots|={np.abs(roots6[0]):.4f},{np.abs(roots6[1]):.4f} (unit circle)")
    t3_ok &= (disc6 < 0) and (abs(abs(roots6[0]) - 1.0) < 1e-9)
    results.append(("T3 palindromic quad lambda_c, real/complex split", t3_ok,
                    f"lambda_c(0.9)={lam_c:.6f}, disc(s*)~0, disc(0.6)<0"))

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
