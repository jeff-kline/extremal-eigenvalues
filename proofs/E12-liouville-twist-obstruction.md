# E12 — The Liouville-twist obstruction: what the singular spectrum cannot see

Numerical guard: `code/out/probe10.txt` (checks C1–C8).
Paper section: "What the singular spectrum cannot see: a Liouville-twist
obstruction" (`\label{sec:obstruction}`).

**Numbering note.** The `E`-prefix namespace is shared with `audit/ledger.md`,
where `E9`, `E10`, `E11` already denote audit passes over the fixed-character
change set. This note is therefore `E12`.

## 0. Setup and scope

`s = σ₀ + iτ`, `σ₀ := Re s`; `f_s(k) := k^{−s}`; `g_s(k) := μ(k)k^{−s}`;
`A(f)_n` is the `n × n` matrix with `A(f)(i,j) = f(i/j)` when `j | i` and `0`
otherwise (lower triangular, unit diagonal); `Ā(f)_n := A(f)_n + e₁vᵀ`,
`v = 1 − e₁`, is the all-ones-row modification; `H̄^{(s)}_n = Ā(f_s)_n`.
`m_s(x) := Σ_{k≤x} μ(k)k^{−s}`; `K_s := Σ_{t≥1} |m_s(t)|²/(t(t+1))`.
`λ_L(k) := (−1)^{Ω(k)}` is the Liouville function.

Everything in E7/E8 concerns the *modified* matrix `H̄^{(s)}_n`. This note
concerns the *unmodified* `A(f_s)_n` and is negative in thrust: its singular
spectrum cannot see Möbius cancellation. Since `A(f_s)_n` is unit lower
triangular all its eigenvalues are `1`, so the singular values carry whatever
spectral content it has.

## 1. The twist group, and what is not new here

**Definition E12.0.** `𝒢` := the set of unimodular completely multiplicative
`ψ : ℕ → 𝕋`. Such `ψ` is a free choice of phase per prime,
`ψ(k) = ∏_p e^{iθ_p v_p(k)}`, so `𝒢 ≅ 𝕋^𝒫` is a compact abelian group with Haar
measure = independent uniform `θ_p`. `D_n(ψ) := diag(ψ(1),…,ψ(n))`, unitary.
Note `ψ` is **not** a Dirichlet character in the sense of E9/`sec:characters`:
it never vanishes and need not be periodic.

**Lemma E12.1 (twist invariance).** *Status: proved; NOT claimed as new — see
E12.1a. NUM-GUARD probe10 C1, C2.* For arbitrary `h : ℕ → ℂ` and `ψ ∈ 𝒢`,

    A(h·ψ̄)_n = D_n(ψ)* A(h)_n D_n(ψ).

Hence `A(h)_n` and `A(h·ψ̄)_n` have identical singular values for every `n`, and
unitarily conjugate Gram matrices.

*Proof.* For `j | i`, complete multiplicativity gives `ψ(i) = ψ(j)ψ(i/j)` and
`|ψ(j)| = 1` gives `ψ̄(j)ψ(j) = 1`, so `ψ̄(i)ψ(j) = ψ̄(i/j)`. Therefore
`(D_n(ψ)*A(h)_nD_n(ψ))_{ij} = ψ̄(i)h(i/j)ψ(j) = (h·ψ̄)(i/j)`; off the divisor
support both sides vanish. Unitary conjugation preserves singular values. ∎

**E12.1a (attribution — prior art).** *Status: audited 2026-07-25; see the
`E12` section of `audit/ledger.md`.* Lemma E12.1 is **not new** and is recorded
only for use below. Three findings fix this.

1. `𝒢` is the character group of **vertical limits** in the theory of Hardy
   spaces of Dirichlet series: the vertical limit functions of `Σ aₖk^{−s}` are
   exactly `Σ aₖψ(k)k^{−s}` for `ψ ∈ 𝒢` (Hedenmalm–Lindqvist–Seip).
