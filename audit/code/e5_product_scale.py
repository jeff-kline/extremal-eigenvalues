"""E5 independent check: interpolating family H-bar^(sigma) = A-bar(k^{-sigma}).

Self-contained. Imports nothing from code/. Deterministic. PASS/FAIL with
residuals vs thresholds.

Verifies, for sigma in [0,1):
  C1  det H-bar^(sigma)_n = m_sigma(n) = sum_{k<=n} mu(k) k^{-sigma}   (Thm F1a)
  C2  dense eigenvalues (small n) == roots of Q_sigma built from d_nk(sigma)
      (validates the polynomial method the scale check relies on).
  C3  dominant pair s+- = 1 +- sqrt(D) + O((log n)^2), D = sum_{2<=j<=n} j^{-sigma}.
  C4  Pi_small = m_sigma(n)/(s+ s-)  and the predicted scale
      -(1-sigma) m_sigma(n) / n^{1-sigma}: report ratio at growing n.
  C5  sigma=0 reduces to Redheffer: predicted scale = -M(n)/n (E3 cross-check).

Build of the matrix (independent of the author's code):
  A(i,j) = (j/i)^sigma for j|i (lower-tri, unit diagonal); row 1 = all ones.
"""
import numpy as np

# ---------- number theory primitives (own sieves) ----------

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
                mu[i * p] = 0
                break
            else:
                mu[i * p] = -mu[i]
    mu[0] = 0
    return mu

def m_sigma(n, sigma, mu=None):
    if mu is None:
        mu = mobius(n)
    k = np.arange(1, n + 1, dtype=np.float64)
    return float(np.sum(mu[1:] * k ** (-sigma)))

def T_arrays(n, mmax):
    """T[k] : length n+1 array with T[k][j] = # ordered factorizations of j
    into k factors each >=2. k = 1..mmax. Via Dirichlet convolution by (zeta-1).
    """
    t = np.zeros(n + 1, dtype=np.float64)
    t[1] = 1.0  # level k=0
    Ts = {}
    for k in range(1, mmax + 1):
        nxt = np.zeros(n + 1, dtype=np.float64)
        # nxt[e*d] += t[e] for d>=2
        for e in range(1, n + 1):
            if t[e] == 0.0:
                continue
            te = t[e]
            j = 2 * e
            while j <= n:
                nxt[j] += te
                j += e
        Ts[k] = nxt
        t = nxt
    return Ts

def d_nk_all(n, sigma, mmax):
    """d_nk(sigma) = sum_{2<=j<=n} T(j,k) j^{-sigma}, k=1..mmax."""
    Ts = T_arrays(n, mmax)
    j = np.arange(1, n + 1, dtype=np.float64)
    w = j ** (-sigma)  # weight; w[0] corresponds to j=1
    d = {}
    for k in range(1, mmax + 1):
        d[k] = float(np.sum(Ts[k][1:] * w))
    return d

# ---------- dense matrix (small n) ----------

def build_H(n, sigma):
    H = np.zeros((n, n), dtype=np.float64)
    for i in range(1, n + 1):
        for j in range(1, i + 1):
            if i % j == 0:
                H[i - 1, j - 1] = (j / i) ** sigma
    H[0, :] = 1.0  # first row all ones
    return H

# ---------- polynomial roots (any n) ----------

def nontrivial_eigs(n, sigma):
    m = int(np.floor(np.log2(n))) + 1
    d = d_nk_all(n, sigma, m - 1)
    # Q~(u) = u^m - sum_{k=1}^{m-1} d_nk u^{m-k-1}
    c = np.zeros(m + 1, dtype=np.float64)
    c[0] = 1.0            # u^m
    # no u^{m-1} term
    for k in range(1, m):
        c[1 + k] = -d[k]  # coeff of u^{m-k-1}
    u = np.roots(c)
    s = 1.0 + u
    return s, d, m

def split_dominant(s):
    u = s - 1.0
    idx = np.argsort(-np.abs(u))
    dom = s[idx[:2]]
    small = s[idx[2:]]
    return dom, small

# ---------- checks ----------

