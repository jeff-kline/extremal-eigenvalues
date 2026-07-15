"""probe8: singular VECTORS of H-bar^(s)_n vs the rank-one predictions.

Predictions (Wedin via the SM inverse):
  right sing. vector of sigma_min  ~ ghat = g_s/||g_s||,  g_s = (mu(k)k^{-s})
  left  sing. vector of sigma_min  ~ what = conj(w)/||w||, w = (m_s(n)-1, m_s(n/2), ...)
  right sing. vector of sigma_max  ~ ones-off-first / sqrt(n-1)
  left  sing. vector of sigma_max  ~ e_1
  |<ghat, what>| small (near-orthogonality of the min pair).

Run: python3 probe8.py
"""
import numpy as np
import os, time

DENSE = [800, 1500]
SVALS = [1.0 + 0.0j, 0.8 + 0.5j]
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "out", "probe8.txt")

t0 = time.time()
lines = []
def emit(x=""):
    print(x, flush=True)
    lines.append(x)

NK = 4000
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
    msig = np.cumsum(mu * kk ** (-s))
    emit(f"\ns = {s}:")
    emit("   n     |<v_min,ghat>|  |<u_min,what>|  |<v_max,ones'>|  |<u_max,e1>|  |<ghat,what>|")
    for nd in DENSE:
        H = np.zeros((nd, nd), dtype=np.complex128)
        for j in range(1, nd + 1):
            mult = np.arange(j, nd + 1, j)
            H[mult - 1, j - 1] = (j / mult) ** s
        H[0, :] = 1.0
        U, S, Vh = np.linalg.svd(H)
        v_min = Vh[-1].conj()      # right singular vector (column of V)
        u_min = U[:, -1]
        v_max = Vh[0].conj()
        u_max = U[:, 0]
        k = np.arange(1, nd + 1, dtype=np.float64)
        g = mu[1:nd + 1] * k ** (-s)
        ghat = g / np.linalg.norm(g)
        w = np.array([msig[nd] - 1] + [msig[nd // j] for j in range(2, nd + 1)])
        what = w.conj() / np.linalg.norm(w)
        ones_p = np.zeros(nd); ones_p[1:] = 1.0 / np.sqrt(nd - 1)
        e1 = np.zeros(nd); e1[0] = 1.0
        a1 = abs(np.vdot(v_min, ghat))
        a2 = abs(np.vdot(u_min, what))
        a3 = abs(np.vdot(v_max, ones_p))
        a4 = abs(np.vdot(u_max, e1))
        a5 = abs(np.vdot(ghat, what))
        emit(f"  {nd:>5}    {a1:.6f}      {a2:.6f}       {a3:.6f}       {a4:.6f}     {a5:.4f}")

emit(f"\n[{time.time()-t0:6.1f}s] total")
os.makedirs(os.path.dirname(OUT), exist_ok=True)
with open(OUT, "w") as f:
    f.write("\n".join(lines) + "\n")
