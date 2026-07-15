# E2 — Conjecture C-VEC: disproof as stated, and the corrected expansion

Companion to
`E1-conjecture1.md` (its Theorem 1 is consumed here as a
black box). Numerical guards: `code/out/probe3.txt` ([NUM-GUARD] tags below)
— **all guards PASS**: W-formula exact to ≤4.2e-13 vs dense
eigenvectors (n = 1500, 2500); (E2.1a) constant has 4× headroom (max ratio
0.25, at j = 2); (E2.1b) ≈2× headroom (max ratio 0.5002); A(2^t) = 2^{t−1}
exact; pair lemma min of
2n·max(|m(n)|,|m(n−1)|) over squarefree n ≤ 2·10⁵ is 1.000288 (at
n = 163829) — the 1/(2n) bound is essentially sharp.

Target (paper, Section 5, second conjecture — "C-VEC"): with vₙ the
eigenvector of H̄ₙ associated with the smallest-modulus eigenvalue λₙ,
normalized vₙ(1) = 1,

    vₙ(i) = μ(i)/i + o(n⁻¹)  for 1 ≤ i ≤ n.        (C-VEC)

**Results.** Theorem E2.2: C-VEC is false as stated (unconditionally); it
fails already at i = 2, where the error is ≍ |m(n)|. Theorem E2.3: even the
weaker reading O(n^{−θ}) is false for every θ > 1/2. Theorem E2.1: the
correct replacement — a two-term expansion with explicit, signature-weighted
error:

    j·vₙ(j) = μ(j) + λₙ[(μ∗μ)(j) − μ(j)] + O(λₙ² (log₂ 2j)² A(j)),

which also explains the χ_sig "level" structure of the paper's Fig. 3.

---

## 0. Setup, notation, quoted facts

Standing notation from E1 §0 (h, H̄ₙ, m(x), T(j,k), μ^{*i}, m = ⌊log₂n⌋+1),
plus:

- ord j := the set of ordered factorizations of j into factors ≥ 2
  (ord 1 = {()}, the empty factorization); len s := number of factors of
  s ∈ ord j. So #{s ∈ ord j : len s = k} = T(j,k).
- A(j) := |ord j| = Σ_{k≥0} T(j,k)  (A(1) = 1; A(j) = Σ_{k≥1}T(j,k) for j ≥ 2).
- sig j := the prime signature of j (multiset of exponents); P := the set of
  smallest representatives of each signature (paper §4); i(j) := the element
  of P with sig i(j) = sig j.
- λₙ := the smallest-modulus eigenvalue of H̄ₙ. By E1 Theorem 1 (n ≥ n₀):
  λₙ is real, simple, λₙ = m(n)(1 + O(exp(−c√log n))), |λₙ| ≤ 2|m(n)|
  ≤ 2exp(−c₀√log n), and every other eigenvalue exceeds exp(−(c₀/2)√log n)
  in modulus.

**Fact V (paper, Thm 12, with f = h; proved there — pp. 420–423).** Let f be
completely multiplicative and λ ≠ 1 an eigenvalue of Ā(f)ₙ. Define
v(j) := f(j) Σ_{i∈P} Σ_{s∈ord i} (λ−1)^{−len s} χ_{sig i}(j). Then
vₙ := (v(1), …, v(n)) satisfies Ā(f)ₙ vₙ = λ vₙ. Note v(1) = 1 (the i = 1
term contributes the empty factorization, (λ−1)⁰ = 1; all other χ_{sig i}
vanish at 1). [Unlike the F3 situation in E1, this theorem
IS proved in the paper for the Ā (bar) case, which is the case used here.]

**Fact Z (classical).** ζ has at least one nontrivial zero (indeed
infinitely many — Riemann–von Mangoldt; Hardy puts infinitely many on
Re w = 1/2, though existence alone suffices below).

C-VEC concerns H̄ₙ = Ā(h)ₙ, so Fact V applies with f = h, f(j) = 1/j.

---

## 1. The scalar eigenvector functions W_j

**Lemma V1 (signature invariance).** T(j,k), and hence A(j), depend on j
only through sig j.

*Proof.* Write j = Π p_l^{a_l} and j′ = Π q_l^{a_l} with the same exponent
multiset. The bijection p_l ↔ q_l on primes induces a multiplicative
bijection between divisors of j and divisors of j′ preserving
factorization structure; it maps ordered factorizations of j of length k
bijectively onto those of j′ of length k. ∎

