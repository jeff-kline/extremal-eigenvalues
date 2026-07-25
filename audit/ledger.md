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

## E9 — fixed-character Dirichlet transfer change set · adversarial audit 2026-07-24

**Frozen scope.** Only the newly added character-transfer material was reviewed:
the abstract/introduction/result summary; Section 13 (Fact D, Theorem 17,
Corollary 10, and Remark 15); the character numerical subsection and manuscript
ledger rows; `code/probe9.py` and `code/out/probe9.txt`; the registration/count
edits in `code/run_all.py`, `code/REPRODUCE.md`, and `README.md`; and privacy
properties of the generated PDF/build artifacts implicated by these changes.
No earlier theorem or proof was reopened.

**Independence.** Three fresh subagents independently handled mathematical
gatekeeping, computational/reproducibility falsification, and privacy/security.
They made no edits and used no Git. The root agent adjudicated and applied the
localized repairs below; the original findings remain recorded.

### Mathematical gate

| ID | Statement/check | Audit outcome | Evidence and disposition |
|---|---|---|---|
| E9-M1 | Definitions, dimensions, divisor indexing, complete multiplicativity with zeros, and `g_chi=mu f_chi` | PROVED | Fresh reconstruction; valid for primitive and imprimitive nonprincipal characters. |
| E9-M2 | `B_chi=(15/pi^2) product_(ell|q)(1+ell^-2)^-1` and positivity/finiteness of `B_chi,K_chi` | PROVED | Euler factors and the `t=1` term checked independently. |
| E9-M3 | Fixed-character limit `m_chi(x)->1/L(1,chi) != 0` | CITED / SOUND | Zero-free line plus Abel summation is correct for fixed `chi`; no conductor-uniformity is used. Davenport locator remains non-pinpoint and is explicitly marked pending in the manuscript ledger. |
| E9-M4 | Determinant, row identity, and Sherman--Morrison inverse (C1)--(C2) | PROVED | Reconstructed algebraically and checked for real and nonreal characters; the plain transpose `w_chi^T` is correct. |
| E9-M5 | Norm limits and extreme singular-value/condition-number formulas (C3)--(C5) | PROVED | `||g||^2=B+O(n^-1)`, `||w||^2=Kn+O_chi(sqrt n)`, and rank-one perturbation ratios checked. |
| E9-M6 | Singular-vector orientations and eventual simplicity (C6) | PROVED | Right minimum tends to `g_chi`, left minimum to `conj(w_chi)`; largest pair has the stated orientation. |
| E9-M7 | Display (C9) printed `||A(g_chi)||le Phi_1(n)` | RESOLVED | MINOR typesetting defect: missing backslash before `le`. Repaired to `\le`. |
| E9-M8 | Zero-determinant kernel sentence attributed the left kernel to “(C1) and its transpose” | RESOLVED | MINOR reasoning-description defect. Replaced by the explicit identities `ker H=span(g_chi)` and `ker H*=span(conj(w_chi))`, with the second attributed to the left-row computation. |
| E9-M9 | Complex near-orthogonality identity (C10) and `O_chi(log n/sqrt n)` angle | PROVED | Primitive quartic character modulo 5 gave C10 residual `9.502e-16` under the manuscript's linear-in-first inner-product convention. |
| E9-M10 | Odd-prime quadratic supply, `D_p=(-1)^((p-1)/2)p`, and both class-number formulas | PROVED / CITED | Infinite source, natural-index distinctness, Euler factor, discriminants, and real/imaginary factors checked. |
| E9-M11 | “Recover class-number/regulator data” | RESOLVED / QUALIFIED | The spectral constant alone contains `K_chi`. Abstract now says that `L(1,chi)` is obtained after dividing `kappa/n` by `sqrt(B_chi K_chi)`; no new class-number formula is claimed. |
| E9-M12 | Prior-art/novelty status | UNRESOLVED | Cardon's determinant framework is cited (DOI 10.1016/j.jnt.2009.05.013). Metadata searches found no direct inverse/SVD match, but a non-finding is not novelty proof. “New arithmetic parameters” was replaced by the factual “conductor parameters.” |
| E9-M13 | First repair said normalization by `B_chi K_chi` and described probe coverage as C1--C6 | RESOLVED ON RE-AUDIT | Corrected normalization to division by `sqrt(B_chi K_chi)` and narrowed coverage to C1--C2, finite-`n` C3, C4 scale, minimal-vector C6, and C10. |

