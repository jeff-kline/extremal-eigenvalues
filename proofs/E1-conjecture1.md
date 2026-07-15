# E1 — Proof of Conjecture C-EIG (smallest eigenvalue ~ determinant)

LaTeX-ready markdown. Status: complete modulo the cited
classical estimate (Fact CL below) and the facts quoted from the paper
(F1–F3). Numerical guards: `code/out/probe1.txt` (P1–P4),
`code/out/probe2.txt` (H̃ second-order prediction).

Throughout, "the paper" = J. Kline, LAA 584 (2020) 409–430.

---

## 0. Notation and standing facts

- h(k) := 1/k (completely multiplicative). H := A(h), i.e. H(i,j) = j/i when j|i,
  0 otherwise (lower triangular, unit diagonal).
- H̄ₙ := the n×n matrix agreeing with Hₙ except its first row is (1,1,…,1);
  H̃ₙ := same except the first row is (|μ(1)|, …, |μ(n)|).
- m(x) := Σ_{k≤x} μ(k)/k.
- T(j,k) := #{ordered factorizations of j into exactly k factors, each ≥ 2};
  T(j,k) = 0 when k > log₂ j. As formal Dirichlet series, Σ_j T(j,k) j^{−s} = (ζ(s)−1)^k.
- μ^{*i} := Dirichlet coefficients of ζ(s)^{−i} (i-fold Möbius convolution),
  μ^{*0} = δ, μ^{*1} = μ, μ^{*i}(1) = 1 for all i ≥ 0.
