# E3 — The classical Redheffer matrix: the small-eigenvalue product

Companion to E1/E2. Numerical guard:
`code/out/probe4.txt` (all findings below tagged). Scope: the *product* statement is in scope; asymptotics of the
*individual* minimal eigenvalue of Rₙ are explicitly OUT OF SCOPE
(Vaughan-hard; probe4 shows Θ(1) erratic behavior — see Remark 3).

## 0. Setup and quoted facts

Rₙ := Ā(**1**)ₙ — the n×n matrix with R(i,j) = 1 if j | i, plus first row
all ones. (Observation, ours not the paper's: by inspection of the
definitions, R(i,j) = A_cl(j,i), where A_cl is the classical Redheffer
matrix — A_cl(i,j) = 1 iff j = 1 or i | j — so Rₙ is its transpose and has
the same spectrum.)
m := ⌊log₂ n⌋ + 1 as before. T(j,k), μ^{*i} as in E1 §0.

**Fact R1 (paper, Thm 8, quoting Barrett–Forcade–Pollington and
Barrett–Jarvis).** The characteristic polynomial of Rₙ is
pₙ(s) = (s−1)ⁿ − Σ_{k=1}^{m−1} c_{nk}(s−1)^{n−k−1}, where c_{nk} is the
number of k-lists (paper Thm 8, part 2 — verbatim). Derived restatement
(ours): regrouping the k-lists [1, i₁, …, i_k] by their top element j = i_k
— the chains with top j correspond bijectively to the ordered
factorizations of j into k factors ≥ 2, via consecutive ratios, exactly as
in Lemma 6's proof — gives c_{nk} = Σ_{2≤j≤n} T(j,k). Consequently
pₙ(s) = (s−1)^{n−m} Q_R(s) with
Q_R(s) := (s−1)^m − Σ_{k=1}^{m−1} c_{nk}(s−1)^{m−k−1},
and the eigenvalues of Rₙ are 1 (with multiplicity ≥ n−m) together with the
multiset of the m roots of Q_R ("the nontrivial eigenvalues").

