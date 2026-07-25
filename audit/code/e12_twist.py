"""e12_twist.py -- INDEPENDENT adversarial check of proofs/E12-liouville-twist-obstruction.md
(paper section \\label{sec:obstruction}) and of code/probe10.py's claims.

Nothing is imported from code/; every arithmetic object (mu, Omega, Liouville
lambda, prime-exponent table, Steinhaus twists, divisor matrices, m_s, K_s) is
rebuilt here from a smallest-prime-factor sieve, which is a different sieve from
the one probe10 uses.  Paper/proof-note numbers are hardcoded as PAPER_* and
compared against what this script computes.

Checks (each prints a residual and an explicit threshold):

  A1  Lemma E12.1 (twist invariance), entrywise, for an ADVERSARIAL h
      (random complex, h(1) = 0, so A(h) is not even unit triangular) and a
      Haar-random Steinhaus psi.                          [positive]
  A2  NEGATIVE CONTROLS for E12.1: (a) psi unimodular and MULTIPLICATIVE but
      not completely multiplicative (psi(4) != psi(2)^2); (b) psi unimodular
      and not multiplicative at all.  The identity must FAIL by O(1).  Also
      the sharpness statement: with h == 1 the entrywise identity holds iff
      psi(i) = psi(j)psi(i/j) for all j | i, i.e. iff psi is completely
      multiplicative -- so complete multiplicativity is necessary, not just
      sufficient.
  A3  Theorem E12.2: sv(A(mu f_s)) = sv(A(mu^2 f_{Re s})) at real s (must be
      BIT-EXACT, conjugator +/-1), at complex s, and at Re s <= 0.
  A4  NEGATIVE CONTROL for E12.2: a unimodular MULTIPLICATIVE f with
      f(2) = 1, f(4) = -1 has sv(A(f)) != sv(A(|f|)).  So "singular values see
      only |f|" is false in general and E12.2 really uses mu * lambda_L = mu^2.
  A5  Corollary E12.3 reciprocity, including at Re s = 0 and Re s < 0 (the
      stated hypothesis sigma0 > 0 is unnecessary).
  A6  Determinant test (dagger): sum_j log sigma_j(Abar(f_s conj psi))
      = log |sum_{k<=n} mu(k) conj(psi)(k) k^{-s}| (slogdet + sum of logs, no
      naive products), sum_j log sigma_j(A) = 0, and the sigma_min spread.
  A7  K_1 decomposition 1/2 + 1/24 + tail, with the truncation error bounded by
      recomputing at 10x the cutoff.
  A8  Calibration table, with zeta(2s0+1)/zeta(4s0+2) evaluated by mpmath
      (independent of the Euler-product sum), vs the paper's table.
  A9  Proposition E12.5, E||w||^2 = tr(A(g)^*A(g)) - 1, by Monte Carlo against
      the MC standard error; w built as A(f)^{-T} v by a numpy solve (so the
      j = 1 correction |m(n)-1|^2 - |m(n)|^2 is checked, not assumed), and also
      at sigma0 < 0 (the stated hypothesis sigma0 > 0 is unnecessary).
  A10 Corollary E12.6 at sigma0 = 0.3 < 1/2: the exact finite-cutoff Haar
      identity E[K_T] = sum_{a<=T} mu^2(a) a^{-2s0} (1/a - 1/(T+1)) by MC, and
      the limit value zeta(2s0+1)/zeta(4s0+2).  The hypothesis sigma0 > 1/2 of
      E12.6 is unnecessary; only E12.7 needs it.
  A11 Proposition E12.7: the vertical average (1/T) int_0^T K_{s0+i tau} d tau
      against the Haar mean of the same truncation, and how large T must be.
  A12 Proposition E12.8: the floor, over Haar samples and under direct
      numerical minimisation of K over prime phases; plus a tau-scan asking
      whether tau = 0 is beaten (the note lists that as open).

Run: ~/.venvs/claude/bin/python audit/code/e12_twist.py
"""
import numpy as np

try:
    from mpmath import mp, zeta as mp_zeta
    mp.dps = 30
    HAVE_MP = True
except Exception:                                    # pragma: no cover
    HAVE_MP = False

from scipy.optimize import minimize

SEED = 424242
rng = np.random.default_rng(SEED)

# ---- thresholds ---------------------------------------------------------
TOL_ENTRY = 1e-13      # entrywise identity, absolute
TOL_SV = 1e-12         # singular-value lists, relative
TOL_LOGDET = 1e-9      # log-determinant identities, absolute
NEG_MIN = 1e-2         # negative controls must fail by at least this much
MC_SIGMA = 3.0         # Monte Carlo deviation allowed, in standard errors
TOL_PAPER = 1e-5       # agreement with the paper's 6-decimal table entries

# ---- paper / proof-note numbers, transcribed --------------------------
PAPER_TABLE = {         # sigma0 -> (floor, K(tau=0), Haar mean, ratio)
    1.00: (0.541667, 0.546014, 1.181565, 0.068),
    0.75: (0.527391, 0.543694, 1.293713, 0.055),
    0.60: (0.519295, 0.572877, 1.407126, 0.080),
}
PAPER_K1_TAIL = 0.004347        # "K_1 = 1/2 + 1/24 + 0.004347..."
PAPER_K1_TAIL_PCT = 0.80        # "terms t >= 3 contributing 0.80% of K_1"
PAPER_SMIN_SPREAD = 3.3         # "sigma_min moves by a factor 3.3"
PAPER_PROBE_SPREAD = 3.327      # probe10 C5 printed value
PAPER_PROBE_K1 = 0.546013514    # probe10 C6 printed value
PAPER_PROBE_TAIL = 0.004346847
PAPER_PROBE_PCT = 0.796

results = []            # (label, residual, threshold, ok, note)


def report(label, residual, threshold, ok, note=""):
    results.append((label, residual, threshold, bool(ok), note))
    mark = "ok " if ok else "FAIL"
    print(f"  [{mark}] {label:<58s} res={residual:< 12.4e} thr={threshold:< 10.2e} {note}")


def head(title):
    print("\n" + title)
    print("-" * len(title))


# =======================================================================
# independent arithmetic: smallest-prime-factor sieve
# =======================================================================
def spf_sieve(limit):
    spf = np.zeros(limit + 1, dtype=np.int64)
    for i in range(2, limit + 1):
        if spf[i] == 0:
            spf[i::i] = np.where(spf[i::i] == 0, i, spf[i::i])
    return spf


def factor_tables(limit):
    """mu, Omega (with multiplicity), omega (distinct), primes, via spf."""
    spf = spf_sieve(limit)
    mu = np.ones(limit + 1, dtype=np.int64)
    Om = np.zeros(limit + 1, dtype=np.int64)
    om = np.zeros(limit + 1, dtype=np.int64)
    mu[0] = 0
    for k in range(2, limit + 1):
        p, m, e = spf[k], k, 0
        while m % p == 0:
            m //= p
            e += 1
        Om[k] = e + Om[m]
        om[k] = 1 + om[m]
        mu[k] = 0 if e >= 2 else -mu[m]
    primes = [p for p in range(2, limit + 1) if spf[p] == p]
    return mu, Om, om, primes, spf


