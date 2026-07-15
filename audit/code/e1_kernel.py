"""E1 check B: Lemma 1 (kernel identity) in exact integer arithmetic.

  sum_{k>=1} (-1)^k C(k-1+i, i) T(j,k) = mu^{*(i+1)}(j) - mu^{*i}(j),   all i>=0.

T(j,k) = coeff of (zeta-1)^k at j; mu^{*i} = coeff of zeta^{-i} at j.
All exact integers; the identity must hold with EXACT zero residual.

Also verifies the special case i=0: sum_k (-1)^k T(j,k) = mu(j) for j>=2.
"""

from math import comb, floor, log2
import e1_common as C


def main():
    N = 5000
    imax = 6
    Kmax = floor(log2(N)) + 2
    print(f"== E1 Lemma 1 kernel identity (exact integers), j<={N}, i=0..{imax} ==")
    T = C.T_arrays(N, Kmax)
    ms = C.mu_star(N, imax + 1)

    ok = True
    worst = 0
    for i in range(0, imax + 1):
        bad = 0
        for j in range(1, N + 1):
            lhs = 0
            for k in range(1, Kmax + 1):
                t = T[k][j]
                if t:
                    lhs += ((-1) ** k) * comb(k - 1 + i, i) * t
            rhs = ms[i + 1][j] - ms[i][j]
            if lhs != rhs:
                bad += 1
                worst = max(worst, abs(lhs - rhs))
        status = "PASS" if bad == 0 else f"FAIL ({bad} mismatches)"
        print(f"  i={i}: {status}")
        if bad:
            ok = False

    # special case i=0 vs mu directly
    mu = C.mobius(N)
    bad0 = 0
    for j in range(2, N + 1):
        lhs = 0
        for k in range(1, Kmax + 1):
            if T[k][j]:
                lhs += ((-1) ** k) * T[k][j]
        if lhs != mu[j]:
            bad0 += 1
    print(f"  i=0 special case sum_k (-1)^k T(j,k) = mu(j), j>=2: "
          f"{'PASS' if bad0 == 0 else 'FAIL'}")
    if bad0:
        ok = False

    print(f"OVERALL e1_kernel: {'PASS' if ok else 'FAIL'} (max residual {worst})")


if __name__ == "__main__":
    main()