**Fact R2 (Barrett–Jarvis; paper's display (5)).** The two dominant
eigenvalues s₊, s₋ of Rₙ satisfy
s± = ±√n + ½ log n + γ − ½ + O(log²n / √n).
[Verified verbatim against display (5) of the source paper (PDF p. 3,
journal p. 411). The quoted display does
not assert realness of s± and none is needed below (Lemma R2 works for
complex error terms); s₊ is real anyway by Perron–Frobenius, Rₙ being
nonnegative. The proof below uses only s± = ±√n + aₙ + O(log²n/√n) with
aₙ = O(log n).]

**Definition.** The *small eigenvalues* of Rₙ are the m − 2 elements of the
root multiset of Q_R other than s₊, s₋ (for n ≥ n₀ so that |s±| > 2 and
s± are indeed roots of Q_R, being eigenvalues ≠ 1).

## 1. Lemma R1 (determinant through the kernel identity)

**Lemma R1.** Q_R(0) = (−1)^m M(n), where M(n) = Σ_{k≤n} μ(k). Hence the
product of the m nontrivial eigenvalues (with multiplicity) equals M(n),
and det Rₙ = M(n) (Redheffer's theorem, re-derived).

*Proof.* Q_R(0) = (−1)^m − Σ_{k=1}^{m−1} c_{nk}(−1)^{m−k−1}
= (−1)^m [1 + Σ_k (−1)^k c_{nk}]. By E1 Lemma 1 with i = 0 (per fixed j,
then summed over 2 ≤ j ≤ n with weight 1, the k-sum being complete since
T(j,k) = 0 for k ≥ m):
Σ_k (−1)^k c_{nk} = Σ_{2≤j≤n} Σ_k (−1)^k T(j,k) = Σ_{2≤j≤n} μ(j) = M(n) − 1.
So Q_R(0) = (−1)^m M(n). The root product is (−1)^m Q_R(0) = M(n), and
det Rₙ = 1^{n−m} · M(n). ∎
[NUM-GUARD probe4: internal identity Π_small · s₊s₋ = M(n) holds across the
grid; M(10⁶) = 212, the classical value.]

**Remark (exact multiplicity).** Q_R(1) = −c_{n,m−1} ≠ 0
(the k = m−1 term is the only one with exponent 0, and c_{n,m−1} ≥
T(2^{m−1}, m−1) = 1 since 2^{m−1} ≤ n). So 1 is not a root of Q_R, and the
eigenvalue 1 of Rₙ has multiplicity exactly n − m. This also explains the
numerically "scattered" unit-eigenvalue cluster seen in dense computations:
the eigenvalue is defective (non-normal matrix), not multiplicity-deficient.

## 2. Lemma R2 (dominant product)

**Lemma R2.** s₊ s₋ = −n + O(log² n) = −n (1 + O(log²n / n)).

*Proof.* Write s± = ±√n + aₙ + δ± with aₙ = O(log n) and
|δ±| ≤ C log²n/√n (Fact R2). Then
s₊s₋ = (√n + aₙ + δ₊)(−√n + aₙ + δ₋)
     = −n + √n(δ₋ − δ₊) + (aₙ + δ₊)(aₙ + δ₋)
     = −n + O(log² n). ∎
[NUM-GUARD probe4: at n = 10⁶, s₊s₋ = −999909.9, deviation 90.1 vs
log²n ≈ 190.7.]

## 3. Theorem E3 (the product of the small eigenvalues)

**Theorem E3.** For n ≥ n₀, the product of the m−2 small eigenvalues of Rₙ
(with multiplicity) satisfies

    Π λᵢ = M(n) / (s₊ s₋) = − (M(n)/n) · (1 + O(log²n / n)).

*Proof.* Lemma R1 gives Π over all m nontrivial eigenvalues = M(n); divide
by s₊s₋ (nonzero for n ≥ n₀ by Lemma R2) and apply Lemma R2:
1/(s₊s₋) = −(1/n)(1 + O(log²n/n)). ∎
[NUM-GUARD probe4: Π_small / (−M(n)/n) = 1.0223, 1.0099, 1.0039, 1.0016,
1.0006, 1.0002, 1.0001 at n = 10³, 3·10³, 10⁴, 3·10⁴, 10⁵, 3·10⁵, 10⁶ —
converging at the predicted rate.]

**Corollary 1 (PNT at spectral scale).** The following are equivalent:
(i) Π_{small} λᵢ → 0; (ii) M(n) = o(n); (iii) the prime number theorem.
Quantitatively (classical M(n) ≪ n·exp(−c√log n)):
|Π λᵢ| ≪ exp(−c√log n).

**Corollary 2 (one eigenvalue must be small-ish).** At least one small
eigenvalue has modulus ≤ |M(n)/n|^{1/(m−2)}(1+o(1)) ≤ 1 − c′/√log n
unconditionally; under RH the bound is 2^{−1/2} + o(1).
*Proof.* min|λᵢ| ≤ |Π|^{1/(m−2)}, m−2 ≤ log₂ n; with
|M(n)/n| ≤ exp(−c√log n): exp(−c√log n / log₂ n) = exp(−c log 2/√log n)
= 1 − c′/√log n + O(1/log n). Under RH, |M(n)/n| ≤ n^{−1/2+ε} gives
(n^{−1/2+ε})^{1/log₂ n} = 2^{−1/2+ε'} (note n^{1/log₂ n} = 2 exactly).
(If M(n) = 0 the statement is trivial: the product vanishes, so some small
eigenvalue is 0.) ∎

**Remark 1 (why Rₙ has no E1-type theorem).** The E1 machinery applies
verbatim to Rₙ and yields the eigencondition
λ = M(n) + Σ_{i≥1} λⁱ (S_{i+1}(n) − S_i(n)), S_i(n) := Σ_{j≤n} μ^{*i}(j) —
the *unweighted* analogue of E1's M_i(n). Since S₁(n) = M(n) does not tend
to 0 (it oscillates at √n scale), there is no near-zero eigenvalue at
determinant scale, and no Rouché localization at the origin is possible.
The harmonic weight f = h is exactly what converts the unweighted sums into
the convergent m(n), M₂(n) — this is the structural reason the minimal-
eigenvalue theorem exists for H̄ₙ, H̃ₙ but not for Rₙ.

**Remark 2 (sharpness of the comparison).** The exact identity is
Π_small = M(n)/(s₊s₋); all error in Theorem E3 comes from Lemma R2, i.e.
from the dominant eigenvalues, not from the small ones.

**Remark 3 (out of scope: individual small eigenvalues).** Empirically
(probe4, n ≤ 10⁶) the minimal-modulus eigenvalue of Rₙ is Θ(1) and erratic
(moduli 0.07–0.28 across the grid, no decay, no c/log n law). Known results
are upper bounds: Vaughan [paper refs 16, 17] made a detailed study of the
small eigenvalues — reported bounds include ≪ (log n)^{2/5} unconditionally
and ≪ log log n under RH, with nontrivial eigenvalues approaching 1 (these
specific bounds are cited from secondary accounts and are to be verified
against Vaughan's primary papers before submission); Cardon
disproved a naive modulus conjecture (anchored in the source paper's own §5
text). Individual asymptotics remain open and are not pursued here.

## 4. What is used from where

| Ingredient | Source | Status |
|---|---|---|
| char. poly of Rₙ, c_{nk} = Σ T(j,k) | paper Thm 8 (Barrett et al.) | quoted (R1) |
| dominant eigenvalues s± | Barrett–Jarvis (paper's (5)) | quoted (R2) |
| kernel identity i = 0 | E1 Lemma 1 | proved (E1) |
| Q_R(0) = ±M(n), det = M(n) | this note (Lemma R1) | proved; probe4 |
| s₊s₋ = −n + O(log²n) | this note (Lemma R2) | proved; probe4 |
| product theorem + corollaries | this note | proved; probe4 |
| Vaughan bounds (Remark 3 only) | Vaughan I/II (paper refs [16,17]) | cited, not used in proofs |
