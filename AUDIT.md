# Audit — independent verification log

Every load-bearing statement in this repository — across all six proof documents
(`proofs/E1`–`E8`) — has been independently re-derived and numerically re-checked
from scratch, and a one-command harness reproduces all nine numerical probes
(**9/9 PASS**). The mathematics is sound. The independent audit surfaced one real
cross-document discrepancy (the proof notes understated, relative to the paper,
the range of two singular-value results); it has been reconciled. No error was
found in any main theorem's proof.

This record also **merges a prior, separate multi-round adversarial verification**
of the same proof content (see *Prior verification* below); the two arrive at the
same conclusion independently.

A complete, granular **per-statement ledger** — every statement tested, its
outcome, and the evidence — is in [`audit/ledger.md`](audit/ledger.md). The tables
below summarize it.

## Independent audit (this repository)

Each proof document was audited by a dedicated independent verifier that
reconstructed its load-bearing statements and wrote its own check scripts —
importing nothing from `code/`, rebuilding every matrix and arithmetic function
from scratch. Reports are in [`audit/reports/`](audit/reports/); scripts in
[`audit/code/`](audit/code/).

| Target | Result | Verdict | Independent scripts |
| --- | --- | --- | --- |
| **E1** — C-EIG (smallest eigenvalue `~ m(n)`) | SOUND | 8 proved, CL cited | `e1_charpoly`, `e1_kernel`, `e1_lemmas`, `e1_eig` (+`e1_common`) |
| **E2** — C-VEC (refutation + corrected expansion) | SOUND | 8 proved | `e2_factorization`, `e2_expansion` |
| **E3** — Redheffer small-eigenvalue product | SOUND* | 11 proved | `e3_determinant`, `e3_charpoly`, `e3_multiplicity`, `e3_smallprod` (+`e3_common`) |
| **E5** — `σ`-family + a-point obstruction | SOUND | 11 proved, 1 conjecture (labeled) | `e5_product_scale`, `e5_resolvent_lambda1`, `e5_thresholds` |
| **E7** — extreme singular values at complex `s` | SOUND (post-fix) | 10 proved, 1 conjecture (labeled) | `e7_svd_growth`, `e7_sherman_morrison`, `e7_wnorm_bracket`, `e7_hilberdink_normgrowth` |
| **E8** — singular vectors, trichotomy, exact identity | SOUND (post-fix) | proved | `e8_identity`, `e8_alignment`, `e8_reciprocity` (+`e8_common`) |

\* E3's only open item is a secondary citation (Vaughan bounds in Remark 3) that
the note itself flags as unverified and that is **not used** in any proof — out of
scope for the Theorem, recorded below.

### What the independent scripts established (selected)

- **E1.** Characteristic-polynomial coefficients of `H̄ₙ` and `H̃ₙ` match the
  claimed closed forms **coefficient-by-coefficient with zero difference** in exact
  rational arithmetic (`n ≤ 26`); `det H̄ₙ = det H̃ₙ = m(n)` exactly (`n ≤ 64`, two
  independent algorithms); the smallest-modulus eigenvalue is real, simple, solves
  the scalar eigencondition `Φₙ(λ*)=0` to `≤1.5e-14`, and `λ*/m(n)` drifts
  `0.957 → 1.007` over `n = 500…2500`.
- **E2.** The naive conjecture fails at `i=2` with error of order `|m(n)|`; the
  corrected two-term expansion's residual scales as `λₙ²` and matches
  `(μ^{*3}−μ^{*2})(j)` pointwise (rel. err ≤ 0.002); the primorial witness
  `|(μ^{*3}−μ^{*2})(P_r)| = 3^r − 2^r` holds **exactly** for `r = 1..6`.
- **E3.** `det Rₙ = M(n)` exactly (`n ≤ 600`); eigenvalue-1 multiplicity is exactly
  `n − m` (`n ≤ 1025`); the small-eigenvalue product ratio to `−M(n)/n` runs
  `1.0223 → 1.00009` over `n = 10³…10⁶`.
- **E5.** `det = m_σ(n)` to `1e-15`; the resolvent kernel degeneracy `Sₙ(1) ≡ 0`
  confirmed to machine precision (the `λ=1` exceptional point); `σ=0` reduces to the
  Redheffer `−M(n)/n` scale.
- **E7.** At genuinely complex `s`, `σ_max/√(n−1) → 1` and
  `σ_min·√(B_{σ₀}K_s n)/|m_s(n)| → 1`; the Sherman–Morrison inverse holds to
  `~1e-15`; constants `K₁ = 0.546014…`, `B₁ = 1.519818…` reproduced independently.
- **E8.** The exact identity `⟨g_s, w̄⟩ = M₂^{(s)}(n) − 1` verified to `~2e-16` at
  real and complex `s`; minimal/maximal singular-pair alignment angles → 0;
  SVD-of-inverse reciprocity to `~1e-13`.

The **exact-arithmetic identity checks** (char-poly coefficients over `Fraction`,
kernel identities in exact integers, `det = m(n)`) are the decisive layer — they
would expose any derivation or transcription error. The inner-product identity
`⟨g_s, w̄⟩ = M₂^{(s)}(n) − 1` (E8.6a) is likewise an **exactly-derived algebraic
identity** — it follows by direct algebraic manipulation, not asymptotics — but
because `k^{−s}` is transcendental for complex `s`, it cannot itself be checked in
exact rational arithmetic; it is instead **numerically corroborated** to `~2e-16`
in `complex128`, which is still a decisive check at that precision. The remaining
floating-point checks corroborate the asymptotics but cannot reach the
(unreachable) asymptotic regime, and are treated as corroboration only.