### Computational and reproducibility gate

| ID | Finding/check | Audit outcome | Evidence and disposition |
|---|---|---|---|
| E9-C1 | Legendre implementation, first ten odd primes, Möbius sieve, table, inverse, and negative control | PROVED | Independent residue-set/trial-factor checks; exact rational controls for `p=3,5,7,11` at `n=7,12`; all printed `n=240` values reproduced. |
| E9-C2 | Original criteria could also pass for principal characters | RESOLVED | MEDIUM false-pass vulnerability. Added independent primality, quadratic-residue, nonprincipality, and zero-period-sum assertions. |
| E9-C3 | Original probe exercised only real quadratic characters and C1--C3 | RESOLVED | MEDIUM coverage gap. Added a semantically validated primitive order-four character modulo 5 testing C1--C2, the finite-`n` C3 formula, C4 scale, the minimal-vector part of C6, and C10. At `n=240`: inverse residual `1.041e-13`, `sigma_min`/prediction `0.9958215`, `sigma_max/sqrt(n-1)=1.0042464`, right/left cosines `0.9978938/0.9967201`; wrong unconjugated-left cosine `0.9364235`. The guard requires a positive conjugation-separation margin. |
| E9-C4 | `run_all.py` omitted probe9 from internal FAIL scanning | RESOLVED | MEDIUM harness false-pass if both reference and regenerated output contained FAIL. Probe9 was added to `INTERNAL_VERDICT_PROBES`. |
| E9-C5 | “10 probes (probe1...probe9)” hid the `probe8b` entry | RESOLVED | LOW documentation ambiguity. Enumerations now say probe1--probe8, probe8b, and probe9. |
| E9-C6 | Numerical prose could imply coverage of the whole theorem | RESOLVED | README, reproduction guide, numerical paragraph, and manuscript ledger now state the bounded quadratic/nonreal controls precisely. Numerics remain guards, not proof or source supply. |
| E9-C7 | Conditioning and singular-value separation at tested sizes | PASS | Condition numbers approximately 92--219 (`n=120`) and 186--486 (`n=240`); next-to-smallest/smallest gap at least 6.40 at `n=240`. |
| E9-C8 | First complex-control repair could itself pass after replacement by the principal character modulo 5 | RESOLVED ON RE-AUDIT | MEDIUM second-order false-pass. Added order-four/nonreal/multiplicativity/zero-sum validation to `overall_ok` and required the correct conjugated-left cosine to exceed the wrong-left cosine by more than 0.03. |

### Privacy and security gate

| ID | Finding/check | Audit outcome | Evidence and disposition |
|---|---|---|---|
| E9-P1 | Secrets or private content in changed source/docs/probe/saved output/PDF | PASS | No credentials, keys, tokens, passwords, private-key material, emails, IPs, home paths, Codex traces, external-request traces, or high-entropy secret candidates. Public author/citation/GitHub identifiers are intentional scholarly identifiers. |
| E9-P2 | Generated LaTeX log contains an absolute home path and toolchain paths | OPEN — RELEASE HYGIENE | MEDIUM. `paper/extremal-eigenvalues.log` exposes a `/Users/<local-user>/.texlive2021/...` path, exact build time/tool versions, and `/opt/local/...`. Keep local for audit evidence; exclude or sanitize build logs before any publication/staging. |
| E9-P3 | PDF build fingerprint | ACCEPTED / DEFERRED | LOW. PDF metadata contains exact creation/modification time and pdfTeX producer; visible manuscript date is intentional. Scrub only for reproducible/low-fingerprint release artifacts. |
| E9-P4 | macOS extended attributes on PDF | ACCEPTED / DEFERRED | LOW. Preview/quarantine provenance and opaque timestamps are not embedded and normally do not travel through Git; strip before direct archive/cloud distribution if desired. |
| E9-P5 | Harness prints `sys.executable` | NOTE — PRE-EXISTING | A shared transcript could expose an interpreter path, but no such transcript is present and this behavior was not introduced by the character patch. |
| E9-P6 | Probe/harness security behavior | PASS | Probe9 has no network, subprocess, environment, or untrusted-input behavior and writes only its script-relative output. Fixed probe registration creates no command-injection path. PDF has no embedded files, JavaScript, forms, encryption, or external links. |
| E9-P7 | Post-repair ledger/privacy regression check | PASS | The ledger uses `/Users/<local-user>/...` and does not repeat the actual username; expanded quartic output and repaired artifacts add no secrets or private paths. The build-log exclusion remains open. |