- M_i(n) := Σ_{j≤n} μ^{*i}(j)/j.  So M₀(n) = 1, M₁(n) = m(n).
- d_i := coefficients of ζ(s)^i (i-fold divisor function), d_i ≥ 0.
- m := ⌊log₂ n⌋ + 1 (context distinguishes it from m(·)).
- β(n) := the largest number of prime factors of a squarefree integer ≤ n
  (the paper's largest k with π′_k(n) ≠ 0). Since a squarefree integer with b
  prime factors is ≥ 2·3⋯ ≥ 2^b, β(n) ≤ ⌊log₂ n⌋ = m − 1.
- L := 2e^γ log n.

**Fact F1 (paper, Thms 9–10 and proof of Thm 12, with f = h).**
The characteristic polynomial of H̄ₙ is
pₙ(s) = (s−1)ⁿ − Σ_{k=1}^{m−1} d_{nk}(s−1)^{n−k−1}, with
d_{nk} = Σ_{2≤j≤n} T(j,k)/j
(each k-list [1,i₁,…,i_k] contributes h(i₁)h(i₂/i₁)⋯h(i_k/i_{k−1})·1 = 1/i_k,
the trailing 1 being the first-row entry at column i_k). Hence, writing
Q(s) := (s−1)^m − Σ_{k=1}^{m−1} d_{nk}(s−1)^{m−k−1},
we have pₙ(s) = (s−1)^{n−m} Q(s), the eigenvalue set of H̄ₙ is {1} ∪ {roots of Q},
and a number λ ≠ 1 is an eigenvalue iff Q(λ) = 0, with algebraic multiplicity
equal to its multiplicity as a root of Q.

**Fact F2 (paper, Lemma 7).** det H̄ₙ = det H̃ₙ = m(n).

**Fact F3 (paper, Thm 11, with f = h).** The characteristic polynomial of H̃ₙ
has the same form: det(sI − H̃ₙ) = (s−1)ⁿ − Σ_{k=1}^{β(n)} d̃_{nk}(s−1)^{n−k−1}
for some scalars d̃_{nk}, with d̃_{nk} = 0 for k > β(n) (the paper's proof: the
closing first-row entry is |μ(i_k)|, which forces the top of the divisor chain
— hence the whole chain — to be squarefree). The paper proves *existence* of
the d̃_{nk} only; the explicit identification
d̃_{nk} = Σ_{2≤j≤n} |μ(j)| T(j,k)/j
is not carried out there (the analogous computation, in Thm 12's proof, covers
only the H̄ case). We derive it here as Lemma 6 (§7). (The formula's truth was verified in exact rational arithmetic.)

**Fact CL (classical).** There are absolute constants c₀ ∈ (0,1), x₀ such that
|m(x)| ≤ exp(−c₀ √log x) for all x ≥ x₀.
[Unconditional. Standard route: the classical zero-free region gives the
Mertens-function bound M(x) ≪ x·exp(−c√log x) (de la Vallée Poussin–Landau,
textbook material), and since Σ_{k≥1}μ(k)/k = 0 (Landau), Abel summation on
the TAIL gives m(x) = −Σ_{k>x}μ(k)/k = M(x)/x − ∫_x^∞ M(t)t^{−2}dt, whence
|m(x)| ≪ exp(−c√log x) + ∫_{log x}^∞ e^{−c√u}du ≪ (1+√log x)e^{−c√log x}
≤ exp(−c₀√log x) for any c₀ < c and x ≥ x₀. (Caution: head-form Abel summation,
m(x) = M(x)/x + ∫_1^x M(t)t^{−2}dt, shows only m(x) = I + o(1) with
I := ∫_1^∞ M(t)t^{−2}dt; the identification I = 0 IS Landau's theorem, and
subtracting it yields precisely the tail form above — the head form alone
carries no rate.) Walfisz
zero-free regions give the stronger exponent (log x)^{3/5}(log log x)^{−1/5}.
Explicit constants of exponential shape for M(x): Lee–Leong, arXiv:2208.06141.
(Ramaré's explicit estimates are not used here: those
bounds have the shape O(1/log x), not exp(−c√log x).)
Only the √log-form is used below.]

---

## 1. Lemma 1 (kernel identity)

**Lemma 1.** For every j ≥ 1 and every integer i ≥ 0,

    Σ_{k≥1} (−1)^k C(k−1+i, i) T(j,k) = μ^{*(i+1)}(j) − μ^{*i}(j),

the sum being finite (terms vanish for k > log₂ j).

*Proof.* Work in the ring D of formal Dirichlet series with the filtration by
"support above N": E := ζ − 1 has coefficient 0 at j = 1, so E^k has vanishing
coefficients at all j < 2^k; consequently, for any formal power series
G(y) = Σ_k g_k y^k with g₀ = 0, the substitution G(E) := Σ_k g_k E^k is a
well-defined element of D (each Dirichlet coefficient is a finite sum), and
G ↦ G(E) is a ring homomorphism.

For i ≥ 0 one has the formal power series identity
Σ_{k≥1} C(k−1+i, i) y^k = y (1−y)^{−(i+1)}.
Substituting y = −E:

    Σ_{k≥1} (−1)^k C(k−1+i, i) E^k = −E·(1+E)^{−(i+1)} = (1−ζ)/ζ^{i+1}
                                   = ζ^{−(i+1)} − ζ^{−i}.

(Here 1 + E = ζ is a unit of D — its coefficient at j = 1 equals 1 ≠ 0 — so
ζ^{−1} exists in D and the identity is read entirely inside D.)

The j-th Dirichlet coefficient of E^k is T(j,k) (for j ≥ 2; 0 for j = 1), and of
the right-hand side is μ^{*(i+1)}(j) − μ^{*i}(j). Comparing coefficients gives
the claim for j ≥ 2; at j = 1 both sides vanish. ∎

Special case i = 0: Σ_k (−1)^k T(j,k) = μ(j) for j ≥ 2 (classical).
[NUM-VERIFIED: probe1 P1, exact integers, i = 0..3, j ≤ 4000.]

---

## 2. Lemma 2 (series form of the eigencondition)

**Lemma 2.** Fix n ≥ 2. For every λ with |λ| < 1,

    Σ_{k=1}^{m−1} d_{nk} (λ−1)^{−k} = Σ_{i≥0} λ^i (M_{i+1}(n) − M_i(n)),

the right side converging absolutely. Consequently, defining on |λ| < 1 the
analytic function

    Φₙ(λ) := λ − m(n) − Σ_{i≥1} λ^i (M_{i+1}(n) − M_i(n)),

we have Q(λ) = (λ−1)^{m−1} Φₙ(λ) on |λ| < 1. In particular, for |λ| < 1:
λ is an eigenvalue of H̄ₙ ⟺ Φₙ(λ) = 0, and the algebraic multiplicity of such
an eigenvalue equals its order as a zero of Φₙ.

*Proof.* For |λ| < 1 and k ≥ 1 the binomial series
(λ−1)^{−k} = (−1)^k (1−λ)^{−k} = (−1)^k Σ_{i≥0} C(k−1+i, i) λ^i
converges absolutely. Insert this and d_{nk} = Σ_{2≤j≤n} T(j,k)/j into the left
side; the resulting triple sum is absolutely convergent, since

    Σ_{k=1}^{m−1} Σ_{2≤j≤n} Σ_{i≥0} (T(j,k)/j)·C(k−1+i,i)·|λ|^i
      = Σ_{k=1}^{m−1} d_{nk} (1−|λ|)^{−k} < ∞

(finitely many k, finitely many j). By Fubini we may sum in the order i, then j,
then k. For each fixed j ≤ n we have T(j,k) = 0 for k > log₂ j, and
log₂ j ≤ log₂ n < m, so the k-sum Σ_{k=1}^{m−1} may be replaced by Σ_{k≥1};
Lemma 1 then evaluates the inner sums:

    Σ_{2≤j≤n} (1/j) Σ_{k≥1} (−1)^k C(k−1+i,i) T(j,k)
      = Σ_{2≤j≤n} (μ^{*(i+1)}(j) − μ^{*i}(j))/j
      = (M_{i+1}(n) − 1) − (M_i(n) − 1) = M_{i+1}(n) − M_i(n),

using μ^{*i}(1) = 1. This proves the displayed identity, with absolute
convergence inherited from the triple sum. Moreover, on any closed disk
|λ| ≤ ρ < 1 the i-series is dominated termwise by the convergent majorant
obtained by replacing |λ| with ρ, so convergence is locally uniform and Φₙ is
analytic on |λ| < 1 (Weierstrass M-test). The i = 0 term is M₁ − M₀ = m(n) − 1.

For the second claim: for |λ| < 1, λ ≠ 1, so dividing Q by (λ−1)^{m−1},

    Q(λ)/(λ−1)^{m−1} = (λ−1) − Σ_{k=1}^{m−1} d_{nk}(λ−1)^{−k}
                     = (λ−1) − (m(n)−1) − Σ_{i≥1} λ^i (M_{i+1}−M_i) = Φₙ(λ).

Since (λ−1)^{m−1} is nonvanishing on |λ| < 1, zeros of Q in the open unit disk
coincide with zeros of Φₙ, with equal orders; Fact F1 converts this into the
eigenvalue statement. ∎

[NUM-VERIFIED: probe1 P2 (i = 0 aggregate, to 1e-11); P3/P4 (the root of Φₙ
matches dense eigensolves to machine precision).]

---

## 3. Lemma 3 (trivial bound; no cancellation)

**Lemma 3.** There is an absolute n₁ such that for all n ≥ n₁ and all i ≥ 1,

    |M_i(n)| ≤ Σ_{j≤n} d_i(j)/j ≤ Π_{p≤n} (1 − 1/p)^{−i} ≤ L^i,  L = 2e^γ log n.

*Proof.* |μ^{*i}(j)| ≤ Σ_{a₁⋯a_i = j} |μ(a₁)⋯μ(a_i)| ≤ d_i(j), giving the first
inequality. Every j ≤ n has all prime factors ≤ n, and d_i ≥ 0, so
Σ_{j≤n} d_i(j)/j ≤ Π_{p≤n} (Σ_{v≥0} d_i(p^v) p^{−v}) = Π_{p≤n} (1−1/p)^{−i},
the local factor being the Euler factor of ζ^i at s = 1 truncated to p ≤ n
(all series absolutely convergent since d_i(p^v) = C(v+i−1, i−1) grows
polynomially in v). Mertens' third theorem gives
Π_{p≤n}(1−1/p)^{−1} = e^γ log n (1+o(1)) ≤ 2e^γ log n for n ≥ n₁
(explicitly n₁ = 285 works, Rosser–Schoenfeld). Raise to the i-th power. ∎

---

## 4. Lemma 4 (the two cancellation inputs)

**Lemma 4.** With c₀ from Fact CL, there are absolute c₁ > 0, n₂ such that for
n ≥ n₂:
(a) |M₁(n)| = |m(n)| ≤ exp(−c₀ √log n);
(b) |M₂(n)| ≤ 2 (log n) sup_{x ≥ √n} |m(x)| + m(√n)² ≤ exp(−c₁ √log n).

*Proof.* (a) is Fact CL. (b): μ∗μ is the Dirichlet square, so by the hyperbola
identity with both weights μ(a)/a,

    M₂(n) = Σ_{ab≤n} μ(a)μ(b)/(ab)
          = 2 Σ_{a≤√n} (μ(a)/a) m(n/a) − m(√n)².

For a ≤ √n we have n/a ≥ √n, so |m(n/a)| ≤ sup_{x≥√n}|m(x)|, and
Σ_{a≤√n} 1/a ≤ 1 + log √n ≤ log n (n ≥ 8). Enlarge n₂ if necessary so that
n₂ ≥ x₀² (then every point x ≥ √n ≥ x₀ lies where Fact CL applies). By (a),
sup_{x≥√n}|m(x)| ≤ exp(−c₀ √(½ log n)) = exp(−(c₀/√2)√log n), so
|M₂(n)| ≤ 2(log n)exp(−(c₀/√2)√log n) + exp(−c₀√2·√log n)
        ≤ exp(−c₁√log n) for any fixed c₁ < c₀/√2 and n large. ∎

[NUM-VERIFIED: probe1 P3 — M₂−M₁ matches the measured second-order ratio.]

---

## 5. Lemma 5 (Rouché: localization, uniqueness, realness, simplicity)

Set

    r = rₙ := exp(−(c₀/2) √log n).

**Lemma 5.** There are absolute c₂ > 0, n₃ such that for all n ≥ n₃:

(i) On |λ| = r: |Φₙ(λ) − (λ − m(n))| ≤ r·εₙ, where
    εₙ := |M₂(n)| + |M₁(n)| + 4L³ r ≤ exp(−c₂ √log n) < 1/2.
(ii) Φₙ has exactly one zero λ* in {|λ| ≤ r}, counted with multiplicity;
     λ* is real; λ* is a simple eigenvalue of H̄ₙ; every other eigenvalue of
     H̄ₙ has modulus > r.
(iii) |λ* − m(n)| ≤ |λ*| εₙ; hence λ* = m(n)(1 + O(exp(−c₂√log n))), and
      λ* = 0 iff m(n) = 0.

*Proof.* First note L ≥ 1 (n ≥ 3; used below as L^{i+1} + L^i ≤ 2L^{i+1}),
r·L ≤ 1/2 for n large, and |m(n)| ≤ exp(−c₀√log n) = r² ≤ r/2.

(i) For |λ| ≤ r, using Lemma 3 for i ≥ 2 and splitting off i = 1:

    |Σ_{i≥1} λ^i (M_{i+1} − M_i)|
      ≤ |λ| |M₂ − M₁| + Σ_{i≥2} |λ|^i (L^{i+1} + L^i)
      ≤ |λ| (|M₂| + |M₁|) + 2 L³ |λ|² Σ_{i≥2} (L|λ|)^{i−2}
      ≤ |λ| (|M₂| + |M₁|) + 4 L³ |λ|²                    (since L|λ| ≤ 1/2)
      ≤ |λ| εₙ.                                           (★)

On |λ| = r this is (i). The size of εₙ: by Lemma 4,
|M₂| + |M₁| ≤ 2 exp(−c₁' √log n) with c₁' = min(c₀, c₁), while
4L³ r = 4(2e^γ log n)³ exp(−(c₀/2)√log n) ≤ exp(−(c₀/4)√log n) for n large.
Take c₂ := min(c₁', c₀/4)/2, say.

(ii) On |λ| = r: |λ − m(n)| ≥ r − |m(n)| ≥ r/2 > r εₙ. By Rouché's theorem
(applicable: Φₙ analytic on |λ| < 1 ⊃ closed disk of radius r), Φₙ and
λ ↦ λ − m(n) have the same number of zeros in |λ| < r, namely exactly one,
counted with multiplicity; and Φₙ has no zero on |λ| = r since
|Φₙ| ≥ |λ − m(n)| − rεₙ > 0 there.

The Taylor coefficients of Φₙ at 0 are real, so Φₙ(λ̄) = conj(Φₙ(λ)); zeros come
in conjugate pairs, and a nonreal λ* would force a second zero λ̄* ≠ λ* in the
disk, contradicting the count. Hence λ* ∈ ℝ.

Since the Rouché count is with multiplicity, λ* is a simple zero of Φₙ; by
Lemma 2, λ* is an eigenvalue of H̄ₙ of algebraic multiplicity 1. Conversely any
eigenvalue λ of H̄ₙ with |λ| ≤ r satisfies λ ≠ 1 (as r < 1) and hence
Φₙ(λ) = 0 (Lemma 2), so λ = λ*. Thus all other eigenvalues, including the
eigenvalue 1, have modulus > r.

(iii) Φₙ(λ*) = 0 reads λ* − m(n) = Σ_{i≥1} λ*^i (M_{i+1} − M_i); apply (★) with
λ = λ* (|λ*| ≤ r): |λ* − m(n)| ≤ |λ*| εₙ. Then
|λ*|(1 − εₙ) ≤ |m(n)|, so |λ*| ≤ 2|m(n)| (and λ* = 0 if m(n) = 0; conversely if
λ* = 0 then Φₙ(0) = −m(n) = 0), and
|λ* − m(n)| ≤ 2|m(n)| εₙ, i.e. λ* = m(n)(1 + O(exp(−c₂√log n))). (When
m(n) = 0 this multiplicative form degenerates to the dichotomy λ* = 0 just
proved.) ∎

---

## 6. Theorem 1 (C-EIG for H̄ₙ)

**Theorem 1.** There are absolute constants c > 0 and n₀ such that for every
n ≥ n₀ the matrix H̄ₙ has a unique eigenvalue λₙ in the disk
{|λ| ≤ exp(−(c₀/2)√log n)} (c₀ the constant of Fact CL). This λₙ is real and simple, satisfies

    λₙ = m(n) · (1 + O(exp(−c √log n))) = det H̄ₙ · (1 + O(exp(−c √log n))),

and every other eigenvalue of H̄ₙ has strictly larger modulus. In particular λₙ
is the eigenvalue of smallest modulus, and

    limₙ λₙ / det H̄ₙ = 1

along every sequence of n with m(n) ≠ 0 (if m(n) = 0 then λₙ = 0 = det H̄ₙ).

*Proof.* Combine Lemma 5 (with c = c₂) and Fact F2 (det H̄ₙ = m(n)). Since
|λₙ| ≤ 2|m(n)| ≤ 2r² < r for n large, λₙ has strictly smaller modulus than every
other eigenvalue (all of modulus > r). ∎

**Remarks.**
1. The error is multiplicative; no lower bound on |m(n)| is used anywhere. This
   matters because no useful lower bounds on |m(n)| are known (and m(n) → 0).
2. Second-order term: from Φₙ(λ*) = 0, λ* = m(n)[1 + (M₂(n) − M₁(n)) + O(εₙ²)].
   Derivation: Φₙ(λ*) = 0 gives λ* = m(n) + λ*(M₂−M₁) + T with
   |T| ≤ 4L³|λ*|² as in (★). Substitute λ* = m(n)(1 + O(εₙ)) (Lemma 5(iii)) in
   the middle term; for the tail use |λ*| ≤ 2|m(n)| and
   16L³|m(n)| ≤ 16L³r² ≤ εₙ² (valid since εₙ ≥ 4L³r ≥ 4r, L ≥ 1). Collecting,
   λ* = m(n)[1 + (M₂−M₁) + O(εₙ²)]. Checked numerically (probe1 P3: agreement
   ≈ 1% at n = 10⁵, 2·10⁵).
3. With Walfisz's form of Fact CL the rate improves to
   exp(−c (log n)^{3/5} (log log n)^{−1/5}) throughout, by the same proof.
4. The theorem also yields: all nontrivial eigenvalues ≠ λₙ lie in
   exp(−(c₀/2)√log n) < |λ| ≤ ‖H̄ₙ‖; nothing here needs their finer structure.
5. Effectivity: the result is asymptotic and, as proved, ineffective
   in practice — with a realistic de la Vallée Poussin constant (c₀ ≈ 0.1) the
   proof's constraints (rL ≤ 1/2, εₙ < 1/2) are first satisfied only around
   n ≈ 10^{3.9·10⁵}. An explicit-constant version is a separate project (§8).

---

## 7. The H̃ₙ variant (Theorem 2)

Define M̃_i(n) := Σ_{j≤n} |μ(j)| μ^{*i}(j)/j (so M̃₀ = 1 and, since |μ|μ = μ,
M̃₁(n) = m(n)).

**Lemma 6 (coefficient identification for H̃ₙ).** In the notation of Fact F3,
for 1 ≤ k ≤ β(n): d̃_{nk} = Σ_{2≤j≤n} |μ(j)| T(j,k)/j.

*Proof.* (The paper proves existence of the d̃_{nk} but performs the coefficient computation only
for the H̄ case; we supply it here.) Expand det(sI − H̃ₙ) = Σ_σ sgn(σ) Π_{i=1}^n Q(σ(i), i) with
Q := sI − H̃ₙ. As in the paper (comments following Thm 8, used in the proofs
of Thms 9, 11, 12), the nonvanishing terms are indexed by the identity
permutation, contributing (s−1)ⁿ, and by permutations expressible as
(k+1)-cycles σ = (1, i₁, …, i_k) with 1 < i₁ | i₂ | ⋯ | i_k ≤ n: in any other
permutation some nontrivial cycle avoids index 1, and its indices would have
to satisfy a cyclic chain of proper divisibilities i | i′ | ⋯ | i, impossible.

Fix such a σ. Its term factors as (s−1)^{n−k−1} from the n−k−1 fixed points,
times sgn(σ) = (−1)^k, times the cycle product

    Q(i₁,1) Q(i₂,i₁) ⋯ Q(i_k,i_{k−1}) · Q(1,i_k)
      = (−1)^{k+1} h(i₁) h(i₂/i₁) ⋯ h(i_k/i_{k−1}) · |μ(i_k)|
      = (−1)^{k+1} |μ(i_k)|/i_k,

using Q = −H̃ off the diagonal, the first row H̃(1, i_k) = |μ(i_k)|, and the
telescoping h(i₁)h(i₂/i₁)⋯h(i_k/i_{k−1}) = h(i_k) = 1/i_k (h completely
multiplicative). Total contribution: −(s−1)^{n−k−1}|μ(i_k)|/i_k. The chains
1 < i₁ | ⋯ | i_k = j with fixed top j correspond bijectively to ordered
factorizations of j into k factors ≥ 2 (take consecutive ratios), so there are
T(j,k) of them. Summing over all such cycles,

    det(sI − H̃ₙ) = (s−1)ⁿ − Σ_{k≥1} (s−1)^{n−k−1} Σ_{2≤j≤n} |μ(j)| T(j,k)/j,

where the k-sum terminates at β(n): non-squarefree j are killed by |μ(j)|, and
for squarefree j, T(j,k) = 0 once k > ω(j), while ω(j) ≤ β(n). Comparing with
the form in Fact F3 (the polynomials (s−1)^{n−k−1} have distinct degrees,
hence are linearly independent) gives the claim. ∎

(The resulting formula was independently confirmed in exact rational
arithmetic: zero coefficient-wise difference at n = 8…64.)

**Lemma 2′.** For |λ| < 1: λ is an eigenvalue of H̃ₙ iff
Φ̃ₙ(λ) := λ − m(n) − Σ_{i≥1} λ^i (M̃_{i+1}(n) − M̃_i(n)) = 0, with
multiplicities as in Lemma 2.

*Proof.* As Lemma 2, with two bookkeeping changes made explicit.
First, the reduction: Fact F3's k-sum stops at β(n) ≤ ⌊log₂ n⌋ = m − 1 (§0).
Setting d̃_{nk} := 0 for β(n) < k ≤ m − 1, the characteristic polynomial reads
(s−1)ⁿ − Σ_{k=1}^{m−1} d̃_{nk}(s−1)^{n−k−1}, and dividing by (s−1)^{n−m}
exactly as in Lemma 2 gives Q̃(s) := (s−1)^m − Σ_{k=1}^{m−1} d̃_{nk}(s−1)^{m−k−1},
with eigenvalue set {1} ∪ {roots of Q̃} and the same multiplicity transfer for
λ ≠ 1. Second, the k-extension for fixed j ≤ n: |μ(j)| T(j,k) = 0 for every
k ≥ m — if j is not squarefree the weight vanishes, and if j is squarefree
then T(j,k) = 0 for k > ω(j), while ω(j) ≤ β(n) ≤ m − 1. So Σ_{k=1}^{m−1} may
again be replaced by Σ_{k≥1}. With d̃_{nk} identified by Lemma 6, the
computation of Lemma 2 carries the weight |μ(j)|/j through Lemma 1 per fixed j:
Σ_{2≤j≤n} (|μ(j)|/j) Σ_k (−1)^k C(k−1+i,i) T(j,k)
= Σ_{2≤j≤n} |μ(j)|(μ^{*(i+1)}(j) − μ^{*i}(j))/j = M̃_{i+1}(n) − M̃_i(n)
(the j = 1 terms again cancel: |μ(1)| μ^{*i}(1) = 1 for all i). Constant term:
M̃₁ − M̃₀ = m(n) − 1, consistent with det H̃ₙ = m(n) (Fact F2). ∎

**Lemma 3′.** |M̃_i(n)| ≤ Σ_{j≤n} d_i(j)/j ≤ L^i (since |μ| ≤ 1; Lemma 3). ∎

**Lemma 4′.** M̃₂(n) ≪ exp(−c₁'' √log n) for an absolute c₁'' > 0.

*Proof.* Let ν := |μ|·(μ∗μ) (pointwise product), a multiplicative function with
ν(p) = (μ∗μ)(p) = −2 and ν(p^a) = 0 for a ≥ 2. Define g := ν ∗ d₂ where
d₂ = 1∗1 is the Dirichlet inverse of μ∗μ; then ν = (μ∗μ) ∗ g and g is
multiplicative with

    g(p) = ν(1)d₂(p) + ν(p) = 2 − 2 = 0,
    g(p^a) = d₂(p^a) + ν(p) d₂(p^{a−1}) = (a+1) − 2a = 1 − a   (a ≥ 2).

So g is supported on squarefull numbers and |g| ≤ d₂ pointwise
(|1−a| ≤ a+1). Both Σ_a |g(a)|/a and its tails converge fast:
Σ_a |g(a)|/a = Π_p (1 + Σ_{a≥2}(a−1)p^{−a}) ≤ Π_p(1 + 4p^{−2}) =: C_g < ∞, and
since there are O(√x) squarefull a ≤ x and |g(a)| ≤ d₂(a) ≪ a^{1/4} (say),

    Σ_{a>y} |g(a)|/a ≪ y^{−1/4}.                       (†)

Now M̃₂(n) = Σ_{ab≤n} g(a)(μ∗μ)(b)/(ab) = Σ_{a≤n} (g(a)/a) M₂(n/a). Split at √n:
- a ≤ √n: n/a ≥ √n, so |M₂(n/a)| ≤ sup_{x≥√n}|M₂(x)| ≤ exp(−c₁√(½ log n))
  by Lemma 4(b); multiplied by Σ|g(a)|/a ≤ C_g.
- a > √n: for every 1 ≤ x ≤ n, |M₂(x)| ≤ Σ_{j≤x} d₂(j)/j ≤ A₀ + L², where
  A₀ := Σ_{j≤285} d₂(j)/j is an absolute constant (x ≥ 285: Lemma 3 with
  log x ≤ log n; x < 285: the sum is ≤ A₀; Lemma 3 alone does not cover x < 285). Multiplied by (†) with y = √n: ≪ n^{−1/8}(L² + A₀).
Both are ≤ exp(−c₁''√log n) for n large. ∎

**Theorem 2.** The statement of Theorem 1 holds verbatim for H̃ₙ (with its
smallest-modulus eigenvalue ηₙ): ηₙ is real, simple, isolated in the disk of
radius exp(−(c₀/2)√log n), and ηₙ = m(n)(1 + O(exp(−c̃ √log n))), where
c̃ := min(min(c₀, c₁″), c₀/4)/2 is the constant produced by the proof of
Lemma 5 with c₁ replaced by the c₁″ of Lemma 4′; in particular ηₙ/det H̃ₙ → 1.

*Proof.* Lemma 5 verbatim with (Φ̃ₙ, M̃_i) in place of (Φₙ, M_i): step (★) uses
Lemma 3′ for i ≥ 2 and Lemma 4′ + M̃₁ = m(n) for i = 1; the Rouché comparison
function is again λ − m(n); the constant produced is c̃ as defined in the
statement. Fact F2 supplies det H̃ₙ = m(n). ∎

[NUM-GUARD: probe2 checks the g-values (g(p) = 0, g(p^a) = 1−a, squarefull
support) in exact integers and the H̃ second-order prediction
ηₙ/m(n) − 1 ≈ M̃₂(n) − M̃₁(n).]

---

## 8. What is used from where

| Ingredient | Source | Status |
|---|---|---|
| char. poly of H̄ₙ, d_{nk} formula | paper Thm 9–10 (f = h) | quoted (F1) |
| char. poly of H̃ₙ: existence + β(n) cutoff | paper Thm 11 (f = h) | quoted (F3) |
| d̃_{nk} closed form | this note (Lemma 6, cycle expansion) | proved; A7-C2 exact |
| det = m(n) | paper Lemma 7 | quoted (F2) |
| kernel identity (L1) | this note | proved; NUM-VERIFIED |
| series eigencondition (L2, L2′) | this note | proved; NUM-VERIFIED |
| trivial bound (L3, L3′) | Mertens/Rosser–Schoenfeld | proved |
| m(x) ≪ exp(−c₀√log x) | classical M(x) bound + tail Abel summation (see CL) | cited + derived |
| M₂, M̃₂ bounds (L4, L4′) | this note (hyperbola) | proved |
| Rouché localization (L5) | this note | proved |

Open write-up chores (not gaps): finalize the Fact CL citation formatting
(verify Lee–Leong author initials; Walfisz for the stronger rate); explicit n₀
if an effective statement is wanted (see Remark 5 — the as-proved thresholds
are astronomical).

The results below were checked against the numerical probes in `code/`.
