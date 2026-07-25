"""probe10: the Liouville-twist obstruction and the calibration of K_s.

Numerical guard for the section "What the singular spectrum cannot see: a
Liouville-twist obstruction".  All matrices are A(f)_n with
A(f)(i,j) = f(i/j) when j | i and 0 otherwise.

  C1  Lemma (twist invariance), entrywise: A(h*conj(psi))_n = D_n^* A(h)_n D_n
      with D_n = diag(psi(1..n)), for a random Steinhaus psi (unimodular and
      completely multiplicative).
  C2  The one-parameter case psi(k) = k^{i tau}: sv(A(f_s)) = sv(A(f_{Re s})).
  C3  Theorem (Liouville-twist obstruction):
      sv(A(mu f_s)) = sv(A(mu^2 f_{Re s})) at real s, at complex s, and for a
      Steinhaus-twisted symbol.  At REAL s the conjugator is
      diag(lambda_L(k)), entries +/-1, so the two matrices differ entrywise only
      by signs, with identical magnitudes, and the singular values agree to
      machine precision.  They need NOT agree bit-exactly: LAPACK's
      divide-and-conquer SVD is not sign-equivariant and one-ulp residuals do
      occur (e.g. at (n,sigma0) = (120,1) and (240,1/4)).  An earlier version of
      this probe gated on == 0.0 and would have failed OVERALL on a
      mathematically identical run; the gate is a few machine epsilons.
  C4  Corollary (reciprocity):
      sigma_j(A(f_s)) * sigma_{n+1-j}(A(mu^2 f_{sigma0})) = 1.
  C5  Where the obstruction stops (the surviving channel).  For the row-one
      modification Abar(f) = A(f) + e_1 v^T: sigma_min(Abar) MUST move under
      twisting, sum_j log sigma_j(A) = 0 = log|det A| (so the unmodified
      singular spectrum carries no arithmetic), and
      sum_j log sigma_j(Abar) = log|det Abar| = log|sum_k mu(k) conj(psi)(k) k^-s|.
      Products of n singular values overflow (sigma_max ~ 15 at n = 240), so
      this is done throughout with sums of logarithms and slogdet.
  C6  Proposition (floor), decomposition at sigma0 = 1, tau = 0:
      K = 1/2 + 1/24 + (tail t >= 3), the tail a small fraction of K.
  C7  Proposition (exact Haar identity)
      E_G ||w_psi||^2 = tr(A(g_sigma0)^* A(g_sigma0)) - 1, by Monte Carlo over
      the group.  ||w||^2 has sample standard deviation about std(K)*n, so this
      is tested against the Monte Carlo standard error (3 s.e.), NOT against a
      fixed relative tolerance.
  C8  Deterministic calibration table: the floor, K at tau = 0, and the Haar
      mean zeta(2s0+1)/zeta(4s0+2) computed as sum_a mu(a)^2 a^{-2s0-1}, at
      sigma0 = 1, 3/4, 3/5.

Run: python3 probe10.py
"""
import os
import time

import numpy as np

N = 240
SIG, TAU = 0.75, 3.5
SEED = 20260725
T_FLOOR = 200_000
R_MC = 8000

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "out", "probe10.txt")

lines = []


def emit(message=""):
    print(message)
    lines.append(message)


t0 = time.time()


def mobius_sieve(limit):
    """mu[1..limit] by sieve."""
    mu = np.ones(limit + 1, dtype=np.int64)
    mu[0] = 0
    is_comp = np.zeros(limit + 1, dtype=bool)
    for i in range(2, limit + 1):
        if not is_comp[i]:
            is_comp[i::i] = True
            mu[i::i] *= -1
            sq = i * i
            if sq <= limit:
                mu[sq::sq] = 0
    return mu


def omega_big(limit):
    """Omega(k), the number of prime factors of k with multiplicity."""
    om = np.zeros(limit + 1, dtype=np.int64)
    for p in range(2, limit + 1):
        if om[p] == 0:                      # p is prime
            q = p
            while q <= limit:
                om[q::q] += 1
                q *= p
    return om


