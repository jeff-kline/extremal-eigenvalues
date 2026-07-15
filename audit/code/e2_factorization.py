"""
Independent check of the combinatorial / arithmetic-function claims behind E2:

  (F-A)  A(j) = number of ordered factorizations of j into factors >= 2,
         verified by (i) brute-force enumeration for small j and
         (ii) the T(j,k) recursion; plus A(2^t) = 2^(t-1) and the
         signature-invariance sample A(12)=A(18)=A(50)=8.

  (F-mu) mu^{*i} = Dirichlet coefficients of zeta(s)^{-i}, built by repeated
         Dirichlet convolution.  Sanity: mu^{*i}(p) = -i on primes.

  (F-W)  Necessity witness (Corollary 3):  the lambda^2-coefficient of W_j at
         a primorial P_r = p_1...p_r equals (mu^{*3}-mu^{*2})(P_r) = (-3)^r-(-2)^r,
         |.| = 3^r - 2^r, EXACTLY, for r = 1..several.
         Also the closed form W_{2^t}(lambda) = lambda^(t-1)/(lambda-1)^t, whose
         lambda^2-coefficient (mu^{*3}-mu^{*2})(2^t) is O(1) (=3-2=1 only at t=2),
         showing powers of two are NOT a witness.

All exact integer arithmetic (Python ints), deterministic.
"""

from functools import lru_cache

# ---------- brute force ordered factorizations ----------