def exponent_table(limit, primes, spf):
    """v_p(k) for p in primes, k = 1..limit."""
    E = np.zeros((len(primes), limit + 1), dtype=np.int64)
    pidx = {p: i for i, p in enumerate(primes)}
    for k in range(2, limit + 1):
        m = k
        while m > 1:
            p = spf[m]
            e = 0
            while m % p == 0:
                m //= p
                e += 1
            E[pidx[p], k] = e
    return E


def big_mobius(limit):
    """mu on 1..limit, vectorised (for large cutoffs)."""
    mu = np.ones(limit + 1, dtype=np.int8)
    mu[0] = 0
    is_c = np.zeros(limit + 1, dtype=bool)
    for p in range(2, limit + 1):
        if not is_c[p]:
            is_c[p::p] = True
            mu[p::p] = -mu[p::p]
            if p * p <= limit:
                mu[p * p::p * p] = 0
    return mu


NMAX = 144
MU, OM, OMEGA, PRIMES, SPF = factor_tables(NMAX)
LAM = np.where(OM % 2 == 0, 1, -1).astype(float)     # Liouville lambda
LAM[0] = 0.0
EXPO = exponent_table(NMAX, PRIMES, SPF)
KVEC = np.arange(NMAX + 1, dtype=float)
KVEC[0] = 1.0


def sanity():
    head("A0  independent sieve sanity (mu, Omega, lambda_L, mu*lambda_L = mu^2)")
    ok = (MU[1] == 1 and MU[2] == -1 and MU[4] == 0 and MU[6] == 1
          and MU[30] == -1 and MU[12] == 0 and MU[105] == -1)
    ok &= (OM[8] == 3 and OM[12] == 3 and OM[1] == 0 and OM[97] == 1)
    ok &= (LAM[8] == -1 and LAM[12] == -1 and LAM[1] == 1)
    ok &= PRIMES[:6] == [2, 3, 5, 7, 11, 13]
    # the two identities (*) of the note
    r1 = float(np.max(np.abs(MU[1:] * LAM[1:] - MU[1:] ** 2)))
    r2 = float(np.max(np.abs(MU[1:] ** 2 * LAM[1:] - MU[1:])))
    report("known values of mu, Omega, lambda_L, primes", 0.0 if ok else 1.0, 0.5, ok)
    report("mu*lambda_L = mu^2  (identity (*) left)", r1, 0.0, r1 == 0.0)
    report("mu^2*lambda_L = mu  (identity (*) right)", r2, 0.0, r2 == 0.0)


