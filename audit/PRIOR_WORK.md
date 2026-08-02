# Prior work and claim boundary

**Gate:** P1 — PASS for the local release candidate

**Coverage date:** August 2, 2026

This is a bounded comparison, not a proof of global novelty. It consolidates
the primary-source and citation-forward review already recorded in
[audit/ledger.md](ledger.md), especially E10 and E12, and a targeted update
search on August 2, 2026. Sources that were not obtained or checked are not
counted as negative evidence.

## Principal contribution and its ancestry

The principal result settles the two conjectures in Kline (2020): the
smallest-modulus eigenvalue is asymptotic to the determinant for both
row-modified harmonic divisor matrices, while the proposed eigenvector
estimate is false and has a proved two-term replacement.

The larger paper adds results for the Redheffer-to-harmonic interpolation,
extreme singular values and vectors, fixed Dirichlet-character weights, and a
Liouville-twist obstruction. These contributions use known matrix classes and
standard analytic inputs; they are not presented as a wholly new framework.

## Closest mechanisms and dispositions

| Present component | Closest prior work | Disposition |
|---|---|---|
| Sparse divisor matrices and bordered determinant identity | Kline (2020); Cardon (2010); Camargo (2021) | Matrix class and determinant framework are known. |
| Redheffer characteristic polynomial and dominant eigenvalues | Barrett–Forcade–Pollington (1988); Barrett–Jarvis (1992) | Quoted inputs; the small-eigenvalue product result is the present deduction. |
| Multiplicative-Toeplitz/divisor-matrix singular values and norm bounds | Hilberdink (2009, 2015, 2017); Hilberdink–Pushnitski (2023) | Section-norm and unmodified-matrix theory are prior work. The row modification and stated extreme-pair formulas are the present scope. |
| Largest singular vector of the ordinary Redheffer matrix | Clément–Steinerberger (2025) | Different unweighted matrix and different vector approximation. |
| Character-weighted Dirichlet/Redheffer matrices and determinants | Cardon (2010); Camargo (2021); a public 2016 character-Redheffer example | The character twist, matrix class, and determinant are not novelty-bearing. |
| Fixed-character smallest singular value, extreme singular vectors, and normalized condition-number constant | No matching combined result found in the corpus recorded in E10 | Source-negative within the bounded corpus; universal priority remains unresolved. |
| Matrix encodings of `L`-values and class-number data | Dirichlet's class-number formula; Molteni (2004); Guo (2022) | The broad interpretation is known. Only the specific condition-number route is source-negative in the recorded corpus. |
| Twist invariance of divisor matrices | Vertical-limit theory; Hilberdink (2017) | Classical/known and explicitly disclaimed. |
| Liouville specialization, finite-dimensional sign-blindness, reciprocity, and surviving all-ones-row channel | No exact prior statement located in the E12 corpus | The mechanism's ingredients are classical; the stated obstruction is not promoted to a global novelty claim. |

Full bibliographic metadata and claim-by-claim findings appear in
[audit/ledger.md](ledger.md) and the paper bibliography.

## Supply-first assessment of the character family

```text
T (target, frozen) : all-ones-row divisor matrices with a proved fixed-character
                     extreme-SVD and condition-number law
Supply {S_p}       : Legendre characters chi_p for every odd prime p
                     [strong] (classical/cited)
Transformation F   : chi -> Abar(chi(k)/k)_n for every n (proved definition)
Transfer theorem   : fixed nonprincipal chi implies C1--C6 (proved in the paper)
Parameter map      : p -> conductor p, B_chi_p, K_chi_p, and L(1,chi_p)
Equivalence        : naturally indexed matrices are distinct by their first zero;
                     distinct singular spectra are not proved
```

| Yield | Finding |
|---|---|
| Realization | Infinite: every odd prime supplies a character and a matrix family over all `n`. |
| Equivalence | Infinite as naturally indexed arithmetic matrices; spectral inequivalence is open. |
| Novelty | The combined C3–C6 theorem is source-negative only within the audited corpus. |
| Order | No new matrix dimensions; all matrices are `n × n`. |

The supply grade is **strong**. The value is a uniform spectral transfer, not a
new-order construction.

## Search limits and residual risks

- The detailed search corpus and queries are recorded in E10. It covered
  Cardon and Camargo citation trails, Redheffer and multiplicative-Toeplitz SVD
  work, character matrices, `L(1,chi)`/class-number matrices, and indexed
  literature through July 25, 2026; a targeted query update was run on August
  2, 2026.
- Books, theses, non-indexed or non-English literature, unpublished work, and
  terminology outside the searched graph may contain an earlier equivalent.
- Vaughan's detailed results on individual Redheffer eigenvalues are credited
  but are not used to support a theorem in this release.
- No “first,” universal novelty, or priority claim is authorized.

## P1 disposition

**PASS for the local release candidate.** The final README, abstract,
introduction, source-status table, citation metadata, and admission record were
checked against this boundary. The closest known mechanisms and parameter
families are compared, known components are disclaimed, and novelty is bounded to
the recorded corpus. The live GitHub description remains an A1/public-metadata
item because it still uses broader promotional language.