**Lemma V2 (W-formula).** For n ≥ n₀ (E1 Theorem 1) the eigenvector v of
H̄ₙ for λₙ with v(1) = 1 exists, is unique, and satisfies

    j · vₙ(j) = W_j(λₙ)  for 1 ≤ j ≤ n,  where
    W_j(λ) := Σ_{k≥1} T(j,k) (λ−1)^{−k}  (j ≥ 2),  W_1 := 1,

a finite sum (T(j,k) = 0 for k > log₂ j).

*Proof.* λₙ ≠ 1 (E1: |λₙ| < 1), so Fact V applies at λ = λₙ and yields an
eigenvector with v(1) = 1. Since λₙ is simple (E1 Theorem 1), the eigenspace
is one-dimensional, so the eigenvector normalized at the first coordinate is
unique and equals Fact V's v. For j ≥ 2, the only nonvanishing term of the
i-sum in Fact V is i = i(j), and Σ_{s∈ord i(j)}(λ−1)^{−len s}
= Σ_k T(i(j),k)(λ−1)^{−k} = Σ_k T(j,k)(λ−1)^{−k} by Lemma V1. With
f(j) = 1/j this is v(j) = W_j(λₙ)/j. ∎
[NUM-GUARD probe3-G1: max_j |j·v(j) − W_j(λ)| at machine precision for dense
eigenvectors, n = 1500, 2500.]

**Lemma V3 (Taylor data for W_j).** Let j ≥ 2.
(a) For |λ| < 1: W_j(λ) = Σ_{i≥0} λ^i (μ^{*(i+1)}(j) − μ^{*i}(j)).
(b) W_j(0) = μ(j) and W_j′(0) = (μ∗μ)(j) − μ(j).
(c) If 0 ≤ ρ ≤ 1/4 and (log₂ j + 2)·ρ ≤ 1/4, then for all real t with
    |t| ≤ ρ:
      |W_j′(t)| ≤ 2 (log₂ j) A(j)   and   |W_j″(t)| ≤ 2 (log₂ 2j)² A(j).

*Proof.* (a) Expand (λ−1)^{−k} = (−1)^k Σ_i C(k−1+i, i) λ^i (absolutely
convergent, |λ| < 1; the k-sum is finite) and apply E1 Lemma 1 per fixed j:
Σ_k (−1)^k C(k−1+i,i) T(j,k) = μ^{*(i+1)}(j) − μ^{*i}(j).
(b) The i = 0 and i = 1 coefficients of (a): μ^{*1}(j) − μ^{*0}(j) = μ(j)
(j ≥ 2, so δ(j) = 0) and μ^{*2}(j) − μ^{*1}(j) = (μ∗μ)(j) − μ(j).
(c) Differentiate the finite sum directly:
W_j′(t) = −Σ_k k T(j,k)(t−1)^{−k−1}, W_j″(t) = Σ_k k(k+1) T(j,k)(t−1)^{−k−2}.
For real |t| ≤ ρ ≤ 1/4: |t−1|^{−1} = (1−t)^{−1} ≤ (1−ρ)^{−1} ≤ e^{2ρ}
(valid for ρ ≤ 1/2), so (1−t)^{−(k+2)} ≤ e^{2ρ(k+2)} ≤ e^{1/2} < 2 using
ρ(k+2) ≤ ρ(log₂ j + 2) ≤ 1/4. Hence
|W_j″(t)| ≤ 2 Σ_k k(k+1) T(j,k) ≤ 2 (log₂ j)(log₂ j + 1) A(j)
≤ 2 (log₂ 2j)² A(j), and similarly |W_j′(t)| ≤ 2 (log₂ j) A(j). ∎

---

## 2. Theorem E2.1 (two-term expansion — the corrected statement)

**Theorem E2.1.** There is an absolute n₁ such that for all n ≥ n₁ and all
2 ≤ j ≤ n:

    | j·vₙ(j) − μ(j) − λₙ[(μ∗μ)(j) − μ(j)] |  ≤  λₙ² (log₂ 2j)² A(j),   (E2.1a)
    | j·vₙ(j) − μ(j) |  ≤  2 |λₙ| (log₂ j) A(j).                        (E2.1b)

