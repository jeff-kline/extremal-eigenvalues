"""probe1: validate the derivation of the smallest-eigenvalue asymptotics.

Checks (exact where possible):
  P1  Lemma A per-j integer identity, i = 0..3, j <= JCHK.
  P2  Aggregated: sum_k (-1)^k d_nk = m(n) - 1 (float, cancellation check).
  P3  Newton root lam* of the scalar eigencondition vs m(n): ratio -> 1,
      and second-order prediction ratio - 1 ~ M2(n) - M1(n).  (H-bar and H-tilde)
  P4  Dense-matrix cross-check at n_dense: det = m(n), min-|eig| = lam*,
      eigenvector residual j*v(j) - mu(j) - lam*[(mu*mu)(j) - mu(j)] = O(lam*^2 ...).
  P5  C-VEC failure scale: n * |v_n(2) - mu(2)/2| = n|lam*|/(2|1-lam*|), growing.

Run: python3 probe1.py
"""
import numpy as np
from math import comb, log
import os, time

N = 200000
JCHK = 4000
GRID = [1000, 3000, 10000, 30000, 100000, 200000]
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "out", "probe1.txt")

t0 = time.time()
lines = []
def emit(s=""):
    print(s, flush=True)
    lines.append(s)

# ---------- Mobius sieve ----------
mu = np.ones(N + 1, dtype=np.int64)
is_comp = np.zeros(N + 1, dtype=bool)
for p in range(2, N + 1):
    if not is_comp[p]:
        is_comp[p*p::p] = True
        mu[p::p] *= -1
        mu[p*p::p*p] = 0
mu[0] = 0

idx = np.arange(N + 1); idx[0] = 1
m_pref = np.cumsum(mu / idx); m_pref[0] = 0.0  # m(n) = sum_{k<=n} mu(k)/k

def dconv(a, b):
    """Dirichlet convolution up to N (index 0 unused)."""
    c = np.zeros(N + 1, dtype=a.dtype)
    for i in range(1, N + 1):
        ai = a[i]
        if ai:
            q = N // i
            c[i::i] += ai * b[1:q + 1]
    return c

# mu^{*i}, i = 0..4 ; M_i prefix sums
delta = np.zeros(N + 1, dtype=np.int64); delta[1] = 1
mu_pows = [delta, mu.copy()]
for i in range(2, 5):
    mu_pows.append(dconv(mu_pows[-1], mu))
M_pref = [np.cumsum(mp / idx) for mp in mu_pows]  # M_i(n) = M_pref[i][n]
for Mp in M_pref: Mp[0] = 0.0
emit(f"[{time.time()-t0:6.1f}s] sieves + mu^*i done")

