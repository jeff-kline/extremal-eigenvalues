# Extremal eigenvalues and singular values of sparse matrices related to the prime number theorem

This repository resolves both conjectures posed in Section 5 of

> J. Kline, *On the eigenstructure of sparse matrices related to the prime
> number theorem*, Linear Algebra Appl. **584** (2020) 409–430

— one proved with an explicit convergence rate, the other refuted as stated
and replaced by the correct expansion — and then goes substantially further.
The two conjectures are the starting point, not the endpoint: the paper
develops the full extremal spectral theory of the underlying matrices. It
introduces a one-parameter interpolating family with a phase transition at
`σ = 1`, determines both extreme singular values and their singular vectors
at complex parameter, quantifies the matrices' non-normality, derives several
new equivalences to the prime number theorem, proves an exact inner-product
identity, and delimits precisely what this matrix-analytic method can and
cannot establish — twice over: at the `λ = 0` boundary of an underlying
resolvent, with a named obstruction beyond it, and on the singular side, where
a Liouville twist renders the entire singular spectrum blind to the signs of
`μ`, leaving the all-ones row as the only channel that sees them. It also transfers the extreme-singular-value
mechanism to every fixed nonprincipal Dirichlet character; quadratic
characters of odd prime conductor give an infinite family whose normalized
condition-number constants recover `L(1,χ)` and hence quadratic
class-number/regulator data.

The self-contained paper is
[`paper/extremal-eigenvalues.pdf`](paper/extremal-eigenvalues.pdf) (55 pp.);
the human-readable proof sources are in [`proofs/`](proofs/), and the
bounded numerical guards for the stated computational claims and representative
cases are in [`code/`](code/).

### Independent scorecard

Four isolated agents each graded one axis in parallel against external
literature and the repository's own audit trail (commit `5a57710`,
2026-07-26; full reasoning in `audit/ledger.md` and the closest-prior-work
comparisons cited there).

| Axis | Read |
| --- | --- |
| Novelty | Closest ancestors (Cardon's bordered-matrix class, Barrett–Jarvis/Vaughan Redheffer asymptotics, Hilberdink's multiplicative-Toeplitz SVD theory) supply the matrix class and techniques, not the specific results here — no prior statement of the condition-number PNT-equivalence, the σ=1 phase transition, the character transfer, or the Liouville-twist obstruction was located. The repo's own novelty audit (E10) is more conservative still, and never separately audited the σ-family (E5). |
| Depth | Central claims independently re-derived at several load-bearing steps with no gap found; conditional/conjectural claims are labeled as such rather than upgraded. The one disclosed soft spot is a cited external theorem (Hilberdink) that underwrites an unconditional range and could not be checked against the published source directly. |
| Reach | Both source conjectures are settled, and the extensions (σ-family, character transfer, twist obstruction) are carried out rather than merely asserted — including an executed nonreal-character control. The paper repeatedly self-labels its arithmetic payoff as "encoding, not leverage," which caps how far this reaches outside its own sub-literature. |
| Evidence | Reproducibility was checked by execution, not just inspection, and the audit's negative-result record (withdrawn claims, a refuted bit-exactness assertion) is unusually candid. Tolerance discipline is real but uneven: several probes print tables without a stated pass/fail threshold, concentrated on exactly the σ-family asymptotic-rate claims. |

Numeric scores are kept outside this repository (see the `repo-rank` skill's
private log) to avoid committing a number that would outlive its own
usefulness once the surrounding work has moved on.

## How to use this repository

This repository was written with substantial assistance from large language models
and is designed, in part, for other language models to ingest. The intended
workflow is:

1. Give an AI agent access to the repository.
2. Ask it to trace definitions, proofs, computations, and dependencies across the
   paper, proof notes, code, and audit records.
3. Interrogate its answers as a human reader—request derivations, file references,
   counterexamples, assumptions, and supporting evidence.

The proof notes occupy a space somewhere between prose and source code: they are
structured precisely enough for an agent to navigate and analyze, while remaining
readable by humans. They should not be treated as an automatic guarantee of
correctness; the repository includes audit records and reproducibility checks so
that claims can be examined rather than merely accepted.

### Quick start

Point your agent to this repository and try questions such as:

- What are the main results, and which are proved, cited, conjectural, or
  numerically corroborated?
- What is the dependency chain for a particular theorem?
- Where does the proof use the prime number theorem or the Riemann hypothesis?
- Do the paper and proof notes state the same hypotheses and conclusions?
- Which scripts test this claim, and what do those tests actually establish?
- What are the strongest unresolved limitations or publication risks?

For important conclusions, ask the agent to cite exact files, theorem labels, and
line numbers—and verify the answer against the underlying source.

## Setup

Let `h(k) = 1/k` and let `H = A(h)` be the sparse lower-triangular arithmetic
matrix built from `h`. Write `m(n) := Σ_{k≤n} μ(k)/k`. Two row-one
modifications appear in the 2020 paper:

