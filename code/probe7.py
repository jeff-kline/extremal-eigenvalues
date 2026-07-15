"""probe7: singular values of H-bar^(s)_n at COMPLEX s vs Theorem E7.3/E7.4.

s in {1 + 1i, 0.8 + 0.5i, 0.75 - 2i}; n in {1000, 2000}.
Predictions: s_min = |m_s(n)| / sqrt(B_{s0} K_s n), s_max = sqrt(n-1),
B_{s0} = zeta(2 s0)/zeta(4 s0), K_s = sum_t |m_s(t)|^2/(t(t+1)), s0 = Re s.

Run: python3 probe7.py
"""
import numpy as np
import os, time

NK = 100000
DENSE = [1000, 2000]
SVALS = [1.0 + 1.0j, 0.8 + 0.5j, 0.75 - 2.0j]
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "out", "probe7.txt")

t0 = time.time()
lines = []
def emit(x=""):
    print(x, flush=True)
    lines.append(x)

def zeta_em(sig, K=5000):
    k = np.arange(1, K + 1, dtype=np.float64)
    return (np.sum(k ** (-sig)) + K ** (1 - sig) / (sig - 1)
            - 0.5 * K ** (-sig) + sig * K ** (-sig - 1) / 12.0)

mu = np.ones(NK + 1, dtype=np.int64)
is_comp = np.zeros(NK + 1, dtype=bool)
for p in range(2, NK + 1):
    if not is_comp[p]:
        is_comp[p*p::p] = True
        mu[p::p] *= -1
        mu[p*p::p*p] = 0
mu[0] = 0
kk = np.arange(NK + 1, dtype=np.float64); kk[0] = 1.0

for s in SVALS:
    s0 = s.real
    msig = np.cumsum(mu * kk ** (-s))          # complex prefix m_s(t)
    t_arr = np.arange(1, NK + 1, dtype=np.float64)
    K_s = np.sum(np.abs(msig[1:]) ** 2 / (t_arr * (t_arr + 1)))
    B = zeta_em(2 * s0) / zeta_em(4 * s0)
    emit(f"\ns = {s}:  K_s = {K_s:.6f}  B = {B:.6f}")
    emit("   n      s_max/sqrt(n-1)   s_min          pred           ratio")
    for nd in DENSE:
        H = np.zeros((nd, nd), dtype=np.complex128)
        for j in range(1, nd + 1):
            mult = np.arange(j, nd + 1, j)
            H[mult - 1, j - 1] = (j / mult) ** s
        H[0, :] = 1.0
        sv = np.linalg.svd(H, compute_uv=False)
        smax, smin = sv[0], sv[-1]
        pred = abs(msig[nd]) / np.sqrt(B * K_s * nd)
        emit(f"  {nd:>5}   {smax/np.sqrt(nd-1):9.4f}     {smin:.6e}  {pred:.6e}  "
             f"{smin/pred:7.4f}")

emit(f"\n[{time.time()-t0:6.1f}s] total")
os.makedirs(os.path.dirname(OUT), exist_ok=True)
with open(OUT, "w") as f:
    f.write("\n".join(lines) + "\n")
