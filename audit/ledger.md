# Audit ledger — every statement, outcome, and evidence

Consolidated per-statement record of the independent audit. Each row is a
statement as its report labels it; the **Outcome** is the report's own verdict;
**Evidence** names the independent script (in `audit/code/`, importing nothing from
`code/`) and the decisive residual. Full narrative per statement is in the linked
report.

**Outcome legend.** `PROVED` — independently reconstructed and/or checked to the
stated residual. `CITED` — classical result quoted, not reproved (flagged as such
in the note). `CONJECTURE` — explicitly labeled open/research-grade in the note,
not claimed as a theorem. `SKETCH` — stated but not fully re-derived within the
document (prose remark, or a statement carrying an issue noted in the row).
`RESOLVED` — an issue found by the audit and since fixed (see Resolution rows).

Numerics **verify**; they do not prove. Where a statement's true content is an
asymptotic beyond any computable `n`, the audit certifies the exact algebra and the
mechanism, not the asymptotic rate.

---

## E1 — C-EIG, smallest eigenvalue `~ m(n)`  ·  [report](reports/E1.md)  ·  verdict: 9 audited, 8 PROVED, 1 CITED — **SOUND**

| # | Statement | Outcome | Evidence |
|---|---|---|---|
| F1 | Char. polynomial of `H̄ₙ`, `d_nk = Σ T(j,k)/j` | PROVED | `e1_charpoly`: coeff-by-coeff diff = 0 (exact `Fraction`, n≤26) |
| F2 | `det H̄ₙ = det H̃ₙ = m(n)` | PROVED | `e1_charpoly`: exact, n≤64, two algorithms (Bareiss + Faddeev–LeVerrier) |
| F3/L6 | Char. polynomial of `H̃ₙ`, `d̃_nk = Σ|μ|T(j,k)/j` | PROVED | `e1_charpoly`: coeff diff = 0 (exact) |
| L1 | Kernel identity `Σ(−1)^k C(k−1+i,i)T(j,k) = μ^{*(i+1)}−μ^{*i}` | PROVED | `e1_kernel`: residual 0, exact integers, j≤5000, i=0..6 |
| L2/2′ | Series form of the eigencondition (`Φₙ`) | PROVED | `e1_lemmas` (constant term exact) + `e1_eig` (`Φₙ(λ*)=0` to ≤1.5e-14) |
| L3/3′ | Trivial bound `|M_i| ≤ Σ d_i(j)/j ≤ L^i` | PROVED | `e1_lemmas`: full inequality chain verified |
| L4/4′ | `M₂`, `M̃₂` cancellation bounds (hyperbola, g-convolution) | PROVED (mod. CL) | `e1_lemmas`: hyperbola + `(μ∗μ)∗g=ν` exact |
| CL | Classical Mertens bound `|m(x)| ≪ exp(−c₀√log x)` | CITED | classical; correctly flagged cited-not-reproved |
| L5 / Thm 1–2 | Rouché localization: real, simple, minimal, `λ* = m(n)(1+O(exp(−c√log n)))` | PROVED (mechanism) | `e1_eig`: real (`|Im|=0`), simple (gap 63×–1730×), `λ*/m(n)` 0.957→1.007 (n=500…2500) |

## E2 — C-VEC, refutation + corrected expansion  ·  [report](reports/E2.md)  ·  verdict: 8 audited, 8 PROVED — **SOUND**

| # | Statement | Outcome | Evidence |
|---|---|---|---|
| S1 | Lemma V2 (W-formula): `j·vₙ(j) = W_j(λₙ)` | PROVED | `e2_expansion` |
| S2 | Lemma V3 (Taylor data for `W_j`) | PROVED | `e2_expansion` |
| S3 | Theorem E2.1 (corrected two-term expansion) | PROVED | `e2_expansion`: residual/λ² → `(μ^{*3}−μ^{*2})(j)` (rel err ≤0.002; scale sharp) |
| S4 | Corollary 3 (necessity of the `A(j)` weight; primorial witness) | PROVED | `e2_factorization`: `|(μ^{*3}−μ^{*2})(P_r)| = 3^r−2^r` exact, r=1..6 |
| S5 | Theorem E2.2 (C-VEC false already at `i=2`) | PROVED | `e2_expansion`: error order `|m(n)|`; Lemma P min = 1.000288 at n=163829 |
| S6 | Theorem E2.3 (no power better than `n^{−1/2}`) | PROVED (given classical) | by hand against classical inputs |
| S7 | Combinatorial base: `A(j)`, signature invariance, `A(2^t)` | PROVED | `e2_factorization`: exact |
| S8 | Closed form `W_{2^t}(λ) = λ^{t−1}/(λ−1)^t` | PROVED | `e2_factorization`: exact |