MU_N = mobius_sieve(N).astype(float)
OM_N = omega_big(N)
LAM_N = np.where(OM_N % 2 == 0, 1.0, -1.0)      # Liouville lambda_L
LAM_N[0] = 0.0
PRIMES = [p for p in range(2, N + 1) if OM_N[p] == 1]
KS = np.arange(0, N + 1, dtype=float)
KS[0] = 1.0

# lambda_L = mu on the squarefree integers, so mu*lambda_L = mu^2 identically.
semantic_ok = bool(np.all(MU_N[1:] * LAM_N[1:] == MU_N[1:] ** 2))
semantic_ok &= bool(np.all(MU_N[1:] ** 2 * LAM_N[1:] == MU_N[1:]))
semantic_ok &= (MU_N[1] == 1 and MU_N[4] == 0 and MU_N[6] == 1
                and MU_N[30] == -1 and LAM_N[8] == -1 and LAM_N[12] == -1)


def divisor_matrix(h):
    """A(h)_n with entries h(i/j) for j | i, else 0.  h indexed 1..N."""
    A = np.zeros((N, N), dtype=complex)
    for i in range(1, N + 1):
        for j in range(1, i + 1):
            if i % j == 0:
                A[i - 1, j - 1] = h[i // j]
    return A


def sv(A):
    return np.linalg.svd(A, compute_uv=False)


def relsv(a, b):
    return float(np.max(np.abs(a - b)) / np.max(np.abs(a)))


emit("Liouville-twist obstruction, reciprocity, and the calibration of K_s")
emit(f"n = {N}, sigma0 = {SIG}, tau = {TAU}, seed = {SEED}, "
     f"#primes <= n = {len(PRIMES)}")
emit(f"semantic checks (mu, lambda_L, mu*lambda_L = mu^2) = "
     f"{'PASS' if semantic_ok else 'FAIL'}")
emit()

# ---- Steinhaus psi ------------------------------------------------------
rng = np.random.default_rng(SEED)
theta = dict(zip(PRIMES, rng.uniform(0, 2 * np.pi, size=len(PRIMES))))
psi = np.ones(N + 1, dtype=complex)
for k in range(2, N + 1):
    m, z = k, 1.0 + 0j
    for p in PRIMES:
        if p * p > m:
            break
        while m % p == 0:
            z *= np.exp(1j * theta[p])
            m //= p
    if m > 1:
        z *= np.exp(1j * theta[m])
    psi[k] = z
psi_unimod = float(np.max(np.abs(np.abs(psi[1:]) - 1)))
psi_cm = max(abs(psi[a] * psi[b] - psi[a * b])
             for a in range(1, N + 1) for b in range(1, N // a + 1))

# ---- C1 twist identity, entrywise --------------------------------------
h = MU_N * KS ** (-SIG)
D = np.diag(psi[1:N + 1])
c1 = float(np.max(np.abs(divisor_matrix(h * np.conj(psi))
                        - D.conj().T @ divisor_matrix(h) @ D)))

# ---- C2 the k^{i tau} case ---------------------------------------------
c2 = relsv(sv(divisor_matrix(KS ** (-(SIG + 1j * TAU)))),
           sv(divisor_matrix(KS ** (-SIG))))

# ---- C3 Liouville obstruction ------------------------------------------
sv_sqfree = sv(divisor_matrix(MU_N ** 2 * KS ** (-SIG)))
c3_complex = relsv(sv(divisor_matrix(MU_N * KS ** (-(SIG + 1j * TAU)))), sv_sqfree)
c3_stein = relsv(sv(divisor_matrix(MU_N * psi * KS ** (-SIG))), sv_sqfree)
c3_exact = [relsv(sv(divisor_matrix(MU_N * KS ** (-s0))),
                  sv(divisor_matrix(MU_N ** 2 * KS ** (-s0))))
            for s0 in (1.0, 0.75, 0.5)]

# ---- C4 reciprocity ----------------------------------------------------
c4 = []
for s0 in (1.0, 0.75, 0.5):
    a = sv(divisor_matrix(KS ** (-(s0 + 1j * TAU))))
    b = sv(divisor_matrix(MU_N ** 2 * KS ** (-s0)))
    c4.append(float(np.max(np.abs(a * b[::-1] - 1))))

emit(f"C1 entrywise twist identity  max|A(h conj(psi)) - D* A(h) D| = {c1:.3e}")
emit(f"   psi unimodular residual {psi_unimod:.3e}, "
     f"completely multiplicative residual {psi_cm:.3e}")
emit(f"C2 sv(A(f_s)) vs sv(A(f_sigma0))                      rel = {c2:.3e}")
emit(f"C3 sv(A(mu f_s)) vs sv(A(mu^2 f_sigma0)), s complex    rel = {c3_complex:.3e}")
emit(f"   same, Steinhaus-twisted symbol                      rel = {c3_stein:.3e}")
emit("   same at REAL s (conjugator +/-1; agrees to machine precision, NOT "
     "guaranteed bit-exact) "
     f"sigma0=1,3/4,1/2: {c3_exact[0]:.1e} {c3_exact[1]:.1e} {c3_exact[2]:.1e}")
emit("C4 reciprocity max|sigma_j sigma_{n+1-j} - 1|, sigma0=1,3/4,1/2: "
     f"{c4[0]:.3e} {c4[1]:.3e} {c4[2]:.3e}")

identity_ok = (c1 < 1e-13 and c2 < 1e-12 and c3_complex < 1e-12
               and c3_stein < 1e-12 and all(r <= 4e-16 for r in c3_exact)
               and all(r < 1e-12 for r in c4)
               and psi_unimod < 1e-13 and psi_cm < 1e-13)

# ---- C5 where the obstruction stops ------------------------------------
emit()
E = np.zeros((N, N), dtype=complex)
E[0, 1:] = 1.0
smins, c5_ok = [], True
for lbl, tw in [("untwisted  psi = 1     ", np.ones(N + 1, dtype=complex)),
                ("psi(k) = k^{i tau}     ", KS ** (1j * TAU)),
                ("Steinhaus psi          ", psi)]:
    symbol = KS ** (-SIG) * np.conj(tw)          # f_sigma0 * conj(psi)
    A = divisor_matrix(symbol)
    Abar = A + E
    x, xb = sv(A), sv(Abar)
    smins.append(xb[-1])
    logdetA, logdetAbar = np.linalg.slogdet(A)[1], np.linalg.slogdet(Abar)[1]
    m_pred = float(abs(np.sum(MU_N[1:] * np.conj(tw)[1:] * KS[1:] ** (-SIG))))
    r_unmod = abs(float(np.sum(np.log(x))) - logdetA)
    r_mod = abs(float(np.sum(np.log(xb))) - logdetAbar)
    r_arith = abs(logdetAbar - np.log(m_pred))
    c5_ok &= (abs(float(np.sum(np.log(x)))) < 1e-9 and r_unmod < 1e-9
              and r_mod < 1e-9 and r_arith < 1e-9)
    emit(f"C5 {lbl} sigma_min(Abar) = {xb[-1]:.6e}  "
         f"sum log sigma_j(A) = {float(np.sum(np.log(x))):+.2e}  "
         f"|det Abar| = {m_pred:.6f}")
    emit(f"   residuals: unmodified {r_unmod:.2e}, modified {r_mod:.2e}, "
         f"vs sum_k mu(k) conj(psi)(k) k^-s {r_arith:.2e}")
spread = max(smins) / min(smins)
emit(f"C5 sigma_min spread across twists = {spread:.3f}x (must exceed 2); "
     f"log-determinant identities: {'PASS' if c5_ok else 'FAIL'}")
channel_ok = spread > 2.0 and c5_ok

# ---- C6 floor decomposition -------------------------------------------
emit()
mu_big = mobius_sieve(T_FLOOR)
kk = np.arange(1, T_FLOOR + 1, dtype=float)
wt = 1.0 / (kk * (kk + 1))
m1 = np.cumsum(mu_big[1:] / kk)
K_tau0 = float(np.sum(np.abs(m1) ** 2 * wt))
tail = K_tau0 - 0.5 - 1.0 / 24.0
t2_ok = abs(float(np.abs(m1[1]) ** 2 / 6) - 1.0 / 24.0) < 1e-15
emit(f"C6 K_1(tau=0) summed to t <= {T_FLOOR} = {K_tau0:.9f}")
emit(f"   = 1/2 (floor) + 1/24 (t=2 term) + {tail:.9f} (t >= 3, "
     f"{100 * tail / K_tau0:.3f}% of K)")
floor_ok = t2_ok and 0.0 < tail < 0.01

# ---- C7 exact Haar identity -------------------------------------------
emit()
d = np.arange(1, N + 1, dtype=float)
expo = np.zeros((len(PRIMES), N), dtype=np.int8)
for pi, p in enumerate(PRIMES):
    q = p
    while q <= N:
        expo[pi, q - 1::q] += 1
        q *= p
expo_f = expo.astype(float)
idx = (N // np.arange(1, N + 1)) - 1
haar_rows = []
for s0 in (1.0, 0.75):
    trGinv = float(np.sum(MU_N[1:] ** 2 * d ** (-2 * s0) * np.floor(N / d)))
    coef = MU_N[1:] * d ** (-s0)
    samples = np.empty(R_MC)
    for b in range(0, R_MC, 1000):
        nb = min(1000, R_MC - b)
        th = rng.uniform(0, 2 * np.pi, size=(nb, len(PRIMES)))
        m = np.cumsum(coef[None, :] * np.exp(1j * (th @ expo_f)), axis=1)
        samples[b:b + nb] = (np.sum(np.abs(m[:, idx]) ** 2, axis=1) + 1.0
                             - 2.0 * np.real(m[:, -1]))
    mc, sd = float(samples.mean()), float(samples.std(ddof=1))
    se = sd / np.sqrt(R_MC)
    nsig = abs(mc - (trGinv - 1.0)) / se
    haar_rows.append(nsig)
    emit(f"C7 sigma0={s0:4.2f}: MC E||w||^2 = {mc:10.4f} +/- {se:.4f}  "
         f"exact tr - 1 = {trGinv - 1.0:10.4f}  dev = {nsig:.2f} s.e.")
haar_ok = all(z <= 3.0 for z in haar_rows)

# ---- C8 deterministic calibration table --------------------------------
emit()
emit("C8 calibration   sigma0    floor    K(tau=0)   Haar mean   (K-.5)/(mean-.5)")
calib_ok = True
for s0 in (1.0, 0.75, 0.6):
    floor = 0.5 + (1.0 - 2.0 ** (-s0)) ** 2 / 6.0
    Ks = float(np.sum(np.abs(np.cumsum(mu_big[1:] * kk ** (-s0))) ** 2 * wt))
    # sum_a mu(a)^2 a^{-2 s0 - 1} = zeta(2 s0 + 1) / zeta(4 s0 + 2)
    zr = float(np.sum(mu_big[1:] ** 2 * kk ** (-2 * s0 - 1)))
    frac = (Ks - 0.5) / (zr - 0.5)
    calib_ok &= (floor < Ks < zr) and (0.0 < frac < 0.2)
    emit(f"                 {s0:4.2f}   {floor:.6f}  {Ks:.6f}   {zr:.6f}    "
         f"{frac:.4f}")
emit("   (floor < K(tau=0) << Haar mean in every row: the arithmetic case is "
     "near-extremal)")

emit()
emit(f"semantic checks = {'PASS' if semantic_ok else 'FAIL'}")
emit(f"twist / obstruction / reciprocity identities = "
     f"{'PASS' if identity_ok else 'FAIL'}")
emit(f"surviving channel (twist moves sigma_min; log-det identities) = "
     f"{'PASS' if channel_ok else 'FAIL'}")
emit(f"floor decomposition = {'PASS' if floor_ok else 'FAIL'}")
emit(f"exact Haar identity within 3 s.e. = {'PASS' if haar_ok else 'FAIL'}")
emit(f"calibration ordering = {'PASS' if calib_ok else 'FAIL'}")
overall_ok = (semantic_ok and identity_ok and channel_ok and floor_ok
              and haar_ok and calib_ok)
emit(f"OVERALL: {'PASS' if overall_ok else 'FAIL'}")
emit(f"[{time.time() - t0:6.1f}s] total")

os.makedirs(os.path.dirname(OUT), exist_ok=True)
with open(OUT, "w") as output:
    output.write("\n".join(lines) + "\n")
