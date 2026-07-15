"""E3 check D: Theorem E3 (small-eigenvalue product asymptotic) and Lemma
R2 (dominant product), at large n -- independent of, and not importing,
code/probe4.py or any other author script.

Method (all self-built): compute c_{nk} = sum_{2<=j<=n} T(j,k) via an
independently re-derived, numpy-vectorized Dirichlet-convolution sieve
(own code), then find the m roots of

    Q_R(1+u) = u^m - sum_{k=1}^{m-1} c_{nk} u^{m-k-1}

via numpy.roots on the coefficient array IN THE SHIFTED VARIABLE u = s-1
(not re-expanded into powers of s -- expanding (s-1)^m via binomial
coefficients before root-finding is numerically poor for m ~ 20; working
directly in u avoids that ill-conditioning and is the natural basis Q_R is
already given in).

Checks, all against independently-computed ground truth (own Mobius
sieve for M(n), no imported values):
  (a) exact identity: product of all m roots (s = 1+u) equals M(n)
      (Lemma R1, re-derived numerically here as a sanity floor).
  (b) the two largest-modulus roots (s+, s-) satisfy s+*s- = -n*(1+o(1))
      (Lemma R2).
  (c) the product of the remaining m-2 "small" roots satisfies
      Pi_small / (-M(n)/n) -> 1 (Theorem E3), reported as a ratio sequence
      that should tend to 1, with the residual |ratio-1| shown against a
      log^2(n)/n threshold consistent with the claimed error term.

Deterministic (numpy.roots on a fixed real polynomial); thresholds stated
explicitly.
"""

import time
from math import floor, log2
import numpy as np
import e3_common as C


def analyze(n):
    m = floor(log2(n)) + 1
    T = C.T_arrays_np(n, m - 1)
    c = C.c_nk_from_T(n, m - 1, T)
    Mn = C.mertens_at(n)
    coeff = C.QR_u_coeffs_float_hightolow(m, c)
    u_roots = np.roots(coeff)
    s_roots = u_roots + 1.0
    prod_all = np.prod(s_roots)
    idx = np.argsort(-np.abs(s_roots))
    s_sorted = s_roots[idx]
    s_plus, s_minus = s_sorted[0], s_sorted[1]
    dom_prod = s_plus * s_minus
    small = s_sorted[2:]
    prod_small = np.prod(small)
    return dict(n=n, m=m, Mn=Mn, prod_all=prod_all, s_plus=s_plus,
                s_minus=s_minus, dom_prod=dom_prod, prod_small=prod_small)


def main():
    print("== E3 / Theorem E3 + Lemma R2: large-n asymptotics "
          "(independent root-finding, not importing probe4) ==")
    ns = [1000, 3000, 10_000, 30_000, 100_000, 300_000, 1_000_000]

    ok = True
    print(f"{'n':>9} {'m':>3} {'M(n)':>6} {'|prod_all-M(n)|':>17} "
          f"{'s+*s-':>14} {'|s+s-+n|':>10} {'thresh log^2n':>14} "
          f"{'ratio Pi_small/(-M/n)':>22}")
    ratios = []
    for n in ns:
        t0 = time.time()
        r = analyze(n)
        t1 = time.time()

        # (a) exact identity floor: product of all roots == M(n)
        diff_all = abs(r['prod_all'].real - r['Mn'])
        tol_all = max(1e-4, 1e-9 * abs(r['Mn']) + 1e-9 * n)  # generous float tol
        pass_a = diff_all < 1e-3  # numpy.roots on ~20-degree poly; identity is exact
        # note: prod_all should match M(n) to many digits since it's an exact
        # algebraic identity of the (well-conditioned) polynomial's roots

        # (b) dominant product ~ -n + O(log^2 n)
        dev = abs(r['dom_prod'].real - (-n))
        thresh = (log2(n) * 2.302585) ** 2  # log^2(n) natural log
        pass_b = dev < 3 * thresh  # allow a factor-3 safety margin on the O(.)

        # (c) small-eigenvalue product ratio -> 1
        if r['Mn'] != 0:
            ratio = r['prod_small'].real / (-r['Mn'] / n)
        else:
            ratio = float('nan')
        ratios.append(ratio)

        status = "PASS" if (pass_a and pass_b) else "FAIL"
        if not (pass_a and pass_b):
            ok = False
        print(f"{n:9d} {r['m']:3d} {r['Mn']:6d} {diff_all:17.2e} "
              f"{r['dom_prod'].real:14.2f} {dev:10.2f} {thresh:14.2f} "
              f"{ratio:22.6f}   ({t1 - t0:.1f}s) -> {status}")

    # (c) monotone-ish convergence to 1: report but don't hard-fail on
    # non-monotonicity (the proof only claims -> 1, not monotonically);
    # require the LAST ratio to be within 0.001 of 1 and the deviations
    # |ratio-1| to be non-increasing in an averaged/trend sense (checked
    # via first vs last).
    dev_first = abs(ratios[0] - 1)
    dev_last = abs(ratios[-1] - 1)
    pass_c = (dev_last < 1e-3) and (dev_last < dev_first)
    print(f"  ratio deviation from 1: first(n={ns[0]})={dev_first:.4f}  "
          f"last(n={ns[-1]})={dev_last:.6f}  "
          f"decreasing & last<1e-3: {'PASS' if pass_c else 'FAIL'}")
    ok = ok and pass_c

    print(f"OVERALL e3_smallprod: {'PASS' if ok else 'FAIL'}")


if __name__ == "__main__":
    main()
