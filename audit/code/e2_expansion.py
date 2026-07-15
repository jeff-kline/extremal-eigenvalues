"""
Independent numeric verification of E2's eigenvector claims.

Builds Hbar_n (unit lower-triangular arithmetic matrix H(i,j)=j/i for j|i, with
row 1 replaced by all-ones), computes the smallest-modulus eigenvalue lambda_n
and its eigenvector normalized v(1)=1, then checks:

  G1  j*v(j) == W_j(lambda_n)  (W-formula, Lemma V2), W built from T(j,k).
  G2  |j*v(j) - mu(j) - lam[(mu*mu)(j)-mu(j)]| <= lam^2 (log2 2j)^2 A(j)   (E2.1a)
  G3  |j*v(j) - mu(j)|          <= 2|lam| (log2 j) A(j)                    (E2.1b)
  SHRINK  the two-term residual / lam^2 -> (mu^{*3}-mu^{*2})(j) pointwise
          (residual genuinely of order lam^2, with the claimed leading coeff),
          tested at fixed j across a sweep of n (lam -> 0).
  DISPROOF  naive mu(j)/j FAILS at i=2: v(2)= 1/(2(lam-1)) exactly, so
          v(2)+1/2 = lam/(2(lam-1)), and n*|v(2)+1/2| does NOT -> 0
          (order n|m(n)|; the two-term expansion nails v(2) to O(lam^2)).

Everything is self-contained (numpy + stdlib). Deterministic.
"""

import numpy as np

# ---------- number theory helpers ----------

def mobius_upto(N):
    mu = np.zeros(N + 1, dtype=np.int64)
    mu[1] = 1
    is_comp = np.zeros(N + 1, dtype=bool)
    primes = []
    for i in range(2, N + 1):
        if not is_comp[i]:
            primes.append(i)
            mu[i] = -1
        for p in primes:
            if i * p > N:
                break
            is_comp[i * p] = True
            if i % p == 0:
                mu[i * p] = 0
                break
            mu[i * p] = -mu[i]
    return mu

