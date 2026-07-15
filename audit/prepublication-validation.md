# Pre-publication validation

A second, independent adversarial pass over this repository (complementing the
per-statement record in [`../AUDIT.md`](../AUDIT.md) and
[`ledger.md`](ledger.md)), covering not just the mathematics but reproducibility,
the document build, privacy/history hygiene, the external-citation chain, and
release readiness.

**Verdict: publishable.** Every central theorem is proved or rests on a
primary-source–verified citation; the paper and proof notes agree at the claimed
strength; the numerical layer reproduces; the paper builds; and no secret or
private path appears in the tree or history.

## Mathematics
All six proof families (E1, E2, E3, E5, E7, E8) were independently re-derived from
definitions by fresh, blind verifiers and then cross-checked against the repository's
own audit. Exact-arithmetic layers reproduce with zero error — `det = m(n)` and the
characteristic-polynomial / kernel identities over exact rationals and integers, and
the primorial witness `|(μ*³−μ*²)(P_r)| = 3^r − 2^r`. The exact inner-product
identity `⟨g_s, w̄⟩ = M₂^{(s)}(n) − 1` was derived symbolically and corroborated
numerically to ~2e-16 (it cannot be checked in exact rational arithmetic because
`k^{−s}` is transcendental for complex `s` — so it is an exactly-derived identity
with numeric corroboration, not an exact-arithmetic computation). Asymptotic-rate
claims are treated as mechanism-proved with numerically unreachable thresholds, as
the notes state.

One cross-document strength gap was found and fixed during this pass: the E8
bulk-window corollaries (E8.4/E8.5) had retained a weaker Schur exponent and now
match the paper's `Φ_{σ₀}(n) = n^{o(1)}` window on the full `σ₀ ∈ (1/2, 1]`.

## External citations (load-bearing)
All verified against primary sources:

- **Hilberdink** — section-norm growth `Φ_α(N) = N^{o(1)}` on `[1/2,1]`
  (Fact H): *Multiplicative Toeplitz matrices and the Riemann zeta function*,
  Four Faces of Number Theory (EMS, 2015), Theorem 3.1 and eq. (3.33), with proofs
  in *An arithmetical mapping…*, Acta Arith. 139 (2009), Theorem 2.3.
- **Kline**, LAA 584 (2020) — characteristic-polynomial / determinant / kernel
  machinery used across E1–E3.
- **Barrett–Jarvis**, LAA 162 (1992), and **Barrett–Forcade–Pollington**,
  LAA 107 (1988) — the Redheffer characteristic-polynomial decomposition and the
  dominant eigenvalues `s± = ±√n + ½ log n + …` (E3, Facts R1–R2).
- **Walfisz** (1963), **Lee–Leong** (arXiv:2208.06141), **Rosser–Schoenfeld**
  (Illinois J. Math. 6, 1962) — the classical/explicit Mertens bounds.
- The Landau oscillation theorem (`n^{−1/2}` optimality) is standard.

Cardon (a disproved modulus conjecture) and Vaughan I/II (E3 Remark 3 only) are
cited but used in no proof.

## Reproducibility
`code/run_all.py` re-runs all nine probes and checks each against its tracked
reference, restoring `code/out/` afterwards: **9/9 PASS** in a fresh
Python 3.9 / NumPy 2.0.2 environment (~150 s; the script's `TIMEOUT_S = 900` is a
per-probe safety ceiling). The harness restores its reference outputs from a
per-probe `finally` — so an interrupt (Ctrl-C) or unexpected error leaves
`code/out/` untouched — and takes a repo-scoped exclusive lock (POSIX `fcntl`;
macOS/Linux) so two runs cannot race; a second concurrent run exits with status 2.
Both properties are exercised by `code/test_run_all.py`.

## Document and hygiene
The paper builds cleanly (44 pp) and is text-identical to the tracked PDF; its
metadata carries no author path, username, or machine name, and no embedded
files/JavaScript. The tree and history contain no credentials and no absolute local
paths.

## Method
One independent verifier per proof family, each reconstructing the load-bearing
statements in its own words and writing checks that import nothing from `code/`;
a separate primary-source pass on every load-bearing citation; and an independent
reproduction, build, and hygiene pass. Numerics **verify**; they do not prove.
