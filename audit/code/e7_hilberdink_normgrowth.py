"""
Independent check (E7 audit) — supplementary plausibility check for the
paper's Fact H / Lemma phinorm claim (paper/extremal-eigenvalues.tex,
around \\label{fact:hilberdink} and \\label{lem:phinorm}), which is used
to upgrade Lemma E7.2(b)'s Schur bound

    ||A(f_s)||_2, ||A(g_s)||_2 <= C n^{(1-sigma0)/2 + o(1)}

to the much stronger, cited (Hilberdink 2009/2015) sub-polynomial bound

    ||A(f_s)||_2, ||A(g_s)||_2 <= Phi_{sigma0}(n) = n^{o(1)}

This upgrade is what lets the paper's Theorem svd (smallest singular
value) hold UNCONDITIONALLY on the full range sigma0 in (1/2,1] --
whereas proofs/E7-singular-values.md (Theorem E7.3), which does not cite
Fact H, only gets sigma0 in (2/3,1] unconditionally and needs RH for
sigma0 in (1/2,2/3]. See the audit report for this discrepancy.

We cannot re-derive Hilberdink's theorem here; this script only checks
that the claim is at least numerically PLAUSIBLE (not contradicted): the
observed spectral norm ||A(f_s)|| (resp. ||A(g_s)||) should grow
markedly SLOWER than the naive Schur power law n^{(1-sigma0)/2} as n
increases -- i.e. the ratio observed/Schur-bound should trend downward,
not track a constant or grow. This is consistent with (necessary for,
not sufficient to prove) sub-polynomial growth.

Uses scipy.sparse + scipy.sparse.linalg.svds (Lanczos on A^T A) to reach
larger n than a dense SVD would allow. Self-contained: numpy, scipy,
stdlib only. Deterministic (fixed random seed inside svds via ARPACK
default; result is a converged top singular value to a small tolerance).
"""
import numpy as np
import scipy.sparse as sp
import scipy.sparse.linalg as spla


def linear_sieve_mobius(n):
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


def sparse_Af(n, s):
    rows, cols, data = [], [], []
    for j in range(1, n + 1):
        for i in range(j, n + 1, j):
            ratio = i // j
            rows.append(i - 1)
            cols.append(j - 1)
            data.append(ratio ** (-s))
    return sp.csr_matrix((data, (rows, cols)), shape=(n, n), dtype=np.complex128)


def sparse_Ag(n, s, mu):
    rows, cols, data = [], [], []
    for j in range(1, n + 1):
        for i in range(j, n + 1, j):
            ratio = i // j
            m = mu[ratio]
            if m != 0:
                rows.append(i - 1)
                cols.append(j - 1)
                data.append(m * (ratio ** (-s)))
    return sp.csr_matrix((data, (rows, cols)), shape=(n, n), dtype=np.complex128)


def top_sv(A):
    return float(spla.svds(A, k=1, return_singular_vectors=False)[0])


def main():
    n_list = [500, 1000, 2000, 4000, 8000, 16000]
    N_MAX = max(n_list)
    mu = linear_sieve_mobius(N_MAX)

    cases = [
        ("A(f_s), sigma0=0.60", lambda n, s: sparse_Af(n, s), 0.60 + 0j),
        ("A(g_s), sigma0=0.55", lambda n, s: sparse_Ag(n, s, mu), 0.55 + 0j),
        ("A(f_s), sigma0=0.75", lambda n, s: sparse_Af(n, s), 0.75 + 0j),
    ]

    all_pass = True
    print("=" * 100)
    print("E7 supplementary check: is ||A(f_s)|| growth sub-power-law (plausibility check for Fact H)?")
    print("=" * 100)

    for label, builder, s in cases:
        sigma0 = s.real
        print(f"\n--- {label}   s={s} ---")
        print(f"{'n':>6} {'||A||':>10} {'Schur n^((1-s0)/2)':>20} {'ratio':>10}")
        ratios = []
        for n in n_list:
            A = builder(n, s)
            smax = top_sv(A)
            schur_pred = n ** ((1 - sigma0) / 2)
            ratio = smax / schur_pred
            ratios.append(ratio)
            print(f"{n:6d} {smax:10.4f} {schur_pred:20.4f} {ratio:10.4f}")

        # Plausibility criterion: ratio at n_max is strictly below ratio at n_min
        # (i.e. the norm is NOT tracking the full Schur power law -- it is growing
        # more slowly), and the trend is monotone non-increasing over the last
        # three points (no re-acceleration back toward the power law).
        ok_decreasing = ratios[-1] < ratios[0]
        tail = ratios[-3:]
        ok_tail_monotone = all(tail[i] >= tail[i + 1] - 1e-9 for i in range(len(tail) - 1))
        ok = ok_decreasing and ok_tail_monotone
        all_pass = all_pass and ok
        status = "PASS" if ok else "FAIL"
        print(f"  [{status}] ratio(n_min)={ratios[0]:.4f} -> ratio(n_max)={ratios[-1]:.4f} "
              f"(strictly decreasing={ok_decreasing}, tail monotone={ok_tail_monotone})")

    print("\n" + "=" * 100)
    print(f"OVERALL: {'PASS' if all_pass else 'FAIL'}")
    print("This is a PLAUSIBILITY check only -- it does not independently prove")
    print("Hilberdink's cited theorem, only that the data does not contradict it")
    print("and is inconsistent with the norm actually saturating the Schur power law.")
    print("=" * 100)
    return 0 if all_pass else 1


if __name__ == "__main__":
    raise SystemExit(main())
