"""E1 check C: numerical spectrum of Hbar_n and Htil_n.

For feasible n (dense eigensolve):
  * smallest-modulus eigenvalue lambda* is REAL (|Im| tiny);
  * it is SIMPLE (large modulus gap to the next-smallest eigenvalue);
  * it satisfies the scalar eigencondition Phi_n(lambda*) = 0 to ~1e-13, where
        Phi_n(lam) = (lam-1) - sum_{k=1}^{m-1} d_nk (lam-1)^{-k}
    (= Q(lam)/(lam-1)^{m-1}, Lemma 2 / Fact F1);  d_nk built independently.

For large n (Newton root of Phi_n, no dense solve): report ratio lambda*/m(n),
which converges to 1 slowly (expected, exp(-c sqrt(log n)) rate).

Coefficients d_nk are computed by a vectorized numpy Dirichlet recurrence:
u_k(j) = T(j,k)/j satisfies u_k = u_{k-1} *' e-hat, e-hat(d)=1/d for d>=2;
then d_nk = sum_j u_k(j) (bar) or sum over squarefree j (tilde), since the
|mu| weight in dtil_nk restricts the CHAIN TOP j to squarefree.
"""

from math import log2, floor
import sys
import numpy as np
import e1_common as C


def dconv_ehat(a):
    """b[m] = sum_{d>=2, d|m} (1/d) a[m/d], numpy-vectorized. len(a)=n+1."""
    n = len(a) - 1
    b = np.zeros(n + 1)
    for d in range(2, n + 1):
        cnt = n // d
        b[d:d * cnt + 1:d] += a[1:cnt + 1] / d
    return b


_cache = {}


def d_nk_arrays(n, tilde=False):
    """Return (d[1..Kmax], Kmax) with d[k] float.
    d_nk (bar) = sum_j u_k(j); dtil_nk = sum_{j squarefree} u_k(j)."""
    key = (n, tilde)
    if key in _cache:
        return _cache[key]
    Kmax = max(1, floor(log2(n)) + 1)
    u = np.zeros(n + 1)
    u[1] = 1.0  # u_0 = delta
    if tilde:
        mu = C.mobius(n)
        mask = np.array([0.0] + [1.0 if mu[j] != 0 else 0.0 for j in range(1, n + 1)])
    d = [0.0] * (Kmax + 1)
    for k in range(1, Kmax + 1):
        u = dconv_ehat(u)
        if tilde:
            d[k] = float(np.dot(u, mask))
        else:
            d[k] = float(u.sum())
    _cache[key] = (d, Kmax)
    return d, Kmax


def Phi(lam, d, Kmax):
    val = (lam - 1.0)
    for k in range(1, Kmax + 1):
        val -= d[k] * (lam - 1.0) ** (-k)
    return val


def dPhi(lam, d, Kmax):
    val = 1.0
    for k in range(1, Kmax + 1):
        val += d[k] * k * (lam - 1.0) ** (-k - 1)
    return val


def newton_root(d, Kmax, lam0):
    lam = lam0
    for _ in range(80):
        f = Phi(lam, d, Kmax)
        df = dPhi(lam, d, Kmax)
        step = f / df
        lam -= step
        if abs(step) < 1e-16 * (1 + abs(lam)):
            break
    return lam


def dense_check(n, tilde):
    A = C.Htil_float(n) if tilde else C.Hbar_float(n)
    ev = np.linalg.eigvals(A)
    order = np.argsort(np.abs(ev))
    lam1 = ev[order[0]]
    lam2 = ev[order[1]]
    d, Kmax = d_nk_arrays(n, tilde=tilde)
    resid = abs(Phi(lam1.real, d, Kmax))
    mn = float(C.m_exact(n))
    return {
        "lam1": lam1, "lam2": lam2, "imag": abs(lam1.imag),
        "gap_ratio": abs(lam2) / abs(lam1), "phi_resid": resid,
        "mn": mn, "ratio": lam1.real / mn if mn != 0 else float('nan'),
    }


def main():
    print("== E1 numerical spectrum: dense eigensolve, feasible n ==", flush=True)
    ok = True
    IMAG_TOL = 1e-9
    PHI_TOL = 1e-11
    GAP_MIN = 5.0  # next eigenvalue at least 5x farther out => isolated/simple
    for tilde in (False, True):
        name = "Htil" if tilde else "Hbar"
        for n in (500, 1000, 1500, 2000, 2500):
            r = dense_check(n, tilde)
            real_ok = r["imag"] < IMAG_TOL
            simple_ok = r["gap_ratio"] > GAP_MIN
            phi_ok = r["phi_resid"] < PHI_TOL
            status = "PASS" if (real_ok and simple_ok and phi_ok) else "FAIL"
            if status == "FAIL":
                ok = False
            print(f"  {name} n={n:5d}: lam*={r['lam1'].real:+.6e} "
                  f"|Im|={r['imag']:.1e} gap(|lam2/lam1|)={r['gap_ratio']:.1f} "
                  f"Phi_resid={r['phi_resid']:.1e} ratio lam*/m(n)={r['ratio']:+.4f} -> {status}",
                  flush=True)

    print("== E1 ratio lambda*/m(n) via Newton root of Phi_n (large n) ==", flush=True)
    print("   (converges to 1 slowly; sign & magnitude tracked)", flush=True)
    ratios = {}
    for tilde in (False, True):
        name = "Htil" if tilde else "Hbar"
        # Capped at n=1e5: this is a corroborative trend check, not a
        # load-bearing certification (the theorem's asymptotic regime is
        # unreachable at any computable n). A larger n only costs minutes of
        # Dirichlet-convolution time for a marginally smaller |ratio-1|.
        for n in (1000, 10000, 100000):
            d, Kmax = d_nk_arrays(n, tilde=tilde)
            mn = float(C.m_exact(n))
            lam = newton_root(d, Kmax, mn)
            resid = abs(Phi(lam, d, Kmax))
            ratio = lam / mn
            ratios[(name, n)] = ratio
            solve_ok = resid < 1e-12
            if not solve_ok:
                ok = False
            print(f"  {name} n={n:6d}: lam*={lam:+.6e} m(n)={mn:+.6e} "
                  f"ratio={ratio:+.6f} |ratio-1|={abs(ratio-1):.3e} "
                  f"Phi_resid={resid:.1e} {'PASS' if solve_ok else 'FAIL'}", flush=True)

    r_small = abs(ratios[("Hbar", 1000)] - 1)
    r_big = abs(ratios[("Hbar", 100000)] - 1)
    trend_ok = r_big < r_small
    print(f"  convergence trend (Hbar): |ratio-1| n=1e3 -> {r_small:.3e}, "
          f"n=1e5 -> {r_big:.3e}: {'PASS' if trend_ok else 'FAIL'}", flush=True)
    if not trend_ok:
        ok = False

    print(f"OVERALL e1_eig: {'PASS' if ok else 'FAIL'}", flush=True)


if __name__ == "__main__":
    main()
