"""e8_alignment.py -- independent check of Theorems E8.2 (min pair) and E8.3
(max pair), plus Corollaries E8.4/E8.5 (trichotomy), from
proofs/E8-singular-vectors.md and the matching paper theorems
thm:minpair/thm:maxpair/cor:onesmall/cor:trichotomy.

Self-contained: builds Hbar^{(s)}_n and the comparison matrices A(f_s),
A(g_s) directly from the definitions (e8_common.py), computes a dense SVD
with numpy, and checks:
  - sin<(v_n, ghat)  <= 2*theta_n   (right singular vector of sigma_min ~ Mobius)
  - sin<(u_n, what)  <= 2*theta_n   (left singular vector of sigma_min ~ Mertens profile)
  - sin<(u_1, e1)    <= 2*eps_max/sqrt(n-1)
  - sin<(v_1, that)  <= 2*eps_max/sqrt(n-1)
  - simplicity gaps sigma_1>sigma_2, sigma_{n-1}>sigma_n
  - Corollary E8.4: sigma_{n-1} >= 1/eps_A  (eps_A = ||A(g_s)||)
  - Corollary E8.5 (Weyl bulk upper bound): sigma_2 <= ||A(f_s)||

theta_n and eps_A/eps_max are computed independently (via a fresh spectral
norm of A(g_s)/A(f_s) built from scratch), not copied from the proof.

PASS/FAIL: every inequality above must hold (with 1e-9 floating-point
slack); residuals (bound - observed) reported.
"""
import numpy as np
from e8_common import (mobius_sieve, g_s_vals, w_vals, m_s_partial,
                        build_Hbar, build_A_fs, build_A_gs, sin_angle,
                        spectral_norm)

SLACK = 1e-9


def run():
    lines = []
    def emit(x=""):
        print(x)
        lines.append(x)

    cases = [
        (1.0 + 0.0j, [400, 800, 1500]),
        (0.8 + 0.5j, [400, 800, 1500]),
    ]

    all_pass = True
    n_max = max(n for _, ns in cases for n in ns)
    mu = mobius_sieve(n_max)

    for s, ns in cases:
        for n in ns:
            emit(f"\n=== s = {s}, n = {n} ===")
            H = build_Hbar(s, n, mu)
            U, S, Vh = np.linalg.svd(H)
            sigma1, sigma2 = S[0], S[1]
            sigma_nm1, sigma_n = S[-2], S[-1]

            v_min = Vh[-1].conj()
            u_min = U[:, -1]
            v_max = Vh[0].conj()
            u_max = U[:, 0]

            gs = g_s_vals(mu, s, n)
            w = w_vals(mu, s, n)
            msig = m_s_partial(mu, s, n)
            m_s_n = msig[n]

            ghat = gs / np.linalg.norm(gs)
            what = np.conj(w) / np.linalg.norm(w)
            t = np.ones(n); t[0] = 0.0
            that = t / np.sqrt(n - 1)
            e1 = np.zeros(n); e1[0] = 1.0

            A_gs = build_A_gs(mu, s, n)
            A_fs = build_A_fs(s, n)
            eps_A = spectral_norm(A_gs)          # independent computation
            eps_max = spectral_norm(A_fs)

            g_norm = np.linalg.norm(gs)
            w_norm = np.linalg.norm(w)
            theta_n = eps_A * abs(m_s_n) / (g_norm * w_norm)

            sinv = sin_angle(v_min, ghat)
            sinu = sin_angle(u_min, what)
            sinv1 = sin_angle(v_max, that)
            sinu1 = sin_angle(u_max, e1)

            bound_min = 2 * theta_n
            bound_max = 2 * eps_max / np.sqrt(n - 1)

            ok_v = sinv <= bound_min + SLACK
            ok_u = sinu <= bound_min + SLACK
            ok_v1 = sinv1 <= bound_max + SLACK
            ok_u1 = sinu1 <= bound_max + SLACK
            gap_top = sigma1 > sigma2
            gap_bot = sigma_nm1 > sigma_n

            emit(f"  theta_n = {theta_n:.6e}   (eps_A={eps_A:.4f}, |m_s(n)|={abs(m_s_n):.4e}, "
                 f"||g||={g_norm:.4f}, ||w||={w_norm:.4f})")
            emit(f"  min pair: sin<(v_n,ghat)={sinv:.6e}  bound 2*theta_n={bound_min:.6e}  "
                 f"{'PASS' if ok_v else 'FAIL'}")
            emit(f"            sin<(u_n,what)={sinu:.6e}  bound 2*theta_n={bound_min:.6e}  "
                 f"{'PASS' if ok_u else 'FAIL'}")
            emit(f"  max pair: sin<(v_1,that) ={sinv1:.6e}  bound 2*eps_max/sqrt(n-1)={bound_max:.6e}  "
                 f"{'PASS' if ok_v1 else 'FAIL'}")
            emit(f"            sin<(u_1,e1)   ={sinu1:.6e}  bound 2*eps_max/sqrt(n-1)={bound_max:.6e}  "
                 f"{'PASS' if ok_u1 else 'FAIL'}")
            emit(f"  simplicity: sigma1={sigma1:.4f} > sigma2={sigma2:.4f}: {'PASS' if gap_top else 'FAIL'}  |  "
                 f"sigma_{{n-1}}={sigma_nm1:.4e} > sigma_n={sigma_n:.4e}: {'PASS' if gap_bot else 'FAIL'}")

            # Corollary E8.4: sigma_{n-1} >= 1/eps_A
            cor_e84 = sigma_nm1 >= (1.0 / eps_A) - SLACK
            emit(f"  Cor E8.4: sigma_{{n-1}}={sigma_nm1:.6f} >= 1/eps_A={1/eps_A:.6f}: "
                 f"{'PASS' if cor_e84 else 'FAIL'}")

            # Cor E8.5 bulk upper Weyl bound: sigma_2 <= ||A(f_s)||
            cor_e85 = sigma2 <= eps_max + SLACK
            emit(f"  Cor E8.5: sigma_2={sigma2:.6f} <= ||A(f_s)||={eps_max:.6f}: "
                 f"{'PASS' if cor_e85 else 'FAIL'}")

            # sigma_max ~ sqrt(n-1)
            top_ratio = sigma1 / np.sqrt(n - 1)
            emit(f"  sigma_1/sqrt(n-1) = {top_ratio:.6f}  (-> 1)")

            all_pass &= (ok_v and ok_u and ok_v1 and ok_u1 and gap_top and gap_bot
                         and cor_e84 and cor_e85)

    emit(f"\nOVERALL: {'PASS' if all_pass else 'FAIL'}")
    return all_pass, lines


if __name__ == "__main__":
    ok, _ = run()
    raise SystemExit(0 if ok else 1)