2. The one-parameter subgroup `ψ(k) = k^{iτ}` is the vertical shift and is built
   into the standard parametrisation of these very matrices: Hilberdink
   associates to the matrix with `(i,j)` entry `c(i/j)` the series
   `Σ_{q∈ℚ⁺} c(q)q^{it}`, so `t ↦ t+τ` **is** `c(q) ↦ c(q)q^{iτ}`.
3. For completely multiplicative `f`, Hilberdink (2017) Prop. 2.1 computes
   `(A(f)_n*A(g)_n)_{ij}` in general, and at `g = f` it collapses to
   `f̄(j)f(i)|f((i,j))|^{−2}F(n/[i,j])` with `F(x) = Σ_{n≤x}|f(n)|²`; writing
   `f = |f|ψ` exhibits the phases as `ψ̄(j)ψ(i)`. His asymptotic theory runs
   entirely through `|f|`, culminating in `λ²_{r,n} ∼ μ_r F(n)` (Cor. 2.3).
4. Restricting to `n × n` adds **nothing**: `D_n(ψ)` is diagonal and diagonal
   conjugation commutes with passing to a principal submatrix, so the truncated
   statement is an immediate corollary of the infinite-dimensional one. An
   earlier draft of this note argued otherwise; that argument is withdrawn.

What is *not* in that framework is Theorem E12.2 and the consequences drawn from
it (§§2–5).

## 2. The obstruction

`λ_L` is completely multiplicative and real unimodular, so `λ_L ∈ 𝒢`, and
`λ_L = μ` on squarefree `k`. Hence, both sides vanishing off the squarefree
integers,

    μ·λ_L = μ²     and     μ²·λ_L = μ .                              (∗)

**Theorem E12.2 (Liouville-twist obstruction).** *Status: proved; NUM-GUARD
probe10 C3.* For every `n ≥ 1`, every `s`, and every `j`,

    σ_j( A(μ f_s)_n )  =  σ_j( A(μ² f_{σ₀})_n ).

The Möbius divisor matrix and the squarefree-indicator divisor matrix are
unitarily equivalent by a diagonal unitary; at real `s` the conjugator is a
`±1` signature matrix, so the equivalence is orthogonal.

*Proof.* Put `ψ(k) := λ_L(k)k^{iτ} ∈ 𝒢`, so `ψ̄(k) = λ_L(k)k^{−iτ}`. With
`h := μ²f_{σ₀}`, the second identity of (∗) gives
`(h·ψ̄)(k) = μ(k)²k^{−σ₀}λ_L(k)k^{−iτ} = μ(k)k^{−σ₀−iτ} = (μf_s)(k)`.
Apply Lemma E12.1. At `τ = 0`, `D_n(ψ) = diag(λ_L(k))` has entries `±1`. ∎

**Remark E12.2a (a machine-precision test; the bit-exact claim is withdrawn).**
*Status: corrected 2026-07-25 after adversarial audit.* At real `s` the
conjugator is a `±1` diagonal, so the two matrices differ entrywise only by
signs, with identical magnitudes. An earlier draft concluded the singular-value
lists must therefore agree **bit-exactly**; that is **false**. LAPACK's
divide-and-conquer SVD is not sign-equivariant, and one-ulp residuals do occur —
the audit found nonzero residuals at 14 of 52 `(n, σ₀)` pairs tested, including
`(120, 1)` and `(240, 1/4)`. probe10 C3 accordingly tests agreement to a few
machine epsilons, not to exact zero; the earlier `== 0.0` gate would have failed
`OVERALL` on a mathematically identical run. At `n = 240` and
`σ₀ ∈ {1, 3/4, 1/2}` the residual is in fact `0`, against `≈3·10⁻¹⁵` at complex
`s`.

