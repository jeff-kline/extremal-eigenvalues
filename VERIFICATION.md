# Verification record

**State:** CANDIDATE

**Candidate version:** 0.1.0

**Planned tag:** `v0.1.0`

This file records checks against the working release candidate. Final commit,
manifest, tag, archive, and DOI fields remain empty until those objects exist.

## Tested environment

| Component | Version |
|---|---|
| Operating system | Darwin 25.5.0, x86_64 |
| Python | 3.9.6 |
| NumPy | 2.0.2 |
| SciPy (optional audit) | 1.13.1 |
| mpmath (optional audit) | 1.4.1 |
| pdfTeX | 3.141592653-2.6-1.40.22 (TeX Live 2021/MacPorts) |

The main-probe dependency is pinned in `requirements.txt`; optional audit
dependencies are pinned in `requirements-audit.txt`.

## Numerical reproduction

Command:

```sh
.venv/bin/python code/run_all.py
```

Coordinating result:

```text
SUMMARY: 11/11 probes PASS  (total 181.1s)
```

A process-separated release-mechanics lane reran the same command with NumPy
2.0.2 and obtained `11/11` in 186.1 seconds. Both runs exited with status zero
and left the tracked reference outputs unchanged. This agreement is process
evidence, not peer review.

The reference outputs contain elapsed-time annotations. They are pinned as
release evidence but are not promised to regenerate byte for byte. The supported
comparison is the tolerance-aware harness and its exit status; see
`audit/reports/reproduction.md`.

## Harness robustness

Command:

```sh
.venv/bin/python code/test_run_all.py
```

Result:

```text
[P1] interrupt mid-probe -> restored=True interrupted=True: PASS
[P2] second concurrent run -> rc=2 (expect 2): PASS
OVERALL: PASS
```

## Paper build and visual inspection

The source uses a literal draft date. With the build environment fixed by
`SOURCE_DATE_EPOCH=1785646800` and `FORCE_SOURCE_DATE=1`, two clean three-pass
pdfTeX builds were byte-identical.

Validation-step PDF:

```text
pages: 55
sha256: afc02c727ec947b81d6ae73ced03f86639b580f51e0d0d5e212102e4f9c51045
```

Pages 1–8 were rendered and visually inspected after the abstract and
introduction rewrite; page 52 was inspected after the final source-status edit.
No clipping, overlap, broken glyphs, or section-flow defect was found. This
candidate hash is pinned again in the complete release manifest.

## Exact and adversarial checks

Fresh release-preparation runs passed the exact E1 characteristic-polynomial,
determinant, and kernel checks; E2 factorization and expansion checks; E3
characteristic-polynomial, determinant, multiplicity, and million-scale product
checks; E5 determinant, resolvent, and threshold checks; E7 inverse, norm,
extreme-SVD, and boundary-bracket checks; E8 identity, alignment, and reciprocity
checks; and all 128 E12 adversarial checks. The Hilberdink norm-growth script is
only a plausibility check for the cited theorem and is recorded as such.

The dense `e1_eig.py` corroboration was started in a parallel batch but not counted
as a fresh result: its ten dense eigensolves were still running after the batch's
bounded window, and the orchestration was stopped. The main eleven-probe harness
already covers the corresponding numerical behavior; exact checks are the
load-bearing fresh layer.

## Metadata and hygiene

- Tracked-file scans found no credentials or unredacted private paths.
- Virtual environments, LaTeX intermediates, caches, and temporary renders are
  ignored and excluded from the release manifest.
- `CITATION.cff` parses as YAML and its required release fields were checked
  manually; a dedicated CFF-schema utility was not installed.
- `MANIFEST.sha256` covers all 80 other tracked candidate files exactly once and
  passes its hash check. The manifest excludes only itself.

Candidate audit command:

```sh
/usr/bin/python3 /Users/klinellc/.codex/skills/admit-research-release/scripts/release_audit.py \
  --root . --state candidate --tag v0.1.0
```

Pre-commit result: **4 PASS, 0 FAIL**. The three expected warnings were the
staged candidate changes, the repository's nonstandard paper path
(`paper/extremal-eigenvalues.tex` rather than `paper/main.tex`), and the planned
tag not yet existing. The audit passed manifest coverage/hashes, local Markdown
links, release-state metadata, and `git diff --check`.

## Frozen and archived object

| Field | Value |
|---|---|
| Commit | Pending |
| Tag | Pending |
| GitHub Release | Pending |
| Zenodo record | Pending |
| DOI | Pending |
| Provider-artifact byte check | Pending |

The release must not be described as verified or admitted until these fields and
the corresponding R1 checks are complete.