*Proof.* Set ρ := |λₙ|. By E1 Theorem 1, ρ ≤ 2exp(−c₀√log n), so
(log₂ n + 2)ρ → 0; take n₁ ≥ n₀ so large that (log₂ n + 2)ρ ≤ 1/4 and
ρ ≤ 1/4 for n ≥ n₁. Since λₙ is real, Taylor–Lagrange on the real segment
[0, λₙ] applies to the rational function W_j (analytic there):
W_j(λₙ) = W_j(0) + λₙ W_j′(0) + (λₙ²/2) W_j″(ξ) for some ξ between 0 and λₙ.
Lemma V3(b) supplies the first two terms and Lemma V3(c) (with |ξ| ≤ ρ and
log₂ j ≤ log₂ n) bounds the remainder by (λₙ²/2)·2(log₂2j)²A(j). Lemma V2
converts W_j(λₙ) into j·vₙ(j). (E2.1b): mean value theorem with V3(c). ∎
[NUM-GUARD probe3-G2/G3: the ratios |LHS| / (λ²(log₂2j)²A(j)) stay below 1
across all j at n = 1500, 2500.]

**Corollaries.**
1. (Fixed j.) vₙ(j) = μ(j)/j + λₙ[(μ∗μ)(j) − μ(j)]/j + O_j(λₙ²); when
   (μ∗μ)(j) ≠ μ(j), the second term is exact to first order:
   vₙ(j) − μ(j)/j ~ m(n)[(μ∗μ)(j) − μ(j)]/j (using λₙ ~ m(n), E1).
2. (Uniform range.) On {j ≤ n : (log₂ 2j)² A(j) ≤ |λₙ|^{−1/2}} the error in
   (E2.1a) is at most |λₙ|^{3/2}, i.e. smaller than the first-order term's
   scale |λₙ| by a factor |λₙ|^{1/2}.
3. (The A(j)-weight is necessary.) No bound of the A-free shape
   λₙ²(log 2j)^C can replace (E2.1a) uniformly in j: at a primorial
   j = p₁⋯p_r (fixed, n → ∞), the λ²-coefficient of W_j is
   (μ^{*3} − μ^{*2})(j) = (−3)^r − (−2)^r, of absolute value 3^r − 2^r, so
   the remainder is λₙ²(3^r − 2^r)(1 + o(1)); along primorials
   3^r = j^{log 3/log log j} beats every fixed power of log j. (Caution:
   powers of two are NOT a witness, despite A(2^t) = 2^{t−1}: the closed
   form W_{2^t}(λ) = λ^{t−1}/(λ−1)^t makes the remainder at j = 2^t of size
   O(λₙ^{t−1}), negligible. Witness corrected; the
   corrected claim is numerically verified — |R_j|/λₙ² tracks 3^r − 2^r:
   19, 211, 2059 at P₃, P₅, P₇.) [NUM-GUARD probe3-G4 for A(2^t) = 2^{t−1}.]
4. (Fig. 3 of the paper explained.) By (E2.1a),
   j·vₙ(j) − μ(j) ≈ λₙ[(μ∗μ)(j) − μ(j)], and (μ∗μ) − μ is a function of
   sig j only (Lemma V1 applied to its convolution structure — both μ and
   μ∗μ are signature functions); the observed horizontal "levels", scalar
   multiples of χ_{sig i}, are exactly these values, with scalar λₙ.

**Proposed replacement statement (C-VEC′).** For n ≥ n₁ and 1 ≤ i ≤ n:
vₙ(i) = μ(i)/i + λₙ[(μ∗μ)(i) − μ(i)]/i + E(i,n) with
|E(i,n)| ≤ λₙ²(log₂ 2i)² A(i)/i — a theorem (E2.1a), not a conjecture. The
error scale replacing the false o(n⁻¹) is |m(n)|·|(μ∗μ)(i) − μ(i)|/i.

---

## 3. Theorem E2.2 (C-VEC is false as stated)

**Lemma P (adjacent squarefree pair).** For every squarefree n ≥ 2,
max(|m(n)|, |m(n−1)|) ≥ 1/(2n). Consequently there are infinitely many n′
with |m(n′)| ≥ 1/(3n′).

*Proof.* m(n) − m(n−1) = μ(n)/n = ±1/n, so the two values cannot both lie
in (−1/(2n), 1/(2n)). Given squarefree n ≥ 3, choose n′ ∈ {n−1, n} realizing
the max: |m(n′)| ≥ 1/(2n) ≥ 1/(3n′) (n′ ≥ n−1 and 3(n−1) ≥ 2n for n ≥ 3). There
are infinitely many squarefree n, and n′ ≥ n−1 → ∞, so infinitely many
distinct n′ occur. ∎
[NUM-GUARD probe3-G5: min over squarefree n ≤ 2·10⁵ of 2n·max(|m(n)|,|m(n−1)|)
is ≥ 1, with near-equality attained.]