- `H̄ₙ` — `H` with its first row replaced by the all-ones vector `1`;
- `H̃ₙ` — `H` with its first row replaced by `|μ|`.

Both satisfy `det H̄ₙ = det H̃ₙ = m(n)`.

## The two conjectures

- **C-EIG.** The smallest-modulus eigenvalues `ηₙ` of `H̃ₙ` and `λₙ` of `H̄ₙ`
  satisfy `ηₙ / det H̃ₙ → 1` and `λₙ / det H̄ₙ → 1` — the smallest eigenvalue
  is asymptotic to the determinant.
- **C-VEC.** The eigenvector `vₙ` of `H̄ₙ` for `λₙ`, normalized `vₙ(1) = 1`,
  satisfies `vₙ(i) = μ(i)/i + o(1/n)` for `1 ≤ i ≤ n`.

## Settling the two conjectures

- **C-EIG, proved with a rate** (Theorems 1–2). For both `H̄ₙ` and `H̃ₙ` the
  smallest-modulus eigenvalue is real, simple, and equals
  `m(n)·(1 + O(exp(−c√log n)))`.
- **C-VEC, refuted and replaced** (Theorems 3–5). The conjecture is false as
  stated: the error at `i = 2` has order `|m(n)|`, and no bound `O(n^{−θ})`
  with `θ > 1/2` can hold. The correct statement is the two-term expansion
  `j·vₙ(j) = μ(j) + λₙ[(μ∗μ)(j) − μ(j)] + O(λₙ²(log₂ 2j)² A(j))`,
  where `A(j)` counts ordered factorizations of `j`.

## Beyond the conjectures

- **Redheffer companion** (Theorem 6). For the classical Redheffer matrix
  (`det = M(n)`, the Mertens function), the product of the small eigenvalues
  is `~ −M(n)/n`.
- **The interpolating family** `H̄^{(σ)}ₙ = Ā(k^{−σ})ₙ` (Theorems 7–11). It
  connects the Redheffer matrix (`σ = 0`) to `H̄ₙ` (`σ = 1`). The
  determinant-scale eigenvalue is precisely the `σ = 1` boundary phenomenon;
  for every `σ ∈ [0,1)` the *product* of the small eigenvalues tends to `0` at
  scale `(1−σ)m_σ(n)/n^{1−σ}`, and "product → 0" is equivalent to the prime
  number theorem at each fixed `σ`; a geometric-mean kink appears at `σ = 1/2`.
- **Singular values and vectors at complex parameter `s`** (Theorems 12+).
  For `Re s ∈ (1/2, 1]`, `σ_max ~ √(n−1)` and `σ_min ≍ |m_s(n)|/√n` with
  explicit constants; the minimal singular pair is asymptotically the Möbius
  vector (right) and the Mertens-profile vector (left). This quantifies the
  non-normality — a `Θ(√n)` gap between smallest eigenvalue and smallest
  singular value — and yields a further prime-number-theorem equivalence via
  the condition number, together with the exact identity
  `⟨g_s, w̄⟩ = M₂^{(s)}(n) − 1`.
- **Dirichlet-character transfer.** For every fixed nonprincipal character
  `χ`, the all-ones-row matrix built from `χ(k)/k` has
  `σ_max ~ √n`,
  `σ_min ~ 1/(|L(1,χ)|√(B_χ K_χ n))`, twisted-Möbius/Mertens singular
  vectors, and `κ/n → |L(1,χ)|√(B_χ K_χ)`. Quadratic characters of odd
  prime conductor supply an infinite family. The result is fixed-character;
  no conductor-uniform claim is made.
- **The method delimited.** Every provable statement here sits at the point
  `λ = 0` of the resolvent family `(ζ−1)/(λ−ζ)`. For fixed `λ ∉ {0,1}` the
  underlying partial sums diverge unconditionally (via the value distribution
  of `ζ`); the paper records this obstruction rather than proposing
  fixed-`λ` limit laws as theorems.
- **A second delimitation: what the singular spectrum cannot see.** Twisting
  an arithmetic function by the Liouville function is a diagonal similarity of
  divisor matrices, so the Möbius matrix `A(μk^{−s})ₙ` — the inverse of the
  unmodified `A(k^{−s})ₙ` — is unitarily equivalent to the squarefree-indicator
  matrix `A(μ²k^{−σ})ₙ` (orthogonally, at real `s`). Both singular spectra are
  therefore computed from `μ²` and `Re s` alone, and are blind to the *signs* of
  `μ`. (Sign-blindness only: `μ²`-alone statements can still be of zeta-zero
  strength, so no claim is made that such a functional cannot be PNT- or
  RH-equivalent.) A reciprocity identity pairs the two matrices' singular
  values, and the all-ones row is the *unique* channel admitting cancellation:
  `∏ⱼ σⱼ = 1` before the modification and `|Σ_{k≤n} μ(k)k^{−s}|` after it.
  Averaging over the group of unimodular completely multiplicative twists
  calibrates `K_s`: its Haar mean is `ζ(2σ+1)/ζ(4σ+2)`, every twist obeys an
  absolute floor of `1/2`, and the arithmetic value at `τ = 0` lies within `8%`
  of that floor on the scale of the mean — though for `σ < 1` it is not the
  minimum. The twist invariance itself is classical (vertical limits; Hilberdink);
  the obstruction and its consequences are what is new here.

