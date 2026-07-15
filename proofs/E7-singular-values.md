# E7 — Singular values of H̄^{(s)}ₙ, s complex

Numerical guards: `code/out/probe6.txt`
(real σ), `code/out/probe7.txt` (complex s). The theorems are stated for
COMPLEX parameter s = σ₀ + iτ from the outset: every estimate used is an
absolute-value estimate and depends on s only through σ₀ = Re s, except the
values m_s(t) themselves, which enter only through |m_s(t)|.

## 0. Setup and quoted facts

s = σ₀ + iτ fixed, σ₀ ∈ (1/2, 1], τ ∈ ℝ. f_s(k) := k^{−s} (completely
multiplicative, f_s(1) = 1). Complex scope of the quoted machinery: the paper's Thm 9 and Thm 12 are stated for f : ℕ → ℂ (verified
verbatim); Lemma 7 is printed over ℝ, but extends to ℂ verbatim — the
determinant identity is polynomial in the matrix entries (so its validity
on ℝⁿ extends to ℂⁿ), and the paper itself applies it with complex-valued
data inside the proof of Thm 11. We use the complex form throughout.
H̄^{(s)}ₙ := Ā(f_s)ₙ = A(f_s) + e₁vᵀ, v := 1 − e₁ (plain transpose; the
matrix is complex, first row all ones).

- m_s(x) := Σ_{k≤x} μ(k)k^{−s}  (the partial sums of 1/ζ(s));
- g_s := (μ(k)k^{−s})_{k≤n}, the Dirichlet inverse of f_s (E5 Theorem F1(a)
  proof, verbatim for complex s);
- w = w_s := (m_s(n)−1, m_s(⌊n/2⌋), m_s(⌊n/3⌋), …, m_s(1));
- K_s := Σ_{t≥1} |m_s(t)|²/(t(t+1)) ∈ (0, ∞)  (convergent: |m_s(t)| ≤
  C t^{1−σ₀} trivially, so terms ≪ t^{−2σ₀}, summable for σ₀ > 1/2; positive:
  the t = 1 term is 1/2);
- B_{σ₀} := ζ(2σ₀)/ζ(4σ₀) = Σ_{k≥1} μ(k)²k^{−2σ₀}  (depends on Re s only).

**Fact CL″ (classical; fixed τ).** M_τ(x) := Σ_{k≤x}μ(k)k^{−iτ} ≪_τ
x·exp(−c√log x). [Zero-free region at bounded height; same de la Vallée
Poussin–Landau class as Fact CL′; for τ = 0 it IS Fact CL′.]

**Fact L (classical; PNT-strength).** For τ ≠ 0, m_{1+iτ}(n) → 1/ζ(1+iτ)
≠ 0 as n → ∞ (zero-free line). For τ = 0, m₁(n) = m(n) → 0 (Landau).

**Lemma E7.0 (trivial and CL-size bounds on m_s).** |m_s(x)| ≤
Σ_{k≤x}k^{−σ₀} ≤ 1 + x^{1−σ₀}/(1−σ₀) for σ₀ < 1 (≤ 1 + log x at σ₀ = 1);
and via Abel against Fact CL″ (as in E5 Theorem F1(b), verbatim):
|m_s(x)| ≤ C_τ,δ x^{1−σ₀} exp(−c₁√log x) for σ₀ ∈ [1/2, 1−δ]; at σ₀ = 1,
|m_s(x)| ≤ C_τ (bounded; convergent by Fact L).

## 1. The exact inverse

**Lemma E7.1.** Suppose m_s(n) ≠ 0. Then H̄^{(s)}ₙ is invertible and

    (H̄^{(s)}ₙ)^{−1} = A(g_s) − (1/m_s(n)) · g_s wᵀ,

with w as above. Moreover H̄^{(s)}ₙ g_s = m_s(n) e₁ (exact), and
H̄^{(s)}ₙ is singular iff m_s(n) = 0.

