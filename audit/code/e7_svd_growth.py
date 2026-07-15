"""
Independent check (E7 audit) — extreme singular values of H-bar^(s)_n at
GENUINELY COMPLEX s.

Verifies, from scratch (no import from code/ or proofs/):
  (1) sigma_max(H-bar^(s)_n) / sqrt(n-1) -> 1  as n grows
  (2) sigma_min(H-bar^(s)_n) * sqrt(n) / |m_s(n)|  stays close to the
      predicted constant  (B_sigma0 * K_s)^{-1/2}, converging as n grows,
      for sigma0 = Re(s) ranging from 0.6 (near the (1/2,1] boundary) up
      to 1, at both real and non-real s (s=0.7+3j, s=1+2j are the
      literal examples requested by the audit brief).

H-bar^(s)_n := A(f_s) + e_1 v^T,  f_s(k) = k^{-s},  v = 1 - e_1
  (A(f) is the n x n "divisor matrix": A(f)_{i,j} = f(i/j) if j | i, else 0)
m_s(x) := sum_{k<=x} mu(k) k^{-s}   (partial sums of 1/zeta(s))
B_sigma0 := zeta(2 sigma0)/zeta(4 sigma0)
K_s := sum_{t>=1} |m_s(t)|^2 / (t(t+1))   (approximated by truncation to T_K)

Self-contained: only numpy + mpmath (for zeta) + stdlib. Deterministic.
PASS/FAIL thresholds are fixed constants chosen with a >5x safety margin
over what was observed in development runs (see report for the numbers).
"""
import time
import numpy as np
import mpmath as mp


def linear_sieve_mobius(n):
    """mu[1..n] via a linear (O(n)) sieve."""
    mu = [0] * (n + 1)
    mu[1] = 1
    primes = []
    comp = [False] * (n + 1)
    for i in range(2, n + 1):
        if not comp[i]:
            primes.append(i)
            mu[i] = -1
        for p in primes:
            if i * p > n:
                break
            comp[i * p] = True
            if i % p == 0:
                mu[i * p] = 0
                break
            else:
                mu[i * p] = -mu[i]
    return np.array(mu, dtype=np.int64)


def cum_ms(s, mu, kmax):
    """cum[t-1] = m_s(t) for t = 1..kmax."""
    k = np.arange(1, kmax + 1)
    terms = mu[1:kmax + 1].astype(np.complex128) * (k.astype(np.complex128) ** (-s))
    return np.cumsum(terms)


def build_H(n, s, mu):
    """H-bar^(s)_n = A(f_s) + e_1 v^T, f_s(k)=k^{-s}, v = 1-e_1."""
    i = np.arange(1, n + 1).reshape(-1, 1)
    j = np.arange(1, n + 1).reshape(1, -1)
    divides = (i % j == 0)
    ratio = np.where(divides, i // j, 1).astype(np.complex128)
    A = np.zeros((n, n), dtype=np.complex128)
    A[divides] = ratio[divides] ** (-s)
    v = np.ones(n, dtype=np.complex128)
    v[0] = 0.0
    A[0, :] += v
    return A


def main():
    t_start = time.time()
    N_MU = 200_000          # mobius sieve range, also used to truncate K_s
    n_list = [200, 500, 1000, 1600]
    s_list = [1.0 + 0j, 0.7 + 3j, 1 + 2j, 0.85 + 0.5j, 0.6 + 1.0j]

    THRESH_SMAX = 0.02      # |sigma_max/sqrt(n-1) - 1| at the largest n tested
    THRESH_SMIN = 0.15      # |ratio - 1| for the sigma_min asymptotic at largest n
    THRESH_SMAX_SMALL_N = 0.2   # looser bound allowed at the smallest n
    THRESH_SMIN_SMALL_N = 0.35

    mu = linear_sieve_mobius(N_MU)
    kmu = np.arange(1, N_MU + 1)

    all_pass = True
    print("=" * 100)
    print("E7 independent check: sigma_max/sqrt(n-1) -> 1,  sigma_min*sqrt(n)/|m_s(n)| -> (B*K)^(-1/2)")
    print("=" * 100)

    for s in s_list:
        sigma0 = s.real
        cum_full = cum_ms(s, mu, N_MU)
        Kterms = (np.abs(cum_full) ** 2) / (kmu.astype(np.float64) * (kmu.astype(np.float64) + 1))
        K_s = float(np.sum(Kterms))
        B = float(mp.zeta(2 * sigma0) / mp.zeta(4 * sigma0))

        print(f"\n--- s = {s}   sigma0 = Re(s) = {sigma0}   K_s = {K_s:.6f}   B_sigma0 = {B:.6f} ---")
        print(f"{'n':>6} {'smax/sqrt(n-1)':>16} {'smin':>14} {'pred_smin':>14} {'ratio':>9}")

        smax_devs = []
        smin_devs = []
        for n in n_list:
            H = build_H(n, s, mu)
            sv = np.linalg.svd(H, compute_uv=False)
            smax, smin = sv[0], sv[-1]
            ms_n = cum_full[n - 1]
            pred_smin = abs(ms_n) / np.sqrt(B * K_s * n)
            r_max = smax / np.sqrt(n - 1)
            r_min = smin / pred_smin if pred_smin > 0 else float("nan")
            smax_devs.append(abs(r_max - 1))
            smin_devs.append(abs(r_min - 1))
            print(f"{n:6d} {r_max:16.4f} {smin:14.6e} {pred_smin:14.6e} {r_min:9.4f}")

        ok_smax_large = smax_devs[-1] < THRESH_SMAX
        ok_smax_small = smax_devs[0] < THRESH_SMAX_SMALL_N
        ok_smin_large = smin_devs[-1] < THRESH_SMIN
        ok_smin_small = smin_devs[0] < THRESH_SMIN_SMALL_N
        # trend: deviation at largest n should not exceed deviation at smallest n
        # (both metrics should be improving, not diverging, as n grows)
        ok_trend_smax = smax_devs[-1] <= smax_devs[0] + 1e-9
        ok_trend_smin = smin_devs[-1] <= smin_devs[0] + 1e-9

        ok = ok_smax_large and ok_smax_small and ok_smin_large and ok_smin_small and ok_trend_smax and ok_trend_smin
        status = "PASS" if ok else "FAIL"
        print(f"  [{status}] smax dev @large-n={smax_devs[-1]:.4f} (<{THRESH_SMAX}), "
              f"smin dev @large-n={smin_devs[-1]:.4f} (<{THRESH_SMIN}), trend-improving={ok_trend_smax and ok_trend_smin}")
        all_pass = all_pass and ok

    print("\n" + "=" * 100)
    print(f"OVERALL: {'PASS' if all_pass else 'FAIL'}   ({time.time()-t_start:.1f}s)")
    print("=" * 100)
    return 0 if all_pass else 1


if __name__ == "__main__":
    raise SystemExit(main())
