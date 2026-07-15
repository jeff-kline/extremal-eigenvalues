# E8 — Singular vectors of H̄^{(s)}ₙ and the shape of the singular spectrum

Consumes E7 (Lemmas E7.0–E7.2, the Fact-H norm bound E7.2′, Theorem
E7.3/E7.4 = paper's thm:svd) as proved. Numerical guards:
`code/out/probe8.txt` (vector alignments), `code/out/probe8b.txt`
(spectrum trichotomy).

Conventions: s = σ₀ + iτ fixed; SVD H̄ = UΣV* (conjugate transpose),
singular values σ₁ ≥ … ≥ σₙ ≥ 0, right singular vectors vⱼ (columns of V),
left uⱼ (columns of U), H̄vⱼ = σⱼuⱼ, H̄*uⱼ = σⱼvⱼ. Singular vectors are
determined up to unimodular phase when the singular value is simple; all
alignment statements are phase-invariant (|⟨·,·⟩| form). Notation from E7:
g_s, w, K_s, B_{σ₀}, ε_A := ‖A(g_s)‖ ≤ Φ_{σ₀}(n) = n^{o(1)} (Fact H, E7.2′),
θ_n := ε_A|m_s(n)|/(‖g_s‖‖w‖) = O(|m_s(n)| n^{−1/2+o(1)}).
ĝ := g_s/‖g_s‖, ŵ := w̄/‖w‖ (conjugated, normalized Mertens-profile),
t := 1 − e₁ (the all-ones-off-first vector), t̂ := t/√(n−1).

## 1. The top-pair alignment lemma (self-contained)

**Lemma E8.1.** Let B = ρ·x y* + E with ‖x‖ = ‖y‖ = 1, ρ > 0, and
ε := ‖E‖₂ ≤ ρ/2. Then σ₁(B) ∈ [ρ−ε, ρ+ε], σ₂(B) ≤ ε, the top singular
value is simple when ε < ρ/2 (σ₁ − σ₂ ≥ ρ − 2ε > 0), and any top singular
pair (u₁, v₁) of B satisfies

    sin∠(u₁, x) ≤ ε/(ρ−ε) ≤ 2ε/ρ,   sin∠(v₁, y) ≤ ε/(ρ−ε) ≤ 2ε/ρ.

*Proof.* Weyl for singular values gives |σⱼ(B) − σⱼ(ρxy*)| ≤ ε with
σ₁(ρxy*) = ρ, σ₂(ρxy*) = 0. For the angles: σ₁u₁ = Bv₁ = ρ(y*v₁)x + Ev₁,
so the component of u₁ orthogonal to x has norm ≤ ‖Ev₁‖/σ₁ ≤ ε/(ρ−ε);
this is sin∠(u₁, x). Likewise σ₁v₁ = B*u₁ = ρ̄(x*u₁)y + E*u₁ gives the
second bound (‖E*‖ = ‖E‖). ∎

## 2. Theorem E8.2 (the minimal singular pair: Möbius in, Mertens out)

**Theorem E8.2.** Fix s with σ₀ ∈ (1/2, 1] and n ≥ n₁(s) (the threshold of
E7.3), and suppose m_s(n) ≠ 0. Then σₙ(H̄^{(s)}ₙ) is simple, and the
associated singular pair satisfies (up to unimodular phases)

    sin∠(vₙ, ĝ) ≤ 2θ_n,   sin∠(uₙ, ŵ) ≤ 2θ_n,
    θ_n = O(|m_s(n)| n^{−1/2+o(1)}).

Degenerate case: if m_s(n) = 0
then σₙ = 0 and the alignments are EXACT — ker H̄ = span(g_s) and
ker H̄* = span(w̄).

*Proof.* Apply Lemma E8.1 to B := (H̄^{(s)}ₙ)⁻¹ = A(g_s) − m_s(n)^{−1}g_s wᵀ
(E7 Lemma E7.1). The rank-one part is ρxy* with ρ = ‖g_s‖‖w‖/|m_s(n)|,
x = (phase)·ĝ, y = (phase)·ŵ: indeed g_s wᵀ z = (wᵀz)g_s = ⟨z, w̄⟩g_s, so
−m^{−1}g_swᵀ = ρ x y* with the phases absorbed. E := A(g_s), ε = ε_A, and
ε/ρ = θ_n = o(1) (E7.3), in particular ≤ 1/4 after enlarging n₁(s) if
necessary; the σ₀ > 1/2 range is exactly E7.3's. Lemma E8.1 gives: σ₁(B) simple with
top pair aligned to (ĝ, ŵ) within 2θ_n. Now if H̄ = UΣV*, then
B = H̄⁻¹ = VΣ⁻¹U*, which is an SVD of B with singular values 1/σₙ ≥ … ;
its top LEFT singular vector is vₙ (the right singular vector of H̄ for σₙ)
and its top RIGHT singular vector is uₙ. Matching Lemma E8.1's (u₁, v₁) =
(vₙ, uₙ) yields the two alignments, and simplicity of σ₁(B) is simplicity
of σₙ(H̄).
Degenerate case: H̄g_s = m_s(n)e₁ = 0 gives g_s ∈ ker H̄; and
yᵀH̄ = 0 ⟺ yᵀA = −y₁tᵀ ⟺ yᵀ = −y₁ tᵀA⁻¹ = −y₁wᵀ (E7.1's computation
vᵀA⁻¹ = wᵀ with v = t), so ker H̄* = span(w̄); both kernels are
one-dimensional since rank H̄ ≥ n−1 (the lower-triangular block of size
n−1 obtained by deleting row 1 and column n... more simply: A is invertible
and H̄ differs from A by rank one, so dim ker H̄ ≤ 1). ∎
[NUM-GUARD probe8: |⟨vₙ, ĝ⟩| = 1.000000 (s = 1, n = 800 and 1500; θ_n there
≈ 10⁻⁵) and 0.999823/0.999908 at s = 0.8+0.5i; |⟨uₙ, ŵ⟩| = 1.000000 resp.
0.999441/0.999705 — errors scale with |m_s(n)| exactly as θ_n predicts.]

## 3. Theorem E8.3 (the maximal singular pair: trivial, arithmetic-free)

**Theorem E8.3.** Fix s with σ₀ ∈ (0, 1], n ≥ n₀(s). Then σ₁(H̄^{(s)}ₙ) is
simple and (up to phases)

    sin∠(u₁, e₁) ≤ 2‖A(f_s)‖/√(n−1) = O(n^{−σ₀/2+o(1)}),
    sin∠(v₁, t̂) ≤ 2‖A(f_s)‖/√(n−1) = O(n^{−σ₀/2+o(1)}).

*Proof.* Lemma E8.1 with B := H̄ = √(n−1)·e₁ t̂ᵀ + A(f_s) (here t is real,
so the rank-one part is √(n−1)·e₁t̂* exactly), ε = ‖A(f_s)‖ ≤
n^{(1−σ₀)/2+o(1)} (E7.2(b); its proof — Schur bound with row sums n^{o(1)}
and column sums ≪ n^{1−σ₀} — is valid for all σ₀ ∈ (0, 1], though E7
stated it only on (1/2, 1]), ρ = √(n−1),
ε/ρ = O(n^{−σ₀/2+o(1)}) → 0. ∎
[NUM-GUARD probe8: alignments 0.998–0.9997, improving with n.]

## 4. Corollary E8.4 (exactly one small singular value) and E8.5 (trichotomy)

**Corollary E8.4.** For σ₀ ∈ (1/2, 1] and n ≥ n₁(s):
σ_{n−1}(H̄^{(s)}ₙ) ≥ 1/ε_A ≥ 1/Φ_{σ₀}(n) = n^{−o(1)} — explicitly
≥ exp(−C(log n)^{1−σ₀}/log log n) for σ₀ < 1 and ≥ (e^γ log log n + O(1))^{−1}
at σ₀ = 1. In particular the singular spectrum has exactly one
determinant-scale small value, while σₙ ≍ |m_s(n)|/√n.

*Proof.* σ₂(B) ≤ ε_A by Lemma E8.1, and σ₂(B) = 1/σ_{n−1}(H̄). ∎

**Corollary E8.5 (shape of the singular spectrum).** For σ₀ ∈ (1/2, 1]
and n large:
σ₁ = √(n−1)(1+o(1)); σⱼ ∈ [Φ_{σ₀}(n)^{−1}, Φ_{σ₀}(n)] for
2 ≤ j ≤ n−1, a window of quasi-polynomial size
exp(±C(log n)^{1−σ₀}/log log n) for σ₀ < 1;
σₙ = |m_s(n)|/√(B_{σ₀}K_s n)·(1+o(1)). At σ₀ = 1 the bulk window is
e^γ log log n + O(1) and its reciprocal; in all cases one giant value, one
determinant-scale value, and n−2 values within a sub-polynomial (n^{±o(1)})
window of 1.

*Proof.* Top: E7.4. Bulk upper: σ₂(H̄) ≤ σ₂(√(n−1)e₁t̂ᵀ) + ‖A(f_s)‖ =
‖A(f_s)‖ (Weyl). Bulk lower: E8.4. Bottom: E7.3. ∎
[NUM-GUARD probe8b: at s = 1, n = 800→1500: σ₂ = 2.57→2.71, σ_{n−1} =
0.460→0.446, σₙ = 1.3e-4→8.5e-6, σ₁ tracking √(n−1); complex s similar
with σₙ ~ |m_s(n)| scale (1.9e-2→1.4e-2).]

## 5. Proposition E8.6 (near-orthogonality of the minimal pair; exact identity)

**Proposition E8.6.** ⟨g_s, w̄⟩ = M₂^{(s)}(n) − 1 exactly, where
M₂^{(s)}(n) := Σ_{kl≤n} μ(k)μ(l)(kl)^{−s}. Consequently

    |⟨ĝ, ŵ⟩| = |M₂^{(s)}(n) − 1| / (‖g_s‖‖w‖)
             = (1+o(1))·|M₂^{(s)}(n) − 1| / √(B_{σ₀}K_s·n) → 0

unconditionally for every σ₀ ∈ (1/2, 1], by the one-line bound
|M₂^{(s)}(n)| ≤ Σ_{k≤n} k^{−σ₀} |m_s(⌊n/k⌋)| ≤
Σ_{k≤n} k^{−σ₀} · C(n/k)^{1−σ₀} = C n^{1−σ₀} Σ_{k≤n} 1/k
≤ C n^{1−σ₀} (log n + 1) = o(√n)   (σ₀ > 1/2).
The rate is exactly ≍ 1/√n whenever M₂^{(s)}(n) converges — at σ₀ = 1
(where M₂ → 1/ζ(1+iτ)²-type limits, classical), for σ₀ > 1, and for
σ₀ > 1/2 under RH; unconditionally on (1/2, 1) only the o(1) is claimed.

*Proof of the identity.* ⟨g_s, w̄⟩ = Σ_{k≤n} g_s(k)·w(k) (conjugation of the
conjugate); the k = 1 term is w(1) = m_s(n) − 1, and for k ≥ 2 the terms
are μ(k)k^{−s}m_s(⌊n/k⌋). Hence
⟨g_s, w̄⟩ = Σ_{k≤n} μ(k)k^{−s} m_s(⌊n/k⌋) − 1
          = Σ_{k≤n} μ(k)k^{−s} Σ_{l≤n/k} μ(l)l^{−s} − 1
          = M₂^{(s)}(n) − 1. ∎
[NUM-GUARD: at s = 1, n = 1500 the identity predicts |⟨ĝ,ŵ⟩| =
|M₂(1500)−1|/(‖g‖‖w‖) = 0.9854/(‖g‖‖w‖) = 0.0279 — probe8 observes
0.0279, EXACT agreement.]

**Remark 1 (non-normality localized).** At s = 1 the right singular vector
of σₙ and the eigenvector of λₙ (E2, Theorem E2.1) coincide to leading
order — both are ĝ + o(1)-rotations — while the values differ by
Θ(√n) (E7.6). The entire non-normality of the bottom of the spectrum is
carried by the LEFT singular vector, which is the nearly-orthogonal
Mertens-profile ŵ (Proposition E8.6). Input Möbius; eigen-output Möbius
again; singular-output Mertens.

**Remark 2 (σ₀ = 0 excluded, honestly).** At σ = 0 (Redheffer) the
rank-one/triangular gap closes (‖A(1)‖ ≍ √n·polylog vs ρ = √(n−1)) and
Lemma E8.1 gives nothing; the top singular vector of Rₙ is a genuinely
hard problem and is the subject of recent literature. Our statements are
strictly for σ₀ > 0 (max pair) and σ₀ > 1/2 (min pair).

## 6. What is used from where

| Ingredient | Source | Status |
|---|---|---|
| SM inverse, ε_A, θ_n, norms | E7 | consumed |
| alignment lemma E8.1 | this note (Weyl + two lines) | proved |
| min pair E8.2 (+ degenerate m=0 exact kernels) | this note | proved; probe8 |
| max pair E8.3 | this note | proved; probe8 |
| one-small-value E8.4; trichotomy E8.5 | this note (Weyl) | proved; probe8b |
| exact identity ⟨g,w̄⟩ = M₂^{(s)}−1 (E8.6) | this note | proved; probe8 EXACT match 0.0279 |
| M₂^{(s)} = o(√n), all σ₀ ∈ (1/2,1] | this note (one-line convolution bound) | proved |