*Proof.* For the divisor matrices, A(f)A(g) = A(f∗g): entry (i,j) with j|i
is Σ_{j|k|i} f(i/k)g(k/j) = Σ_{d | (i/j)} f((i/j)/d) g(d) = (f∗g)(i/j), and
0 otherwise. Since f_s ∗ (μ f_s) = δ (complete multiplicativity:
Σ_{d|n}μ(d)f_s(d)f_s(n/d) = f_s(n)Σ_{d|n}μ(d)), A(f_s)^{−1} = A(g_s).
Sherman–Morrison for H̄ = A + e₁vᵀ:
H̄^{−1} = A^{−1} − A^{−1}e₁ vᵀA^{−1} / (1 + vᵀA^{−1}e₁), valid iff
1 + vᵀA^{−1}e₁ ≠ 0. Here A^{−1}e₁ = first column of A(g_s) = g_s;
(vᵀA^{−1})(j) = Σ_{j|i, i≥2} g_s(i/j) = Σ_{d≤n/j}μ(d)d^{−s} − δ_{j1}
= m_s(⌊n/j⌋) − δ_{j1}, i.e. vᵀA^{−1} = wᵀ; and
1 + vᵀA^{−1}e₁ = 1 + (m_s(n) − 1) = m_s(n). The identity H̄g_s = m_s(n)e₁ is
the row computation of E1 §0 with weight s (rows j ≥ 2: (1/j^s)Σ_{d|j}μ(d)
= 0; row 1: Σμ(k)k^{−s}); det H̄ = m_s(n) (E5 F1(a), verbatim complex). ∎

## 2. Norm estimates

**Lemma E7.2.** For n ≥ n₀(s):
(a) ‖g_s‖₂² = B_{σ₀} + O(n^{1−2σ₀});
(b) ‖A(f_s)‖₂ and ‖A(g_s)‖₂ are ≤ C n^{(1−σ₀)/2 + o(1)} (≤ n^{o(1)} at
    σ₀ = 1);
(c) ‖w‖₂² = K_s·n·(1 + o(1)).

*Proof.* (a) Σ_{k≤n}μ(k)²k^{−2σ₀} = ζ(2σ₀)/ζ(4σ₀) − Σ_{k>n} = B_{σ₀} +
O(n^{1−2σ₀}). [In (c) below, the boundary bracket is
|m_s(n)−1|² − |m_s(n)|² = 1 − 2Re m_s(n) = O(n^{1−σ₀}) = o(n), corrected
from O(1) — the conclusion is unchanged.]
(b) ‖·‖₂² ≤ ‖·‖₁‖·‖_∞. For A(f_s): max row abs sum = max_i Σ_{j|i}(j/i)^{σ₀}
= max_i Σ_{d|i} d^{−σ₀} ≤ exp(C Σ_{p|i} p^{−σ₀}) = n^{o(1)}; max column abs
sum = max_j Σ_{d≤n/j} d^{−σ₀} ≤ C n^{1−σ₀} (≤ 1 + log n at σ₀ = 1). Same
for A(g_s) with |μ| ≤ 1.
(c) Write ‖w‖² = (|m_s(n)−1|² − |m_s(n)|²) + Σ_{j=1}^{n} |m_s(⌊n/j⌋)|², and
the first bracket is 1 − 2Re m_s(n) = O(n^{1−σ₀}) = o(n). Split the sum at
j = √n.
For j ≤ √n: ⌊n/j⌋ ≥ √n, and by Lemma E7.0 (trivial form suffices),
|m_s(n/j)|² ≤ C(n/j)^{2−2σ₀}, so
Σ_{j≤√n} ≤ C n^{2−2σ₀} Σ_{j≤√n} j^{2σ₀−2} ≤ C′ n^{2−2σ₀}·n^{(2σ₀−1)/2}
= C′ n^{(3−2σ₀)/2} = o(n)   (exponent < 1 ⟺ σ₀ > 1/2).
For j > √n: t := ⌊n/j⌋ ranges over 1 ≤ t ≤ √n with
#{j : ⌊n/j⌋ = t} = ⌊n/t⌋ − ⌊n/(t+1)⌋ = n/(t(t+1)) + O(1); hence
Σ_{j>√n} = n Σ_{t≤√n} |m_s(t)|²/(t(t+1)) + O(Σ_{t≤√n}|m_s(t)|²)
= n(K_s + O(n^{(1−2σ₀)/2})) + O(n^{(3−2σ₀)/2}) = K_s n (1+o(1)). ∎

