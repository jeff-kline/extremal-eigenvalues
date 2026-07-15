"""
Independent check (E7 audit) — the ||w||^2 boundary-bracket estimate used
in the proof of Lemma E7.2(c):

    |m_s(n)-1|^2 - |m_s(n)|^2  =  1 - 2 Re(m_s(n))  =  O(n^{1-sigma0})

(this bracket is the "boundary" term split off from ||w||^2 =
 (1-2 Re m_s(n)) + sum_{j=1}^n |m_s(floor(n/j))|^2, and the claim needed
 for Lemma E7.2(c) is only that it is o(n), which O(n^{1-sigma0}) gives
 for every sigma0 > 0; here we check the O(n^{1-sigma0}) bound itself).

We check this directly at genuinely complex s (Im s != 0) across five
decades of n, for several sigma0 spanning the claimed range (0.6 up to
1.0), and confirm the ratio |bracket(n)| / n^{1-sigma0} stays bounded
(does not grow) as n grows -- i.e. no violation of the claimed O-bound,
and in particular the bracket is o(n) since n^{1-sigma0} = o(n) for all
sigma0 > 0.

Self-contained: only numpy + stdlib. Deterministic.
"""
import numpy as np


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


def main():
    N = 400_000
    mu = linear_sieve_mobius(N)
    k = np.arange(1, N + 1)

    s_list = [1.0 + 0j, 0.7 + 3j, 1 + 2j, 0.85 + 0.5j, 0.6 + 1.0j]
    n_list = [1000, 5000, 25000, 100000, 400000]

    CAP = 5.0          # |bracket|/n^{1-sigma0} must never exceed this
    GROWTH_CAP = 3.0    # ratio at n_max must not exceed GROWTH_CAP * ratio at n_min
                        # (i.e. no unbounded growth as n -> infinity)

    all_pass = True
    print("=" * 100)
    print("E7 independent check: ||w||^2 boundary bracket  1-2Re(m_s(n)) = O(n^(1-sigma0))")
    print("=" * 100)

    for s in s_list:
        sigma0 = s.real
        terms = mu[1:].astype(np.complex128) * (k.astype(np.complex128) ** (-s))
        cum = np.cumsum(terms)

        print(f"\n--- s = {s}   sigma0 = {sigma0} ---")
        print(f"{'n':>8} {'bracket=1-2Re(m_s(n))':>22} {'n^(1-sigma0)':>14} {'ratio':>12}")

        ratios = []
        for n in n_list:
            val = 1 - 2 * cum[n - 1].real
            bound = n ** (1 - sigma0)
            ratio = abs(val) / bound
            ratios.append(ratio)
            print(f"{n:8d} {val:22.4e} {bound:14.4e} {ratio:12.4e}")

        ok_cap = max(ratios) < CAP
        ok_growth = ratios[-1] < GROWTH_CAP * ratios[0]
        ok = ok_cap and ok_growth
        all_pass = all_pass and ok
        status = "PASS" if ok else "FAIL"
        print(f"  [{status}] max ratio={max(ratios):.4e} (<{CAP}), "
              f"ratio(n_max)/ratio(n_min)={ratios[-1]/ratios[0]:.4e} (<{GROWTH_CAP}, i.e. bounded not growing)")

    print("\n" + "=" * 100)
    print(f"OVERALL: {'PASS' if all_pass else 'FAIL'}")
    print("=" * 100)
    return 0 if all_pass else 1


if __name__ == "__main__":
    raise SystemExit(main())
