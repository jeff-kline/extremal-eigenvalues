"""probe4: scales for the classical Redheffer matrix R_n = A-bar(1).

  Q1  validate the u-polynomial route (Thm 8 coefficients c_nk = sum_j T(j,k))
      against dense eigenvalues at n = 1000.
  Q2  scaling of the minimal-modulus eigenvalue: lam_min, lam_min*log n,
      distance of small eigenvalues to the circle |lam - 1/2| = 1/2.
  Q3  product of small eigenvalues vs -M(n)/n (Mertens at spectral scale).

Run: python3 probe4.py
"""
import numpy as np
import os, time

N = 1000000
GRID = [1000, 3000, 10000, 30000, 100000, 300000, 1000000]
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "out", "probe4.txt")

t0 = time.time()
lines = []
def emit(s=""):
    print(s, flush=True)
    lines.append(s)

mu = np.ones(N + 1, dtype=np.int64)
is_comp = np.zeros(N + 1, dtype=bool)
for p in range(2, N + 1):
    if not is_comp[p]:
        is_comp[p*p::p] = True
        mu[p::p] *= -1
        mu[p*p::p*p] = 0
mu[0] = 0
M_pref = np.cumsum(mu)
emit(f"[{time.time()-t0:6.1f}s] mobius done")

K = int(np.floor(np.log2(N))) + 1
t_prefix = []  # prefix sums of T(j,k)
t = np.zeros(N + 1, dtype=np.int64); t[2:] = 1
t_prefix.append(np.cumsum(t))
prev = t
for k in range(2, K + 1):
    tn = np.zeros(N + 1, dtype=np.int64)
    for a in range(2, N // 2 + 1):
        q = N // a
        if q < 2: break
        tn[2*a : a*q + 1 : a] += prev[2 : q + 1]
    if not tn.any(): break
    t_prefix.append(np.cumsum(tn))
    prev = tn
K = len(t_prefix)
emit(f"[{time.time()-t0:6.1f}s] c_nk prefix sums done, K = {K}")

def nontrivial_eigs(n):
    m = int(np.floor(np.log2(n))) + 1
    # u-poly: u^m - sum_{k=1}^{m-1} c_nk u^{m-k-1}
    coef = np.zeros(m + 1)
    coef[0] = 1.0
    for k in range(1, m):
        c = float(t_prefix[k - 1][n]) if k <= K else 0.0
        coef[m - (m - k - 1)] = -c   # position of degree m-k-1 term
    u = np.roots(coef)
    return 1.0 + u

# Q1: dense validation at n=1000
nd = 1000
R = np.zeros((nd, nd))
for j in range(1, nd + 1):
    R[np.arange(j, nd + 1, j) - 1, j - 1] = 1.0
R[0, :] = 1.0
ev = np.linalg.eig(R)[0]
nt_dense = ev[np.abs(ev - 1.0) > 1e-6]
nt_poly = nontrivial_eigs(nd)
nt_dense_s = np.sort_complex(nt_dense)
nt_poly_s = np.sort_complex(nt_poly)
match = np.max(np.abs(nt_dense_s - nt_poly_s)) if len(nt_dense_s) == len(nt_poly_s) else np.inf
emit(f"Q1 n=1000: #nontrivial dense={len(nt_dense_s)} poly={len(nt_poly_s)}  "
     f"max|diff|={match:.2e}  {'PASS' if match < 1e-6 else 'CHECK'}")

emit("")
emit("Q2/Q3  n       lam_min      lam_min*ln(n)  -M(n)/n      prod(small)   "
     "ratio        max dist to circle")
for n in GRID:
    lam = nontrivial_eigs(n)
    order = np.argsort(-np.abs(lam))
    dom = lam[order[:2]]
    small = lam[order[2:]]
    k0 = int(np.argmin(np.abs(small)))
    lmin = small[k0]
    prod_small = np.prod(small)
    target = -M_pref[n] / n
    circ = np.max(np.abs(np.abs(small - 0.5) - 0.5))
    ratio = np.real(prod_small) / target if target != 0 else np.nan
    emit(f"  {n:>8} {np.real(lmin):+.5f}{np.imag(lmin):+.5f}i "
         f"{abs(lmin)*np.log(n):8.4f}   {target:+.3e} {np.real(prod_small):+.3e} "
         f"{ratio:8.4f}   {circ:.4f}")
    if n == GRID[-1]:
        srt = small[np.argsort(np.abs(small))]
        emit(f"    smalls at n={n}: " + ", ".join(
            f"{z.real:+.3f}{z.imag:+.3f}i" for z in srt[:8]))
        emit(f"    dominant: {dom[0]:.3f}, {dom[1]:.3f}; s+s- = {np.real(dom[0]*dom[1]):.1f} vs -n = {-n}")

emit(f"\n[{time.time()-t0:6.1f}s] total")
os.makedirs(os.path.dirname(OUT), exist_ok=True)
with open(OUT, "w") as f:
    f.write("\n".join(lines) + "\n")