Note: (c) uses NO cancellation input — only σ₀ > 1/2. The arithmetic
(Facts CL″/L) enters solely through the size of |m_s(n)| in the theorems.

## 2b. Sub-polynomial norm bound (Fact H)

The Schur bound E7.2(b) loses a power of n away from σ₀ = 1; that loss is what
would otherwise confine the smallest-singular-value asymptotic to σ₀ > 2/3.
Hilberdink's theorem on multiplicative Toeplitz matrices removes it uniformly on
the critical strip, which is what makes Theorem E7.3 unconditional down to
σ₀ > 1/2.

**Fact H (Hilberdink).** For α ≥ 0 let Φ_α(N) be the spectral norm of the N×N
lower-triangular section A_N(k^{−α}). Then (Hilberdink, *Multiplicative Toeplitz
matrices and the Riemann zeta function*, Thm 3.1):
Φ₁(N) = e^γ log log N + O(1); log Φ_α(N) ≍ (log N)^{1−α}/log log N for
1/2 < α < 1; and log Φ_{1/2}(N) ∼ (log N / log log N)^{1/2}. In particular
Φ_{σ₀}(N) = N^{o(1)} for every fixed σ₀ ∈ [1/2, 1]. (The upper bound uses the
prime number theorem — a classical import, recorded in §7.)

**Lemma E7.2′ (domination; improved norm bound).** If |B_{ij}| ≤ A_{ij}
entrywise with A ≥ 0 then ‖B‖₂ ≤ ‖A‖₂ (for any x, ‖Bx‖₂ ≤ ‖A|x|‖₂ ≤
‖A‖₂‖x‖₂). The entries of A(f_s) and A(g_s) have moduli (i/j)^{−σ₀} and
|μ(i/j)|(i/j)^{−σ₀}, both ≤ the entries of A_n(k^{−σ₀}); hence for
σ₀ ∈ [1/2, 1], ‖A(f_s)‖₂, ‖A(g_s)‖₂ ≤ Φ_{σ₀}(n) = n^{o(1)}.

## 3. Theorem E7.3 (smallest singular value)

**Theorem E7.3.** Fix s with σ₀ = Re s ∈ (1/2, 1]. For n ≥ n₁(s) with
m_s(n) ≠ 0:

    σ_min(H̄^{(s)}ₙ) = |m_s(n)| / (‖g_s‖‖w‖) · (1 + O(θ_n))
                     = |m_s(n)| · B_{σ₀}^{−1/2} (K_s n)^{−1/2} (1 + o(1)),

where θ_n := ‖A(g_s)‖·|m_s(n)|/(‖g_s‖‖w‖) = o(1). If m_s(n) = 0 then
σ_min = 0 (Lemma E7.1).

