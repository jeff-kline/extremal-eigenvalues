"""probe3: numerical guards for proofs/E2-conjecture2.md.

  G1  W-formula (Lemma V2): j*v(j) == sum_k T(j,k)(lam-1)^{-k} for the dense
      eigenvector of H-bar_n at lambda_min (n = 1500, 2500).
  G2  Two-term bound (E2.1a): |j v(j) - mu(j) - lam((mu*mu)(j)-mu(j))|
      <= lam^2 (log2 2j)^2 A(j); report max ratio over j (want <= 1).
  G3  First-order bound (E2.1b): |j v(j) - mu(j)| <= 2|lam| (log2 j) A(j),
      j >= 2; report max ratio (want <= 1).
  G4  A(2^t) == 2^{t-1} for t = 1..11; T(12,.) == T(18,.) == T(50,.)
      (signature invariance, sig = {2,1}).
  G5  Pair lemma: min over squarefree 3 <= n <= 200000 of
      2n * max(|m(n)|, |m(n-1)|) >= 1.

Run: python3 probe3.py
"""
import numpy as np
import os, time

NBIG = 200000
DENSE = [1500, 2500]
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "out", "probe3.txt")

t0 = time.time()
lines = []
def emit(s=""):
    print(s, flush=True)
    lines.append(s)

# sieve
mu = np.ones(NBIG + 1, dtype=np.int64)
is_comp = np.zeros(NBIG + 1, dtype=bool)
for p in range(2, NBIG + 1):
    if not is_comp[p]:
        is_comp[p*p::p] = True
        mu[p::p] *= -1
        mu[p*p::p*p] = 0
mu[0] = 0
idx = np.arange(NBIG + 1); idx[0] = 1
m_pref = np.cumsum(mu / idx); m_pref[0] = 0.0

# mu*mu up to max dense n
NT = 4200
mumu = np.zeros(NT + 1, dtype=np.int64)
for a in range(1, NT + 1):
    if mu[a]:
        q = NT // a
        mumu[a::a] += mu[a] * mu[1:q + 1]

# T(j,k) up to NT
K = int(np.floor(np.log2(NT))) + 1
t_arrs = []
t = np.zeros(NT + 1, dtype=np.int64); t[2:] = 1
t_arrs.append(t)
for k in range(2, K + 1):
    tn = np.zeros(NT + 1, dtype=np.int64)
    prev = t_arrs[-1]
    for a in range(2, NT // 2 + 1):
        q = NT // a
        if q < 2: break
        tn[2*a : a*q + 1 : a] += prev[2 : q + 1]
    if not tn.any(): break
    t_arrs.append(tn)
K = len(t_arrs)
A = np.zeros(NT + 1, dtype=np.int64)
A[1] = 1
for tk in t_arrs:
    A += tk
emit(f"[{time.time()-t0:5.1f}s] sieves + T(j,k) done, K = {K}")

# G4
ok4a = all(A[2**tt] == 2**(tt-1) for tt in range(1, 12))
ok4b = all(all(int(tk[12]) == int(tk[18]) == int(tk[50]) for tk in t_arrs) for _ in [0])
emit(f"G4 A(2^t)=2^(t-1), t=1..11: {'PASS' if ok4a else 'FAIL'}; "
     f"T(12,.)==T(18,.)==T(50,.): {'PASS' if ok4b else 'FAIL'}"
     f"   [A(12)={A[12]}, A(18)={A[18]}, A(50)={A[50]}]")

# G5
sq = (mu[3:NBIG + 1] != 0)
nvals = np.arange(3, NBIG + 1)[sq]
pairmax = np.maximum(np.abs(m_pref[nvals]), np.abs(m_pref[nvals - 1]))
crit = 2 * nvals * pairmax
emit(f"G5 pair lemma: min over squarefree n<=2e5 of 2n*max(|m(n)|,|m(n-1)|) = "
     f"{crit.min():.6f} at n={nvals[np.argmin(crit)]}  ->  "
     f"{'PASS (>=1)' if crit.min() >= 1.0 - 1e-12 else 'FAIL'}")

# dense checks
log2_2j = lambda jj: np.log2(2.0 * jj)
for nd in DENSE:
    H = np.zeros((nd, nd))
    for j in range(1, nd + 1):
        mult = np.arange(j, nd + 1, j)
        H[mult - 1, j - 1] = j / mult
    H[0, :] = 1.0
    ev, V = np.linalg.eig(H)
    k0 = int(np.argmin(np.abs(ev)))
    lam = float(np.real(ev[k0]))
    v = np.real(V[:, k0] / V[0, k0])
    jj = np.arange(1, nd + 1)
    jv = jj * v

    # G1: W-formula
    W = np.zeros(nd + 1)
    W[1] = 1.0
    for k, tk in enumerate(t_arrs, start=1):
        W[2:] += tk[2:nd + 1] * (lam - 1.0) ** (-k)
    g1 = np.max(np.abs(jv - W[1:]))

    # G2/G3 over j >= 2
    j2 = jj[1:]
    r2 = jv[1:] - mu[2:nd + 1] - lam * (mumu[2:nd + 1] - mu[2:nd + 1])
    bound2 = lam**2 * log2_2j(j2)**2 * A[2:nd + 1]
    ratio2 = np.abs(r2) / bound2
    r1 = jv[1:] - mu[2:nd + 1]
    bound1 = 2 * abs(lam) * np.log2(j2) * A[2:nd + 1]
    ratio1 = np.abs(r1) / bound1

    emit(f"n={nd}: lam={lam:+.6e}  m(n)={m_pref[nd]:+.6e}")
    emit(f"  G1 max|j*v - W_j(lam)|          = {g1:.3e}   "
         f"{'PASS' if g1 < 1e-9 else 'FAIL'}")
    emit(f"  G2 max ratio (E2.1a, want <=1)  = {ratio2.max():.4f} "
         f"at j={int(j2[np.argmax(ratio2)])}   "
         f"{'PASS' if ratio2.max() <= 1.0 else 'FAIL'}")
    emit(f"  G3 max ratio (E2.1b, want <=1)  = {ratio1.max():.4f} "
         f"at j={int(j2[np.argmax(ratio1)])}   "
         f"{'PASS' if ratio1.max() <= 1.0 else 'FAIL'}")
    emit(f"  disproof scale: n*|v(2)+1/2| = {nd * abs(v[1] + 0.5):.4f}")

emit(f"[{time.time()-t0:5.1f}s] total")
os.makedirs(os.path.dirname(OUT), exist_ok=True)
with open(OUT, "w") as f:
    f.write("\n".join(lines) + "\n")