### Post-repair verification

| ID | Check | Outcome | Evidence |
|---|---|---|---|
| E9-V1 | Direct repaired probe9 run | PASS | Seven internal PASS verdicts, zero FAIL; exact/nonreal values match `code/out/probe9.txt`. |
| E9-V2 | Reference-change detection | PASS | The first suite run after adding the quartic semantic line rejected probe9 because the old reference had 31 lines and regenerated output had 32; the harness restored the reference as designed. |
| E9-V3 | Final full reproducibility suite | PASS | `SUMMARY: 10/10 probes PASS` in 195.8 s; probe9 reported seven internal PASS and zero FAIL. |
| E9-V4 | Harness robustness regression | PASS | `code/test_run_all.py`: interrupt restoration PASS; concurrent-run refusal PASS; OVERALL PASS. |
| E9-V5 | Manuscript build and visual inspection | PASS | Two clean pdfLaTeX passes, 50 pages, no undefined references/errors/oversized floats; abstract and affected theorem/numerical/ledger pages visually inspected. |
| E9-V6 | Independent repair re-audits | PASS | Mathematical, computational, and privacy reviewers each returned final PASS after the second repair round. |

### Admission record

- Independence: `FRESH-AGENT` (three separated review roles)
- Typing: `REPAIR -> PASS`
- Seed supply: `PASS`
- Witness supply: `PASS`
- Output occupation: natural matrices `PASS`; distinct singular spectra `UNKNOWN`
- Obstruction escape: `PASS` for fixed characters; growing conductor remains outside scope
- Prior-art adjacency: `UNRESOLVED`
- Computational scale: `REPAIR -> PASS` inside the bounded quadratic/quartic controls
- Falsification attempts: principal-character substitution (original probe falsely
  passed, now blocked); primitive quartic character modulo 5 (the theorem's
  complex identities and orientations passed)
- Synthesis attempt: independent reconstruction of the divisor inverse,
  Sherman--Morrison term, norm limits, SVD orientation, and quadratic
  specialization
- Earliest failing gate: original presentation/typing at (C9) and the zero-kernel
  sentence; both repaired
- Surviving contribution: complete fixed-character extreme-singular-pair theorem
  and quadratic prime-conductor specialization
- Mathematical verdict after localized repair: `ADMIT-BOUNDED`
- Publication/novelty verdict: `PARK` any novelty headline until theorem-level
  citation-forward prior-art review; exclude build logs before release

### Supply-first assessment

| Item | Finding |
|---|---|
| Declared target | Fixed-character all-ones-row divisor matrices with certified extreme singular values, vectors, and normalized condition-number limits |
| Certified source | Legendre characters `chi_p` for every odd prime `p` |
| Transfer | `f_chi(k)=chi(k)/k` followed by the uniform row-one matrix construction |
| Transfer theorem | Complete multiplicativity plus fixed-character reciprocal-sum boundedness imply (C1)--(C6) |
| Parameter image | `p -> (q,D)=(p,(-1)^((p-1)/2)p)`, with every dimension `n>=1` |
| Supply grade | **Strong** |
| Realization/equivalence yield | Every odd prime survives; naturally indexed matrices are pairwise distinct. Singular-spectrum equivalence growth is unproved; conjugate characters alias |
| Novelty/parameter yield | Infinite conductor image; no new matrix dimensions; literature novelty unresolved |
| Missing bridge | No `q=q(n)` uniformity, no pairwise-distinct-spectrum theorem, and no completed theorem-level prior-art audit |
| Verdict | Continue the fixed-character theorem after repair; park broader novelty claims |

---

## E10 — novelty audit of the E9 fixed-character transfer · 2026-07-25

**Frozen scope.** This audit covers only the new material already delimited in
E9: the all-ones-row Dirichlet-character matrix, its determinant/row/inverse
identities, fixed-character extreme singular values and vectors, normalized
condition-number limit, and quadratic prime-conductor/class-number
specialization. Earlier manuscript results were not reopened.