*Proof.* σ_min(H̄) = ‖H̄^{−1}‖₂^{−1}. By Lemma E7.1,
H̄^{−1} = A(g_s) − m_s(n)^{−1} g_s wᵀ. The rank-one term has spectral norm
exactly ‖g_s‖‖w‖/|m_s(n)| (for x, y complex, ‖xyᵀ‖₂ = ‖x‖₂‖y‖₂: xyᵀ maps
the unit vector ȳ/‖y‖ to ‖y‖x and annihilates {ȳ}^⊥). Triangle inequality
both ways:
‖H̄^{−1}‖ = (‖g_s‖‖w‖/|m_s(n)|)(1 + O(θ_n)).
Size of θ_n: by Lemma E7.2′ (Fact H) and Lemma E7.2(c),
θ_n ≤ Φ_{σ₀}(n)·|m_s(n)|/√(K_s n) = |m_s(n)| n^{−1/2+o(1)}. With the trivial
|m_s(n)| ≤ Cn^{1−σ₀} (Lemma E7.0): θ_n ≤ n^{1/2−σ₀+o(1)} → 0 for every fixed
σ₀ ∈ (1/2, 1] — no cancellation input is needed for θ_n = o(1). (Historical
note: with the Schur bound E7.2(b) in place of E7.2′ the same chain gives
θ_n ≤ C n^{1−(3σ₀/2)+o(1)}, which forces σ₀ > 2/3; Fact H removes that
constraint, and with it the RH hypothesis formerly needed for σ₀ ∈ (1/2, 2/3].)
Invert and insert Lemma E7.2(a),(c). ∎

## 4. Theorem E7.4 (largest singular value)

**Theorem E7.4.** For fixed s with σ₀ ∈ (0, 1] and n ≥ n₀(s):
σ_max(H̄^{(s)}ₙ) = √(n−1)·(1 + O(n^{−σ₀/2+o(1)})).

*Proof.* H̄ = e₁vᵀ + A(f_s); ‖e₁vᵀ‖ = ‖v‖ = √(n−1); by the triangle
inequality and Lemma E7.2(b),
|σ_max − √(n−1)| ≤ ‖A(f_s)‖ ≤ Cn^{(1−σ₀)/2+o(1)}. ∎

## 5. Corollaries

**Corollary E7.5 (σ = 1: explicit constants; probe6).**
B₁ = ζ(2)/ζ(4) = 15/π² = 1.519817…, K₁ = 0.546014…, so
σ_min(H̄ₙ) = |m(n)|/(√(B₁K₁)·√n)·(1+o(1)) = |m(n)|/(0.911·√n)·(1+o(1)).
[NUM-GUARD probe6: observed/predicted = 0.9983, 0.9992, 0.9996, 0.9998 at
n = 500, 1000, 2000, 3000; ‖w‖²/(K₁n) → 1; σ_max/√(n−1) → 1.]

**Corollary E7.6 (non-normality quantified).** At s = 1, combining with E1
Theorem 1 (λₙ = m(n)(1+o(1))):
|λₙ| / σ_min(H̄ₙ) = √(B₁K₁·n)·(1+o(1)) — the smallest eigenvalue exceeds
the smallest singular value by exactly the factor ≍ √n.

**Corollary E7.7 (condition number; PNT).** By Theorems E7.3 and E7.4,

    κ(H̄^{(s)}ₙ) := σ_max/σ_min
                 = √(n−1) · ‖g_s‖‖w‖ / |m_s(n)| · (1+o(1))
                 = n · √(B_{σ₀} K_s) / |m_s(n)| · (1+o(1)).

At s = 1:
**PNT ⟺ κ(H̄ₙ)/n → ∞** (m(n) → 0 ⟺ PNT, Landau); and κ ≳ n² infinitely
often: at a sign change of m (consecutive values of opposite sign),
min(|m(n−1)|, |m(n)|) ≤ |μ(n)|/n ≤ 1/n, and m changes sign infinitely
often — classical oscillation: if m(x)
were eventually of one sign, Landau's theorem on Mellin transforms of
eventually-one-signed functions would force the rightmost singularity of
1/(sζ(s+1)) to lie on the real axis, contradicting the (complex, non-real)
zeros of ζ — the same mechanism family as Theorem E2.3.

**Corollary E7.8 (the punctured line Re s = 1; unconditional).** For fixed
τ ≠ 0:
σ_min(H̄^{(1+iτ)}ₙ)·√n → (B₁ K_{1+iτ})^{−1/2}/|ζ(1+iτ)| ∈ (0, ∞),
by Theorem E7.3 and Fact L; while at τ = 0, σ_min(H̄ₙ)·√n → 0 (PNT).
**The singular-value family detects the pole of ζ at s = 1 as the unique
degeneracy on the line Re s = 1.** (All constants finite and positive;
K_{1+iτ} < ∞ as in §0.)

