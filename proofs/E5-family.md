# E5 — The interpolating family H̄^{(σ)} = Ā(k^{−σ}), 0 ≤ σ ≤ 1

Companion to E1 (σ = 1), E3 (σ = 0).
Numerical guard: `code/out/probe5.txt`. Status: F0–F4 proved below (F2 is the
only one with real analytic content — a Rankin-trick bound plus three Rouché
circles); the limit-law material (F6/F7) is stated as formal conjectures with
an explicit limit object and a named obstruction.

## 0. Setup and quoted facts

Fix σ ∈ [0, 1]. f_σ(k) := k^{−σ} is completely multiplicative with f_σ(1)=1.
H̄^{(σ)}ₙ := Ā(f_σ)ₙ — entries A(f_σ)(i,j) = f_σ(i/j) = (j/i)^σ for j | i
(lower triangular, unit diagonal), with first row all ones. σ = 0: the
Redheffer transpose Rₙ (E3). σ = 1: H̄ₙ (E1).
m := ⌊log₂n⌋ + 1; T(j,k), μ^{*i} as in E1 §0. Throughout, δ ∈ (0,1) is fixed
and σ ∈ [0, 1−δ] unless stated; constants may depend on δ but never on σ
within that range, except where displayed.

- m_σ(x) := Σ_{k≤x} μ(k) k^{−σ}   (m₀ = M, m₁ = m of E1).
- d_{nk}(σ) := Σ_{2≤j≤n} T(j,k) j^{−σ};  D := d_{n1}(σ) = Σ_{2≤j≤n} j^{−σ}.
- M_i^{(σ)}(n) := Σ_{j≤n} μ^{*i}(j) j^{−σ}.

**Fact G1 (paper, Thm 9 + proof of Thm 12, with f = f_σ; same scope as E1's
Fact F1, verified for general completely multiplicative f).**
Char. polynomial of H̄^{(σ)}ₙ = (s−1)^{n−m} Q_σ(s),
Q_σ(s) = (s−1)^m − Σ_{k=1}^{m−1} d_{nk}(σ)(s−1)^{m−k−1}, with the k-list
coefficient identified as d_{nk}(σ) = Σ_{2≤j≤n}T(j,k)j^{−σ} (telescoping of
f_σ along divisor chains; chains↔ordered-factorizations bijection as in
Lemma 6 of E1). Eigenvalues = {1} ∪ roots(Q_σ), multiplicity transfer for
λ ≠ 1.

**Fact G2 (paper, Lemma 7).** det H̄^{(σ)}ₙ = Σ_{k≤n} g_σ(k) where g_σ is the
Dirichlet inverse of f_σ.

