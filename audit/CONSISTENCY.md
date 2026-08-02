# Claim and artifact consistency audit

**Gate:** A1 — PASS for the local release candidate

**Coverage date:** August 2, 2026

This audit compares the principal claims, qualifications, version language, and
reproduction statements across the release surfaces. It records the disposition
of the process-separated release-mechanics report without rewriting that dated
report.

## Principal-claim matrix

| Claim or limit | README | Paper | CFF / admission record | Disposition |
|---|---|---|---|---|
| C-EIG holds with the stated rate | Yes | Abstract, introduction, theorem | Yes | Aligned |
| C-VEC is false; a two-term replacement is proved | Yes | Abstract, introduction, theorem | Yes | Aligned |
| Interpolation gives a classical PNT encoding, not a new PNT proof | Yes | Yes | Evidence boundary states this | Aligned |
| Extreme singular values and vectors hold for fixed `s`, `1/2 < Re(s) <= 1` | Yes | Yes | Bounded summary | Aligned |
| Character result is fixed-character, not conductor-uniform | Yes | Yes | Residual risk recorded | Aligned |
| Twist invariance is known; obstruction novelty is unconfirmed | Yes | Yes | Prior-work boundary records this | Aligned |
| Numerics verify finite cases but do not prove asymptotics | Yes | Yes | Verification record states this | Aligned |
| AI checking is not peer review | Yes | Yes | Admission and reports state this | Aligned |

## Release-mechanics report disposition

The report `audit/reports/opus-release-mechanics-draft.md` was produced by a
process-separated Opus 5.0 lane while the coordinating tree was live. Its original
measurements and addendum remain intact.

| Finding | Current disposition |
|---|---|
| M1–M5: stale probe/proof/PDF counts | Reconciled to eleven probes, seven proof notes, and 55 pages |
| M6: source date used `\today` | Replaced with a literal August 2, 2026 draft date; deterministic build checked |
| M7: no tag, release, archive, or DOI | Open by design; requires explicit public-action authority |
| M8: release artifacts missing | CFF, corrections, admission, verification, and prior-work records drafted; manifest waits for freeze |
| M9: no public result page | Open; separate site update required before final admission |
| M10: promotional GitHub description | Resolved August 2, 2026 with the user-approved bounded description |
| O1: harness regression checks undocumented | Added to `code/REPRODUCE.md` |
| O2: dependency unpinned | Added `requirements.txt` with `numpy==2.0.2` |

The report's dependency import scan also omitted SciPy from `e12_twist.py`.
That script failed at import in the coordinating rerun, before any assertion was
executed. The audit dependency record was corrected, a separate pinned
`requirements-audit.txt` was added, and E12 was rerun afterward.

## Cross-surface release metadata

| Field | Current value | Status |
|---|---|---|
| Title | *Extremal eigenvalues and singular values of sparse matrices related to the prime number theorem* | Aligned |
| Author | Jeffery Kline | Aligned |
| Candidate version | 0.1.0 | Aligned; not released |
| Planned tag | `v0.1.0` | Aligned; not created |
| Date | August 2, 2026 draft | Aligned locally |
| License | GPL-3.0-only | Aligned |
| DOI | None | Honest pending state |

## A1 disposition

**PASS for the local release candidate.** The prose and candidate metadata are
materially aligned; the proof/parameter checks, link review, metadata parse, and
deterministic rebuild passed. The live GitHub description now uses the bounded,
user-approved summary. Manifest generation and the clean-tree review are R1
artifact-integrity steps rather than an open claim-consistency defect.