# ---------- T(j,k) arrays ----------
K = int(np.floor(np.log2(N))) + 1  # t_k = 0 for k > log2(N)
t_arrs = []
t = np.zeros(N + 1, dtype=np.int64); t[2:] = 1
t_arrs.append(t)
for k in range(2, K + 1):
    tn = np.zeros(N + 1, dtype=np.int64)
    prev = t_arrs[-1]
    for a in range(2, N // 2 + 1):
        q = N // a
        if q < 2: break
        tn[2*a : a*q + 1 : a] += prev[2 : q + 1]
    t_arrs.append(tn)
    if not tn.any():
        break
K = len(t_arrs)
emit(f"[{time.time()-t0:6.1f}s] T(j,k) arrays done, K = {K}")

# ---------- P1: Lemma A ----------
ok = True
for i in range(0, 4):
    lhs = np.zeros(JCHK + 1, dtype=np.int64)
    for k in range(1, K + 1):
        lhs += ((-1) ** k) * comb(k - 1 + i, i) * t_arrs[k - 1][:JCHK + 1]
    rhs = (mu_pows[i + 1] - mu_pows[i])[:JCHK + 1]
    good = bool(np.array_equal(lhs[2:], rhs[2:]))
    ok &= good
    emit(f"P1 Lemma A  i={i}: j<= {JCHK}  ->  {'PASS' if good else 'FAIL'}")
assert ok, "Lemma A failed"

# ---------- d_nk prefix sums (H-bar and H-tilde) ----------
S  = [np.cumsum(t / idx) for t in t_arrs]                    # d_nk = S[k-1][n]
St = [np.cumsum((np.abs(mu) * t) / idx) for t in t_arrs]     # d~_nk
emit(f"[{time.time()-t0:6.1f}s] d_nk prefix sums done")

# P2
for n in GRID:
    alt = sum(((-1) ** k) * S[k - 1][n] for k in range(1, K + 1))
    emit(f"P2 n={n:>7}: sum(-1)^k d_nk = {alt:+.12f}   m(n)-1 = {m_pref[n]-1:+.12f}"
         f"   diff = {alt - (m_pref[n]-1):+.2e}")

# ---------- Newton on scalar eigencondition ----------
def lam_star(dk, lam0):
    lam = lam0
    for _ in range(200):
        u = lam - 1.0
        f  = lam - 1.0 - sum(dk[k - 1] * u ** (-k) for k in range(1, len(dk) + 1))
        fp = 1.0 + sum(k * dk[k - 1] * u ** (-k - 1) for k in range(1, len(dk) + 1))
        step = f / fp
        lam -= step
        if abs(step) < 1e-19:
            break
    return lam

emit("")
emit("P3  n        m(n)          lam*(Hbar)     ratio-1      M2-M1(pred)   "
     "lam*(Htil)     ratio-1(til)")
for n in GRID:
    dk  = [S[k - 1][n] for k in range(1, K + 1)]
    dkt = [St[k - 1][n] for k in range(1, K + 1)]
    mn = m_pref[n]
    lb = lam_star(dk, mn)
    lt = lam_star(dkt, mn)
    pred = M_pref[2][n] - M_pref[1][n]
    emit(f"   {n:>7} {mn:+.6e} {lb:+.6e} {lb/mn-1:+.4e} {pred:+.4e} "
         f"{lt:+.6e} {lt/mn-1:+.4e}")

# ---------- P4: dense cross-check ----------
emit("")
for nd in (1200, 2000):
    H = np.zeros((nd, nd))
    ii = np.arange(1, nd + 1)
    for j in range(1, nd + 1):
        mult = np.arange(j, nd + 1, j)
        H[mult - 1, j - 1] = j / mult
    H[0, :] = 1.0
    sgn, logdet = np.linalg.slogdet(H)
    det = sgn * np.exp(logdet)
    ev, V = np.linalg.eig(H)
    k0 = int(np.argmin(np.abs(ev)))
    lam = ev[k0]
    v = V[:, k0] / V[0, k0]
    dk = [S[k - 1][nd] for k in range(1, K + 1)]
    lb = lam_star(dk, m_pref[nd])
    r = ii * np.real(v) - mu[1:nd + 1]                       # j v(j) - mu(j)
    first = np.real(lam) * (mu_pows[2] - mu_pows[1])[1:nd + 1]
    resid = r - first
    emit(f"P4 n={nd}: det={det:+.6e} m(n)={m_pref[nd]:+.6e} "
         f"| min|eig|={lam:+.6e} newton={lb:+.6e} imag={np.imag(lam):+.1e}")
    emit(f"   eigvec: max|j v(j)-mu(j)| = {np.max(np.abs(r)):.3e}, "
         f"max|resid after 1st-order| = {np.max(np.abs(resid)):.3e}, "
         f"lam*^2 = {np.real(lam)**2:.3e}, "
         f"argmax resid j = {int(np.argmax(np.abs(resid))) + 1}")
    emit(f"   v(2) check: v(2) = {np.real(v[1]):+.8f}  vs 1/(2(lam-1)) = "
         f"{1.0/(2*(np.real(lam)-1)):+.8f}")

# ---------- P5: C-VEC failure scale ----------
emit("")
emit("P5  n        lam*           n*|v(2)+1/2| = n|lam|/(2|1-lam|)     n*|m(n)|/2")
for n in GRID:
    dk = [S[k - 1][n] for k in range(1, K + 1)]
    lb = lam_star(dk, m_pref[n])
    emit(f"   {n:>7} {lb:+.6e}   {n*abs(lb)/(2*abs(1-lb)):12.4f}"
         f"                  {n*abs(m_pref[n])/2:12.4f}")

emit(f"\n[{time.time()-t0:6.1f}s] total")
os.makedirs(os.path.dirname(OUT), exist_ok=True)
with open(OUT, "w") as f:
    f.write("\n".join(lines) + "\n")
