"""probe2: guard the H-tilde branch of proofs/E1-conjecture1.md.

  G1  g := (|mu|(mu*mu)) * d2 satisfies: g(p) = 0, g(p^a) = 1-a (a >= 2),
      g supported on squarefull numbers, |g| <= d2.  (exact integers, j <= N2)
  G2  nu = (mu*mu) * g reproduces |mu|(mu*mu).       (exact integers, j <= N2)
  G3  Lemma 2': sum_k (-1)^k d~_nk = m(n) - 1.
  G4  second-order prediction for H-tilde: eta_n/m(n) - 1 ~ Mt2(n) - Mt1(n),
      where Mt_i(n) = sum_{j<=n} |mu(j)| mu^{*i}(j)/j and Mt1 = m(n).

Run: python3 probe2.py
"""
import numpy as np
import os, time

N = 200000     # for G3/G4
N2 = 30000     # exact-integer checks
GRID = [1000, 3000, 10000, 30000, 100000, 200000]
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "out", "probe2.txt")

t0 = time.time()
lines = []
def emit(s=""):
    print(s, flush=True)
    lines.append(s)

def mobius(n):
    mu = np.ones(n + 1, dtype=np.int64)
    is_comp = np.zeros(n + 1, dtype=bool)
    for p in range(2, n + 1):
        if not is_comp[p]:
            is_comp[p*p::p] = True
            mu[p::p] *= -1
            mu[p*p::p*p] = 0
    mu[0] = 0
    return mu

def dconv(a, b, n):
    c = np.zeros(n + 1, dtype=np.int64)
    for i in range(1, n + 1):
        ai = a[i]
        if ai:
            q = n // i
            c[i::i] += ai * b[1:q + 1]
    return c

# ---------- G1/G2 at N2 ----------
mu2s = mobius(N2)
one = np.ones(N2 + 1, dtype=np.int64); one[0] = 0
d2 = dconv(one, one, N2)
mumu = dconv(mu2s, mu2s, N2)
nu = np.abs(mu2s) * mumu
g = dconv(nu, d2, N2)

# squarefull mask
sqfull = np.ones(N2 + 1, dtype=bool)
spf = np.zeros(N2 + 1, dtype=np.int64)
for p in range(2, N2 + 1):
    if spf[p] == 0:
        spf[p::p] = np.where(spf[p::p] == 0, p, spf[p::p])
for j in range(2, N2 + 1):
    x = j
    while x > 1:
        p = spf[x]; e = 0
        while x % p == 0: x //= p; e += 1
        if e == 1: sqfull[j] = False; break

ok1 = bool(np.all(g[2:][~sqfull[2:]] == 0))
# check prime powers
ok_pp = True
for p in [2, 3, 5, 7, 11, 13]:
    a = 1; q = p
    while q <= N2:
        want = 0 if a == 1 else 1 - a
        if g[q] != want: ok_pp = False
        a += 1; q *= p
ok_bound = bool(np.all(np.abs(g[1:]) <= d2[1:]))
recon = dconv(mumu, g, N2)
ok2 = bool(np.array_equal(recon[1:], nu[1:]))
emit(f"G1 g support squarefull: {'PASS' if ok1 else 'FAIL'}; "
     f"g(p)=0,g(p^a)=1-a: {'PASS' if ok_pp else 'FAIL'}; |g|<=d2: {'PASS' if ok_bound else 'FAIL'}")
emit(f"G2 (mu*mu)*g == |mu|(mu*mu): {'PASS' if ok2 else 'FAIL'}")
assert ok1 and ok_pp and ok_bound and ok2

# ---------- G3/G4 at N ----------
mu = mobius(N)
idx = np.arange(N + 1); idx[0] = 1
m_pref = np.cumsum(mu / idx); m_pref[0] = 0.0
mumuN = dconv(mu, mu, N)
absmu = np.abs(mu)
Mt2_pref = np.cumsum((absmu * mumuN) / idx); Mt2_pref[0] = 0.0
emit(f"[{time.time()-t0:6.1f}s] sieves done")

K = int(np.floor(np.log2(N))) + 1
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
    if not tn.any(): break
K = len(t_arrs)
St = [np.cumsum((absmu * t) / idx) for t in t_arrs]
emit(f"[{time.time()-t0:6.1f}s] d~_nk prefix sums done, K = {K}")

for n in GRID:
    alt = sum(((-1) ** k) * St[k - 1][n] for k in range(1, K + 1))
    emit(f"G3 n={n:>7}: sum(-1)^k d~_nk = {alt:+.12f}  m(n)-1 = {m_pref[n]-1:+.12f}"
         f"  diff = {alt-(m_pref[n]-1):+.2e}")

def lam_star(dk, lam0):
    lam = lam0
    for _ in range(200):
        u = lam - 1.0
        f  = lam - 1.0 - sum(dk[k-1] * u ** (-k) for k in range(1, len(dk) + 1))
        fp = 1.0 + sum(k * dk[k-1] * u ** (-k-1) for k in range(1, len(dk) + 1))
        step = f / fp
        lam -= step
        if abs(step) < 1e-19: break
    return lam

emit("")
emit("G4  n        m(n)          eta*(Htil)     ratio-1      Mt2-Mt1(pred)")
for n in GRID:
    dkt = [St[k - 1][n] for k in range(1, K + 1)]
    mn = m_pref[n]
    lt = lam_star(dkt, mn)
    pred = Mt2_pref[n] - mn
    emit(f"   {n:>7} {mn:+.6e} {lt:+.6e} {lt/mn-1:+.4e} {pred:+.4e}")

emit(f"\n[{time.time()-t0:6.1f}s] total")
os.makedirs(os.path.dirname(OUT), exist_ok=True)
with open(OUT, "w") as f:
    f.write("\n".join(lines) + "\n")
