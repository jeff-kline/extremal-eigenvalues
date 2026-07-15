"""probe6: singular values of H-bar^(sigma)_n vs the Sherman-Morrison prediction.

Predictions (sigma in (1/2, 1]):
  s_max(n) = sqrt(n-1) (1 + o(1))
  s_min(n) = |m_sigma(n)| / ( sqrt(zeta(2s)/zeta(4s)) * sqrt(K_sigma * n) ) (1+o(1)),
  K_sigma = sum_t m_sigma(t)^2 / (t(t+1)).

Run: python3 probe6.py
"""
import numpy as np
import os, time

NK = 200000          # for K_sigma and m_sigma prefix
DENSE = [500, 1000, 2000, 3000]
SIGMAS = [1.0, 0.75]
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "out", "probe6.txt")

t0 = time.time()
lines = []
def emit(s=""):
    print(s, flush=True)
    lines.append(s)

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
tt = np.arange(NK + 1, dtype=np.float64); tt[0] = 1.0

for sig in SIGMAS:
    msig = np.cumsum(mu * tt ** (-sig))
    t_arr = np.arange(1, NK + 1, dtype=np.float64)
    K_sig = np.sum(msig[1:] ** 2 / (t_arr * (t_arr + 1)))
    gnorm2 = zeta_em(2 * sig) / zeta_em(4 * sig)   # sum mu^2 k^{-2s} = zeta(2s)/zeta(4s)
    emit(f"\nsigma = {sig}:  K_sigma = {K_sig:.6f}   ||g||^2 -> {gnorm2:.6f}")
    emit("   n      s_max     sqrt(n-1)  ratio    s_min        pred_s_min   ratio    "
         "||w||^2/(K n)")
    for nd in DENSE:
        H = np.zeros((nd, nd))
        for j in range(1, nd + 1):
            mult = np.arange(j, nd + 1, j)
            H[mult - 1, j - 1] = (j / mult) ** sig
        H[0, :] = 1.0
        sv = np.linalg.svd(H, compute_uv=False)
        smax, smin = sv[0], sv[-1]
        mn = msig[nd]
        pred = abs(mn) / (np.sqrt(gnorm2) * np.sqrt(K_sig * nd))
        w2 = (mn - 1) ** 2 + np.sum(msig[nd // np.arange(2, nd + 1)] ** 2)
        emit(f"  {nd:>5} {smax:9.4f} {np.sqrt(nd-1):9.4f} {smax/np.sqrt(nd-1):7.4f}  "
             f"{smin:.6e}  {pred:.6e}  {smin/pred:7.4f}   {w2/(K_sig*nd):7.4f}")

emit(f"\n[{time.time()-t0:6.1f}s] total")
os.makedirs(os.path.dirname(OUT), exist_ok=True)
with open(OUT, "w") as f:
    f.write("\n".join(lines) + "\n")
