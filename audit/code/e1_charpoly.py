"""E1 check A: exact characteristic polynomials of Hbar_n and Htil_n.

Independently computes det(sI - A) over exact rational arithmetic
(Faddeev-LeVerrier) and compares COEFFICIENT-BY-COEFFICIENT against the
claimed closed forms:

  Fact F1:  p_n(s) = (s-1)^n - sum_{k>=1} d_nk (s-1)^{n-k-1},
            d_nk   = sum_{2<=j<=n} T(j,k)/j
  Lemma 6:  det(sI - Htil_n) = (s-1)^n - sum_{k>=1} dtil_nk (s-1)^{n-k-1},
            dtil_nk = sum_{2<=j<=n} |mu(j)| T(j,k)/j

Also checks det Hbar_n = det Htil_n = m(n) exactly (Fact F2), over a wider n.

Deterministic; prints PASS/FAIL with the max exact-coefficient difference.
"""

from fractions import Fraction
from math import log2, floor
import e1_common as C


def d_nk_formula(n, tilde=False):
    """Return list d[1..Kmax] with d[k] = sum_{2<=j<=n} w(j) T(j,k)/j,
    w = 1 (bar) or |mu| (tilde).  Exact Fractions."""
    Kmax = max(1, floor(log2(n)) + 1)
    T = C.T_arrays(n, Kmax)
    mu = C.mobius(n)
    d = [Fraction(0)] * (Kmax + 1)
    for k in range(1, Kmax + 1):
        Tk = T[k]
        s = Fraction(0)
        for j in range(2, n + 1):
            t = Tk[j]
            if t == 0:
                continue
            if tilde and mu[j] == 0:
                continue
            s += Fraction(t, j)
        d[k] = s
    return d, Kmax


def check_charpoly(n, tilde):
    A = C.Htil_frac(n) if tilde else C.Hbar_frac(n)
    coeffs_exact, det_fl = C.charpoly_faddeev(A)  # [1, c1, ..., cn], s^n..s^0
    d, Kmax = d_nk_formula(n, tilde=tilde)
    # formula uses m_ceil = floor(log2 n)+1; extend to Kmax+1 as upper bound
    m_ceil = floor(log2(n)) + 1
    # d indexed 1..m_ceil-1 are the ones that appear; make dict
    formula = C.poly_from_formula(n, d, m_ceil)  # coeff s^n .. s^0
    maxdiff = max(abs(coeffs_exact[i] - formula[i]) for i in range(n + 1))
    return maxdiff, det_fl


def main():
    print("== E1 charpoly: exact coefficient-by-coefficient (Faddeev-LeVerrier) ==")
    ok = True
    for tilde in (False, True):
        name = "Htil" if tilde else "Hbar"
        for n in range(4, 27):
            maxdiff, det_fl = check_charpoly(n, tilde)
            status = "PASS" if maxdiff == 0 else "FAIL"
            if maxdiff != 0:
                ok = False
                print(f"  {name} n={n:2d}: maxcoeffdiff={maxdiff} -> {status}")
        # report one line summary at largest n
        maxdiff, _ = check_charpoly(26, tilde)
        print(f"  {name}: n=4..26 all coeff diffs exact-zero: "
              f"{'PASS' if maxdiff == 0 else 'FAIL'} (n=26 diff={maxdiff})")

    print("== E1 det: det Hbar_n = det Htil_n = m(n) exactly (Fact F2) ==")
    detok = True
    for n in range(2, 65):
        mn = C.m_exact(n)
        db = C.det_bareiss(C.Hbar_frac(n))
        dt = C.det_bareiss(C.Htil_frac(n))
        if db != mn or dt != mn:
            detok = False
            print(f"  n={n}: detbar={db} dettil={dt} m(n)={mn} -> FAIL")
    print(f"  det Hbar = det Htil = m(n) for n=2..64: "
          f"{'PASS' if detok else 'FAIL'}")

    # cross-check: FL determinant equals Bareiss determinant equals m(n) at a few n
    for n in (8, 16, 24):
        _, det_fl_bar = C.charpoly_faddeev(C.Hbar_frac(n))
        _, det_fl_til = C.charpoly_faddeev(C.Htil_frac(n))
        mn = C.m_exact(n)
        s = "PASS" if (det_fl_bar == mn and det_fl_til == mn) else "FAIL"
        if s != "PASS":
            detok = False
        print(f"  FL det n={n}: bar={det_fl_bar} til={det_fl_til} m={mn} -> {s}")

    overall = "PASS" if (ok and detok) else "FAIL"
    print(f"OVERALL e1_charpoly: {overall}")


if __name__ == "__main__":
    main()
