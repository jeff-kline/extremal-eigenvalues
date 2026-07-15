"""probe5: the interpolating family H-bar^(sigma) = A-bar(k^{-sigma}), 0 <= sigma <= 1.

For sigma in {0, 0.25, 0.5, 0.75, 0.9, 1.0} and n up to 10^6:
  P1  det = m_sigma(n) = sum mu(k) k^{-sigma}; for sigma > 1/2 compare vs
      1/zeta(sigma) (Euler-Maclaurin reference).
  P2  nontrivial eigenvalues via the u-polynomial with
      d_nk(sigma) = sum_{2<=j<=n} T(j,k) j^{-sigma}:
      - min-modulus eigenvalue (phase transition: bounded away from 0 for
        sigma < 1 vs -> 0 at sigma = 1)
      - dominant pair vs prediction +-sqrt(d_n1(sigma))
      - Pi_small = m_sigma/(s+s-) and geometric mean of small moduli vs
        2^{-(1-sigma)}.

Run: python3 probe5.py
"""
import numpy as np
import os, time

N = 1000000
GRID = [10000, 100000, 1000000]
SIGMAS = [0.0, 0.25, 0.5, 0.75, 0.9, 1.0]
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "out", "probe5.txt")

t0 = time.time()
lines = []
def emit(s=""):
    print(s, flush=True)
    lines.append(s)

def zeta_em(sig, K=2000):
    """Euler-Maclaurin zeta(sig) for 0 < sig < 1 (also works sig > 1)."""
    k = np.arange(1, K + 1, dtype=np.float64)
    return (np.sum(k ** (-sig)) + K ** (1 - sig) / (sig - 1)
            - 0.5 * K ** (-sig) + sig * K ** (-sig - 1) / 12.0)

mu = np.ones(N + 1, dtype=np.int64)
is_comp = np.zeros(N + 1, dtype=bool)
for p in range(2, N + 1):
    if not is_comp[p]:
        is_comp[p*p::p] = True
        mu[p::p] *= -1
        mu[p*p::p*p] = 0
mu[0] = 0
emit(f"[{time.time()-t0:6.1f}s] mobius done")

K = int(np.floor(np.log2(N))) + 1
t_arrs = []
t = np.zeros(N + 1, dtype=np.int64); t[2:] = 1
t_arrs.append(t)
prev = t
for k in range(2, K + 1):
    tn = np.zeros(N + 1, dtype=np.int64)
    for a in range(2, N // 2 + 1):
        q = N // a
        if q < 2: break
        tn[2*a : a*q + 1 : a] += prev[2 : q + 1]
    if not tn.any(): break
    t_arrs.append(tn)
    prev = tn
K = len(t_arrs)
emit(f"[{time.time()-t0:6.1f}s] T(j,k) arrays done, K = {K}")

jj = np.arange(N + 1, dtype=np.float64); jj[0] = 1.0

for sig in SIGMAS:
    w = jj ** (-sig)
    msig = np.cumsum(mu * w)
    dk_grid = {}   # d_nk at grid points
    for k, tk in enumerate(t_arrs, start=1):
        c = np.cumsum(tk * w)
        for n in GRID:
            dk_grid.setdefault(n, []).append(c[n])
    zs = zeta_em(sig) if 0 < sig < 1 else None
    ref = (1.0 / zs) if zs is not None else None
    emit("")
    emit(f"sigma = {sig}:  " + (f"1/zeta(sigma) = {ref:+.6f}" if ref is not None else
         "(sigma=0: det = M(n); sigma=1: det = m(n))"))
    emit("   n        det=m_sig(n)   min|lam|   dom_pair_pred_ratio  "
         "Pi_small      (1-s)m/n^(1-s)  geomean  2^-(1-s)")
    for n in GRID:
        m_n = msig[n]
        dk = dk_grid[n]
        mloc = int(np.floor(np.log2(n))) + 1
        coef = np.zeros(mloc + 1)
        coef[0] = 1.0
        for k in range(1, mloc):
            c = dk[k - 1] if k <= len(dk) else 0.0
            coef[mloc - (mloc - k - 1)] = -c
        lam = 1.0 + np.roots(coef)
        order = np.argsort(-np.abs(lam))
        dom = lam[order[:2]]
        small = lam[order[2:]]
        lmin = np.min(np.abs(small))
        prod_small = np.real(np.prod(small))
        s2 = np.real(dom[0] * dom[1])
        pred_dom = np.sqrt(dk[0])
        dom_ratio = abs(np.real(dom[0])) / pred_dom
        target = (1 - sig) * m_n / n ** (1 - sig) if sig < 1 else float('nan')
        geo = abs(prod_small) ** (1.0 / len(small)) if len(small) else float('nan')
        emit(f"  {n:>8} {m_n:+.6e} {lmin:9.4f}   {dom_ratio:8.4f}        "
             f"{prod_small:+.3e}  {(-target if sig<1 else float('nan')):+.3e}    "
             f"{geo:.4f}   {2**(-(1-sig)):.4f}")
    if ref is not None:
        emit(f"   det(n=1e6) - 1/zeta = {msig[GRID[-1]] - ref:+.4e}")

emit(f"\n[{time.time()-t0:6.1f}s] total")
os.makedirs(os.path.dirname(OUT), exist_ok=True)
with open(OUT, "w") as f:
    f.write("\n".join(lines) + "\n")