**Theorem E2.2.** There are infinitely many n with
n·|vₙ(2) − μ(2)/2| ≥ 1/10. In particular
sup_{1≤i≤n} n·|vₙ(i) − μ(i)/i| does not tend to 0, and C-VEC fails —
already at i = 2.

*Proof.* ord 2 = {(2)}, so W_2(λ) = (λ−1)^{−1} exactly and (Lemma V2)
vₙ(2) = 1/(2(λₙ−1)). Hence
vₙ(2) − μ(2)/2 = vₙ(2) + 1/2 = λₙ/(2(λₙ−1)), and for n large (|λₙ| ≤ 1/2):
|vₙ(2) + 1/2| ≥ |λₙ|/3.
Take the infinitely many n′ of Lemma P. By E1 Theorem 1,
|λ_{n′}| = |m(n′)|(1 + o(1)) ≥ (1 − o(1))/(3n′). Therefore
n′·|v_{n′}(2) + 1/2| ≥ n′|λ_{n′}|/3 ≥ (1 − o(1))/9 ≥ 1/10 for n′ large. ∎

Remark: the paper's own data already shows this scale — at n = 10⁴,
λₙ ≈ −0.00204 gives n·|vₙ(2)+1/2| ≈ 10.2.

---

## 4. Theorem E2.3 (even O(n^{−θ}) fails for every θ > 1/2)

**Theorem E2.3.** For every θ > 1/2: m(x) = O(x^{−θ}) is false; hence (via
vₙ(2) + 1/2 = λₙ/(2(λₙ−1)) and λₙ ~ m(n)) the estimate
vₙ(2) − μ(2)/2 = O(n^{−θ}) is false for every θ > 1/2.

*Proof.* Suppose |m(x)| ≤ C x^{−θ} for all x ≥ 1 (the real- and
integer-argument O-statements are equivalent: m(x) = m(⌊x⌋) and
⌊x⌋ ≥ x/2 for x ≥ 1, so an integer bound C n^{−θ} gives 2^θ C x^{−θ}). For Re s > 0, Abel
summation gives Σ_{k≤X} μ(k)k^{−1−s} = m(X)X^{−s} + s∫₁^X m(x)x^{−s−1}dx,
and letting X → ∞: 1/ζ(1+s) = s·G(s) with G(s) := ∫₁^∞ m(x)x^{−s−1}dx.
Under the hypothesis, G converges absolutely and locally uniformly on
Re s > −θ, hence is analytic there (Weierstrass: it is the locally uniform
limit of the entire functions ∫₁^X m(x)x^{−s−1}dx); so s·G(s) furnishes an analytic
continuation of 1/ζ(1+s) to Re s > −θ, i.e. of 1/ζ(w) to Re w > 1−θ. On
that region ζ is analytic except for the pole at w = 1, and ζ(w)·(1/ζ)(w)=1
persists by analytic continuation, so ζ has NO zeros with Re w > 1−θ. By
the functional-equation symmetry (ζ(ρ) = 0 ⟺ ζ(1−ρ) = 0 for nontrivial ρ,
together with conjugation symmetry), every nontrivial zero would also have
Re ρ ≥ θ > 1/2 > 1−θ — leaving no nontrivial zeros at all, contradicting
Fact Z. ∎

Consequences: the true error at i = 2 exceeds n^{−θ} infinitely often for
every θ > 1/2; under RH it is n^{−1/2+o(1)} infinitely often. So C-VEC's
o(n⁻¹) is not just false — no power better than n^{−1/2} can hold.

---

## 5. What is used from where

| Ingredient | Source | Status |
|---|---|---|
| eigenvector formula (Fact V) | paper Thm 12 (f = h), proved there | quoted |
| λₙ real/simple/= m(n)(1+o(1)) | E1 Theorem 1 | proved (E1) |
| kernel identity per j (V3a) | E1 Lemma 1 | proved (E1) |
| signature invariance (V1) | this note | proved |
| W-formula (V2) | this note (Fact V + simplicity) | proved; probe3-G1 |
| Taylor bounds (V3c) | this note | proved; probe3-G2/G3 |
| two-term expansion (E2.1) | this note | proved; probe3-G2 |
| pair lemma (P) | this note (elementary) | proved; probe3-G5 |
| disproof (E2.2) | this note | proved |
| no-power-better-than-1/2 (E2.3) | this note + Fact Z | proved |
| ζ has nontrivial zeros (Fact Z) | classical | cited |

Open chores: LaTeX rendering (fold into `paper/` as a second section or a
companion note — E1+E2 are one paper's worth); optional H̃ eigenvector
analogue; optimal-exponent uniformity (deliberately not pursued).