**Remark E12.2b (why the Frobenius identities carry `μ²`).** Hilberdink's trace
formula gives `tr(A(f)_n*A(f)_n) = Σ_{r≤n}Σ_{d|r}|f(d)|² = Σ_{d≤n}|f(d)|²⌊n/d⌋`,
so `tr(A(g_s)_n*A(g_s)_n) = Σ_{d≤n}μ(d)²d^{−2σ₀}⌊n/d⌋`, with `μ` entering only
through `μ²`. Theorem E12.2 shows this is not an artefact of the Frobenius norm
taking absolute values: the same replacement happens in *every* unitarily
invariant functional.

## 3. Reciprocity

**Corollary E12.3.** *Status: proved; NUM-GUARD probe10 C4.* For every `n`,
every `j`, and every `s ∈ ℂ` (no hypothesis on `σ₀`),

    σ_j( A(f_s)_n ) · σ_{n+1−j}( A(μ² f_{σ₀})_n )  =  1 .

*Proof.* `A(f_s)_n^{-1} = A(g_s)_n = A(μf_s)_n` by complete multiplicativity
(E7.1; also Hilberdink 2017 §0), so
`σ_j(A(μf_s)_n) = σ_{n+1−j}(A(f_s)_n)^{-1}`. Apply Theorem E12.2. ∎

**Remark E12.3a.** This transports every question about the singular spectrum of
the divisor matrix into the same question for the squarefree-indicator matrix,
whose symbol is `0/1`-valued with a clean Euler product and no cancellation: the
two log-singular-value multisets are negatives of one another. Both matrices are
unit lower triangular, so `Σ_j log σ_j = 0` on both sides (probe10 C5).

## 4. The delimitation, and exactly where it stops

**Proposition E12.4 (no-go).** *Status: proved (a restatement of E12.2 + E12.3);
statement corrected 2026-07-25 after adversarial audit.*
Let `Φ` be any function of the singular spectrum of `A(f_s)_n` or `A(g_s)_n` —
any Schatten or operator norm, the condition number, any symmetric function of
the `σ_j`. Then for every `n` and every `s`, the values `Φ(sv(A(f_s)_n))` and
`Φ(sv(A(g_s)_n))` depend on `s` only through `σ₀ = Re s`, and are computed from
`n`, `σ₀`, and the squarefree indicator alone. In particular no such `Φ` is
sensitive to the **signs** of `μ`, so the cancellation mechanism of E7/E8/E9 is
unavailable to it.

*Proof.* By E12.1, `Φ` is invariant under `h ↦ h·ψ̄` for all `ψ ∈ 𝒢`; by E12.2
the `𝒢`-orbit of `μf_s` contains `μ²f_{σ₀}`; by E12.3 the singular values of
`A(f_s)_n` are determined by those of `A(μ²f_{σ₀})_n`. ∎

**Remark E12.4a (the scope of the no-go).** *Status: added after audit.* E12.4
asserts **sign-blindness and nothing stronger**. An earlier draft added that no
such `Φ` could be equivalent to PNT or RH; that is **not proved** and is
withdrawn. Statements about `μ²` alone can be of zeta-zero strength — the
squarefree counting function `Q(x) = Σ_{n≤x} μ²(n)` is a pure `μ²` functional
whose error term comes from the same zero-free region that gives PNT. No such
`Φ` was exhibited, so this is a named gap, not a refutation; but the claim may
not be made. What is closed is the route *through cancellation in `Σ μ`*.

**Where it stops (the determinant test).** *Status: proved; NUM-GUARD probe10
C5.* For the unmodified matrix `det A(f_s)_n = 1`, so `∏_j σ_j = 1` carries no
arithmetic at all. Adjoining the all-ones row changes that at once: by E7.1,
`det Ā(f_sψ̄)_n = Σ_{k≤n} μ(k)ψ̄(k)k^{−s}`, so

    ∏_j σ_j( Ā(f_s ψ̄)_n )  =  | Σ_{k≤n} μ(k) ψ̄(k) k^{−s} | ,          (†)