# =======================================================================
# divisor matrices
# =======================================================================
def A(h, n):
    """A(h)_n, entry (i,j) = h(i/j) if j | i else 0.  h indexed from 0, h[1..n] used."""
    M = np.zeros((n, n), dtype=complex)
    for j in range(1, n + 1):
        i = j
        while i <= n:
            M[i - 1, j - 1] = h[i // j]
            i += j
    return M


def sv(M):
    return np.linalg.svd(M, compute_uv=False)


def relsv(a, b):
    return float(np.max(np.abs(a - b)) / np.max(np.abs(a)))


def steinhaus(n, gen):
    """Haar-random psi in G, built from independent uniform prime phases."""
    th = gen.uniform(0, 2 * np.pi, size=len(PRIMES))
    psi = np.concatenate(([0.0 + 0j],
                          np.exp(1j * (th @ EXPO[:, 1:n + 1].astype(float)))))
    return psi, th


def psi_from_phases(th, n):
    return np.concatenate(([0.0 + 0j], np.exp(1j * (th @ EXPO[:, 1:n + 1]))))


# =======================================================================
# A1 / A2  Lemma E12.1 and its negative controls
# =======================================================================
def check_lemma():
    head("A1  Lemma E12.1  A(h conj psi)_n = D_n(psi)* A(h)_n D_n(psi)   [positive]")
    n = 96
    psi, th = steinhaus(n, rng)
    r_uni = float(np.max(np.abs(np.abs(psi[1:]) - 1.0)))
    r_cm = max(abs(psi[a] * psi[b] - psi[a * b])
               for a in range(1, n + 1) for b in range(1, n // a + 1))
    report("psi unimodular", r_uni, TOL_ENTRY, r_uni < TOL_ENTRY)
    report("psi completely multiplicative", r_cm, TOL_ENTRY, r_cm < TOL_ENTRY)

    D = np.diag(psi[1:n + 1])
    # adversarial h: random complex, h(1) = 0 (A(h) not unit triangular),
    # h supported only on even arguments for a second case.
    h1 = (rng.standard_normal(n + 1) + 1j * rng.standard_normal(n + 1))
    h1[1] = 0.0
    h2 = h1.copy()
    h2[1::2] = 0.0                                   # odd support killed
    for lbl, h in [("h random complex with h(1)=0", h1),
                   ("h supported on even arguments only", h2),
                   ("h = mu * k^{-3/4}", MU[:n + 1] * KVEC[:n + 1] ** -0.75)]:
        r = float(np.max(np.abs(A(h * np.conj(psi[:n + 1]), n)
                                - D.conj().T @ A(h, n) @ D)))
        report(f"entrywise identity, {lbl}", r, TOL_ENTRY, r < TOL_ENTRY)

    head("A2  NEGATIVE CONTROLS for Lemma E12.1 (identity must FAIL)")
    h = MU[:n + 1] * KVEC[:n + 1] ** -0.75
    # (a) unimodular, multiplicative (coprime), but NOT completely multiplicative
    psi_mult = np.ones(n + 1, dtype=complex)
    for k in range(2, n + 1):
        z = 1.0 + 0j
        m = k
        while m > 1:
            p = SPF[m]
            e = 0
            while m % p == 0:
                m //= p
                e += 1
            # phase depends on the exponent nonlinearly => multiplicative only
            z *= np.exp(1j * float(th[PRIMES.index(p)]) * (e ** 1.5))
        psi_mult[k] = z
    r_mult_cm = max(abs(psi_mult[a] * psi_mult[b] - psi_mult[a * b])
                    for a in range(1, n + 1) for b in range(1, n // a + 1))
    r_mult_cop = max(abs(psi_mult[a] * psi_mult[b] - psi_mult[a * b])
                     for a in range(1, n + 1) for b in range(1, n // a + 1)
                     if np.gcd(a, b) == 1)
    Dm = np.diag(psi_mult[1:n + 1])
    r_a = float(np.max(np.abs(A(h * np.conj(psi_mult[:n + 1]), n)
                              - Dm.conj().T @ A(h, n) @ Dm)))
    report("control (a) psi IS multiplicative on coprimes", r_mult_cop, TOL_ENTRY,
           r_mult_cop < TOL_ENTRY)
    report("control (a) psi NOT completely multiplicative", r_mult_cm, NEG_MIN,
           r_mult_cm > NEG_MIN, "(must be large)")
    report("control (a) entrywise identity FAILS", r_a, NEG_MIN, r_a > NEG_MIN,
           "(must be large)")
    # ... but at h = mu f_s the SINGULAR VALUES still coincide, because h is
    # supported on squarefree k, where v_p(k) in {0,1} and psi_mult agrees with
    # the completely multiplicative psi.  FINDING: for E12.2's h the effective
    # hypothesis is only multiplicativity on coprime squarefree arguments.
    sva = relsv(sv(A(h * np.conj(psi_mult[:n + 1]), n)), sv(A(h, n)))
    report("control (a) INFO: sv coincide anyway (h lives on squarefree k)",
           sva, TOL_SV, sva < TOL_SV, "(hypothesis of E12.1 is stronger than needed)")
    r_supp = float(np.max(np.abs((h * np.conj(psi_mult[:n + 1]))
                                 - (h * np.conj(psi[:n + 1])))))
    report("control (a) INFO: h conj psi_mult == h conj psi as symbols", r_supp,
           TOL_ENTRY, r_supp < TOL_ENTRY)

    # (a2) a twist that is NOT multiplicative on coprime squarefree arguments:
    # psi2 = psi except for a phase flip at k = 6.  Now the singular values must
    # move, even though psi2 is still unimodular.
    psi2 = psi.copy()
    psi2[6] *= np.exp(1j * 1.1)
    r_cm2 = max(abs(psi2[a] * psi2[b] - psi2[a * b])
                for a in range(1, n + 1) for b in range(1, n // a + 1)
                if np.gcd(a, b) == 1)
    D2 = np.diag(psi2[1:n + 1])
    r_a2 = float(np.max(np.abs(A(h * np.conj(psi2[:n + 1]), n)
                               - D2.conj().T @ A(h, n) @ D2)))
    sva2 = relsv(sv(A(h * np.conj(psi2[:n + 1]), n)), sv(A(h, n)))
    report("control (a2) psi2 NOT multiplicative on coprime squarefree", r_cm2,
           NEG_MIN, r_cm2 > NEG_MIN, "(must be large)")
    report("control (a2) entrywise identity FAILS", r_a2, NEG_MIN, r_a2 > NEG_MIN,
           "(must be large)")
    report("control (a2) singular values DIFFER", sva2, 1e-8, sva2 > 1e-8,
           "(must be large)")

    # (b) unimodular, not multiplicative at all
    psi_rand = np.exp(1j * rng.uniform(0, 2 * np.pi, size=n + 1))
    psi_rand[1] = 1.0
    Dr = np.diag(psi_rand[1:n + 1])
    r_b = float(np.max(np.abs(A(h * np.conj(psi_rand[:n + 1]), n)
                              - Dr.conj().T @ A(h, n) @ Dr)))
    svb = relsv(sv(A(h * np.conj(psi_rand[:n + 1]), n)), sv(A(h, n)))
    report("control (b) random unimodular psi: identity FAILS", r_b, NEG_MIN,
           r_b > NEG_MIN, "(must be large)")
    report("control (b) random unimodular psi: sv DIFFER", svb, NEG_MIN,
           svb > NEG_MIN, "(must be large)")

    # (c) sharpness: with h == 1 the identity holds at (i,j) iff
    #     psi(i) = psi(j) psi(i/j).  Necessity of complete multiplicativity.
    one = np.ones(n + 1, dtype=complex)
    worst = 0.0
    for lbl, p_ in [("Steinhaus (c.m.)", psi[:n + 1]), ("non-c.m.", psi_mult[:n + 1])]:
        Dx = np.diag(p_[1:n + 1])
        r = float(np.max(np.abs(A(one * np.conj(p_), n) - Dx.conj().T @ A(one, n) @ Dx)))
        if lbl.startswith("Ste"):
            report("sharpness: h==1, c.m. psi -> identity holds", r, TOL_ENTRY,
                   r < TOL_ENTRY)
        else:
            worst = r
            report("sharpness: h==1, non-c.m. psi -> identity fails", r, NEG_MIN,
                   r > NEG_MIN, "(so c.m. is necessary)")
    return worst


# =======================================================================
# A3 / A4  Theorem E12.2 and its negative control
# =======================================================================
def check_theorem():
    head("A3  Theorem E12.2  sv(A(mu f_s)) = sv(A(mu^2 f_{Re s}))")
    n = 120
    ks = KVEC[:n + 1]
    mu = MU[:n + 1].astype(float)
    # real s: conjugator is diag(lambda_L) = +/-1
    for s0 in (1.0, 0.75, 0.5, 0.25):
        a = sv(A(mu * ks ** (-s0), n))
        b = sv(A(mu ** 2 * ks ** (-s0), n))
        r = relsv(a, b)
        report(f"real s, sigma0={s0}: sv equality", r, 1e-14, r < 1e-14)
    # complex s, including Re s <= 0 (the theorem says "every s")
    for s in (0.75 + 3.5j, 1.0 + 0.3j, 0.6 + 12.0j, 0.0 + 2.0j, -0.5 + 1.0j):
        a = sv(A(mu * ks ** (-s), n))
        b = sv(A(mu ** 2 * ks ** (-s.real), n))
        r = relsv(a, b)
        report(f"complex s = {s}: sv equality", r, TOL_SV, r < TOL_SV)
    # the entrywise similarity itself, at complex s
    s = 0.75 + 3.5j
    psi = LAM[:n + 1] * ks ** (1j * s.imag)
    D = np.diag(psi[1:n + 1])
    r = float(np.max(np.abs(A(mu * ks ** (-s), n)
                            - D.conj().T @ A(mu ** 2 * ks ** (-s.real), n) @ D)))
    report("similarity A(mu f_s) = D* A(mu^2 f_s0) D entrywise", r, TOL_ENTRY,
           r < TOL_ENTRY)

    head("A3b REFUTATION of Remark E12.2a / paper rem:bitexact ('must be bit-exact')")
    print("       the two matrices are exact entrywise sign flips, yet LAPACK gesdd")
    print("       is NOT exactly sign-equivariant.  scan of the relative sv residual:")
    print("       n        s0=1   s0=0.75    s0=0.5   s0=0.25")
    nonzero, tot, worst_case = 0, 0, None
    for nn in (40, 60, 80, 100, 120, 140, 160, 180, 200, 220, 240, 260, 300):
        mu_n, Om_n, _, _, _ = factor_tables(nn)
        kn = np.arange(nn + 1, dtype=float)
        kn[0] = 1.0
        row = []
        for s0 in (1.0, 0.75, 0.5, 0.25):
            g = mu_n[:nn + 1].astype(float) * kn ** (-s0)
            g2 = mu_n[:nn + 1].astype(float) ** 2 * kn ** (-s0)
            # the two symbols have identical mantissas, opposite signs where mu<0
            assert np.all(np.abs(g) == np.abs(g2))
            r = relsv(sv(A(g, nn)), sv(A(g2, nn)))
            row.append(r)
            tot += 1
            if r != 0.0:
                nonzero += 1
                if nn == 240:
                    worst_case = (nn, s0, r)
        print(f"       {nn:4d} " + " ".join(f"{r:9.2e}" for r in row))
    print(f"       nonzero residuals: {nonzero} of {tot}")
    if worst_case:
        print(f"       counterexample AT probe10's own n: n={worst_case[0]}, "
              f"sigma0={worst_case[1]}, residual={worst_case[2]:.2e} != 0")
    report("counterexample to 'bit-exact' exists (claim is REFUTED)",
           float(nonzero), 1.0, nonzero >= 1,
           "(ok = a counterexample was found)")

    head("A3c REFUTATION of abstract para 2: 'A(k^{-s})_n is orthogonally "
         "equivalent to the squarefree-indicator one'")
    for s0 in (1.0, 0.75, 0.5):
        M1, M2 = A(ks ** (-s0), n), A(mu ** 2 * ks ** (-s0), n)
        a, b = sv(M1), sv(M2)
        gap = relsv(a, b)
        fro = abs(np.linalg.norm(M1) - np.linalg.norm(M2)) / np.linalg.norm(M2)
        recip = float(np.max(np.abs(a * b[::-1] - 1.0)))
        print(f"       s0={s0}: sigma_max {a[0]:.6f} vs {b[0]:.6f}; "
              f"||.||_F {np.linalg.norm(M1):.6f} vs {np.linalg.norm(M2):.6f}; "
              f"reciprocal-pairing residual {recip:.2e}")
        report(f"s0={s0}: A(f_s0) and A(mu^2 f_s0) are NOT equivalent", gap,
               NEG_MIN, gap > NEG_MIN, "(must be large: abstract is wrong)")
        report(f"s0={s0}: what DOES hold is the reciprocal pairing", recip,
               TOL_SV, recip < TOL_SV)

    head("A4  NEGATIVE CONTROL: 'singular values see only |f|' is FALSE in general")
    # f multiplicative, unimodular, f(2)=1, f(4)=-1: f(p^e)=(-1)^(e+1) at p=2,
    # f(p^e)=1 at odd p.  |f| == 1.
    f = np.ones(n + 1, dtype=complex)
    f[0] = 0.0
    for k in range(2, n + 1):
        e2 = int(EXPO[0, k])
        f[k] = 1.0 if (e2 % 2 == 1 or e2 == 0) else -1.0
    assert f[2] == 1 and f[4] == -1 and f[8] == 1 and f[16] == -1
    r_cm = max(abs(f[a] * f[b] - f[a * b])
               for a in range(1, n + 1) for b in range(1, n // a + 1))
    r_uni = float(np.max(np.abs(np.abs(f[1:]) - 1.0)))
    report("f unimodular with f(2)=1, f(4)=-1", r_uni, TOL_ENTRY, r_uni < TOL_ENTRY)
    report("f NOT completely multiplicative", r_cm, NEG_MIN, r_cm > NEG_MIN,
           "(must be large)")
    for nn in (8, 24, 120):
        a = sv(A(f, nn))
        b = sv(A(np.abs(f), nn))
        gap = relsv(a, b)
        report(f"n={nn}: sv(A(f)) != sv(A(|f|))", gap, NEG_MIN, gap > NEG_MIN,
               "(must be large)")
    # and the Frobenius norms agree (so the *trace* cannot see it, but the
    # full spectrum can) -- shows E12.2b's remark is about |f| only
    nn = 120
    fro_a = float(np.linalg.norm(A(f, nn)))
    fro_b = float(np.linalg.norm(A(np.abs(f), nn)))
    r = abs(fro_a - fro_b) / fro_b
    report("Frobenius norms of A(f), A(|f|) DO agree", r, 1e-13, r < 1e-13,
           "(so the gap is not in tr G)")
    # independent check of Hilberdink's trace formula used in E12.2b / E12.5
    d = np.arange(1, nn + 1, dtype=float)
    for s0 in (1.0, 0.6):
        g = MU[:nn + 1].astype(float) * KVEC[:nn + 1] ** (-s0)
        M = A(g, nn)
        lhs = float(np.real(np.trace(M.conj().T @ M)))
        rhs = float(np.sum(MU[1:nn + 1] ** 2 * d ** (-2 * s0) * np.floor(nn / d)))
        r = abs(lhs - rhs) / rhs
        report(f"trace formula tr(A(g)*A(g)) = sum mu^2 d^-2s0 floor(n/d), s0={s0}",
               r, 1e-13, r < 1e-13)


# =======================================================================
# A5  Corollary E12.3
# =======================================================================
def check_reciprocity():
    head("A5  Corollary E12.3  sigma_j(A(f_s)) sigma_{n+1-j}(A(mu^2 f_{s0})) = 1")
    n = 120
    ks = KVEC[:n + 1]
    mu = MU[:n + 1].astype(float)
    for s in (1.0 + 0j, 0.75 + 0j, 0.5 + 0j, 0.75 + 3.5j,
              0.0 + 2.0j, -0.5 + 1.0j, -1.0 + 0j):
        a = sv(A(ks ** (-s), n))
        b = sv(A(mu ** 2 * ks ** (-s.real), n))
        r = float(np.max(np.abs(a * b[::-1] - 1.0)))
        note = "(sigma0 <= 0: outside the STATED hypothesis)" if s.real <= 0 else ""
        report(f"s = {s}", r, TOL_SV, r < TOL_SV, note)
    # also that A(f_s)^{-1} = A(mu f_s) exactly (used in the proof)
    s = 0.75 + 3.5j
    M = A(ks ** (-s), n)
    r = float(np.max(np.abs(np.linalg.inv(M) - A(mu * ks ** (-s), n))))
    report("A(f_s)^{-1} = A(mu f_s)", r, 1e-11, r < 1e-11)


# =======================================================================
# A6  determinant test (dagger) and the surviving channel
# =======================================================================
def check_determinant():
    head("A6  determinant test (dagger) and the sigma_min spread (paper: 3.3x)")
    n, s0, tau = 240, 0.75, 3.5
    mu_b, Om_b, om_b, primes_b, spf_b = factor_tables(n)
    lam_b = np.where(Om_b % 2 == 0, 1.0, -1.0)
    lam_b[0] = 0.0
    ks = np.arange(n + 1, dtype=float)
    ks[0] = 1.0
    expo_b = exponent_table(n, primes_b, spf_b)
    th = rng.uniform(0, 2 * np.pi, size=len(primes_b))
    psi_st = np.concatenate(([0.0 + 0j], np.exp(1j * (th @ expo_b[:, 1:]))))
    E1 = np.zeros((n, n), dtype=complex)
    E1[0, 1:] = 1.0
    smins = []
    for lbl, tw in [("psi = 1", np.ones(n + 1, dtype=complex)),
                    ("psi(k) = k^{i tau}", ks ** (1j * tau)),
                    ("Steinhaus psi", psi_st),
                    ("psi = lambda_L", lam_b.astype(complex))]:
        sym = ks ** (-s0) * np.conj(tw)
        M = A(sym, n)
        Mb = M + E1
        x, xb = sv(M), sv(Mb)
        smins.append(float(xb[-1]))
        r_unmod = abs(float(np.sum(np.log(x))))
        _, ld = np.linalg.slogdet(Mb)
        pred = float(abs(np.sum(mu_b[1:] * np.conj(tw)[1:] * ks[1:] ** (-s0))))
        r_mod = abs(float(np.sum(np.log(xb))) - ld)
        r_ar = abs(float(np.sum(np.log(xb))) - np.log(pred))
        report(f"{lbl}: sum log sigma_j(A) = 0", r_unmod, TOL_LOGDET,
               r_unmod < TOL_LOGDET)
        report(f"{lbl}: sum log sigma_j(Abar) = log|det Abar|", r_mod, TOL_LOGDET,
               r_mod < TOL_LOGDET)
        report(f"{lbl}: = log|sum mu(k) conj psi(k) k^-s|  (dagger)", r_ar,
               TOL_LOGDET, r_ar < TOL_LOGDET, f"sigma_min={xb[-1]:.4e}")
    spread3 = max(smins[:3]) / min(smins[:3])
    spread4 = max(smins) / min(smins)
    print(f"       sigma_min spread over the paper's 3 twists = {spread3:.3f}x "
          f"(probe10 prints {PAPER_PROBE_SPREAD}x, paper says {PAPER_SMIN_SPREAD}x)")
    print(f"       sigma_min spread including psi = lambda_L   = {spread4:.3f}x")
    report("sigma_min really moves under twisting (>2x)", spread3, 2.0, spread3 > 2.0,
           "(threshold is a floor, not a match)")
    return spread3


# =======================================================================
# A7  K_1 decomposition
# =======================================================================
def K_at(mu_big, T, s0):
    kk = np.arange(1, T + 1, dtype=float)
    m = np.cumsum(mu_big[1:T + 1].astype(float) * kk ** (-s0))
    return float(np.sum(np.abs(m) ** 2 / (kk * (kk + 1)))), m


def check_K1():
    head("A7  K_1 = 1/2 + 1/24 + tail   (paper: tail = 0.004347, 0.80% of K_1)")
    T1, T2 = 200_000, 2_000_000
    mu_big = big_mobius(T2)
    K1, m = K_at(mu_big, T1, 1.0)
    K1b, _ = K_at(mu_big, T2, 1.0)
    trunc = abs(K1b - K1)
    tail = K1 - 0.5 - 1.0 / 24.0
    pct = 100 * tail / K1
    t1 = float(np.abs(m[0]) ** 2 / 2)
    t2 = float(np.abs(m[1]) ** 2 / 6)
    print(f"       K_1(T=2e5) = {K1:.9f}   K_1(T=2e6) = {K1b:.9f}   "
          f"truncation change = {trunc:.2e}")
    print(f"       t=1 term = {t1:.9f} (=1/2)   t=2 term = {t2:.9f} (=1/24)   "
          f"tail = {tail:.9f} = {pct:.3f}% of K_1")
    report("t=1 term equals 1/2", abs(t1 - 0.5), 1e-15, abs(t1 - 0.5) < 1e-15)
    report("t=2 term equals 1/24", abs(t2 - 1 / 24), 1e-15, abs(t2 - 1 / 24) < 1e-15)
    report("K_1 matches probe10's printed 0.546013514", abs(K1 - PAPER_PROBE_K1),
           1e-8, abs(K1 - PAPER_PROBE_K1) < 1e-8)
    report("tail matches probe10's 0.004346847", abs(tail - PAPER_PROBE_TAIL),
           1e-8, abs(tail - PAPER_PROBE_TAIL) < 1e-8)
    report("tail matches paper's 0.004347", abs(tail - PAPER_K1_TAIL), 5e-7,
           abs(tail - PAPER_K1_TAIL) < 5e-7)
    report("tail pct matches paper's 0.80%", abs(pct - PAPER_K1_TAIL_PCT), 5e-3,
           abs(pct - PAPER_K1_TAIL_PCT) < 5e-3)
    report("truncation at 2e5 is harmless", trunc, 1e-9, trunc < 1e-9)
    return mu_big


# =======================================================================
# A8  calibration table
# =======================================================================
def check_calibration(mu_big):
    head("A8  calibration table vs the paper (floor, K(tau=0), Haar mean, ratio)")
    T = 200_000
    kk = np.arange(1, T + 1, dtype=float)
    wt = 1.0 / (kk * (kk + 1))
    mu_sq = (mu_big[1:T + 1].astype(float)) ** 2
    print("       sigma0   floor      K(tau=0)   sum mu^2 a^{-2s-1}  zeta(2s+1)/zeta(4s+2)  ratio")
    for s0, (p_floor, p_K, p_mean, p_ratio) in PAPER_TABLE.items():
        floor = 0.5 + (1.0 - 2.0 ** (-s0)) ** 2 / 6.0
        Ks, _ = K_at(mu_big, T, s0)
        euler = float(np.sum(mu_sq * kk ** (-2 * s0 - 1)))
        if HAVE_MP:
            zz = float(mp_zeta(2 * s0 + 1) / mp_zeta(4 * s0 + 2))
        else:
            zz = float("nan")
        ratio = (Ks - 0.5) / (euler - 0.5)
        print(f"       {s0:5.2f}   {floor:.6f}   {Ks:.6f}   {euler:.6f}"
              f"            {zz:.6f}         {ratio:.4f}")
        report(f"s0={s0}: floor matches paper {p_floor}", abs(floor - p_floor),
               TOL_PAPER, abs(floor - p_floor) < TOL_PAPER)
        report(f"s0={s0}: K(tau=0) matches paper {p_K}", abs(Ks - p_K),
               TOL_PAPER, abs(Ks - p_K) < TOL_PAPER)
        report(f"s0={s0}: Haar mean matches paper {p_mean}", abs(euler - p_mean),
               TOL_PAPER, abs(euler - p_mean) < TOL_PAPER)
        if HAVE_MP:
            report(f"s0={s0}: Euler product = zeta(2s+1)/zeta(4s+2)",
                   abs(euler - zz), 1e-5, abs(euler - zz) < 1e-5)
        report(f"s0={s0}: ratio matches paper {p_ratio}", abs(ratio - p_ratio),
               5e-4, abs(ratio - p_ratio) < 5e-4)
        report(f"s0={s0}: floor < K(tau=0) < Haar mean", 0.0, 0.5,
               floor < Ks < euler)


# =======================================================================
# A9  Proposition E12.5
# =======================================================================
def check_haar_w():
    head("A9  Proposition E12.5  E_G ||w_psi||^2 = tr(A(g_s0)*A(g_s0)) - 1")
    R = 6000
    for n, s0 in [(120, 1.0), (120, 0.75), (60, 0.4), (60, -0.25)]:
        mu_n, Om_n, _, primes_n, spf_n = factor_tables(n)
        expo_n = exponent_table(n, primes_n, spf_n).astype(float)[:, 1:]
        d = np.arange(1, n + 1, dtype=float)
        coef = mu_n[1:].astype(float) * d ** (-s0)
        tr = float(np.sum(mu_n[1:] ** 2 * d ** (-2 * s0) * np.floor(n / d)))
        idx = (n // np.arange(1, n + 1)) - 1
        samp = np.empty(R)
        gen = np.random.default_rng(SEED + n + int(1000 * s0))
        for b in range(0, R, 500):
            nb = min(500, R - b)
            th = gen.uniform(0, 2 * np.pi, size=(nb, len(primes_n)))
            m = np.cumsum(coef[None, :] * np.exp(1j * (th @ expo_n)), axis=1)
            w = m[:, idx].copy()
            w[:, 0] -= 1.0                      # the j = 1 boundary correction
            samp[b:b + nb] = np.sum(np.abs(w) ** 2, axis=1)
        mc, sd = float(samp.mean()), float(samp.std(ddof=1))
        se = sd / np.sqrt(R)
        dev = abs(mc - (tr - 1.0)) / se
        print(f"       n={n:4d} s0={s0:6.2f}: MC {mc:14.5f} +/- {se:.5f}   "
              f"exact tr-1 {tr - 1.0:14.5f}   dev {dev:.2f} s.e.")
        note = "(sigma0 <= 0: outside the STATED hypothesis)" if s0 <= 0 else ""
        report(f"n={n}, s0={s0}: MC within 3 s.e. of tr-1", dev, MC_SIGMA,
               dev < MC_SIGMA, note)

    # the j=1 correction and E m(n) = 1, checked directly
    n, s0 = 60, 0.75
    mu_n, _, _, primes_n, spf_n = factor_tables(n)
    expo_n = exponent_table(n, primes_n, spf_n).astype(float)[:, 1:]
    d = np.arange(1, n + 1, dtype=float)
    ks = np.arange(n + 1, dtype=float)
    ks[0] = 1.0
    gen = np.random.default_rng(SEED + 7)
    worst_w, mns = 0.0, []
    for _ in range(40):
        th = gen.uniform(0, 2 * np.pi, size=len(primes_n))
        psi = np.concatenate(([0.0 + 0j], np.exp(1j * (th @ expo_n))))
        sym = ks ** (-s0) * psi                       # f_s0 * psi
        M = A(sym, n)
        v = np.ones(n)
        v[0] = 0.0
        w_solve = np.linalg.solve(M.T, v)             # w = A^{-T} v  (E7)
        m = np.cumsum(mu_n[1:].astype(float) * d ** (-s0) * psi[1:])
        idx = (n // np.arange(1, n + 1)) - 1
        w_form = m[idx].copy()
        w_form[0] -= 1.0
        worst_w = max(worst_w, float(np.max(np.abs(w_solve - w_form))))
        mns.append(m[-1])
        S = float(np.sum(np.abs(m[idx]) ** 2))
        lhs = float(np.linalg.norm(w_form) ** 2)
        rhs = S + abs(m[-1] - 1.0) ** 2 - abs(m[-1]) ** 2
        worst_w = max(worst_w, abs(lhs - rhs))
    report("w = A(f_s psi)^{-T} v equals (m(n)-1, m(n/2), ...)", worst_w, 1e-9,
           worst_w < 1e-9)
    R2 = 20000
    th = gen.uniform(0, 2 * np.pi, size=(R2, len(primes_n)))
    mm = (mu_n[1:].astype(float) * d ** (-s0))[None, :] * np.exp(1j * (th @ expo_n))
    mn = mm.sum(axis=1)
    em, ese = complex(mn.mean()), float(mn.real.std(ddof=1)) / np.sqrt(R2)
    dev = abs(em - 1.0) / ese
    print(f"       E m_(psi,s0)(n) MC = {em.real:.5f}{em.imag:+.5f}i "
          f"+/- {ese:.5f} (claim: 1)  dev {dev:.2f} s.e.")
    report("E m_{psi,s0}(n) = 1", dev, MC_SIGMA, dev < MC_SIGMA)


# =======================================================================
# A10  Corollary E12.6, including sigma0 < 1/2
# =======================================================================
def check_haar_K():
    head("A10 Corollary E12.6: Haar mean of K, and whether sigma0 > 1/2 is needed")
    T = 4000
    mu_T = big_mobius(T).astype(float)
    a = np.arange(1, T + 1, dtype=float)
    _, _, _, primes_T, spf_T = factor_tables(T)
    expo_T = exponent_table(T, primes_T, spf_T).astype(np.int16)[:, 1:]
    for s0 in (1.0, 0.75, 0.3):
        # exact finite-cutoff Haar mean:
        #   E[sum_{t<=T} |m(t)|^2/(t(t+1))] = sum_{a<=T} mu^2(a) a^{-2s0} (1/a - 1/(T+1))
        exact = float(np.sum(mu_T[1:] ** 2 * a ** (-2 * s0) * (1.0 / a - 1.0 / (T + 1))))
        R = 400
        gen = np.random.default_rng(SEED + int(100 * s0))
        coef = mu_T[1:] * a ** (-s0)
        wt = 1.0 / (a * (a + 1))
        samp = np.empty(R)
        for b in range(0, R, 20):
            nb = min(20, R - b)
            th = gen.uniform(0, 2 * np.pi, size=(nb, len(primes_T)))
            m = np.cumsum(coef[None, :] * np.exp(1j * (th @ expo_T)), axis=1)
            samp[b:b + nb] = np.sum(np.abs(m) ** 2 * wt[None, :], axis=1)
        mc, se = float(samp.mean()), float(samp.std(ddof=1)) / np.sqrt(R)
        dev = abs(mc - exact) / se
        zz = float(mp_zeta(2 * s0 + 1) / mp_zeta(4 * s0 + 2)) if HAVE_MP else float("nan")
        print(f"       s0={s0:4.2f}: MC E[K_T] {mc:.5f} +/- {se:.5f}   exact-at-cutoff "
              f"{exact:.5f}   dev {dev:.2f} s.e.   zeta ratio {zz:.5f}")
        note = "(sigma0 < 1/2: outside the STATED hypothesis)" if s0 < 0.5 else ""
        report(f"s0={s0}: MC E[K_T] = exact finite-cutoff Haar mean", dev, MC_SIGMA,
               dev < MC_SIGMA, note)
    # limit value: the untruncated Euler sum vs zeta ratio at s0 = 0.3
    Tbig = 4_000_000
    mu_b = big_mobius(Tbig).astype(np.int8)
    ab = np.arange(1, Tbig + 1, dtype=float)
    for s0 in (0.3, 0.1):
        w = 2 * s0 + 1
        euler = float(np.sum((mu_b[1:].astype(float)) ** 2 * ab ** (-w)))
        zz = float(mp_zeta(w) / mp_zeta(2 * w)) if HAVE_MP else float("nan")
        # the shortfall must be exactly the predicted tail
        #   sum_{a>T} mu^2(a) a^{-w} ~ (6/pi^2) T^{1-w}/(w-1)
        tail_pred = (6 / np.pi ** 2) * Tbig ** (1 - w) / (w - 1)
        r = abs(euler + tail_pred - zz) / zz
        print(f"       s0={s0}: sum_a mu^2 a^{{-{w:.1f}}} (a<=4e6) = {euler:.6f}   "
              f"zeta({w:.1f})/zeta({2 * w:.1f}) = {zz:.6f}   shortfall "
              f"{zz - euler:.6f} vs predicted tail {tail_pred:.6f}")
        report(f"s0={s0} (< 1/2): Euler sum + tail -> zeta(2s+1)/zeta(4s+2)", r,
               5e-3, r < 5e-3, "(convergent, so E12.6 needs only sigma0>0)")


# =======================================================================
# A11  Proposition E12.7: vertical average -> Haar mean
# =======================================================================
def check_vertical():
    head("A11 Proposition E12.7: (1/T) int_0^T K_{s0+i tau} d tau -> Haar mean")
    Tt = 400                                    # truncate K at t <= Tt
    mu_T = big_mobius(Tt).astype(float)
    a = np.arange(1, Tt + 1, dtype=float)
    wt = 1.0 / (a * (a + 1))
    logk = np.log(a)
    dtau = 0.1                                  # frequencies <= log(400) = 6.0
    out = {}
    for s0 in (1.0, 0.6):
        haar_trunc = float(np.sum(mu_T[1:] ** 2 * a ** (-2 * s0)
                                  * (1.0 / a - 1.0 / (Tt + 1))))
        coef = mu_T[1:] * a ** (-s0)
        print(f"       s0={s0}: K truncated at t <= {Tt}; Haar mean of that "
              f"truncation = {haar_trunc:.6f}; quadrature step {dtau}")
        rows = []
        for Tmax in (10, 30, 100, 1000, 10_000):
            ntau = int(Tmax / dtau)
            tot, cnt = 0.0, 0
            for b in range(0, ntau, 4000):
                nb = min(4000, ntau - b)
                tau = (np.arange(b, b + nb) + 0.5) * dtau
                m = np.cumsum(coef[None, :] * np.exp(-1j * np.outer(tau, logk)), axis=1)
                tot += float(np.sum(np.abs(m) ** 2 * wt[None, :]))
                cnt += nb
            avg = tot / cnt
            rel = abs(avg - haar_trunc) / haar_trunc
            rows.append((Tmax, avg, rel))
            print(f"         T = {Tmax:6d}: vertical average = {avg:.6f}   "
                  f"rel. dev from Haar mean = {100 * rel:.3f}%")
        out[s0] = rows
        r100 = [r for r in rows if r[0] == 100][0][2]
        report(f"s0={s0}: vertical average within 1% of Haar mean by T=100", r100,
               0.01, r100 < 0.01)
        report(f"s0={s0}: within 0.1% by T=1e4", rows[-1][2], 1e-3, rows[-1][2] < 1e-3,
               "(convergence is fast but NOT monotone in T)")
    return out


# =======================================================================
# A12  Proposition E12.8: the floor, and attempts to violate it
# =======================================================================
def check_floor():
    head("A12 Proposition E12.8: K >= 1/2 + (1-2^{-s0})^2/6, and attacks on it")
    # Truncating K at t <= T can only DECREASE it, so testing the floor against
    # a truncated K is the harsher test; T = 2000 keeps the optimisation cheap.
    T = 2000
    mu_T = big_mobius(T).astype(float)
    a = np.arange(1, T + 1, dtype=float)
    wt = 1.0 / (a * (a + 1))
    _, _, _, primes_T, spf_T = factor_tables(T)
    expo_T = exponent_table(T, primes_T, spf_T).astype(float)[:, 1:]
    npr = len(primes_T)
    NP_OPT = 12
    expo_small = expo_T[:NP_OPT]
    # a second, much longer truncation, used only to re-evaluate the optimiser's
    # psi so that the "arithmetic case is not the minimiser" claim is not a
    # truncation artefact
    T2 = 50_000
    mu2 = big_mobius(T2).astype(float)
    a2 = np.arange(1, T2 + 1, dtype=float)
    wt2 = 1.0 / (a2 * (a2 + 1))
    ex2 = np.zeros((NP_OPT, T2))
    for i, p in enumerate(primes_T[:NP_OPT]):
        q = p
        while q <= T2:
            ex2[i, q - 1::q] += 1
            q *= p

    def K_long(th, s0):
        mm = np.cumsum(mu2[1:] * a2 ** (-s0) * np.exp(1j * (th @ ex2)))
        return float(np.sum(np.abs(mm) ** 2 * wt2))

    for s0 in (1.0, 0.75, 0.6, 0.2):
        floor = 0.5 + (1.0 - 2.0 ** (-s0)) ** 2 / 6.0
        coef = mu_T[1:] * a ** (-s0)

        def Kof(th_small):
            m = np.cumsum(coef * np.exp(1j * (th_small @ expo_small)))
            return float(np.sum(np.abs(m) ** 2 * wt))

        # (i) genuine Haar samples (ALL primes <= T randomised) clear the floor
        gen = np.random.default_rng(SEED + int(10 * s0))
        worst = np.inf
        for b in range(0, 200, 25):
            th = gen.uniform(0, 2 * np.pi, size=(25, npr))
            m = np.cumsum(coef[None, :] * np.exp(1j * (th @ expo_T)), axis=1)
            worst = min(worst, float(np.min(np.sum(np.abs(m) ** 2 * wt[None, :], axis=1))))
        # (ii) direct minimisation over the phases of the first NP_OPT primes
        best, bestx = np.inf, None
        for _ in range(4):
            x0 = gen.uniform(0, 2 * np.pi, size=NP_OPT)
            res = minimize(Kof, x0, method="Nelder-Mead",
                           options=dict(maxiter=2500, xatol=1e-4, fatol=1e-11))
            if res.fun < best:
                best, bestx = float(res.fun), res.x
        K0 = Kof(np.zeros(NP_OPT))               # psi == 1, i.e. tau = 0
        # (iii) tau-scan for the one-parameter family psi(k) = k^{-i tau}
        taus = np.linspace(0, 40, 4001)[1:]
        Kt = []
        logk = np.log(a)
        for b in range(0, len(taus), 500):
            tt = taus[b:b + 500]
            m = np.cumsum(coef[None, :] * np.exp(-1j * np.outer(tt, logk)), axis=1)
            Kt.append(np.sum(np.abs(m) ** 2 * wt[None, :], axis=1))
        Kt = np.concatenate(Kt)
        print(f"       s0={s0:4.2f}: floor {floor:.6f}   K(psi=1) {K0:.6f}   "
              f"min over 400 Haar draws {worst:.6f}   min over 12-prime phases "
              f"{best:.6f}   min over tau in (0,40] {Kt.min():.6f} at tau="
              f"{taus[int(Kt.argmin())]:.3f}")
        report(f"s0={s0}: floor <= all 400 Haar draws", floor - worst, 0.0,
               worst >= floor - 1e-12)
        report(f"s0={s0}: floor <= optimised minimum over G", floor - best, 0.0,
               best >= floor - 1e-12)
        report(f"s0={s0}: floor <= min over the tau-line", floor - float(Kt.min()),
               0.0, float(Kt.min()) >= floor - 1e-12)
        # re-evaluate at T = 5e4 to rule out a truncation artefact
        K0L, bestL = K_long(np.zeros(NP_OPT), s0), K_long(bestx, s0)
        print(f"                at T={T2}: K(psi=1) {K0L:.6f}   K(optimised psi) "
              f"{bestL:.6f}   diff {bestL - K0L:+.6f}")
        if bestL < K0L - 1e-4:
            print(f"       NOTE s0={s0}: an explicit psi in G BEATS the arithmetic "
                  f"point ({bestL:.6f} < {K0L:.6f}); psi(2)="
                  f"{np.exp(1j * bestx[0]):.4f} -- so the arithmetic K is NOT "
                  f"near-extremal in G at this sigma0")
        if float(Kt.min()) < K0 - 1e-6:
            print(f"       NOTE s0={s0}: some tau in (0,40] beats tau = 0 "
                  f"({float(Kt.min()):.6f} < {K0:.6f})")
        # the t=2 term claim: minimised exactly at psi(2)=1
        z = np.exp(1j * np.linspace(0, 2 * np.pi, 2001))
        t2 = np.abs(1.0 - z * 2.0 ** (-s0)) ** 2 / 6.0
        r = abs(float(t2.min()) - (1.0 - 2.0 ** (-s0)) ** 2 / 6.0)
        report(f"s0={s0}: t=2 term minimised at psi(2)=1", r, 1e-6, r < 1e-6)


def check_tau_min():
    """tau = 0 does NOT minimise K over the vertical line, for sigma0 = 3/4, 3/5.

    proofs/E12 sec.6 item 1 lists this as OPEN; it is in fact FALSE at two of
    the three sigma0 in the paper's own calibration table.  The two tau values
    are hardcoded so the result is reproducible without a long scan; a coarse
    scan is run as well.  Checked at three truncations to rule out a truncation
    artefact.
    """
    head("A13 does tau = 0 minimise K_{sigma0 + i tau}?  (paper calls this OPEN)")
    found = {}
    for T in (4000, 50_000, 400_000):
        mu_T = big_mobius(T).astype(float)
        a = np.arange(1, T + 1, dtype=float)
        wt = 1.0 / (a * (a + 1))
        lg = np.log(a)
        out = []
        for s0, tau in ((1.0, 697.95), (0.75, 1967.20), (0.6, 697.95)):
            coef = mu_T[1:] * a ** (-s0)
            K0 = float(np.sum(np.abs(np.cumsum(coef)) ** 2 * wt))
            Kt = float(np.sum(np.abs(np.cumsum(coef * np.exp(-1j * tau * lg))) ** 2 * wt))
            out.append(f"s0={s0} tau={tau}: K(0)={K0:.6f} K(tau)={Kt:.6f} "
                       f"diff={Kt - K0:+.6f}")
            found.setdefault((s0, tau), []).append(Kt - K0)
        print(f"       T={T:7d}: " + "  |  ".join(out))
    for (s0, tau), diffs in found.items():
        beaten = all(d < -1e-4 for d in diffs)
        stable = max(diffs) - min(diffs) < 1e-4
        if s0 == 1.0:
            report(f"s0={s0}: tau={tau} does NOT beat tau=0", -diffs[-1], 0.0,
                   diffs[-1] > 0, "(consistent with Landau at sigma0=1)")
        else:
            report(f"s0={s0}: tau={tau} BEATS tau=0 (so 'tau=0 minimises' is FALSE)",
                   diffs[-1], -1e-4, beaten and stable,
                   "(stable across T=4e3..4e5)")
    # a coarse independent scan, to show the hardcoded tau are not cherry-picked
    T = 4000
    mu_T = big_mobius(T).astype(float)
    a = np.arange(1, T + 1, dtype=float)
    wt = 1.0 / (a * (a + 1))
    lg = np.log(a)
    for s0 in (1.0, 0.75, 0.6):
        coef = mu_T[1:] * a ** (-s0)
        K0 = float(np.sum(np.abs(np.cumsum(coef)) ** 2 * wt))
        taus = np.arange(1, 10001) * 0.1
        best, bt = np.inf, None
        for b in range(0, len(taus), 2000):
            tt = taus[b:b + 2000]
            mm = np.cumsum(coef[None, :] * np.exp(-1j * np.outer(tt, lg)), axis=1)
            v = np.sum(np.abs(mm) ** 2 * wt[None, :], axis=1)
            i = int(v.argmin())
            if v[i] < best:
                best, bt = float(v[i]), float(tt[i])
        print(f"       coarse scan s0={s0}: min over tau in (0,1000] = {best:.6f} at "
              f"tau={bt:.1f}   vs K(tau=0) = {K0:.6f}   "
              f"{'tau=0 BEATEN' if best < K0 - 1e-6 else 'tau=0 not beaten'}")


def check_mechanism():
    """The stated mechanism ("Landau: m(t) -> 0") holds only at sigma0 = 1."""
    head("A14 the stated mechanism: does m_{sigma0}(t) -> 0 for sigma0 < 1?")
    T = 4_000_000
    mu_T = big_mobius(T).astype(float)
    a = np.arange(1, T + 1, dtype=float)
    for s0 in (1.0, 0.75, 0.6):
        mm = np.cumsum(mu_T[1:] * a ** (-s0))
        inv = 0.0 if s0 == 1.0 else float(1.0 / mp_zeta(s0)) if HAVE_MP else float("nan")
        print(f"       s0={s0}: 1/zeta(s0) = {inv:+.6f}   m(1e4)={mm[9999]:+.6f}  "
              f"m(1e5)={mm[99999]:+.6f}  m(1e6)={mm[999999]:+.6f}  "
              f"m(4e6)={mm[-1]:+.6f}")
        if s0 == 1.0:
            report("s0=1: m(t) -> 0 (Landau/PNT)", abs(mm[-1]), 1e-3,
                   abs(mm[-1]) < 1e-3)
        else:
            far = float(np.mean(np.abs(mm[999999:])))
            report(f"s0={s0}: m(t) does NOT -> 0 (mean|m| over t>1e6)", far, 0.05,
                   far > 0.05, f"(hovers near 1/zeta(s0) = {inv:+.4f})")


# =======================================================================
def main():
    print(__doc__.split("Run:")[0].strip().splitlines()[0])
    print(f"seed = {SEED}, mpmath = {HAVE_MP}")
    sanity()
    check_lemma()
    check_theorem()
    check_reciprocity()
    check_determinant()
    mu_big = check_K1()
    check_calibration(mu_big)
    check_haar_w()
    check_haar_K()
    check_vertical()
    check_floor()
    check_tau_min()
    check_mechanism()

    head("SUMMARY")
    bad = [r for r in results if not r[3]]
    print(f"  checks run: {len(results)}   failures: {len(bad)}")
    for label, res, thr, ok, note in bad:
        print(f"  FAIL {label}: res={res:.4e} thr={thr:.2e} {note}")
    print(f"\nOVERALL: {'PASS' if not bad else 'FAIL'}")


if __name__ == "__main__":
    main()