## E3 — Redheffer small-eigenvalue product  ·  [report](reports/E3.md)  ·  verdict: 12 audited, 11 PROVED, 1 SKETCH — **SOUND** (gap is an unused, out-of-scope citation)

| # | Statement | Outcome | Evidence |
|---|---|---|---|
| R1 | Fact R1: char. poly decomposition `p_n=(s−1)^{n−m}Q_R`, `c_nk` | PROVED | `e3_charpoly`: exact, n≤160, 5 boundary crossings |
| R2 | Fact R2: dominant eigenvalues `s± = ±√n + ½log n + …` | PROVED (cited; spot-check) | `e3_smallprod`: within ~0.19 error band |
| def | Definition of the small eigenvalues (`m−2` roots of `Q_R`) | PROVED (structural) | — |
| L-R1 | Lemma R1: `Q_R(0)=(−1)^m M(n)`, `det R_n = M(n)` | PROVED | `e3_determinant`: exact, n≤600, two routes |
| mult | Remark: eigenvalue 1 has multiplicity exactly `n−m` | PROVED | `e3_multiplicity`: exact, n≤1025 |
| L-R2 | Lemma R2: `s₊s₋ = −n + O(log²n)` | PROVED | `e3_smallprod` |
| E3 | Theorem E3: `Π_small = −(M(n)/n)(1+o(1))` | PROVED | `e3_smallprod`: ratio 1.0223→1.00009 (n=10³…10⁶) |
| C1 | Corollary 1 (PNT at spectral scale) | PROVED | restatement of Landau |
| C2 | Corollary 2 (one eigenvalue must be small-ish) | PROVED | by hand |
| Rm1 | Remark 1 (why `R_n` has no E1-type theorem) | PROVED (context) | standard fact |
| Rm2 | Remark 2 (sharpness: all error from Lemma R2) | PROVED | — |
| Rm3 | Remark 3 (individual small eigenvalues; Vaughan bounds) | SKETCH-with-gap | secondary-source citation, self-flagged, **unused** in any proof |

## E5 — σ-family + a-point obstruction  ·  [report](reports/E5.md)  ·  verdict: 12 audited, 11 PROVED, 1 CONJECTURE — **SOUND**

| # | Statement | Outcome | Evidence |
|---|---|---|---|
| F1(a) | `det H̄^{(σ)}ₙ = m_σ(n)` | PROVED | `e5_product_scale`: to 1e-15 |
| F1(b) | `|m_σ(n)| ≤ C_δ n^{1−σ} e^{−c₁√log n}` | PROVED | classical-type bound |
| F2.0 | Rankin bound `d_nk(σ) ≤ e·n^{1−σ}(log n+1)^k` | PROVED | — |
| F2 | Dominant pair `s±`, `s₊s₋ = −D(1+o(1))` | PROVED | `e5_product_scale`: dominant pair to 1e-13 |
| F3 | `Π_small = −(1−σ)m_σ(n)/n^{1−σ}(1+o(1))` | PROVED | `e5_product_scale`: ratios reproduce (σ=0: 1.0039 → 1) |
| F3′ | `Π_small → 0 ⟺ M(n)=o(n) ⟺ PNT` | PROVED (encoding, not leverage) | cross-check with E3 `−M(n)/n` |
| F4 | Geometric mean + `σ=1/2` kink | PROVED | `e5_thresholds` |
| F5 | Vertical-line encoding | PROVED (encoding, not leverage) | — |
| (d) | A-point obstruction: exceptional set `{0,1}`, `Sₙ(1)≡0` | PROVED | `e5_resolvent_lambda1`: `Sₙ(1)≡0` to machine precision (λ=1 exceptional) |
| F6/F7 | Fixed-λ limit law | CONJECTURE (labeled) | correctly downgraded by unconditional Voronin obstruction |

*(The report's verdict counts 12 audited; the 10 F-labeled claims above are the
enumerated statements — `e5_thresholds` additionally reproduces `ζ(σ*)=−3` at
σ*=0.71881 and `λ_c(0.9)=−0.12034`.)*

## E7 — extreme singular values at complex `s`  ·  [report](reports/E7.md)  ·  verdict: 12 audited, 10 PROVED, 1 SKETCH→RESOLVED, 1 CONJECTURE — **SOUND** (post-fix)