which at `ψ ≡ 1` is exactly `|m_s(n)|`. So a product of singular values *does*
see cancellation — but only after the modification. The reason E12.1 fails for
`Ā` is one line: `ψ(1) = 1` gives `D_n(ψ)*e₁ = e₁`, so

    D_n(ψ)*( A(h)_n + e₁vᵀ )D_n(ψ) = A(h·ψ̄)_n + e₁(vᵀD_n(ψ)),
    vᵀD_n(ψ) = (0, ψ(2), …, ψ(n)),

and the twist is invisible only when `ψ ≡ 1`. **The all-ones row is the unique
channel through which Möbius cancellation enters**, and it is precisely the
channel E7/E8/E9 exploit. probe10 C5: `σ_min(Ā)` moves by `3.3×` across three
twists at `n = 240, σ₀ = 3/4`, while (†) holds to `2.5·10⁻¹⁴`.

## 5. Calibration of `K_s` against the surviving channel

For `ψ ∈ 𝒢` put `m_{ψ,σ₀}(x) := Σ_{k≤x} μ(k)ψ(k)k^{−σ₀}`,
`K_{ψ,σ₀} := Σ_t |m_{ψ,σ₀}(t)|²/(t(t+1))`, and let `w_ψ` be E7's `w_s` with
`m_s` replaced by `m_{ψ,σ₀}`. E7's constants are the case `ψ(k) = k^{−iτ}`.
Haar measure makes the phases independent uniform, so for positive integers
`a, b`

    E[ ψ(a) ψ̄(b) ] = ∏_p E[ e^{i(v_p(a)−v_p(b))θ_p} ] = 1 if a = b, else 0. (‡)

**Proposition E12.5 (exact finite-`n` identity).** *Status: proved; NUM-GUARD
probe10 C7.* For every `n ≥ 1` and real `σ₀ > 0`,

    E_𝒢 ‖w_ψ‖²  =  tr( A(g_{σ₀})_n* A(g_{σ₀})_n ) − 1
                =  Σ_{d≤n} μ(d)² d^{−2σ₀} ⌊n/d⌋ − 1 .

*Proof.* Put `S_ψ(n) := Σ_{j≤n} |m_{ψ,σ₀}(⌊n/j⌋)|²`. By (‡),
`E|m_{ψ,σ₀}(x)|² = Σ_{a≤x} μ(a)²a^{−2σ₀}`. All terms are nonnegative, so summing
over `j`, exchanging, and using that `a ≤ ⌊n/j⌋ ⟺ j ≤ n/a` for integral `a`,

    E S_ψ(n) = Σ_{j≤n} Σ_{a≤n/j} μ(a)²a^{−2σ₀} = Σ_{a≤n} μ(a)²a^{−2σ₀}⌊n/a⌋,

which is `tr(A(g_{σ₀})_n*A(g_{σ₀})_n)` by Remark E12.2b. Finally
`‖w_ψ‖² = S_ψ(n) + |m_{ψ,σ₀}(n)−1|² − |m_{ψ,σ₀}(n)|²
= S_ψ(n) + 1 − 2Re m_{ψ,σ₀}(n)`, and `E m_{ψ,σ₀}(n) = 1` since only `k = 1`
survives in (‡). ∎

This is why E7's `‖w‖²` and the normalised trace of `A(g_s)*A(g_s)` carry the
same constant: they are the same object, one of them averaged over `𝒢`, exactly,
at every `n`. (By E7.1, `w = A(f_s)_n^{-T}v` exactly — the `−1` in `w`'s first
coordinate is the `δ_{j1}` there — and Haar-averaging decoheres the phases of
`v`.)

**Corollary E12.6 (Haar mean).** *Status: proved; NUM-GUARD probe10 C8.* For
real `σ₀ > 0` (the `σ₀ > 1/2` of an earlier draft was unnecessary; it is needed
only in E12.7),

    E_𝒢[ K_{ψ,σ₀} ] = Σ_{a≥1} μ(a)² a^{−2σ₀−1} = ζ(2σ₀+1)/ζ(4σ₀+2).

