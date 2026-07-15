"""E3 check B: Fact R1's factorization p_n(s) = (s-1)^{n-m} Q_R(s), checked
COEFFICIENT-BY-COEFFICIENT, exactly.

Independent recomputation on both sides:
  LHS: p_n(s) = det(sI - A_cl_n), computed via Faddeev-LeVerrier over exact
       integers -- direct from the matrix, no reference to Q_R at all.
  RHS: Q_R built from c_{nk} = sum_{2<=j<=n} T(j,k), with T(j,k) computed
       from an independently re-derived Dirichlet-convolution sieve (own
       code, not the c_{nk} used by any other script's cross-checks beyond
       shared helpers in e3_common.py which are themselves first-principles
       re-derivations).

This is the strongest test of Fact R1: it is an EXACT identity check (no
asymptotics, no floating point), verified for every one of the n+1
coefficients.

Faddeev-LeVerrier is O(n^4); n is kept moderate (up to ~64) so the full
range runs in a few minutes.
"""

import time
from math import floor, log2
import e3_common as C


def check_one(n):
    m = floor(log2(n)) + 1
    A = C.build_Acl_int(n)
    fl = C.charpoly_fl_exact(A)  # [1, c1, ..., cn], exact ints
    T = C.T_arrays_exact(n, m - 1)
    c = C.c_nk_from_T(n, m - 1, T)
    formula = C.full_charpoly_from_QR_hightolow(n, m, c)  # exact ints
    assert len(fl) == len(formula) == n + 1
    maxdiff = max(abs(fl[i] - formula[i]) for i in range(n + 1))
    return m, maxdiff


def main():
    print("== E3 / Fact R1: p_n(s) == (s-1)^(n-m) Q_R(s), exact "
          "coefficient-by-coefficient ==")
    ns = [4, 5, 7, 8, 9, 15, 16, 17, 24, 31, 32, 33, 48, 63, 64, 65,
          96, 127, 128, 129, 160]
    ok = True
    for n in ns:
        t0 = time.time()
        m, maxdiff = check_one(n)
        t1 = time.time()
        status = "PASS" if maxdiff == 0 else "FAIL"
        if maxdiff != 0:
            ok = False
        print(f"  n={n:3d} m={m:2d}  max|coeff diff|={maxdiff}  "
              f"({t1 - t0:.2f}s) -> {status}")
    print(f"OVERALL e3_charpoly: {'PASS' if ok else 'FAIL'}")


if __name__ == "__main__":
    main()