## Findings and resolutions

1. **Hilberdink range — cross-document staleness (resolved).** Two independent
   auditors (E7, E8) found that the proof notes `proofs/E7` and `proofs/E8` stated
   the smallest-singular-value / minimal-pair results only for `σ₀ ∈ (2/3, 1]`
   unconditionally (RH-conditional on `(1/2, 2/3]`), while `paper/` states them
   unconditionally for the full `σ₀ ∈ (1/2, 1]`. No mathematics was wrong; the
   notes simply lagged the paper, which uses a stronger norm input. **Resolved:**
   the notes now carry **Fact H (Hilberdink)** and the domination lemma E7.2′
   (`‖A(f_s)‖, ‖A(g_s)‖ ≤ Φ_{σ₀}(n) = n^{o(1)}`), state the results unconditionally
   on `(1/2, 1]` with `θ_n = O(|m_s(n)| n^{−1/2+o(1)})`, and record the former
   `2/3`/RH boundary as a historical note — matching the paper exactly. Fact H is a
   classical citation (its upper bound uses the PNT) and is not re-derived here.
   The same reconciliation now also covers E8's **bulk-window corollaries**
   (E8.4/E8.5): these previously retained the weaker Schur exponent
   `(1−σ₀)/2` away from `σ₀=1`, but are now reconciled to the paper's
   `Φ_{σ₀}(n) = n^{o(1)}` form for the full `σ₀ ∈ (1/2, 1]`, via the same Fact H
   domination input.
2. **E3 Remark 3 (recorded, out of scope).** The Vaughan bounds cited in E3's
   Remark 3 are flagged by the note itself as unverified against primary sources
   and are used in no proof; they do not affect Theorem E3. Left as a citation
   to-do, not a soundness item.
3. **Labeled conjectures (not defects).** E5's F6/F7 and E7 §6 item 5 are
   explicitly labeled open / research-grade in the notes and are not claimed as
   theorems; the independent audit confirms they are correctly downgraded (E5's by
   the unconditional Voronin obstruction).

## Reproducibility

`code/run_all.py` re-runs all nine probes and checks each against its tracked
reference in `code/out/`, leaving the working tree clean. It was executed
end-to-end: **9/9 probes PASS** (~150 s, ≈2.5 min, in a fresh venv). The harness's
internal `TIMEOUT_S = 900` is a per-probe safety ceiling for slow machines, not
the expected runtime. The only third-party dependency of the probes and harness
is **numpy** (verified by import scan; all other imports are standard library).
See [`code/REPRODUCE.md`](code/REPRODUCE.md) for the one-command recipe and
[`audit/reports/reproduction.md`](audit/reports/reproduction.md) for the harness
report.

The repository therefore carries **two independent numerical layers**: the author's
probes (`code/`) and the auditors' from-scratch checks (`audit/code/`), the latter
importing nothing from the former.

## Prior verification (merged)

The proof content in this repository was previously subjected to a separate,
multi-round independent adversarial verification covering every main statement
across all six documents. Every theorem was independently reconstructed and every
numerically checkable claim verified in exact or high-precision arithmetic; all
main-theorem proofs were found sound. The only defects ever surfaced were three
items in **remark/corollary prose**, all corrected in the versions shipped here:

- a non-sequitur in the *necessity* witness of the C-VEC corollary (the correct
  primorial witness replaces it — see E2);
- the exceptional set of the `σ`-family a-point obstruction being `{0, 1}` rather
  than `{0}` (the `λ=1` trivial-eigenvalue point — see E5);
- an over-strong unconditional phrasing in an E8 corollary (`M₂^{(s)} = O(1)` for
  `σ₀ > 1/2`), replaced by the correct `o(√n)` bound.

The present independent audit re-confirms these conclusions from scratch, and
additionally reconciled the E7/E8 proof notes with the paper on the Hilberdink
range (Finding 1).

## Layout

| Path | Contents |
| --- | --- |
| `audit/ledger.md` | **Master per-statement ledger** — every audited statement, its outcome, and the evidence, in one table. |
| `audit/reports/E1.md … E8.md` | Per-target independent verification reports, each ending in a structured verdict block. |
| `audit/reports/reproduction.md` | The reproduction-harness report. |
| `audit/code/*.py` | Independent, from-scratch check scripts (numpy + stdlib; two E7 scripts also use scipy/mpmath). |
| `code/run_all.py`, `code/REPRODUCE.md` | The reproducibility harness and its usage. |

## Method and independence

- One dedicated verifier per proof document; each confirmed its task was
  well-posed, reconstructed the load-bearing statements in its own words, and wrote
  independent check scripts importing nothing from `code/`.
- Every reported number was re-derived by the verifier's own script and cross-checked
  against the script's actual output before being recorded.
- Numerics **verify**; they do not prove. Where a statement's true content is an
  asymptotic beyond any computable `n`, the audit verifies the mechanism and the
  exact algebra, and says so plainly.