**Method and independence.** Three fresh reviewers independently searched (i)
Cardon's citation graph and exact Dirichlet-matrix formulations, (ii) the
Redheffer/multiplicative-Toeplitz singular-value literature, and (iii) the
Dirichlet-character and class-number literature. The root agent compared the
reports claim by claim. Reviewers made no edits and used no Git. In this entry,
`PROVED` means that an earlier source containing the claimed mechanism was
located, `SOURCE-NEGATIVE` means that no equivalent statement was found in the
specified search corpus, and `UNRESOLVED` means that publication priority is
not certified. A source-negative search is not a proof of novelty.

### Claim decomposition and closest-result comparison

| ID | New-work claim | Closest prior result and difference | Novelty disposition |
|---|---|---|---|
| E10-N1 | The all-ones-row matrix class and `det Hbar_n^(chi)=m_chi(n)` | Camargo's displayed `D(n,alpha,g)` is the same bordered divisor matrix for `alpha=1`, `g(k)=chi(k)/k`, and his determinant formula gives the same partial Dirichlet-inverse sum. Cardon's Theorem 2.1 gives it after transpose and specialization. | **PROVED KNOWN.** Neither the matrix class nor determinant may carry novelty weight. |
| E10-N2 | `Hbar_n^(chi) g_chi=m_chi(n)e_1` | No verbatim statement was located in Cardon, Camargo, or their inspected adjacency. It is an elementary Dirichlet-inverse computation inside their framework. | **SOURCE-NEGATIVE**, but routine and weak as a standalone contribution. |
| E10-N3 | Exact inverse (C2) | The inverse of the triangular divisor matrix is the Dirichlet-inverse matrix; Cardon's determinant proof uses the corresponding inverse/rank-one structure. The displayed bordered inverse was not located verbatim, but follows directly from Sherman--Morrison. | **SOURCE-NEGATIVE** for the exact display; known mechanism, not novelty-bearing by itself. |
| E10-N4 | `sigma_min(Hbar_n^(chi)) ~ 1/(abs(L(1,chi)) sqrt(B_chi K_chi n))` | Hilberdink treats singular values of the unbordered multiplicative-Toeplitz/divisor matrix in a divergent-square-sum regular-variation regime. Here `sum abs(chi(k)/k)^2` converges and the all-ones border is decisive. Cheon--Kim and Bordelles--Cloitre use smallest singular values for different Redheffer-type bounds/RH criteria and give no matching asymptotic or constant. | **SOURCE-NEGATIVE.** Strongest scalar candidate in the audited new work; universal priority remains **UNRESOLVED**. |
| E10-N5 | `sigma_max(Hbar_n^(chi)) ~ sqrt(n)` and the largest singular-vector orientations | Clement--Steinerberger study the largest singular vector of the ordinary unweighted Redheffer matrix and obtain a different arithmetic approximation. No fixed-character match was found. In the present matrix the result is largely rank-one dominance. | **SOURCE-NEGATIVE**, but weak separately. |
| E10-N6 | `kappa(Hbar_n^(chi))/n -> abs(L(1,chi)) sqrt(B_chi K_chi)` | No equivalent condition-number/`L(1,chi)` theorem was found. This is derivative of E10-N4 and E10-N5 rather than an independent mechanism. | **SOURCE-NEGATIVE**; exact route potentially distinctive, priority **UNRESOLVED**. |
| E10-N7 | Minimal right/left singular vectors tend to the normalized twisted-Mobius and reciprocal-sum profiles | No equivalent arithmetic orientation theorem was found. Wedin/rank-one perturbation theory is standard; the explicit arithmetic profiles are the distinctive content. | **SOURCE-NEGATIVE**; part of the viable combined theorem. |
| E10-N8 | The combined fixed-character C3--C6 package | No inspected source combines the explicit smallest constant, largest scale, normalized condition number, and both extreme singular pairs for the all-ones-row `chi(k)/k` matrix. | **SOURCE-NEGATIVE** in the audited corpus; strict novelty/priority **UNRESOLVED**. |
| E10-N9 | Legendre characters at every odd prime give an infinite conductor supply; the formulas for `D_p`, `B_chi_p`, and natural matrix distinctness | Primitive quadratic characters, fundamental discriminants, infinitude of primes, Euler-factor deletion, and first-zero distinctness are classical or elementary. | **PROVED KNOWN.** Valid supply, not novelty-bearing. |
| E10-N10 | Character-twisted Redheffer/divisor matrices | Cardon's arbitrary Dirichlet coefficients already contain the specialization. A public 2016 Math StackExchange construction explicitly uses a `chi`-Redheffer matrix and determinant `sum mu(n)chi(n)` (unscaled and non-refereed). | **PROVED KNOWN** as a general idea; an exact peer-reviewed scaled-character match beyond Cardon's framework is **UNRESOLVED**. |
| E10-N11 | Recovering `L(1,chi_p)` and quadratic class-number/regulator data from the normalized condition number | Dirichlet's class-number formulas are classical. Molteni and Guo, among others, already connect character-based finite matrices/determinants with Dirichlet `L`-values and class numbers. No source was found using this particular bordered divisor-matrix condition-number limit. | Broad matrix-to-class-number interpretation **PROVED KNOWN**; exact condition-number route **SOURCE-NEGATIVE**. |
| E10-N12 | Conjugate characters have identical singular spectra | Immediate from entrywise conjugation. | **PROVED KNOWN/elementary**; not novelty-bearing. |