def dirichlet_convolve(f, g, N):
    h = np.zeros(N + 1, dtype=np.int64)
    for d in range(1, N + 1):
        fd = f[d]
        if fd == 0:
            continue
        h[d::d][:0]  # noop
        idx = np.arange(1, N // d + 1)
        h[d * idx] += fd * g[idx]
    return h

def T_table(N):
    """T[k][j] for j=1..N, k=0..K.  T(j,k)=#ordered factorizations of j into k
    factors >=2.  Recursion T(j,k)=sum_{d|j,d>=2} T(j/d,k-1)."""
    K = max(1, N.bit_length())  # k <= log2 N
    T = [np.zeros(N + 1, dtype=np.float64) for _ in range(K + 1)]
    T[0][1] = 1.0
    for k in range(1, K + 1):
        Tk = T[k]
        Tprev = T[k - 1]
        # T(j,k) = sum over multiples: for each d>=2, add Tprev[j/d] to T[j]
        for d in range(2, N + 1):
            # j = d * e, e = j/d ; contribution Tprev[e] to T[d*e]
            e = np.arange(1, N // d + 1)
            Tk[d * e] += Tprev[e]
    return T, K

def A_from_T(T, K, N):
    A = np.zeros(N + 1, dtype=np.float64)
    A[1] = 1.0
    for k in range(1, K + 1):
        A += T[k]
    return A

def W_values(T, K, N, lam):
    """W_j(lam) = sum_{k>=1} T(j,k)(lam-1)^{-k}; W_1=1."""
    W = np.zeros(N + 1, dtype=np.float64)
    W[1] = 1.0
    x = 1.0 / (lam - 1.0)
    xk = 1.0
    for k in range(1, K + 1):
        xk *= x
        W[2:] += T[k][2:] * xk
    return W

# ---------- matrix + eigen ----------

def build_Hbar(N):
    H = np.zeros((N, N), dtype=np.float64)
    for j in range(1, N + 1):          # column j (1-indexed)
        for i in range(j, N + 1, j):   # i multiple of j  => j | i
            H[i - 1, j - 1] = j / i
    H[0, :] = 1.0                      # first row all ones
    return H

def smallest_modulus_eig(H):
    w, V = np.linalg.eig(H)
    idx = int(np.argmin(np.abs(w)))
    lam = w[idx]
    vec = V[:, idx]
    return lam, vec

def merten(N):
    mu = mobius_upto(N)
    return float(np.sum(mu[1:] / np.arange(1, N + 1)))

# ---------- main ----------

def main():
    results = []
    def rec(name, ok, detail):
        results.append((name, ok, detail))
        print(f"[{'PASS' if ok else 'FAIL'}] {name}: {detail}", flush=True)

    ns = [1500, 2500]
    # shared big sieve for arithmetic functions up to max n
    Nmax = max(ns)
    mu_big = mobius_upto(Nmax)
    mu2_big = dirichlet_convolve(mu_big, mu_big, Nmax)          # mu*mu
    mu3_big = dirichlet_convolve(mu2_big, mu_big, Nmax)         # mu^{*3}
    Tbig, Kbig = T_table(Nmax)
    Abig = A_from_T(Tbig, Kbig, Nmax)

    for N in ns:
        H = build_Hbar(N)
        lam, vec = smallest_modulus_eig(H)
        imag_ratio = abs(lam.imag) / (abs(lam) + 1e-300)
        lam = float(lam.real)
        # normalize v(1)=1
        vec = vec / vec[0]
        v = np.real(vec)
        j = np.arange(1, N + 1)
        jv = j * v

        mu = mu_big[1:N + 1].astype(float)
        mu2 = mu2_big[1:N + 1].astype(float)
        A = Abig[1:N + 1]
        # W_j(lam)
        T_N, K_N = Tbig, Kbig  # T_table for Nmax works for j<=N too
        W = W_values(T_N, K_N, Nmax, lam)[1:N + 1]

        # G1: j*v == W_j(lam)
        g1 = float(np.max(np.abs(jv - W)))
        rec(f"G1 max|j*v - W_j(lam)| (n={N})", g1 < 1e-9,
            f"lam={lam:.6e} m(n)={merten(N):.6e} imag/|lam|={imag_ratio:.1e} resid={g1:.2e}")

        # G2: two-term expansion (E2.1a)
        log2_2j = np.log2(2 * j)
        two_term = mu + lam * (mu2 - mu)
        resid_a = np.abs(jv - two_term)
        bound_a = lam ** 2 * log2_2j ** 2 * A
        ratio_a = resid_a / bound_a
        g2 = float(np.max(ratio_a))
        jstar = int(j[np.argmax(ratio_a)])
        rec(f"G2 max ratio E2.1a<=1 (n={N})", g2 <= 1.0,
            f"maxratio={g2:.4f} at j={jstar}")

        # G3: one-term bound (E2.1b)
        log2_j = np.log2(np.maximum(j, 2))
        resid_b = np.abs(jv - mu)
        bound_b = 2 * abs(lam) * log2_j * A
        # j=1: bound_b=0 and resid_b=0; guard div
        with np.errstate(divide="ignore", invalid="ignore"):
            ratio_b = np.where(bound_b > 0, resid_b / bound_b, 0.0)
        g3 = float(np.max(ratio_b))
        jstarb = int(j[np.argmax(ratio_b)])
        rec(f"G3 max ratio E2.1b<=1 (n={N})", g3 <= 1.0,
            f"maxratio={g3:.4f} at j={jstarb}")

        # DISPROOF at i=2
        v2 = v[1]
        v2_closed = 1.0 / (2.0 * (lam - 1.0))
        err2 = v2 + 0.5                    # v(2) - mu(2)/2
        scale = N * abs(err2)
        rec(f"DISPROOF v(2)=1/(2(lam-1)) exact (n={N})",
            abs(v2 - v2_closed) < 1e-9,
            f"v(2)={v2:.6e} closed={v2_closed:.6e} n*|v2+1/2|={scale:.4f}")

    # ---- SHRINK: residual/lam^2 -> (mu^{*3}-mu^{*2})(j) as n grows ----
    # One eigensolve per n (reused across all test j).  lam -> 0 as n grows,
    # so the two-term residual must scale like lam^2 with leading coeff
    # (mu^{*3}-mu^{*2})(j); we watch residual/lam^2 approach that constant.
    test_js = [6, 30, 210, 12, 2310]
    sweep = [500, 1000, 1500, 2000, 2500]
    Tsw, Ksw = Tbig, Kbig                      # valid for j<=Nmax=2500
    lam_by_n = {}
    ratios_by_j = {jj: [] for jj in test_js}
    for n in sweep:
        H = build_Hbar(n)
        lam, _ = smallest_modulus_eig(H)
        lam = float(lam.real)
        lam_by_n[n] = lam
        W = W_values(Tsw, Ksw, Nmax, lam)
        for jj in test_js:
            jv = W[jj]                          # = jj * v(jj)
            mu_j, mu2_j = float(mu_big[jj]), float(mu2_big[jj])
            resid = jv - mu_j - lam * (mu2_j - mu_j)
            ratios_by_j[jj].append(resid / lam ** 2)
    print("\nSHRINK: two-term residual / lam^2  vs predicted (mu^{*3}-mu^{*2})(j)")
    print("   j  predicted   " + "  ".join(f"n={n}" for n in sweep))
    shrink_ok = True
    last_row_err = {}
    for jj in test_js:
        pred = float(mu3_big[jj] - mu2_big[jj])
        row = ratios_by_j[jj]
        rel = abs(row[-1] - pred) / (abs(pred) + 1e-12)
        last_row_err[jj] = rel
        if rel > 0.20:
            shrink_ok = False
        print(f"  {jj:4d}  {pred:9.3f}  " + "  ".join(f"{x:8.3f}" for x in row)
              + f"   rel@n={sweep[-1]}={rel:.3f}", flush=True)
    rec(f"SHRINK residual/lam^2 -> (mu^{{*3}}-mu^{{*2}})(j) (<=20% at n={sweep[-1]})",
        shrink_ok, f"lam by n {[(n, f'{lam_by_n[n]:.2e}') for n in sweep]}; "
                   f"rel errs {[(jj, round(e,3)) for jj,e in last_row_err.items()]}")

    print("\nALL PASS" if all(ok for _, ok, _ in results) else "\nSOME FAILED")
    return all(ok for _, ok, _ in results)

if __name__ == "__main__":
    import sys
    sys.exit(0 if main() else 1)
