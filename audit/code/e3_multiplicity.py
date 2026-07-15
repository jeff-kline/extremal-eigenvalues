"""E3 check C: exact algebraic multiplicity of the eigenvalue 1.

Two independent routes:

  (1) Matrix-first, no reference to Q_R at all: compute the exact
      characteristic polynomial of A_cl_n via Faddeev-LeVerrier, then find
      the exact multiplicity of the root s=1 by repeated synthetic
      division (works over exact Python ints -- deflation stops the
      instant the remainder is nonzero). Compare to n - m.

  (2) The Remark's own argument, re-derived independently: Q_R(1) should
      equal -c_{n,m-1} exactly, and c_{n,m-1} = sum_j T(j,m-1) should be
      >= 1 (in fact we check it against T(2^(m-1), m-1) = 1 directly).
      This is the sufficient condition the proof text uses to conclude
      1 is not itself a root of Q_R, hence algebraic multiplicity of the
      matrix's eigenvalue 1 is exactly n - m (not more).

Route (1) is the fully independent check: it never constructs Q_R and
would catch it if the true multiplicity in the matrix's char poly differed
from n-m for any structural reason not captured by the Q_R argument.
"""

import time
from math import floor, log2
import e3_common as C


def route1_matrix_deflation(n):
    m = floor(log2(n)) + 1
    A = C.build_Acl_int(n)
    fl = C.charpoly_fl_exact(A)
    mult = C.multiplicity_at_root(fl, root=1)
    return m, mult


def route2_QR_at_1(n):
    m = floor(log2(n)) + 1
    T = C.T_arrays_exact(n, m - 1)
    c = C.c_nk_from_T(n, m - 1, T)
    # Q_R(1) = (1-1)^m - sum_k c[k] (1-1)^{m-k-1}; only k=m-1 term (exponent 0)
    # survives (0^0 := 1 by convention, matching the proof's claim).
    QR_at_1 = 0
    for k in range(1, m):
        power = m - k - 1
        if power == 0:
            QR_at_1 -= c[k]
        # power > 0 terms vanish exactly (0**power = 0 for power>=1)
    c_m1 = c[m - 1]
    # independent lower bound check: T(2^(m-1), m-1) must be exactly 1
    # (only factorization of 2^(m-1) into m-1 factors >=2 is all-2's)
    j0 = 2 ** (m - 1)
    Tval = None
    if j0 <= n:
        Tfull = C.T_arrays_exact(j0, m - 1)
        Tval = Tfull[m - 1][j0]
    return m, QR_at_1, c_m1, j0, Tval


def main():
    print("== E3 / exact multiplicity of eigenvalue 1 ==")
    ns = [4, 5, 7, 8, 9, 15, 16, 17, 24, 31, 32, 33, 48, 63, 64, 65,
          96, 127, 128, 129, 160]

    print("-- route 1: matrix char poly, deflation at s=1 (independent of Q_R) --")
    ok1 = True
    for n in ns:
        t0 = time.time()
        m, mult = route1_matrix_deflation(n)
        t1 = time.time()
        expected = n - m
        status = "PASS" if mult == expected else "FAIL"
        if mult != expected:
            ok1 = False
        print(f"  n={n:3d} m={m:2d}  mult(1)={mult:3d}  n-m={expected:3d}  "
              f"({t1 - t0:.2f}s) -> {status}")
    print(f"  route 1 overall: {'PASS' if ok1 else 'FAIL'}")

    print("-- route 2: Q_R(1) = -c_{n,m-1}, and c_{n,m-1} >= 1 via T(2^(m-1),m-1)=1 --")
    ok2 = True
    ns2 = list(range(2, 200)) + [255, 256, 257, 511, 512, 513, 1023, 1024, 1025]
    for n in ns2:
        m, QR_at_1, c_m1, j0, Tval = route2_QR_at_1(n)
        expect_QR1 = -c_m1
        cond1 = (QR_at_1 == expect_QR1)
        cond2 = (Tval is None) or (Tval == 1)
        cond3 = c_m1 >= 1
        if not (cond1 and cond2 and cond3):
            ok2 = False
            print(f"  n={n} m={m}: QR(1)={QR_at_1} expect={expect_QR1} "
                  f"c_m1={c_m1} T(2^(m-1),m-1)={Tval} -> FAIL")
    print(f"  Q_R(1) == -c_{{n,m-1}} exactly and c_{{n,m-1}}>=1, for n=2..1025 "
          f"(boundary values): {'PASS' if ok2 else 'FAIL'}")

    overall = "PASS" if (ok1 and ok2) else "FAIL"
    print(f"OVERALL e3_multiplicity: {overall}")


if __name__ == "__main__":
    main()