### Primary and closest sources checked

1. D. A. Cardon, “Matrices related to Dirichlet series,” *J. Number
   Theory* **130** (2010), 27--39,
   [doi:10.1016/j.jnt.2009.05.013](https://doi.org/10.1016/j.jnt.2009.05.013),
   [arXiv:0809.0076](https://arxiv.org/abs/0809.0076). Theorem 2.1 is
   the determinant ancestor; the paper treats characteristic polynomials and
   ordinary eigenvectors, not the E10 extreme-SVD package.
2. A. Pierro de Camargo, “Dirichlet matrices: Determinants, permanents and the
   Factorisatio Numerorum problem,” *Linear Algebra Appl.* **628** (2021),
   115--129,
   [doi:10.1016/j.laa.2021.07.006](https://doi.org/10.1016/j.laa.2021.07.006).
   Equations (1)--(2) give the closest exact matrix formulation. This source
   was absent when audited and was added to the scope remark after the audit.
3. T. Hilberdink, “Singular values of multiplicative Toeplitz matrices,”
   *Linear Multilinear Algebra* **65** (2017), 813--829,
   [doi:10.1080/03081087.2016.1204978](https://doi.org/10.1080/03081087.2016.1204978),
   [repository record](https://centaur.reading.ac.uk/66059/). Closest
   unbordered divisor-matrix SVD source; different norm regime and no E10
   constants or vectors.
4. T. Hilberdink and A. Pushnitski, “Spectral asymptotics for a family of LCM
   matrices,” *St. Petersburg Math. J.* **34** (2023), 463--481,
   [doi:10.1090/spmj/1764](https://doi.org/10.1090/spmj/1764),
   [arXiv:2110.14323](https://arxiv.org/abs/2110.14323); and A. Pushnitski,
   “Three families of matrices,” *Expositiones Math.* **42** (2024), 125546,
   [doi:10.1016/j.exmath.2024.125546](https://doi.org/10.1016/j.exmath.2024.125546),
   [arXiv:2401.14802](https://arxiv.org/abs/2401.14802). These cover
   related self-adjoint LCM/multiplicative-Toeplitz spectral theory, not the
   bordered fixed-character theorem.
5. O. Bordelles and B. Cloitre, “A matrix inequality for Mobius functions,”
   *JIPAM* **10** (2009), Article 62,
   [EuDML 230674](https://eudml.org/doc/230674); and G.-S. Cheon and H. Kim,
   “Mertens equimodular matrices of Redheffer type,” *Linear Algebra Appl.*
   **572** (2019), 252--272,
   [doi:10.1016/j.laa.2019.03.009](https://doi.org/10.1016/j.laa.2019.03.009).
   These use singular-value inequalities or smallest singular values in
   different Redheffer-type problems, without character constants or the E10
   asymptotics.
6. F. Clement and S. Steinerberger, “On the largest singular vector of the
   Redheffer matrix,” *Linear Algebra Appl.* **725** (2025), 96--114,
   [doi:10.1016/j.laa.2025.07.003](https://doi.org/10.1016/j.laa.2025.07.003),
   [arXiv:2502.09489](https://arxiv.org/abs/2502.09489). Most recent direct
   Redheffer/SVD comparison located; unweighted and materially different.
7. J. Kline, “On the eigenstructure of sparse matrices related to the prime
   number theorem,” *Linear Algebra Appl.* **584** (2020), 409--430,
   [doi:10.1016/j.laa.2019.09.022](https://doi.org/10.1016/j.laa.2019.09.022),
   and “A sparser matrix representation of the Mertens function,”
   [doi:10.1016/j.laa.2019.07.021](https://doi.org/10.1016/j.laa.2019.07.021).
   These concern ordinary eigenstructure/Mertens representations, not the E10
   SVD/conditioning theorem.
8. G. Molteni, “About two trigonometric matrices,” *Linear Algebra Appl.*
   **382** (2004), 39--59,
   [doi:10.1016/j.laa.2003.12.016](https://doi.org/10.1016/j.laa.2003.12.016),
   and X. Guo, “Determinants of trigonometric functions and class numbers,”
   *Linear Algebra Appl.* **653** (2022), 33--43,
   [doi:10.1016/j.laa.2022.08.001](https://doi.org/10.1016/j.laa.2022.08.001).
   These defeat any broad claim of a first matrix realization of Dirichlet
   `L`-values or class-number data.
9. P. G. L. Dirichlet, “Recherches sur diverses applications de l'Analyse
   infinitesimale a la theorie des Nombres,” *J. reine angew. Math.* **19**
   (1839), 324--369,
   [doi:10.1515/crll.1839.19.324](https://doi.org/10.1515/crll.1839.19.324),
   with its 1840 continuation. This is the classical source of the quadratic
   class-number formulas; no new number-theoretic identity is claimed here.
10. J. Sherman and W. J. Morrison, “Adjustment of an inverse matrix
    corresponding to a change in one element of a given matrix,” *Ann. Math.
    Statist.* **21** (1950), 124--127,
    [doi:10.1214/aoms/1177729893](https://doi.org/10.1214/aoms/1177729893),
    and P.-A. Wedin, “Perturbation bounds in connection with singular value
    decomposition,” *BIT* **12** (1972), 99--111,
    [doi:10.1007/BF01932678](https://doi.org/10.1007/BF01932678). These are
    the standard linear-algebra mechanisms behind the inverse and angle steps.

**Public-disclosure check.** A non-refereed 2016 Math StackExchange answer,
[“A question on Farey sequences”](https://math.stackexchange.com/questions/1851607/a-question-on-farey-sequences),
explicitly constructs a character-twisted Redheffer matrix. It is evidence
against claiming the twist itself, not peer-reviewed authority for the E10
SVD theorem.

### Search record and limitations

Coverage date: **2026-07-25**. Surfaces searched independently included arXiv
metadata/full text, OpenAlex and Cardon's citation graph, Crossref/DOI and
publisher pages, EuDML, MathNet, institutional repositories, and web-indexed
zbMATH/MathSciNet metadata. Citation-forward trails were checked from Cardon,
Camargo, Hilberdink, Pushnitski, Kline, Cheon--Kim, Bordelles--Cloitre, and
Clement--Steinerberger, including a separate 2025--2026 sweep.

Representative query families were:

- `"Matrices related to Dirichlet series" inverse/singular values/condition number/Dirichlet character`;
- `"Dirichlet matrices" determinant/permanent/inverse/singular values` and
  `"D(n, alpha, g)" singular values/inverse`;
- `"Dirichlet character" Redheffer/singular values/divisor matrix/multiplicative Toeplitz`;
- `"twisted Redheffer"`, `"Legendre" "Redheffer"`, and
  `"mu(n) chi(n)/n" matrix`;
- `"L(1, chi)" condition number/smallest singular value/singular vector/matrix`;
- `"smallest singular value" Redheffer`, `"condition number" Redheffer`, and
  `rank-one perturbation divisor matrix condition number`;
- `Dirichlet character GCD/LCM matrix eigenvalues/singular values`; and
- `class number singular value/condition number/arithmetic matrix`.

The arXiv API returned no result for the exact combinations
`"Dirichlet character" AND Redheffer`, `twisted AND Redheffer`, or
`"L(1,chi)" AND matrix`; these are supporting nonfindings only because notation,
terminology, indexing, unpublished work, and inaccessible full text can hide a
match. The audit did not claim exhaustive coverage of all books, theses,
non-indexed journals, or non-English literature.

### Adjudicated novelty verdict

- **Overall priority: `UNRESOLVED`.** No “first,” “new,” or priority claim is
  authorized by this audit.
- **Exact combined theorem: `SOURCE-NEGATIVE`** in the corpus above. The
  potentially original content is the combined fixed-character C3--C6
  transfer, especially the explicit minimum-singular-value constant and
  twisted-Mobius/reciprocal-sum minimal singular vectors.
- **Known/routine components:** the matrix/determinant framework, Dirichlet
  inverse, Sherman--Morrison step, fixed-character `L(1,chi)` convergence,
  Euler products, rank-one/Wedin perturbation, quadratic supply, class-number
  formulas, and the broad idea of character matrices encoding `L`-values.
- **Derivative results:** the largest scale is a rank-one-dominance consequence,
  and the normalized condition number follows by quotient once the two extreme
  asymptotics are known.
- **Citation finding:** Camargo 2021 is a materially closer exact-matrix source
  than Cardon alone, and Clement--Steinerberger 2025 is the most recent direct
  Redheffer singular-vector adjacency. Both were added after this audit to the
  scope remark, with the determinant/matrix class disclaimed and the spectral
  differences stated explicitly.
- **Safe manuscript wording:** “Within the primary and citation-forward
  literature searched through 25 July 2026, we found no prior statement of the
  combined extreme singular-value asymptotics, normalized condition-number
  limit, and explicit extreme singular-vector orientations for the all-ones-row
  Dirichlet matrix with coefficients `chi(k)/k`.”
- **Admission:** mathematical theorem `ADMIT-BOUNDED`; the two citation repairs
  are complete, but novelty headline remains `PARK` until a subject expert or
  formal bibliographic review independently confirms the comparison.

**Audit-integrity/privacy check.** This delta adds only public bibliographic
metadata, public URLs, generic search strings, and claim comparisons. It adds
no local path, username, credential, secret, personal contact detail, or Git
state. Existing E9 privacy findings are unchanged.

---

## E11 — final origin-readiness pass · 2026-07-25

**Scope.** Final delta-only pass over the fixed-character manuscript changes,
their new references and literature comments, probe/harness registration,
documentation, built PDF, and public audit record. Earlier mathematics was not
re-audited. No Git, staging, commit, push, or origin operation was performed.

| ID | Release check | Outcome | Evidence and disposition |
|---|---|---|---|
| E11-V1 | Full numerical reproduction | **PASS** | `python3 code/run_all.py`: `SUMMARY: 10/10 probes PASS` in 196.5 s. Probe9 returned seven internal PASS and zero FAIL. Reference-output restoration completed normally. |
| E11-V2 | Harness failure safety | **PASS** | `code/test_run_all.py`: interrupted-probe restoration PASS; concurrent-run refusal PASS; overall PASS. |
| E11-V3 | Manuscript build | **PASS** | Two final noninteractive `pdflatex` passes completed: 50 pages, no undefined citation/reference, LaTeX error, emergency stop, or fatal error. Existing non-blocking box/bookmark warnings remain outside this delta. |
| E11-V4 | Abstract/result consistency | **PASS** | The abstract states the fixed-character extreme singular values/vectors, normalized condition-number limit, infinite quadratic supply, and explicitly normalized `L(1,chi)`/class-number consequence. It makes no “first” or priority claim. |
| E11-V5 | Prior-art comments and references | **PASS** | Scope remark cites Camargo for the exact bordered matrix, Cardon for the determinant framework, and Clement--Steinerberger for the distinct ordinary-Redheffer largest-vector result. Bibliography entries resolve and render. |
| E11-V6 | Visual PDF inspection | **PASS** | Fresh renders of the abstract (p. 1), character scope/citations (p. 41), and references (pp. 49--50) show legible text, intact equations, resolved links, consistent margins, and no clipping or overlap. |
| E11-P1 | Sendable-source privacy scan | **PASS** | Explicit candidate sources/docs/probes/output were scanned for the local username/home path, common credential/key formats, private-key markers, and assignment-form password/token/secret strings; no match. |
| E11-P2 | PDF privacy/security | **PASS WITH ACCEPTED FINGERPRINT** | Extracted PDF text has no local path or secret-pattern match. `pdfinfo`: blank author/title/subject/keywords, no forms, JavaScript, encryption, or suspect objects. It retains the expected pdfTeX producer and build timestamps already accepted in E9-P3. |
| E11-P3 | Artifact exclusion | **PASS / REPAIRED** | `.aux`, `.log`, `.out`, virtual environments, and Python caches were already ignored. Added `tmp/` to `.gitignore` so local rendered review pages cannot be swept into an origin update. The finished PDF remains intentionally includable. |

**Final verdict.** The reviewed change set is **READY FOR LOCAL STAGING** and,
after inspection of the eventual staged file list, **READY FOR ORIGIN**. The
mathematical SVD result remains proved under E9; the novelty posture remains
E10's `SOURCE-NEGATIVE` exact theorem / `UNRESOLVED` universal priority. The
only remaining scholarly housekeeping item in this delta is the already
disclosed non-pinpoint Davenport locator; it does not affect correctness.

---

## Resolutions (issues found by the audit, since fixed)

| ID | Issue | Fix |
|---|---|---|
| E7.3 / E8.2 | Proof notes stated the smallest-singular-value / minimal-pair results only for `σ₀∈(2/3,1]` unconditionally (RH-conditional below), while the paper states them unconditionally on the full `σ₀∈(1/2,1]`. | Reconciled to the paper: added **Fact H (Hilberdink)** + domination lemma E7.2′ (`‖A(f_s)‖,‖A(g_s)‖ ≤ Φ_{σ₀}(n)=n^{o(1)}`); notes now state the full range with `θ_n=O(|m_s(n)|n^{−1/2+o(1)})`; former boundary kept as a historical note. Fact H is a classical citation (upper bound uses PNT). Post-fix: **SOUND**. |
| E9-M7 / E9-M8 | Character theorem had a malformed `\le` display and an imprecise transpose explanation for the left kernel. | Corrected (C9); stated both exact kernels and attributed the left one to the left-row computation. |
| E9-C2 / E9-C3 | Probe9 could not reject a principal-character substitution and did not exercise complex conjugations. | Added semantic Legendre guards and a primitive quartic-mod-5 control for exact identities, both extremes, vector orientations, and C10. |
| E9-C8 | The first quartic repair could still pass if silently replaced by a principal character. | Added nonreal/order-four/multiplicativity/zero-sum validation and a conjugation-separation threshold. |
| E9-C4 / E9-C5 / E9-C6 | Harness did not inspect probe9's internal FAIL, probe enumeration was ambiguous, and prose coverage was too broad. | Added probe9 verdict enforcement; enumerated probe8b explicitly; narrowed all numerical-coverage statements. |
| E9-M11 / E9-M12 | Class-number phrasing hid the `sqrt(B_chi K_chi)` normalization and “new arithmetic parameters” could imply unproved novelty. | Made the normalization explicit and replaced the novelty-adjacent phrase with “conductor parameters”; novelty remains `UNRESOLVED`. |
| E10 citation finding | Camargo 2021 is the closest exact-matrix source, while Clement--Steinerberger 2025 is the closest recent Redheffer singular-vector comparison; neither was cited in the new scope remark. | Added both references and a comparison paragraph: the matrix/determinant are expressly prior art, and the 2025 result is distinguished from the fixed-character minimum singular value, minimal pair, and condition-number constant. |

## Totals

60 enumerated statement-entries across the six documents (per-report verdict
tallies are authoritative: E5's report counts 12 audited, splitting two of the
rows below). Every entry carries an outcome above;
no statement is in an unresolved ERROR state. The earlier E7.3/E8.2 range issue
and all localized E9 mathematical/computational defects are reconciled.
Remaining non-blocking items: E3 Remark 3's unused Vaughan citation (out of
scope); labeled conjectures E5 F6/F7 and E7 §6.5 (correctly open); E9/E10
publication priority (unresolved, with the exact C3--C6 theorem source-negative
in the audited corpus); the Davenport pinpoint citation; and E9
release-hygiene exclusion of generated
build logs. E9--E11 add delta-only adversarial/release audits
without changing the earlier
per-report counts. Reproducibility of the numerical layer: **10/10 probes PASS** (see
[reproduction.md](reports/reproduction.md)).