@lru_cache(maxsize=None)
def ordered_factorizations(j):
    """Return list of tuples: ordered factorizations of j into factors >= 2.
    ordered_factorizations(1) = [()]."""
    if j == 1:
        return [()]
    out = []
    for d in range(2, j + 1):
        if j % d == 0:
            for rest in ordered_factorizations(j // d):
                out.append((d,) + rest)
    return out

def A_brute(j):
    return len(ordered_factorizations(j))

# ---------- T(j,k) recursion and A via recursion ----------

def divisors_ge2(j):
    return [d for d in range(2, j + 1) if j % d == 0]

@lru_cache(maxsize=None)
def T(j, k):
    """number of ordered factorizations of j into exactly k factors, each >= 2."""
    if k == 0:
        return 1 if j == 1 else 0
    if j == 1:
        return 0
    tot = 0
    for d in divisors_ge2(j):
        tot += T(j // d, k - 1)
    return tot

def A_rec(j):
    if j == 1:
        return 1
    kmax = 0
    x = j
    while x > 1:
        x //= 2
        kmax += 1
    return sum(T(j, k) for k in range(1, kmax + 1))

# ---------- mu^{*i} via Dirichlet convolution ----------

def dirichlet_convolve(f, g, N):
    """(f*g)(n) = sum_{d|n} f(d) g(n/d), for n=1..N. f,g are dicts or lists index 1..N."""
    h = [0] * (N + 1)
    for d in range(1, N + 1):
        fd = f[d]
        if fd == 0:
            continue
        for e in range(1, N // d + 1):
            h[d * e] += fd * g[e]
    return h

def mobius_upto(N):
    mu = [0] * (N + 1)
    mu[1] = 1
    is_comp = [False] * (N + 1)
    primes = []
    for i in range(2, N + 1):
        if not is_comp[i]:
            primes.append(i)
            mu[i] = -1
        for p in primes:
            if i * p > N:
                break
            is_comp[i * p] = True
            if i % p == 0:
                mu[i * p] = 0
                break
            else:
                mu[i * p] = -mu[i]
    return mu

def mu_star(imax, N):
    """Return list muS[i] for i=0..imax, each a list index 1..N.
    muS[0]=delta, muS[1]=mu, muS[i+1]=muS[i]*mu (Dirichlet)."""
    mu = mobius_upto(N)
    delta = [0] * (N + 1)
    delta[1] = 1
    muS = [delta, mu[:]]
    for i in range(2, imax + 1):
        muS.append(dirichlet_convolve(muS[-1], mu, N))
    return muS

def primes_upto(N):
    sieve = [True] * (N + 1)
    sieve[0] = sieve[1] = False
    for i in range(2, int(N**0.5) + 1):
        if sieve[i]:
            for k in range(i * i, N + 1, i):
                sieve[k] = False
    return [i for i in range(2, N + 1) if sieve[i]]

# ---------- run checks ----------

def main():
    results = []
    def rec(name, ok, detail):
        results.append((name, ok, detail))
        print(f"[{'PASS' if ok else 'FAIL'}] {name}: {detail}")

    # (F-A1) brute vs recursion for j=1..200
    mism = [j for j in range(1, 201) if A_brute(j) != A_rec(j)]
    rec("F-A1 A_brute==A_rec (j<=200)", len(mism) == 0,
        f"mismatches={mism}")

    # (F-A2) A(2^t) = 2^(t-1), t=1..15
    bad = [t for t in range(1, 16) if A_rec(2**t) != 2**(t - 1)]
    rec("F-A2 A(2^t)=2^(t-1) t=1..15", len(bad) == 0,
        f"A(2^t)={[A_rec(2**t) for t in range(1,16)]}, bad_t={bad}")

    # (F-A3) signature invariance sample: A(12)=A(18)=A(50)=8 and T-rows equal
    vals = (A_rec(12), A_rec(18), A_rec(50))
    Trow = lambda j: tuple(T(j, k) for k in range(0, 5))
    ok_sig = vals == (8, 8, 8) and Trow(12) == Trow(18) == Trow(50)
    rec("F-A3 A(12)=A(18)=A(50)=8, T-rows equal", ok_sig,
        f"A=(12,18,50)->{vals}, Trow12={Trow(12)}, Trow18={Trow(18)}, Trow50={Trow(50)}")

    # (F-mu1) mu^{*i}(p) = -i on primes p (i=1..4)
    N = 200000
    imax = 4
    muS = mu_star(imax, N)
    ps = primes_upto(200)
    bad_mu = []
    for i in range(1, imax + 1):
        for p in ps:
            if muS[i][p] != -i:
                bad_mu.append((i, p, muS[i][p]))
    rec("F-mu1 mu^{*i}(p) = -i on primes", len(bad_mu) == 0,
        f"num_bad={len(bad_mu)}; e.g. {bad_mu[:3]}")

    # (F-mu2) multiplicativity check: mu^{*i} multiplicative => mu^{*i}(P_r)=(-i)^r
    primes_list = primes_upto(100)
    def primorial(r):
        P = 1
        for k in range(r):
            P *= primes_list[k]
        return P
    # largest r with P_r <= N
    rmax = 0
    while primorial(rmax + 1) <= N:
        rmax += 1
    bad_prim = []
    for i in range(1, imax + 1):
        for r in range(1, rmax + 1):
            if muS[i][primorial(r)] != (-i) ** r:
                bad_prim.append((i, r))
    rec("F-mu2 mu^{*i}(P_r)=(-i)^r", len(bad_prim) == 0,
        f"rmax={rmax}, P_rmax={primorial(rmax)}, num_bad={len(bad_prim)}")

    # (F-W1) THE WITNESS: (mu^{*3}-mu^{*2})(P_r) = (-3)^r-(-2)^r, |.| = 3^r-2^r
    witness_rows = []
    bad_w = []
    for r in range(1, rmax + 1):
        Pr = primorial(r)
        coeff = muS[3][Pr] - muS[2][Pr]      # lambda^2 coeff of W_{P_r}
        expected = (-3) ** r - (-2) ** r
        absval = 3 ** r - 2 ** r
        witness_rows.append((r, Pr, coeff, expected, abs(coeff), absval))
        if coeff != expected or abs(coeff) != absval:
            bad_w.append(r)
    rec("F-W1 (mu^{*3}-mu^{*2})(P_r)=(-3)^r-(-2)^r", len(bad_w) == 0,
        "; ".join(f"r={r}:P={Pr},coeff={c},|.|={ac}(=3^r-2^r={av})"
                  for (r, Pr, c, e, ac, av) in witness_rows[:7]))

    # report the |R|/lambda^2 predicted values quoted in the doc: 19,211,2059 at P3,P5,P7
    quoted = {3: 19, 5: 211, 7: 2059}
    ql = []
    for r, want in quoted.items():
        got = 3 ** r - 2 ** r
        ql.append((r, got, want, got == want))
    ok_q = all(g == w for (_, g, w, _) in [(r, 3**r-2**r, want, None) for r, want in quoted.items()])
    rec("F-W2 doc quotes 3^r-2^r = 19,211,2059 at r=3,5,7",
        all(3**r-2**r == want for r, want in quoted.items()),
        f"{[(r, 3**r-2**r) for r in (3,5,7)]}")

    # (F-W3) powers of two are NOT a witness:
    # lambda^2 coeff (mu^{*3}-mu^{*2})(2^t) stays bounded (=C(3,t)-C(2,t), i.e.
    # 0 for t>=4), unlike 3^r-2^r which explodes.  binom(3,t)-binom(2,t):
    from math import comb
    two_coeffs = [(t, muS[3][2**t] - muS[2][2**t]) for t in range(1, 12)]
    ok_two = (all(c == (-1) ** t * (comb(3, t) - comb(2, t)) for (t, c) in two_coeffs)
              and max(abs(c) for (t, c) in two_coeffs) <= 2)
    rec("F-W3 (mu^{*3}-mu^{*2})(2^t)=(-1)^t(C(3,t)-C(2,t)) bounded (max|.|=2)", ok_two,
        f"{two_coeffs}, max|.|={max(abs(c) for _,c in two_coeffs)}")

    # (F-W4) closed form W_{2^t}(lambda) = lambda^(t-1)/(lambda-1)^t:
    # verify T(2^t,k)=C(t-1,k-1) and W_{2^t}(lam) matches closed form numerically.
    lam = -0.017                       # a representative small real lambda
    bad_cf = []
    for t in range(1, 12):
        # W via T-recursion
        Wt = sum(T(2**t, k) * (lam - 1) ** (-k) for k in range(1, t + 1))
        cf = lam ** (t - 1) / (lam - 1) ** t
        # T(2^t,k) == C(t-1,k-1)
        okT = all(T(2**t, k) == comb(t - 1, k - 1) for k in range(1, t + 1))
        if abs(Wt - cf) > 1e-12 * (1 + abs(cf)) or not okT:
            bad_cf.append((t, Wt, cf, okT))
    rec("F-W4 W_{2^t}(lam)=lam^(t-1)/(lam-1)^t & T(2^t,k)=C(t-1,k-1)",
        len(bad_cf) == 0, f"lam={lam}, max t=11, num_bad={len(bad_cf)}; {bad_cf[:2]}")

    # (F-P) pair lemma (Lemma P): for squarefree n>=2, max(|m(n)|,|m(n-1)|)>=1/(2n).
    #   independent min over squarefree n<=2e5 of 2n*max(|m(n)|,|m(n-1)|).
    NP = 200000
    mu = mobius_upto(NP)
    # m(n) = sum_{k<=n} mu(k)/k  (running)
    mrun = [0.0] * (NP + 1)
    acc = 0.0
    for k in range(1, NP + 1):
        acc += mu[k] / k
        mrun[k] = acc
    best = None
    arg = None
    viol = 0
    for n in range(2, NP + 1):
        if mu[n] == 0:            # squarefree only
            continue
        val = 2 * n * max(abs(mrun[n]), abs(mrun[n - 1]))
        if val < 1.0 - 1e-9:
            viol += 1
        if best is None or val < best:
            best, arg = val, n
    rec("F-P pair lemma min 2n*max(|m(n)|,|m(n-1)|) over sqfree n<=2e5 >=1",
        viol == 0 and best >= 1.0 - 1e-9,
        f"min={best:.6f} at n={arg}, violations={viol}")

    print("\nALL PASS" if all(ok for _, ok, _ in results)
          else "\nSOME FAILED")
    return all(ok for _, ok, _ in results)

if __name__ == "__main__":
    import sys
    sys.exit(0 if main() else 1)