| # | Statement | Outcome | Evidence |
|---|---|---|---|
| E7.0 | Trivial and CL-size bounds on `m_s` | PROVED | `e7_svd_growth` |
| E7.1 | Exact Sherman–Morrison inverse | PROVED | `e7_sherman_morrison`: to ~1e-15 (complex `s`) |
| E7.2(a) | `‖g_s‖² = B_{σ₀} + O(n^{1−2σ₀})` | PROVED | `e7_svd_growth` |
| E7.2(b) | Schur norm bound (superseded by Fact H) | PROVED | `e7_hilberdink_normgrowth` (norm growth check) |
| E7.2(c) | `‖w‖² = K_s·n·(1+o(1))` | PROVED | `e7_wnorm_bracket`: bracket `1−2Re m_s(n)=O(n^{1−σ₀})` |
| E7.3 | Smallest singular value `≍ |m_s(n)|/√n` | **RESOLVED** (was SKETCH) | `e7_svd_growth`: `σ_min·√(B K n)/|m_s(n)|→1`; range reconciled to `(1/2,1]` via Fact H (see Resolution) |
| E7.4 | Largest singular value `~ √(n−1)` | PROVED | `e7_svd_growth`: `σ_max/√(n−1)→1` |
| E7.5 | `σ=1` explicit constants `B₁,K₁` | PROVED | `e7_svd_growth`: `K₁=0.546014`, `B₁=1.519818` reproduced |
| E7.6 | Non-normality quantified (`Θ(√n)` gap) | PROVED | combines E7.3/E7.5 |
| E7.7 | Condition number ⟺ PNT (at `s=1`) | PROVED | derived from E7.3/E7.4 |
| E7.8 | Punctured line `Re s=1` degeneracy | PROVED | given Fact L |
| §6.5 | Punctured-line limit law | CONJECTURE (labeled) | research-grade, explicitly open |

## E8 — singular vectors, trichotomy, exact identity  ·  [report](reports/E8.md)  ·  verdict: 9 audited, 7 PROVED, 2 SKETCH — **SOUND** (post-fix; threshold resolved, 2 SKETCH are prose remarks)

| # | Statement | Outcome | Evidence |
|---|---|---|---|
| E8.1 | Top-pair alignment lemma (Weyl + sin∠ bounds) | PROVED | `e8_alignment` |
| E8.2 | Minimal pair (Möbius in, Mertens out; incl. degenerate `m=0`) | **RESOLVED** (was SKETCH on threshold) | `e8_alignment`: sin∠→0; range reconciled to `(1/2,1]` (see Resolution) |
| E8.3 | Maximal pair (trivial, arithmetic-free) | PROVED | `e8_alignment` |
| E8.4 | Exactly one determinant-scale small singular value | PROVED | `e8_reciprocity` |
| E8.5 | Trichotomy (shape of the singular spectrum) | PROVED | `e8_reciprocity` |
| E8.6a | Exact identity `⟨g_s, w̄⟩ = M₂^{(s)}(n) − 1` | PROVED | `e8_identity`: to ~2e-16 (real and complex `s`), two code paths |
| E8.6b | `M₂^{(s)}(n) = o(√n)` for all `σ₀ ∈ (1/2,1]` | PROVED | `e8_identity`: worst-case cancellation-free stress test |
| Rm1 | Remark 1 (non-normality localized) | SKETCH (prose) | asserted, not fully re-derived in-doc |
| Rm2 | Remark 2 (`σ=0` excluded, honestly) | SKETCH (prose) | asserted, not fully re-derived in-doc |

---

## Resolutions (issues found by the audit, since fixed)

| ID | Issue | Fix |
|---|---|---|
| E7.3 / E8.2 | Proof notes stated the smallest-singular-value / minimal-pair results only for `σ₀∈(2/3,1]` unconditionally (RH-conditional below), while the paper states them unconditionally on the full `σ₀∈(1/2,1]`. | Reconciled to the paper: added **Fact H (Hilberdink)** + domination lemma E7.2′ (`‖A(f_s)‖,‖A(g_s)‖ ≤ Φ_{σ₀}(n)=n^{o(1)}`); notes now state the full range with `θ_n=O(|m_s(n)|n^{−1/2+o(1)})`; former boundary kept as a historical note. Fact H is a classical citation (upper bound uses PNT). Post-fix: **SOUND**. |

## Totals

60 enumerated statement-entries across the six documents (per-report verdict
tallies are authoritative: E5's report counts 12 audited, splitting two of the
rows below). Every entry carries an outcome above;
no statement is in an unresolved ERROR state. The only audit-found issue (the E7.3 /
E8.2 range) is reconciled. Remaining non-blocking items: E3 Remark 3's unused
Vaughan citation (out of scope); labeled conjectures E5 F6/F7 and E7 §6.5 (correctly
open). Reproducibility of the numerical layer: **9/9 probes PASS** (see
[reproduction.md](reports/reproduction.md)).