def run():
    results = []  # (name, passed, detail)

    # ---- C1: determinant on small n, several sigma ----
    print("=== C1: det H-bar^(sigma)_n == m_sigma(n) (dense, small n) ===")
    c1_ok = True
    for n in [50, 200, 600]:
        mu = mobius(n)
        for sigma in [0.0, 0.25, 0.5, 0.9, 1.0]:
            H = build_H(n, sigma)
            det = np.linalg.det(H)
            target = m_sigma(n, sigma, mu)
            rel = abs(det - target) / max(1.0, abs(target))
            ok = rel < 1e-7
            c1_ok &= ok
            print(f"  n={n:4d} sigma={sigma:4.2f}  det={det:+.6e} "
                  f"m_sigma={target:+.6e}  rel={rel:.2e}  {'ok' if ok else 'FAIL'}")
    results.append(("C1 det=m_sigma", c1_ok, "rel<1e-7 all cells"))

    # ---- C2: dense eigs == roots of Q_sigma ----
    # Full-spectrum match at moderate n (where both computations are accurate);
    # the near-zero roots make both np.roots and dense eigvals ill-conditioned
    # at larger n, so there we compare only the well-conditioned dominant pair.
    print("\n=== C2: dense eigenvalues == roots of Q_sigma (poly method) ===")
    c2_ok = True
    c2_maxres = 0.0
    for n in [200, 600]:
        for sigma in [0.0, 0.5, 0.9]:
            H = build_H(n, sigma)
            ev = np.linalg.eigvals(H)
            m = int(np.floor(np.log2(n))) + 1
            ev_sorted = ev[np.argsort(-np.abs(ev - 1.0))]
            ev_nt = ev_sorted[:m]              # m eigenvalues farthest from 1
            s_poly, _, _ = nontrivial_eigs(n, sigma)
            res = np.max(np.abs(np.sort_complex(ev_nt) - np.sort_complex(s_poly)))
            c2_maxres = max(c2_maxres, res)
            ok = res < 1e-4
            c2_ok &= ok
            print(f"  full-spectrum n={n:4d} sigma={sigma:4.2f}  "
                  f"max|dense-poly|={res:.2e}  {'ok' if ok else 'FAIL'}")
    # dominant pair only (well conditioned) at larger n
    for n in [1200, 2000]:
        for sigma in [0.0, 0.5, 0.9]:
            H = build_H(n, sigma)
            ev = np.linalg.eigvals(H)
            u = ev - 1.0
            dom_dense = ev[np.argsort(-np.abs(u))[:2]]
            s_poly, _, _ = nontrivial_eigs(n, sigma)
            dom_poly = s_poly[np.argsort(-np.abs(s_poly - 1.0))[:2]]
            res = np.max(np.abs(np.sort_complex(dom_dense) - np.sort_complex(dom_poly)))
            ok = res < 1e-4
            c2_ok &= ok
            print(f"  dominant-pair n={n:4d} sigma={sigma:4.2f}  "
                  f"max|dense-poly|={res:.2e}  {'ok' if ok else 'FAIL'}")
    results.append(("C2 dense==poly", c2_ok,
                    f"full-spectrum n<=600 res {c2_maxres:.2e}<1e-4; dom-pair n<=2000"))

    # ---- C3 & C4 & C5: dominant pair + product scale at growing n ----
    print("\n=== C3/C4: dominant pair and Pi_small scale (poly method) ===")
    print("  sigma   n       s+s-        -D          Pi_small     "
          "pred=-(1-s)m/n^(1-s)  ratio")
    c3_ok = True
    c4_ratios = {}
    for sigma in [0.0, 0.25, 0.5, 0.75]:
        c4_ratios[sigma] = []
        for n in [10000, 100000]:
            mu = mobius(n)
            ms = m_sigma(n, sigma, mu)
            s, d, m = nontrivial_eigs(n, sigma)
            dom, small = split_dominant(s)
            sp, sm = dom[0], dom[1]
            prod_all = np.prod(s)
            # cross-check product of all nontrivial == m_sigma
            prodres = abs(prod_all - ms) / max(1.0, abs(ms))
            spm = (sp * sm).real
            D = d[1]
            Pi_small = np.prod(small)
            pred = -(1.0 - sigma) * ms / n ** (1.0 - sigma)
            ratio = (Pi_small / pred).real if pred != 0 else float('nan')
            c4_ratios[sigma].append(ratio)
            # C3: |s+- - (1 +- sqrt D)| = O((log n)^2)
            sqrtD = np.sqrt(D)
            err_plus = min(abs(sp - (1 + sqrtD)), abs(sp - (1 - sqrtD)))
            err_minus = min(abs(sm - (1 + sqrtD)), abs(sm - (1 - sqrtD)))
            logn2 = (np.log(n)) ** 2
            c3_here = (err_plus < 20 * logn2) and (err_minus < 20 * logn2)
            c3_ok &= c3_here and (prodres < 1e-6)
            print(f"  {sigma:4.2f}  {n:7d}  {spm:+.4e}  {-D:+.4e}  "
                  f"{Pi_small.real:+.4e}  {pred:+.4e}       {ratio:.4f}")
        # ratio should approach 1 as n grows (for sigma not too close to 1)
    results.append(("C3 dominant pair ~ 1+-sqrt(D)", c3_ok,
                    "err < 20 log^2 n and prod_all==m_sigma"))

    # C4 pass: ratio within predicted band and moving toward 1 for small sigma
    c4_ok = True
    for sigma in [0.0, 0.25, 0.5]:
        r10, r100 = c4_ratios[sigma]
        improved = abs(r100 - 1.0) <= abs(r10 - 1.0) + 1e-9
        near = abs(r100 - 1.0) < 0.10
        ok = improved and near
        c4_ok &= ok
        print(f"  C4 sigma={sigma}: ratio {r10:.4f} -> {r100:.4f} "
              f"(toward 1: {improved}, |r-1|<0.10: {near})")
    results.append(("C4 Pi_small scale ratio->1", c4_ok,
                    "small sigma ratios within 0.10 of 1 and improving"))

    # ---- C5: sigma=0 reduces to Redheffer -M(n)/n ----
    print("\n=== C5: sigma=0 == Redheffer (E3): predicted scale = -M(n)/n ===")
    c5_ok = True
    for n in [10000, 100000]:
        mu = mobius(n)
        M = int(np.sum(mu[1:]))
        pred_family = -(1.0 - 0.0) * m_sigma(n, 0.0, mu) / n ** 1.0
        pred_E3 = -M / n
        rel = abs(pred_family - pred_E3) / max(1e-30, abs(pred_E3))
        ok = rel < 1e-9
        c5_ok &= ok
        print(f"  n={n:7d}  M(n)={M:+d}  family_pred={pred_family:+.6e}  "
              f"-M/n={pred_E3:+.6e}  rel={rel:.2e}  {'ok' if ok else 'FAIL'}")
    results.append(("C5 sigma=0 == -M(n)/n", c5_ok, "rel<1e-9"))

    # ---------- summary ----------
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
