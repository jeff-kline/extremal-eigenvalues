"""probe8b: singular-spectrum trichotomy check (E8 Corollaries E8.4/E8.5)."""
import numpy as np
mu = np.ones(4001, dtype=np.int64); comp = np.zeros(4001, dtype=bool)
for p in range(2, 4001):
    if not comp[p]:
        comp[p*p::p] = True; mu[p::p] *= -1; mu[p*p::p*p] = 0
mu[0] = 0
for s in [1.0+0j, 0.8+0.5j]:
    for nd in [800, 1500]:
        H = np.zeros((nd, nd), dtype=np.complex128)
        for j in range(1, nd+1):
            m_ = np.arange(j, nd+1, j); H[m_-1, j-1] = (j/m_)**s
        H[0,:] = 1.0
        sv = np.linalg.svd(H, compute_uv=False)
        print(f"s={s} n={nd}: s1={sv[0]:.2f} (sqrt(n-1)={np.sqrt(nd-1):.2f}) "
              f"s2={sv[1]:.3f} s_{{n-1}}={sv[-2]:.4f} s_n={sv[-1]:.2e}")
