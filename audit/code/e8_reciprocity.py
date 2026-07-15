"""e8_reciprocity.py -- independent check of the SVD-of-inverse bookkeeping
used throughout proofs/E8-singular-vectors.md Theorem E8.2's proof
(paper's thm:minpair proof): if Hbar = U Sigma V*, then
B := Hbar^{-1} = V Sigma^{-1} U* is an SVD of B, so:
  (a) singular values of B are exactly the reciprocals of Hbar's singular
      values, in reversed order (sigma_j(B) = 1/sigma_{n+1-j}(Hbar));
  (b) the top LEFT singular vector of B is v_n (right sing. vec. of Hbar
      for sigma_n), and the top RIGHT singular vector of B is u_n (left
      sing. vec. of Hbar for sigma_n) -- the U<->V swap.

This is pure linear algebra (holds to machine precision, no arithmetic
input), independent of the Sherman-Morrison formula for B. We compute B via
a plain numpy inverse (np.linalg.inv), NOT via the closed-form Lemma E7.1
formula, so this is a genuine independent check of the SVD-of-inverse
mechanics that the proof of Theorem E8.2 relies on. As a secondary, bonus
check we also verify B agrees with the closed-form Sherman-Morrison
expression A(g_s) - g_s w^T / m_s(n) from Lemma E7.1 / lem:sminverse.

PASS/FAIL thresholds: reciprocity of singular values to relative error
< 1e-10; U<->V swap alignment |<.,.>| > 1 - 1e-10 (i.e. sin<angle> <
~1.5e-5); Sherman-Morrison agreement to < 1e-8 (looser: built from an
independently constructed rank-one term).
"""
import numpy as np
from e8_common import (mobius_sieve, g_s_vals, w_vals, m_s_partial,
                        build_Hbar, build_A_gs, sin_angle)

TOL_RECIP = 1e-10
# TOL_SWAP: the U<->V swap is exact linear algebra, but B=inv(Hbar) is computed
# by LAPACK from Hbar (condition number kappa = sigma_max/sigma_min, which is
# large -- e.g. ~1e4-1e5 for these n), so floating-point noise in B is amplified
# by ~kappa before a second, independent LAPACK SVD call extracts its singular
# vectors. Empirically this chain gives vector residuals at the 1e-8 level
# (vs 1e-13..1e-15 for the singular VALUES, which do not go through a second
# ill-conditioned inversion). 1e-6 is a safe, honest PASS bar for the vectors.
TOL_SWAP = 1e-6
TOL_SM = 1e-8


def run():
    lines = []
    def emit(x=""):
        print(x)
        lines.append(x)

    cases = [(1.0 + 0.0j, [400, 800]),
             (0.8 + 0.5j, [400, 800])]

    all_pass = True
    n_max = max(n for _, ns in cases for n in ns)
    mu = mobius_sieve(n_max)

    for s, ns in cases:
        for n in ns:
            emit(f"\n=== s = {s}, n = {n} ===")
            H = build_Hbar(s, n, mu)
            U, S, Vh = np.linalg.svd(H)
            v_n = Vh[-1].conj()
            u_n = U[:, -1]

            B = np.linalg.inv(H)                 # independent inverse, no SM formula
            Ub, Sb, Vhb = np.linalg.svd(B)
            top_left_B = Ub[:, 0]
            top_right_B = Vhb[0].conj()

            # (a) reciprocity: sorted(Sb) descending should equal 1/S reversed-then-sorted
            predicted = np.sort(1.0 / S)[::-1]   # descending, reciprocals of Hbar's svals
            observed = np.sort(Sb)[::-1]
            rel_err = np.max(np.abs(predicted - observed) / predicted)
            ok_recip = rel_err < TOL_RECIP
            emit(f"  reciprocity: max relative error over all {n} singular values = "
                 f"{rel_err:.3e}  {'PASS' if ok_recip else 'FAIL'}")
            emit(f"    spot check: sigma_min(Hbar)={S[-1]:.8e}, "
                 f"1/sigma_max(B)={1/Sb[0]:.8e}")
            emit(f"    spot check: sigma_max(Hbar)={S[0]:.8e}, "
                 f"1/sigma_min(B)={1/Sb[-1]:.8e}")

            # (b) U<->V swap: top left sing vec of B ~ v_n; top right sing vec of B ~ u_n
            sin_left = sin_angle(top_left_B, v_n)
            sin_right = sin_angle(top_right_B, u_n)
            ok_left = sin_left < TOL_SWAP
            ok_right = sin_right < TOL_SWAP
            emit(f"  U<->V swap: sin<(top-left(B), v_n)  = {sin_left:.3e}  "
                 f"{'PASS' if ok_left else 'FAIL'}")
            emit(f"              sin<(top-right(B), u_n) = {sin_right:.3e}  "
                 f"{'PASS' if ok_right else 'FAIL'}")

            # bonus: Sherman-Morrison closed form vs numpy inverse
            gs = g_s_vals(mu, s, n)
            w = w_vals(mu, s, n)
            msig = m_s_partial(mu, s, n)
            m_s_n = msig[n]
            A_gs = build_A_gs(mu, s, n)
            B_formula = A_gs - np.outer(gs, w) / m_s_n
            sm_err = np.max(np.abs(B_formula - B)) / np.max(np.abs(B))
            ok_sm = sm_err < TOL_SM
            emit(f"  bonus: ||SM-formula - numpy-inverse||_max / ||numpy-inverse||_max = "
                 f"{sm_err:.3e}  {'PASS' if ok_sm else 'FAIL'}")

            all_pass &= (ok_recip and ok_left and ok_right and ok_sm)

    emit(f"\nOVERALL: {'PASS' if all_pass else 'FAIL'}")
    return all_pass, lines


if __name__ == "__main__":
    ok, _ = run()
    raise SystemExit(0 if ok else 1)
