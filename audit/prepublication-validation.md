# Pre-publication validation

This record summarizes the repository's accumulated mathematical, computational,
document, and hygiene checks. Detailed statement-level outcomes are in
[`ledger.md`](ledger.md). Process-separated model checks are not peer review.

**Mathematical and computational verdict:** the stated main results are supported
by the proof notes and the recorded checks. **Release verdict:** still a draft
candidate until the version is frozen, tagged, archived, and verified.

## Mathematics

Seven current proof-note families are present: E1, E2, E3, E5, E7, E8, and E12.
They cover exact characteristic-polynomial and kernel identities, the two original
conjectures, the interpolating family, extreme singular values and vectors, and
the Liouville-twist limitation. Later E9–E12 delta audits and their corrections are
recorded in the ledger.

Exact-arithmetic checks include determinant and characteristic-polynomial
identities and the primorial witness. Floating-point checks corroborate the
finite computations and perturbative mechanisms but do not establish inaccessible
asymptotic regimes. The E8 inner-product identity is derived algebraically and
corroborated numerically; it is not presented as an exact-rational computation for
complex `s`.

## External citations

Load-bearing sources and pinpoints are recorded in the paper and ledger, including
Kline; Barrett–Jarvis; Barrett–Forcade–Pollington; Hilberdink; Walfisz;
Lee–Leong; Rosser–Schoenfeld; and Davenport. Vaughan and Cardon are cited only for
context about individual Redheffer eigenvalues and are not used in a proof.

The prior-work search is bounded and corpus-relative. It supports the comparison
statements in `audit/PRIOR_WORK.md`; it does not prove universal priority.

## Reproducibility

The release-candidate harness completed **11/11 probes PASS** in 181.1 seconds with
Python 3.9.6 and NumPy 2.0.2. A process-separated mechanics lane obtained the same
verdict in 186.1 seconds. The harness restores `code/out/` after each probe and
uses a POSIX lock to refuse concurrent runs. `code/test_run_all.py` checks both
robustness properties. See [`reports/reproduction.md`](reports/reproduction.md).

## Document and hygiene

The current paper builds to 55 pages. With the source date fixed to August 2,
2026, two clean pdfTeX builds were byte-identical; the tracked PDF had SHA-256
`afc02c727ec947b81d6ae73ced03f86639b580f51e0d0d5e212102e4f9c51045`
at this validation step. Pages 1–8 and the revised source-status table on page 52
were rendered and inspected for clipping, overlap, broken glyphs, and section-flow
defects; none were found. Final release
hashes belong in `MANIFEST.sha256` and must be regenerated after the candidate is
otherwise frozen.

Repository scans found no credentials or unredacted private paths in tracked
files. Build intermediates, virtual environments, and temporary renderings are
ignored. Public scholarly identifiers and the intentional AI-assistance disclosure
are not privacy defects.

## Method and limits

The audit combines proof reconstruction, exact and numerical checks, primary-source
pinpoints, reproduction runs, PDF build/render inspection, and repository-hygiene
scans. It supports a bounded admission decision; it is not a certificate of
correctness or originality.