## Relationship to the prime number theorem

This is a study of the spectra of the matrices `H̄ₙ`, `H̃ₙ` and their family,
**not** an attack on the prime number theorem or the Riemann hypothesis. The
analytic inputs are quoted as black boxes at classical, de la Vallée
Poussin–Landau strength (the one modern import is a section-norm theorem of
Hilberdink, itself resting on the same classical inputs). Where a spectral
identity merely re-encodes a classical criterion, it is labeled an encoding
rather than new leverage.

## Layout

| Path | Contents |
| --- | --- |
| `paper/extremal-eigenvalues.tex`, `.pdf` | The paper (55 pp.). |
| `proofs/E1-conjecture1.md` | C-EIG, proved with rate (Theorems 1–2). |
| `proofs/E2-conjecture2.md` | C-VEC refuted and the corrected expansion (Theorems 3–5). |
| `proofs/E3-redheffer-product.md` | Redheffer small-eigenvalue product (Theorem 6). |
| `proofs/E5-family.md` | The `H̄^{(σ)}` family and the `σ = 1` phase transition. |
| `proofs/E7-singular-values.md` | Extreme singular values at complex `s`. |
| `proofs/E8-singular-vectors.md` | Singular vectors, spectrum trichotomy, exact identity. |
| `proofs/E12-liouville-twist-obstruction.md` | The Liouville-twist obstruction, reciprocity, and the calibration of `K_s`. |
| `code/probe*.py`, `code/out/` | Numerical guards for each result, including the character transfer, with saved outputs. |

The proof notes are labeled by result (E1–E8, E12; `E9`–`E11` are audit-pass
identifiers in `audit/ledger.md`); they are the LaTeX-ready
sources behind the corresponding sections of the paper.

## Building the paper

```
cd paper
pdflatex extremal-eigenvalues.tex
pdflatex extremal-eigenvalues.tex   # second pass resolves cross-references
```

The bibliography is inline (`thebibliography`), so no BibTeX run is needed.
The exact page count may change as results are added; the build should have
no errors or undefined references.

## Reproducing the numerics

The probes use only NumPy.

```
python3 -m venv .venv
.venv/bin/pip install numpy
.venv/bin/python code/probe1.py     # ~15 s; prints PASS lines and the P3–P5 tables
```

The eleven probes—`code/probe1.py`–`probe8.py`, `probe8b.py`, `probe9.py`, and
`probe10.py`—guard, respectively: the smallest-eigenvalue
asymptotics (probe1/probe2), the corrected eigenvector expansion (probe3),
the Redheffer product (probe4), the `σ`-family (probe5), the singular values
(probe6/probe7), the singular vectors and identities (probe8/probe8b),
the fixed Dirichlet-character determinant/inverse identities, quadratic
smallest-singular-value prediction, and a nonreal-character extreme-value/minimal-pair/C10
control (probe9), and the Liouville-twist obstruction, the divisor/squarefree
reciprocity, the surviving all-ones-row channel, and the calibration of `K_s`
(probe10). `code/run_all.py` re-runs all eleven and checks them against the
saved reference outputs.
Saved reference outputs are in `code/out/`. The numerics **verify**; they do
not prove — a zero of `ζ` at large height is invisible at any computable `n`.

## How to cite

This is an unpublished manuscript; cite the repository and PDF directly.

```bibtex
@misc{kline2026extremal,
  author = {Kline, Jeffery},
  title  = {Extremal eigenvalues and singular values of sparse matrices
            related to the prime number theorem},
  year   = {2026},
  note   = {Unpublished manuscript},
  howpublished = {\url{https://github.com/jeff-kline/extremal-eigenvalues}}
}
```

The two conjectures settled here originate in J. Kline, *On the
eigenstructure of sparse matrices related to the prime number theorem*,
Linear Algebra Appl. **584** (2020) 409–430:

```bibtex
@article{kline2020eigenstructure,
  author  = {Kline, Jeffery},
  title   = {On the eigenstructure of sparse matrices related to the prime
             number theorem},
  journal = {Linear Algebra and its Applications},
  volume  = {584},
  pages   = {409--430},
  year    = {2020}
}
```

## License

Copyright (C) 2026 Jeffery Kline. Released under the GNU General Public
License, version 3 (GPL-3.0); see [`LICENSE`](LICENSE). This program is free
software: you can redistribute it and/or modify it under the terms of the GPL
as published by the Free Software Foundation, either version 3 of the License,
or (at your option) any later version. It is distributed without any warranty;
see the license for details.