*Proof.* All terms nonnegative, so by Tonelli and `Σ_{t≥a} 1/(t(t+1)) = 1/a`,
`E[K] = Σ_t (t(t+1))^{-1} Σ_{a≤t} μ(a)²a^{−2σ₀} = Σ_a μ(a)²a^{−2σ₀−1}`, and
`Σ_a μ(a)²a^{−w} = ∏_p(1+p^{−w}) = ζ(w)/ζ(2w)` at `w = 2σ₀+1 > 1`. ∎

**Proposition E12.7 (the vertical average equals the Haar mean).** *Status:
proved, given classical Kronecker–Weyl.* For real `σ₀ > 1/2`,
`(1/T)∫₀^T K_{σ₀+iτ} dτ → ζ(2σ₀+1)/ζ(4σ₀+2)`.

*Proof.* View `K` on `𝕋^𝒫`. Each `|m_{ψ,σ₀}(t)|²` depends on finitely many
coordinates and is continuous; the trivial bound
`|m_{ψ,σ₀}(t)| ≤ Σ_{k≤t}k^{−σ₀} ≪_{σ₀} t^{1−σ₀}` (`1+log t` at `σ₀=1`) makes the
`t`-th term `≪ t^{−2σ₀}`, summable for `σ₀ > 1/2` **uniformly in `ψ`**. So the
series converges uniformly and `K` is continuous and bounded on `𝕋^𝒫`. Since
`{log p}` is `ℚ`-linearly independent, the Kronecker line `τ ↦ (−τ log p)_p`
equidistributes for Haar (Kronecker–Weyl); uniform convergence reduces to
finitely many coordinates. Integrate and apply E12.6. ∎

**Proposition E12.8 (an absolute floor).** *Status: proved; NUM-GUARD probe10
C6, C8.* For every `ψ ∈ 𝒢` and real `σ₀ > 0`,

    K_{ψ,σ₀} ≥ 1/2 + (1 − 2^{−σ₀})²/6 > 1/2,

and the `t = 2` term attains its minimum over `𝒢` exactly when `ψ(2) = 1`, which
includes `τ = 0`.

*Proof.* All terms nonnegative; the `t=1` term is `|m_{ψ,σ₀}(1)|²/2 = 1/2`; the
`t=2` term is `|1 − ψ(2)2^{−σ₀}|²/6`, and `min_{|z|=1}|1−zr| = 1−r` for
`r ∈ (0,1)`, attained exactly at `z = 1`. ∎

**Calibration.** *Status: numerics from probe10 C6/C8, `K` truncated at
`t ≤ 2·10⁵`; the closed forms are E12.6/E12.8.*

| `σ₀` | floor (E12.8) | `K_{σ₀}` at `τ=0` | Haar mean `ζ(2σ₀+1)/ζ(4σ₀+2)` | `(K−½)/(mean−½)` |
|---|---|---|---|---|
| `1`   | 0.541667 | 0.546014 | 1.181565 | 0.068 |
| `3/4` | 0.527391 | 0.543694 | 1.293713 | 0.055 |
| `3/5` | 0.519295 | 0.572877 | 1.407126 | 0.080 |

At `σ₀ = 1, τ = 0` the decomposition is exact and stark:
`K₁ = 1/2 + 1/24 + 0.004347…`, terms `t ≥ 3` contributing `0.80%` of `K₁`. The
mechanism is special to `σ₀ = 1`: there Landau's theorem (`m(t) → 0`, equivalent
to PNT) annihilates almost the whole series. **For `σ₀ < 1` it does not apply** —
`m_{σ₀}(t) → 1/ζ(σ₀) ≠ 0` (numerically `−0.2906` at `σ₀ = 3/4`, `−0.5121` at
`σ₀ = 3/5`, verified to `4·10⁶`) — and there `τ = 0` is **not** the minimiser:
`K_{3/5+697.95i} = 0.537791 < 0.572877 = K_{3/5}` and
`K_{3/4+1967.20i} = 0.536834 < 0.543694 = K_{3/4}`. What holds at every `σ₀` is
proximity to the floor, not minimality. By contrast a Haar-typical `ψ` has
`E|m_{ψ,σ₀}(t)|² = Σ_{a≤t}μ(a)²a^{−2σ₀} = Θ(1)` and every term contributes. So
the smallness of `K_s` at `σ₀ = 1` is a quantitative signature of Möbius
cancellation, expressed as proximity to the floor of `𝒢` — and by E12.4 a
comparison against the group is the only form in which such a signature can
survive.

