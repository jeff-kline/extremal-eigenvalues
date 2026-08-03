# Verification record

**State:** ADMITTED

**Version:** 0.1.0

**Tag:** `v0.1.0`

This file records candidate, tag, and public-archive checks for version 0.1.0.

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

Tagged-release PDF:

```text
pages: 55
sha256: afc02c727ec947b81d6ae73ced03f86639b580f51e0d0d5e212102e4f9c51045
```

Pages 1–8 were rendered and visually inspected after the abstract and
introduction rewrite; page 52 was inspected after the final source-status edit.
No clipping, overlap, broken glyphs, or section-flow defect was found. This
candidate hash is pinned in the immutable release manifest.

After DOI activation, the living paper was rebuilt with the active version DOI.
Two clean three-pass builds were again byte-identical:

```text
pages: 55
sha256: b50012433809159302889ea589ff073c2c356c9cf51ccd45f051526420f87cc0
```

The tagged PDF remains unchanged; this second hash belongs to the
postpublication living-metadata commit.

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
| Commit | `77f01e07c08db048a96dbcb136456b008d01a504` |
| Annotated tag | `v0.1.0` (tag object `401bc30dfb6a074482fae8ac996624ffcf85f548`) |
| GitHub Release | [Version 0.1.0](https://github.com/jeff-kline/extremal-eigenvalues/releases/tag/v0.1.0), published 2026-08-02 21:42:17 UTC |
| Zenodo record | [21764114](https://zenodo.org/records/21764114) |
| Version DOI | [10.5281/zenodo.21764114](https://doi.org/10.5281/zenodo.21764114) |
| Concept DOI | [10.5281/zenodo.21764113](https://doi.org/10.5281/zenodo.21764113) |
| Published filename | `jeff-kline/extremal-eigenvalues-v0.1.0.zip` |
| Published size | 947,730 bytes |
| Zenodo checksum | `md5:4c48373d4ba1dc82442d1c0976b3f508` |
| SHA-256 | `fb74afee03c81b5263fae3c89d3e2aa5293a0c6cb1aba65c8b1ef6d2e2e8b84f` |
| Provider-artifact byte check | PASS: two GitHub API zipballs and the Zenodo download are byte-identical |

The archived-state audit reported **10 PASS, 0 FAIL** and one expected warning
for the repository's nonstandard paper path. The extracted Zenodo archive also
passes all 80 entries in its internal manifest.

The public result listing was committed to the site as
`cba52dd560027ed343431befaa51bff84bc1de07` and verified live at
[Experimental Mathematics](https://jeff-kline.github.io/). It links the
canonical repository and exact-version DOI and uses the approved display title
“Sparse Divisor-Matrix Spectra.”

The final admitted-state mechanical audit reported **10 PASS, 0 FAIL** and one
expected warning because the paper source is `paper/extremal-eigenvalues.tex`
rather than the conventional `paper/main.tex` path.

### Archive-representation note

GitHub exposes more than one valid ZIP representation. The web
`/archive/refs/tags/` file was initially pinned twice before release (945,416
bytes, SHA-256 `c7e52f57...`) but is not the form Zenodo ingested. Zenodo used
GitHub's canonical API `zipball/v0.1.0` representation. Two downloads from that
endpoint and the Zenodo file match exactly at 947,730 bytes and the SHA-256
recorded above. A separate deterministic `git archive` also matched across two
runs (945,416 bytes, SHA-256 `77c16c642...`). These representations are kept
distinct rather than incorrectly compared.