## 6. Does the machinery extend to complex σ? (Answer, with statuses)

1. **Algebra: verbatim.** Complete multiplicativity is the only input;
   char. poly + d_nk(s) = ΣT(j,k)j^{−s}, det = m_s(n), kernel identity,
   eigencondition series, Sherman–Morrison inverse — all hold for f_s,
   s ∈ ℂ (the paper's theorems are stated for f : ℕ → ℂ).
2. **SVD: verbatim for Re s ∈ (1/2, 1]** (this note): every norm bound
   depends only on Re s; τ enters only through the values |m_s(t)| inside
   K_s. Verified numerically at genuinely complex s (probe7).
3. **Determinants over the half-plane.** det H̄^{(s)}ₙ = partial sums of
   1/ζ at s: the matrix family encodes 1/ζ pointwise on Re s > 1/2.
   Convergence at any single complex s₀ ⟹ ζ zero-free on Re s > Re s₀
   (E5 Proposition F5(a) verbatim — the proof used only half-plane
   convergence theory, which is insensitive to Im s₀). Remark-grade
   (conditional): at a simple zero ρ with Re ρ > 1/2 one expects
   det H̄^{(ρ)}ₙ ~ (log n)/ζ′(ρ) — zeros of ζ become LOG-DIVERGENCE points
   of the determinant family, with rate encoding ζ′(ρ).
4. **Eigenvalues: the E1 mechanism lives only at s = 1.** For any s ≠ 1
   with the determinant convergent, det → 1/ζ(s) ≠ 0 and there is no
   determinant-scale eigenvalue; the limit-quadratic picture extends with
   z = 1/ζ(s) complex (palindromic quadratic, reciprocal root pairs — one
   root strictly inside the disk unless |roots| = 1). The a-point
   obstruction (E5) persists for Re s < 1.
5. **The most promising new-theorem target (recorded, research-grade):**
   the punctured line s = 1 + iτ, τ ≠ 0. There the coefficient limits
   M_i^{(1+iτ)}(n) → ζ(1+iτ)^{−i} are UNCONDITIONAL (zero-free line), and
   the a-point forest thins doubly-exponentially near Re = 1 (Bohr–Jessen
   large-deviation suppression), so a λ_min → λ_c(1+iτ) limit law on the
   punctured line may be provable — the needed lemma is an a-point-free
   region of shape Re s > 1 − c/f(log t) for the relevant values. Not
   pursued here; would be the complex-s analogue of E1 sitting just off
   the critical point.
6. **Not covered:** Re s ≤ 1/2 (K_s diverges; different regime), and the
   Redheffer end Re s ≤ 1/2 generally (rank-one/triangular competition).

## 7. What is used from where

| Ingredient | Source | Status |
|---|---|---|
| A(f)A(g) = A(f∗g); inverse; SM formula | this note (E7.1) | proved |
| H̄g_s = m_s(n)e₁; det = m_s(n) | E1 §0 / E5 F1(a), complex verbatim | proved |
| norm estimates (E7.2) | this note | proved (no cancellation input for (c)) |
| sub-polynomial norm Φ_{σ₀}(n) = n^{o(1)} (Fact H, E7.2′) | Hilberdink + one-line domination | cited (classical; upper bound uses PNT) + proved |
| M_τ(x) bound (CL″) | classical | cited |
| m_{1+iτ} → 1/ζ(1+iτ) (Fact L) | classical (PNT-strength) | cited |
| S-min (E7.3), S-max (E7.4) | this note | proved; probe6 + probe7 |
| punctured-line corollary (E7.8) | this note | proved (given Fact L) |
| complex-σ status map (§6) | this note | assessment; item 5 OPEN |