## 6. What is NOT established

1. **`τ = 0` does NOT minimise `K_{σ₀+iτ}`.** *Refuted 2026-07-25, not open.*
   Counterexamples: `K_{3/5+697.95i} = 0.537791 < 0.572877 = K_{3/5}`;
   `K_{3/4+1967.20i} = 0.536834 < 0.543694 = K_{3/4}` (stable across truncations
   `4·10³ / 5·10⁴ / 4·10⁵`). E12.8 gives only the `t=2` floor, and minimising
   term by term fails because the minimising `ψ` varies with `t`. Whether
   `τ = 0` minimises at `σ₀ = 1` remains **open**.
2. **No formal link between the floor excess and PNT strength.** Smallness of a
   convergent sum is not equivalent to `m(t) → 0`, so §5's reading of the table
   is an interpretation, not a theorem. *Open.*
3. **`Var K_{ψ,σ₀}` not computed** — would need `E|m_{ψ,σ₀}|⁴`. *Open.*
4. **Only `ψ = λ_L` is exploited.** `𝒢` is infinite-dimensional; no other
   specialisation has been examined. *Unexplored.*
5. **`σ₀ ≤ 1/2` and the Redheffer end `σ₀ ≤ 0` are untouched**, as elsewhere.

## 7. What is used from where

| Ingredient | Source | Status |
|---|---|---|
| twist invariance `A(hψ̄)_n = D*A(h)_nD` (E12.1) | vertical limits (HLS); Hilberdink 2017 Prop. 2.1/Cor. 2.3 | **cited, not new** — see E12.1a |
| `μλ_L = μ²`, `μ²λ_L = μ` | elementary | proved; asserted in probe10 |
| Liouville obstruction (E12.2) | this note | **proved**; probe10 C3 (bit-exact at real `s`) |
| `A(f_s)_n^{-1} = A(g_s)_n` | E7 Lemma E7.1; Hilberdink 2017 §0 | cited |
| trace formula `Σ_d \|f(d)\|²⌊n/d⌋` | Hilberdink 2017 §0, Prop. 2.1 | **cited, not new** |
| reciprocity (E12.3) | this note | **proved**; probe10 C4 |
| no-go (E12.4) | this note | proved (restatement of E12.2+E12.3) |
| determinant test `∏σ_j(Ā) = \|Σμ(k)ψ̄(k)k^{−s}\|` (†) | this note, from E7.1 | proved; probe10 C5 |
| Steinhaus orthogonality (‡) | classical | cited |
| `E_𝒢‖w_ψ‖² = tr − 1` (E12.5) | this note | **proved**; probe10 C7 (≤ 3 s.e.) |
| Haar mean `ζ(2σ₀+1)/ζ(4σ₀+2)` (E12.6) | this note | **proved**; probe10 C8 |
| vertical average → Haar mean (E12.7) | this note + Kronecker–Weyl | proved (given classical K–W) |
| floor `> 1/2 + (1−2^{−σ₀})²/6` (E12.8) | this note | **proved**; probe10 C6/C8 |
| `K₁ = 1/2 + 1/24 + 0.004347` | probe10 C6 | numerical (`t ≤ 2·10⁵`); the `1/24` exact |
| "smallness of `K_s` signals cancellation" | this note | **interpretation**, not proved (§6.2) |
| `τ = 0` minimises `K` for `σ₀ < 1` | audit counterexamples | **REFUTED** |
| `τ = 0` minimises `K` at `σ₀ = 1`; `Var K` | — | **open** |
