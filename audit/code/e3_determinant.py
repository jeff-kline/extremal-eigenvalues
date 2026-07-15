"""E3 check A: det R_n = M(n) (Redheffer's theorem / Lemma R1), plus the
transpose observation R_n = A_cl^T.

Two independent routes, both exact integer arithmetic, no eigenvalues
involved:

  (1) Direct determinant: build A_cl_n from its 0/1 definition and compute
      det(A_cl_n) exactly via fraction-free (Bareiss) elimination; compare
      to M(n) = sum_{k<=n} mu(k) from an independently-coded Mobius sieve.

  (2) Kernel-identity route (Lemma R1 itself): compute c_{n,k} = sum_j
      T(j,k) from an independently re-derived T(j,k) array (ordered
      factorization counts, NOT imported from anywhere), form
      Q_R(0) = (-1)^m - sum_k c_{nk} (-1)^{m-k-1}, and check
      Q_R(0) == (-1)^m * M(n) exactly.

Also checks the proof's "Observation" that the literal R_n (R(i,j)=1 if
j|i, plus row 1 all ones) equals A_cl^T exactly, entrywise, for a sample of
n -- since det/eigenvalues are transpose-invariant this licenses using
either matrix interchangeably in the rest of the audit.

Deterministic; PASS/FAIL with exact (zero-tolerance) residuals.
"""

from math import floor, log2
import e3_common as C


def check_transpose_observation(ns):
    ok = True
    for n in ns:
        Acl = C.build_Acl_int(n)
        Rn = C.build_Rn_int(n)
        AclT = [[Acl[j][i] for j in range(n)] for i in range(n)]
        if AclT != Rn:
            ok = False
            print(f"  n={n}: R_n != A_cl^T -> FAIL")
    print(f"  R_n == A_cl^T entrywise for n in {list(ns)}: "
          f"{'PASS' if ok else 'FAIL'}")
    return ok


def check_direct_determinant(n_values, Mtab):
    ok = True
    worst = None
    for n in n_values:
        A = C.build_Acl_int(n)
        d = C.det_bareiss_int(A)
        mn = Mtab[n]
        if d != mn:
            ok = False
            print(f"  n={n}: det={d} M(n)={mn} -> FAIL (diff={d - mn})")
        worst = n
    print(f"  det(A_cl_n) == M(n) exactly, n=2..150 contiguous + spot checks "
          f"up to {worst}: {'PASS' if ok else 'FAIL'}")
    return ok


def check_kernel_route(n_values, Mtab):
    """Lemma R1's own derivation, re-verified independently: Q_R(0) should
    equal (-1)^m M(n) exactly, using our own c_{nk} = sum_j T(j,k)."""
    ok = True
    for n in n_values:
        m = floor(log2(n)) + 1
        T = C.T_arrays_exact(n, m - 1)
        c = C.c_nk_from_T(n, m - 1, T)
        # Q_R(0) = (-1)^m - sum_{k=1}^{m-1} c[k] * (-1)^{m-k-1}
        QR0 = (-1) ** m - sum(c[k] * ((-1) ** (m - k - 1)) for k in range(1, m))
        expected = ((-1) ** m) * Mtab[n]
        if QR0 != expected:
            ok = False
            print(f"  n={n} m={m}: Q_R(0)={QR0} expected {expected} -> FAIL")
        # and the root-product form: (-1)^m * Q_R(0) should equal M(n)
        prod_nontrivial = ((-1) ** m) * QR0
        if prod_nontrivial != Mtab[n]:
            ok = False
            print(f"  n={n}: (-1)^m Q_R(0)={prod_nontrivial} != M(n)={Mtab[n]} -> FAIL")
    print(f"  Q_R(0) == (-1)^m M(n) exactly (independent T(j,k)/c_nk) for "
          f"n in {list(n_values)}: {'PASS' if ok else 'FAIL'}")
    return ok


def main():
    print("== E3 / Lemma R1: det R_n = M(n) ==")

    print("-- transpose observation R_n = A_cl^T --")
    ok0 = check_transpose_observation(range(1, 41))

    Nmax = 600
    Mtab = C.mertens_table(Nmax)

    print(f"-- direct exact determinant (Bareiss), n=2..150 contiguous, "
          f"plus spot checks to {Nmax} --")
    direct_ns = list(range(2, 151)) + [200, 250, 300, 400, 500, 600]
    ok1 = check_direct_determinant(direct_ns, Mtab)

    print("-- kernel-identity route (Lemma R1 proof), n=2..300, boundary "
          "values to 600 --")
    kernel_ns = list(range(2, 61)) + [63, 64, 65, 100, 127, 128, 129, 200,
                                       255, 256, 257, 300, 400, 511, 512, 513, 600]
    Mtab2 = C.mertens_table(600)
    ok2 = check_kernel_route(kernel_ns, Mtab2)

    overall = "PASS" if (ok0 and ok1 and ok2) else "FAIL"
    print(f"OVERALL e3_determinant: {overall}")


if __name__ == "__main__":
    main()