**Fact CL′ (classical; already used in E1 Fact CL's note).**
M(x) ≪ x·exp(−c√log x), absolute c > 0, unconditionally.

**Fact Z (as in E2).** ζ has a nontrivial zero.

## 1. Theorem F1 (determinant)

**Theorem F1.** (a) det H̄^{(σ)}ₙ = m_σ(n) for every σ ≥ 0 and n ≥ 1.
(b) For σ ∈ [0, 1−δ] and n ≥ n₀(δ):
|m_σ(n)| ≤ C_δ n^{1−σ} exp(−c₁√log n), with c₁ = c/√2 (c from Fact CL′).

*Proof.* (a) The Dirichlet inverse of a completely multiplicative f is μf:
(μf ∗ f)(n) = Σ_{d|n} μ(d)f(d)f(n/d) = f(n)Σ_{d|n}μ(d) = f(n)δ_{n,1} = δ_{n,1}.
So g_σ(k) = μ(k)k^{−σ} and Fact G2 gives det = Σ_{k≤n}μ(k)k^{−σ} = m_σ(n).

(b) Abel summation against M: m_σ(n) = M(n)n^{−σ} + σ∫₁ⁿ M(t)t^{−σ−1}dt.
By Fact CL′ (and |M(t)| ≤ t for t below the CL′ threshold, absorbed into C_δ):
|m_σ(n)| ≤ C n^{1−σ}e^{−c√log n} + σC ∫₁ⁿ t^{−σ} e^{−c√log t}\,dt + O_δ(1).
Split the integral at √n: on [1, √n] bound e^{−c√log t} ≤ 1 to get
≤ n^{(1−σ)/2}/(1−σ) ≤ n^{1−σ}·n^{−(1−σ)/2}/δ ≤ n^{1−σ}n^{−δ/2}/δ; on [√n, n]
bound e^{−c√log t} ≤ e^{−(c/√2)√log n} to get ≤ n^{1−σ}e^{−(c/√2)√log n}/δ.
Since n^{−δ/2} ≤ e^{−(c/√2)√log n} for n ≥ n₀(δ), collect the three terms. ∎

## 2. The uniform coefficient bound (Rankin's trick)

**Lemma F2.0.** For all n ≥ 3, k ≥ 1, and σ ∈ [0, 1]:
d_{nk}(σ) ≤ e · n^{1−σ} (log n + 1)^k.

*Proof.* For any σ′ > 1 and any tuple a₁⋯a_k ≤ n (each aᵢ ≥ 2),
Π aᵢ^{−σ} = Π aᵢ^{−σ′} · (Π aᵢ)^{σ′−σ} ≤ Π aᵢ^{−σ′} · n^{σ′−σ}.
Dropping the constraint Πaᵢ ≤ n and summing each factor independently,
d_{nk}(σ) ≤ n^{σ′−σ}(ζ(σ′) − 1)^k. Take σ′ = 1 + 1/log n: n^{σ′−σ} =
e·n^{1−σ}, and ζ(1+ε) − 1 ≤ Σ_{a≥2}a^{−1−ε} ≤ ∫₁^∞x^{−1−ε}dx = 1/ε = log n
≤ log n + 1. ∎

Remark: at σ = 1 this gives d_{nk}(1) ≤ e(log n + 1)^k, consistent with the
polylog world of E1; the n^{1−σ} factor is exactly what destroys the E1
Rouché-at-the-origin mechanism for σ < 1.

## 3. Theorem F2 (dominant pair)

**Theorem F2.** Fix δ and let σ ∈ [0, 1−δ], n ≥ n₁(δ). Write D = d_{n1}(σ)
(so D = n^{1−σ}/(1−σ) + ζ(σ) − 1 + O(n^{−σ}) for 0 < σ < 1 by
Euler–Maclaurin; D = n−1 at σ = 0). Then Q_σ has exactly two roots s± with
|s − 1| > √D/2, they satisfy

    s± = 1 ± √D + O((log n)²)   (uniformly in σ ∈ [0,1−δ]),

and consequently s₊s₋ = −D·(1 + O((log n)² n^{−(1−σ)/2})). The remaining
m−2 roots ("small eigenvalues") satisfy |s − 1| < √D/2.

*Proof.* Work in u = s − 1; Q̃(u) := u^m − Σ_{k=1}^{m−1} d_{nk}u^{m−k−1}
(d_{nk} = d_{nk}(σ)). Set P(u) := Σ_{k=2}^{m−1} d_{nk}u^{1−k}, so
Q̃(u) = u^{m−2}(u² − D − P(u)) for u ≠ 0.

(i) Bound on P. For |u| ≥ √D/2 and n ≥ n₁(δ) (so that
(log n + 1)/(√D/2) ≤ 2(log n+1)·√(1−σ)·n^{−(1−σ)/2}·... ≤ 1/2, valid since
D ≥ n^{1−σ}/2 and n^{δ/2} ≥ 8(log n + 1)² eventually), Lemma F2.0 gives
|P(u)| ≤ e n^{1−σ} Σ_{k≥2}(log n+1)^k (√D/2)^{1−k}
      = e n^{1−σ}(√D/2) Σ_{k≥2} x^k   with x := 2(log n+1)/√D ≤ 1/2
      ≤ e n^{1−σ}(√D/2)·2x² = 4e·n^{1−σ}(log n+1)²/√D
      ≤ 8e (log n+1)² √D                     (using n^{1−σ} ≤ 2D).

(ii) Three Rouché circles for the comparison u^{m−2}(u² − D) (whose zeros
are 0 with multiplicity m−2 and ±√D):
- On |u| = 2√D: |u² − D| ≥ 3D > |P(u)| (by (i): 8e(log n+1)²√D ≤ 3D ⟺
  (log n+1)² ≤ 3√D/(8e), true for n ≥ n₁(δ)). So Q̃ and the comparison have
  the same number of zeros inside: all m. Hence every root has |u| < 2√D.
- On |u| = √D/2: |u² − D| ≥ 3D/4 > |P(u)| likewise. So exactly m−2 roots of
  Q̃ (matching the zero of multiplicity m−2 at the origin) lie in
  |u| < √D/2.
- On |u ∓ √D| = √D/2: |u² − D| = |u−√D||u+√D| ≥ (√D/2)(3√D/2) = 3D/4
  > |P(u)|. Exactly one root in each disk.
Counting, the two roots u± in the ±√D disks are precisely the roots with
|u| > √D/2.

(iii) Location. u±² − D = P(u±), so
|u± ∓ √D| = |P(u±)|/|u± ± √D| ≤ (4e n^{1−σ}(log n+1)²/√D)/√D
≤ 8e(log n+1)², i.e. u± = ±√D + O((log n)²). Then
u₊u₋ = −D + O(√D (log n)²), u₊ + u₋ = O((log n)²), and
s₊s₋ = 1 + (u₊+u₋) + u₊u₋ = −D(1 + O((log n)² D^{−1/2}))
     = −D(1 + O((log n)² n^{−(1−σ)/2})). ∎

Remark (onset; matches probe5): the additive error (log n)² competes with
√D ≈ n^{(1−σ)/2}/√(1−σ); the asymptotic bites only once n^{(1−σ)/2} ≫ log²n.
At σ = 0.75, n = 10⁶ one has √D ≈ 11 < log²n ≈ 191 — hence probe5's
dominant-ratio 1.46 there; at σ ≤ 0.25 the ratio is already 1.007–1.03. ✓

## 4. Theorem F3 (small-eigenvalue product; PNT at every σ)

**Lemma F3.0.** Q_σ(0) = (−1)^m m_σ(n); hence the product of all m
nontrivial eigenvalues equals m_σ(n) (consistent with F1(a)).

*Proof.* As E3 Lemma R1, with weight j^{−σ}: Q_σ(0) = (−1)^m[1 + Σ_k(−1)^k
d_{nk}(σ)] and Σ_k(−1)^k d_{nk}(σ) = Σ_{2≤j≤n} j^{−σ} Σ_k(−1)^kT(j,k)
= Σ_{2≤j≤n} μ(j) j^{−σ} = m_σ(n) − 1 (E1 Lemma 1, i = 0, k-sum complete as
T(j,k) = 0 for k ≥ m). ∎

**Theorem F3.** Fix σ ∈ [0, 1−δ]. With Π_small := product of the m−2 small
eigenvalues (multiset, Theorem F2):

    Π_small = m_σ(n)/(s₊s₋)
            = −(1−σ)·m_σ(n)/n^{1−σ} · (1 + O((log n)² n^{−(1−σ)/2}))
            ≪ C_δ exp(−c₁√log n)  → 0   unconditionally.

Moreover, for each fixed σ ∈ [0, 1): **Π_small → 0 ⟺ M(n) = o(n) ⟺ PNT.**

*Proof.* The identity is F3.0 divided by s₊s₋ ≠ 0 (F2), and
1/(s₊s₋) = −(1/D)(1+O(·)) with D = n^{1−σ}(1−σ)^{−1}(1 + O(n^{σ−1}∨n^{−σ}));
the unconditional decay is F1(b). Equivalence: (⇒PNT direction) Π → 0 with
the identity gives m_σ(n) = o(n^{1−σ}); Abel back:
M(n) = m_σ(n)n^{σ} − σ∫₁ⁿ m_σ(t)t^{σ−1}dt, and splitting the integral at a
large constant T: given ε, choose T with |m_σ(t)| ≤ εt^{1−σ} for t ≥ T; then
|∫_T^n m_σ(t)σt^{σ−1}dt| ≤ εσ∫_T^n dt ≤ εσn. Hence M(n) = o(n), which is
equivalent to PNT (Landau). (⇐) PNT ⇒ M(x) = o(x) ⇒ m_σ(n) = o(n^{1−σ}) by
the same split as F1(b) with o in place of the exponential ⇒ Π → 0. ∎

[NUM-GUARD probe5: Π_small/(−(1−σ)m_σ/n^{1−σ}) = 1.0000 at display precision
(σ=0; probe4's exact-ratio run gives 1.0001), 1.002 (σ=0.25), 1.04 (σ=0.5)
at n = 10⁶; slow onset at σ = 0.75/0.9 exactly as the (log n)²n^{−(1−σ)/2}
error predicts.]

## 5. Theorem F4 (geometric mean; the σ = 1/2 kink)

**Theorem F4.** Fix σ ∈ [0, 1−δ] and set G_n := |Π_small|^{1/(m−2)}
(defined when m_σ(n) ≠ 0). Then, unconditionally,

    log₂ G_n = −(1−σ) + log|m_σ(n)|/log n + o(1),

the o(1) uniform over n with |m_σ(n)| ≥ exp(−o(log²n)) (near
zeros of m_σ the middle term degenerates; consequences (a)–(c) are
unaffected).

Consequences:
(a) Unconditionally G_n ≤ 1 − c₃/√log n (from F1(b)).
(b) Under RH: for σ ∈ (1/2, 1−δ], m_σ(n) → 1/ζ(σ) ≠ 0, so
    **G_n → 2^{−(1−σ)}**; for σ ∈ [0, 1/2), limsup log|m_σ(n)|/log n = 1/2−σ,
    so **limsup G_n = 2^{−1/2}** — the geometric-mean law has a kink at
    σ = 1/2.
(c) The lower half of (b) is unconditional: limsup_n log|m_σ(n)|/log n ≥
    1/2 − σ for every σ ∈ [0, 1/2) — by the E2.3 mechanism verbatim: if
    m_σ(x) ≪ x^{β} with β < 1/2 − σ then Abel gives an analytic continuation
    of 1/ζ(w) to Re w > σ + β, and the functional-equation reflection
    empties the nontrivial zero set, contradicting Fact Z. Hence
    **limsup G_n ≥ 2^{−1/2} unconditionally (σ < 1/2), and
    "limsup G_n = 2^{−1/2}" at level σ encodes zero-freeness right of
    σ + 1/2 − σ = 1/2** — an RH encoding, flagged as such (packaging, not
    leverage).

*Proof.* From F3, log|Π_small| = log|m_σ(n)| − log D + O(1) and
log D = (1−σ)log n + O_δ(1); divide by m−2 = log n/log 2 + O(1). (a): F1(b)
gives log|m_σ(n)| ≤ (1−σ)log n − c₁√log n + O_δ(1), so log₂G_n ≤
−c₁√log n/(log n·log 2^{-1}...) = −(c₁/log 2)/√log n + o(1/√log n). (b) The
convergence m_σ(n) → 1/ζ(σ) for σ > 1/2 under RH is the classical
Littlewood-type statement (partial sums of 1/ζ converge right of the
critical line under RH); the σ < 1/2 upper bound is the RH Perron estimate
|m_σ(n)| ≪ n^{1/2−σ+ε}. (c) is in the statement. ∎

[NUM-GUARD probe5: G at n = 10⁶: 0.625 (σ=0, vs 2^{−1/2} ≈ 0.707 slowly from
below — the e^{−c√log n} transient), 0.608 (σ=0.25), 0.631 (σ=0.5), 0.740
(σ=0.75, target 2^{−0.25} = 0.841), 0.649 (σ=0.9, target 0.933): direction
and ordering consistent; convergence is 1/√log n-slow, as (a) predicts.]

## 5.5 Proposition F5 (vertical-line encoding)

**Proposition F5.** Fix σ₀ ∈ (1/2, 1).
(a) If det H̄^{(σ₀)}ₙ = m_{σ₀}(n) converges as n → ∞, then ζ(s) ≠ 0 on the
half-plane Re s > σ₀, and the limit is 1/ζ(σ₀).
(b) Conversely, if ζ(s) ≠ 0 for Re s > σ₀, then m_σ(n) → 1/ζ(σ) for every
σ > σ₀ (classical: Perron plus the standard growth bounds for 1/ζ in a
zero-free half-plane; Littlewood-type, cf. Titchmarsh).
(c) Hence: det H̄^{(σ)}ₙ converges for every σ > 1/2 ⟺ RH; and at the single
level σ₀ = 0.9, convergence of the determinants is (by (a)) already
sufficient for "ζ ≠ 0 on Re s > 0.9".

*Proof of (a).* A Dirichlet series convergent at a point s₀ converges
locally uniformly on Re s > Re s₀ and is analytic there (classical). So
F(s) := Σ μ(k)k^{−s} is analytic on Re s > σ₀ and agrees with 1/ζ(s) on
Re s > 1. Then ζ(s)F(s) is analytic on {Re s > σ₀} \ {1} and equals 1 on
Re s > 1, hence ≡ 1 on the connected punctured half-plane (identity theorem;
the point s = 1 is removable since the product is 1 in a punctured
neighborhood). A zero of ζ with Re > σ₀ would force ζF = 0 ≠ 1 there. The
limit value is F(σ₀) = 1/ζ(σ₀) (the boundary value at s = σ₀ itself via
Abel's theorem for Dirichlet series — convergence at σ₀ gives continuity of
F on [σ₀, ∞) along the real axis — together with ζ(σ₀) ≠ 0, ζ real and
nonvanishing on (1/2, 1)). ∎ [Same punctured-domain pattern as
Theorem E2.3.]

**Scope and caveats (binding).**
1. This is an ENCODING of the classical abscissa-of-convergence criterion in
   determinant language — packaging, not leverage. It
   assigns to each vertical line Re s = σ₀ a concrete matrix-analytic
   equivalent, nothing more.
2. The λ_min version is CONJECTURAL only: under Conjecture F6, λ_min
   convergence to λ_c(σ₀) sits in the same regime, but no implication
   "λ_min converges ⟹ zero-free" is claimed — the minimal eigenvalue is a
   single root of Φₙ and its stability does not obviously force coefficient
   convergence. Proving λ_min → λ_c(0.9) unconditionally would be
   quasi-RH-grade and is not pursued here.
3. Numerical caveat: probe5's numerical stability of
   m_{0.9}(n) at n ≤ 10⁶ is structurally incapable of supporting (a)'s
   hypothesis: a zero ρ = β + iγ with β > 0.9 perturbs m_{0.9}(n) by
   ≍ n^{β−0.9}/|ρ ζ′(ρ)|, and since RH is verified to height ≈ 3·10¹², any
   hypothetical violation has astronomical γ, hence a contribution invisible
   until n ≳ γ^{1/(β−0.9)}. The numerics illustrate the encoding; they can
   never certify it.

## 6. Conjectures (the limit law; recorded, not claimed)

Let z := 1/ζ(σ). Under RH, M_i^{(σ)}(n) → z^i for each fixed i (σ > 1/2),
and the eigencondition Φₙ^{(σ)}(λ) = λ − 1 − Σ_{i≥0} λ^i (M^{(σ)}_{i+1}(n) −
M^{(σ)}_i(n)) (E1 Lemma-2 form, weight j^{−σ}) converges coefficientwise to

    Φ_∞^{(σ)}(λ) = λ − 1 − (z−1)/(1 − λz),

whose zeros solve the **palindromic quadratic z λ² − (1+z) λ + z = 0**
(roots in reciprocal pairs; discriminant (1+3z)(1−z)).

- **Conjecture F6.** For σ ∈ (σ*, 1−δ], σ* := ζ^{−1}(−3) = 0.718814…, the
  smallest-modulus eigenvalue of H̄^{(σ)}ₙ converges to the inside root
  λ_c(σ) = [(1+z) − √((1+3z)(1−z))]/(2z) ∈ (−1, 0).
  [probe5: σ = 0.9: λ_min = 0.1218, 0.1208, 0.1199 at n = 10⁴,10⁵,10⁶ vs
  λ_c = −0.120340; σ = 0.75 (near threshold): not yet converged at 10⁶.]
- **Conjecture F7.** For σ ∈ (1/2, σ*): the limit quadratic's roots are
  complex, of modulus exactly 1 (reciprocal pair on the unit circle);
  correspondingly no eigenvalue of H̄^{(σ)}ₙ remains in any fixed compact
  subset of the open unit disk as n → ∞.
- **Named obstruction (why these are not theorems here):** uniform-in-i
  control of M_i^{(σ)}(n) for i up to m. The σ = 1 trivial bound
  (2e^γ log n)^i of E1 Lemma 3 is the σ = 1 magic; for σ < 1 the trivial
  bound is exp(O(i·n^{1−σ}/log n)), and even RH-conditional Perron gives
  i-th-power growth on vertical lines that we could not tame
  at radius Θ(1). This is exactly the obstruction whose absence made E1
  provable — the family shows σ = 1 is the unique provable point of the
  det-scale phenomenon.
- Correction record: an earlier derivation of the limit quadratic
  (λ² − ζλ + (1−ζ) = 0) was WRONG (M₀ bookkeeping); the palindromic form
  above is the correct one and is what matches probe5 at σ = 0.9.

**A-point obstruction (downgrades F6/F7 as stated).** The finite-n eigencondition has the resolvent form
Φₙ(λ) = λ − 1 − Sₙ(λ), where Sₙ(λ) := Σ_{2≤j≤n} j^{−σ}·[(ζ−1)/(λ−ζ)](j) is
the j^{−σ}-weighted partial sum of the Dirichlet coefficients of
F_λ(s) := (ζ(s)−1)/(λ − ζ(s)). The singularities of F_λ are the λ-points of
ζ (solutions of ζ(s) = λ). By Voronin universality (unconditional), for
every λ ∉ {0, 1} there are λ-points with real part arbitrarily close to 1;
hence the abscissa of convergence of F_λ equals 1, and **Sₙ(λ) diverges as
n → ∞ for every fixed λ ∉ {0, 1} and every σ < 1 — unconditionally**.
(λ = 1 is the second exceptional point: F₁ = (ζ−1)/(1−ζ) ≡ −1 is
constant, Sₙ(1) ≡ 0 — this is the trivial-eigenvalue point, where the raw
form Σ_k d_nk(λ−1)^{−k} has its pole.) The pointwise limit function Φ_∞
motivating F6/F7 therefore does not exist off λ ∈ {0, 1}: the
coefficientwise limit M_i → z^i does not commute with the sum.
Consequences:
(i) probe5's σ = 0.9 agreement with λ_c is presumptively PRE-ASYMPTOTIC —
    the λ_c-points of ζ with Re s > 0.9 are large-deviation events whose
    Bohr–Jessen density is doubly-exponentially suppressed as Re s → 1, so
    the lowest ones sit at astronomical height, invisible at n ≤ 10⁶
    (invisible to any finite numerical scan).
(ii) the σ = 0.75 non-convergence is re-attributed: a-point forest in
    addition to near-threshold slowness.
(iii) any surviving version of F6/F7 must be of weaker type — convergence
    along logarithmic density one, or limsup/liminf statements — and a proof
    would go through Bohr–Jessen value-distribution theory: an
    explicit-formula analogue over λ-points, Σ_a n^{ρ_a−σ}/(ρ_a ζ′(ρ_a)),
    asking whether the oscillation at the root averages out. Deep water;
    recorded, NOT a target of this paper.
(iv) Coherence check that strengthens the proved results: λ = 0 is the
    unique NON-TRIVIAL good point (λ = 1 is trivially good, F₁ ≡ −1, the
    trivial eigenvalue) — F₀ = 1/ζ − 1 has σ_c = sup Re(zeros of ζ) (= 1/2
    under RH). Every theorem of this paper lives there: E1's Rouché disk
    shrinks onto λ = 0, and all determinant/product results (E3, F1–F5) are
    λ = 0 evaluations. The provable/unprovable boundary of the method is
    exactly the λ = 0 point of the resolvent F_λ.

Thresholds of the family (for the record): σ = 1 — the phase transition
(det → 0; E1's det-scale eigenvalue; unconditional, PNT-strength);
σ = 1/2 — the geometric-mean kink and all RH-encodings (critical line);
σ* = ζ^{−1}(−3) ≈ 0.7188 — the real/complex transition of the RH-conditional
limit quadratic. σ* is NOT 1/√2 = 0.70711 (ζ(1/√2) = −2.8587 ≠ −3); the
number 1/√2 does occur in the family, but as the geometric-mean VALUE
2^{−1/2} of (b)/(c) above, not as a σ-threshold.

## 7. What is used from where

| Ingredient | Source | Status |
|---|---|---|
| char. poly + d_nk(σ) identification | paper Thm 9 + Thm 12 proof (f = f_σ) | quoted (G1; same scope as E1-F1) |
| det = Σ g_σ | paper Lemma 7 | quoted (G2) |
| Dirichlet inverse μf (F1a) | this note (one line) | proved |
| M(x) ≪ x e^{−c√log x} | classical (CL′) | cited |
| m_σ bound (F1b) | this note (Abel + split) | proved |
| Rankin bound (F2.0) | this note | proved |
| dominant pair (F2) | this note (3 Rouché circles) | proved; probe5 |
| Q_σ(0) = ±m_σ (F3.0) | this note (E1 Lemma 1) | proved |
| product + PNT ⟺ (F3) | this note + Landau equivalence | proved; probe5 |
| geometric mean + kink (F4) | this note (+ Littlewood/RH statements cited; (c) via E2.3 mechanism) | proved as stated; probe5 |
| limit law (F6/F7) | conjectures + probe5 | OPEN; obstruction named |
