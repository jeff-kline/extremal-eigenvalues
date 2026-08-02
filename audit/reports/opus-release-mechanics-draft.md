# DRAFT release-mechanics and reproducibility audit

**Repository:** `jeff-kline/extremal-eigenvalues`
**Working directory:** `/Users/<local-user>/Documents/extremal-eigenvalues_release`
**Branch:** `main`, tracking `origin/main` · **Baseline commit:** `f49574c3972fe5847e5969da4b8ba58ca3c02e87`
**Date:** 2026-08-02 · **Auditor:** process-separated AI lane (Opus 5.0), read-only
**Status of this document:** DRAFT. Not peer review. See *Scope and standing* at the end.

## Mode and constraints

This lane worked read-only. No edit, stage, commit, tag, push, publish, authenticated
portal, or DOI/archive action was taken, with the single exception of writing this
report at the coordinating agent's explicit instruction. No proof validation and no
literature or novelty research was redone. No final file hashes are reported: the
coordinating agent is actively editing the tree, so any hash taken now would be
invalid on arrival.

Proof, parameter, novelty, claim-edit, release-route, integration, tagging,
publication, DOI, and final P1/A1/R1 decisions are reserved to the coordinating
agent. Nothing below takes or implies ownership of those.

**Redaction note.** The harness prints `sys.executable`. The verbatim block below
replaces the local username with `<local-user>`, so that this report does not itself
introduce the private-path exposure recorded as E9-P5 in `audit/ledger.md:172`. No
other character of the harness output is altered.

---

## Commands run, exit codes, timing

| # | Command | Exit | Result |
|---|---|---|---|
| 1 | `git status --short --branch` (pre-harness) | 0 | `## main...origin/main`; ` M README.md`, ` M paper/extremal-eigenvalues.pdf`, ` M paper/extremal-eigenvalues.tex` — matches the stated state exactly |
| 2 | `.venv/bin/python -c 'import numpy; print(numpy.__version__)'` | 0 | `2.0.2` — matches expected |
| 3 | `/usr/bin/time -p .venv/bin/python code/run_all.py` | **0** | **11/11 PASS**, `real 186.37` s |
| 4 | `git status --short --branch` (post-harness) | 0 | **byte-identical to #1** — harness added no tracked changes |
| 5 | `git status --short --untracked-files=all` | 0 | no untracked, unignored files |
| 6 | `pdfinfo paper/extremal-eigenvalues.pdf` | 0 | `Pages: 55` |
| 7 | `gh release list --repo jeff-kline/extremal-eigenvalues` | 0 | no output → zero releases |
| 8 | `git ls-remote --tags origin` | 0 | empty → zero remote tags |

**Elapsed:** 186 s wall-clock (`real 186.37`; `user 811.84` — multithreaded BLAS;
`sys 53.78`).

**Complete summary line, verbatim:**

```
SUMMARY: 11/11 probes PASS  (total 186.1s)
```

**Full harness output** (username redacted as noted above; otherwise verbatim):

```
run_all.py: reproducibility harness for 11 probes
interpreter: /Users/<local-user>/Documents/extremal-eigenvalues_release/.venv/bin/python
numpy: 2.0.2
probes directory: code/ (resolved from this script's location)

[  13.5s] probe1   PASS -- internal verdict lines OK (4 PASS, 0 FAIL)
[   5.4s] probe2   PASS -- internal verdict lines OK (4 PASS, 0 FAIL)
[  13.3s] probe3   PASS -- internal verdict lines OK (9 PASS, 0 FAIL)
[  27.5s] probe4   PASS -- internal verdict lines OK (0 PASS, 0 FAIL)
[  25.0s] probe5   PASS --
[  28.2s] probe6   PASS --
[  43.4s] probe7   PASS --
[  14.5s] probe8   PASS --
[   9.9s] probe8b  PASS --
[   0.4s] probe9   PASS -- internal verdict lines OK (7 PASS, 0 FAIL)
[   5.1s] probe10  PASS --

SUMMARY: 11/11 probes PASS  (total 186.1s)
```

The harness did not fail, so no failure diagnosis was required. Working-tree
neutrality was confirmed empirically, not merely by inspection: the post-harness
`git status` is identical to the pre-harness one.

---

## Verdicts at a glance

| # | Item | Verdict |
|---|---|---|
| 1 | Reproducibility-command accuracy and harness behavior | **PARTIAL** |
| 2 | Stale probe counts and stale public status language | **FAIL** |
| 3 | Missing R1 release/stewardship artifacts | **FAIL** |
| 4 | Tracked-file hygiene | **PASS** |
| 5 | Cross-document agreement | **FAIL** |
| 6 | Proposed manifest inclusion/exclusion policy | **PASS** (proposal delivered; no hashes generated) |

---

## 1. Reproducibility-command accuracy and harness behavior — PARTIAL

### What passes

The README recipe is exactly correct as written, and was executed:

- `README.md:180-184` — `python3 -m venv .venv` / `.venv/bin/pip install numpy` /
  `.venv/bin/python code/run_all.py`. The third command ran verbatim, exit 0.
- `README.md:186-189` — "runs eleven probes, compares their output with the tracked
  files in `code/out/`, restores those files, and exits with status `0` only when
  every probe passes. On macOS and Linux it also prevents two harness runs from
  writing the reference files at once." Every clause is accurate against
  `code/run_all.py:68-72` (11-element `PROBES`), `code/run_all.py:232-236` (per-probe
  `finally` restore), `code/run_all.py:249-276` (`fcntl` repo-scoped lock, exit 2 on
  contention), and `code/run_all.py:315-319` (exit 1 on any failure).
- `code/REPRODUCE.md:65-67` correctly names the two `audit/code/` scripts that need
  `mpmath` / `scipy`. Verified by import scan: `audit/code/e7_svd_growth.py` imports
  `mpmath`; `audit/code/e7_hilberdink_normgrowth.py` imports `scipy.sparse` and
  `scipy.optimize`.

### What fails

`code/REPRODUCE.md` — the operative reproduction document — tells the reader to
expect the wrong result.

| Line | Text | Actual |
|---|---|---|
| `code/REPRODUCE.md:13` | "re-runs all **ten** probes (`probe1.py`–`probe8.py`, `probe8b.py`, and `probe9.py`)" | eleven; `probe10` omitted from the enumeration |
| `code/REPRODUCE.md:16` | "followed by `SUMMARY: k/10 probes PASS`" | `k/11` |
| `code/REPRODUCE.md:26` | "Exit status is 0 iff all **ten** pass" | eleven |
| `code/REPRODUCE.md:29` | "Expected (~150s / ≈2.5 minutes total, measured wall-clock in a fresh venv)" | 186 s observed here; the 150 s figure was measured at 9 probes |
| `code/REPRODUCE.md:32` | sample output `run_all.py: reproducibility harness for 10 probes` | harness prints `for 11 probes` |
| `code/REPRODUCE.md:36` | sample output `SUMMARY: 10/10 probes PASS` | `SUMMARY: 11/11 probes PASS` |

The file is **internally self-contradictory**: its own probe table at
`code/REPRODUCE.md:50` documents `probe10`, while the prose four lines above says ten
probes. A reader who follows this document and observes `11/11` has been told the
harness is behaving abnormally when it is behaving correctly.

Two further inaccuracies about harness behavior:

- `audit/reports/reproduction.md:16` — "Probes 1–4 are additionally checked for the
  absence of any internal `FAIL` line." But `code/run_all.py:77` sets
  `INTERNAL_VERDICT_PROBES = {"probe1","probe2","probe3","probe4","probe9"}`. Probe9
  was added per ledger finding E9-C4 (`audit/ledger.md:158`); the report was never
  updated to match.
- `code/REPRODUCE.md` never mentions `code/test_run_all.py`, which is tracked and is
  the regression test for the two robustness properties that same file advertises at
  lines 17-21. The test is referenced only in audit prose
  (`audit/prepublication-validation.md:58`, `audit/ledger.md:183,418`).

### Recorded, not a defect

Ten of the eleven tracked reference outputs embed wall-clock annotations (for
example `[ 12.2s] total` in `code/out/probe1.txt`). Regenerated outputs are therefore
**not byte-identical** to the tracked references by design; `code/run_all.py:92` and
`:98-100` normalize them out before comparison. This is sound, but it constrains what
a manifest can honestly promise — see section 6.

---

## 2. Stale probe counts and stale public status language — FAIL

Ground truth: `code/run_all.py:68-72` enumerates eleven probes; observed
`SUMMARY: 11/11 probes PASS`.

Five tracked documents contradict it.

| File:line | Stale text |
|---|---|
| `AUDIT.md:5-6` | "reproduces all **nine** numerical probes (**9/9 PASS**)" |
| `AUDIT.md:105` | "re-runs all **nine** probes" |
| `AUDIT.md:107` | "**9/9 probes PASS** (~150 s…)" |
| `audit/prepublication-validation.md:51-53` | "re-runs all **nine** probes … **9/9 PASS**" |
| `audit/reports/reproduction.md:3` | "re-runs all **nine** probes" |
| `audit/reports/reproduction.md:35` | `SUMMARY: 9/9 probes PASS  (total 144.9s)` |
| `audit/reports/reproduction.md:50` | "therefore reproduces all **nine** probes" |
| `audit/reports/reproduction.md:59` | `probes reproduced: 9/9` |
| `audit/ledger.md:548` | Totals: "Reproducibility of the numerical layer: **10/10 probes PASS**" |
| `code/REPRODUCE.md:13,16,26,32,36` | ten / `10/10` (detailed in section 1) |

`audit/ledger.md` contradicts itself: line 487 (E12-C1) records "`run_all.py` updated
to 11 probes; `11/11 PASS`", while the Totals block at line 548 still says 10/10.

### Adjacent stale counts and figures

- `AUDIT.md:3-4` — "across all **six** proof documents (`proofs/E1`–`E8`)". The
  `proofs/` directory contains **seven**: E1, E2, E3, E5, E7, E8, and **E12**.
  `AUDIT.md`'s verification table (lines 27-34) has no E12 row, and the file never
  mentions the E9, E10, E11, or E12 audit passes at all.
- `audit/prepublication-validation.md:15` — "All **six** proof families (E1, E2, E3,
  E5, E7, E8)". Omits E12.
- `audit/prepublication-validation.md:61` — "The paper builds cleanly (**44 pp**) and
  is text-identical to the tracked PDF." The PDF is **55 pages** (`pdfinfo`). The
  intermediate 50-page figure is recorded at `audit/ledger.md:184,419`. Both the page
  count and the text-identity assertion are stale.
- `audit/ledger.md:535` — "60 enumerated statement-entries across the **six**
  documents". The parenthetical does tally E12's 29 entries separately, so this is
  ambiguous rather than plainly wrong. Minor.

### Public status language

- **The public site has no result page for this work.** `https://jeff-kline.github.io/`
  links only `p1mod4`, `geometric-difference-families`, and two posts. The standard's
  uniform result page (Claim / Context / Evidence / Artifacts / Notes /
  Citation-and-version) is therefore **absent, not stale** — a section 3 gap, not a
  correction.
- **The GitHub repository description is the live public summary** and reads:
  *"Resolves both conjectures of Kline (LAA 2020) and develops the full extremal
  spectral theory of PNT-related sparse matrices; new equivalences to the PNT."*
  Two problems against the standard's "stated precisely and without promotional
  language" and "the abstract, repository summary, and paper state materially the
  same result": *"the full extremal spectral theory"* is promotional and unbounded,
  and *"new equivalences to the PNT"* drops the qualification that both the paper and
  the README carry — `README.md:97-98`, "a new matrix formulation of a classical
  criterion, not a new proof of the prime number theorem."

### Already handled by the coordinating agent (recorded for completeness)

The committed README at `HEAD` already says eleven probes
(`git show HEAD:README.md:212,221`), and the working-tree README does too
(`README.md:186`). README is **not** among the stale-count documents. The working-tree
edit also removes the AI-generated repo-rank scorecard that `HEAD:README.md:43-44`
carried, which is consistent with the standard's "Model agreement is not described as
independent peer review." This lane takes no position on that edit; it is the
coordinating agent's.

### Honest self-flagging, credited

`README.md:190-192` already states that `code/REPRODUCE.md` and
`audit/reports/reproduction.md` "must be refreshed for the release candidate because
they predate the eleventh probe," and `README.md:217-218` flags `AUDIT.md` as "an
earlier audit summary that must be brought current before release."

Two stale documents are **not** covered by that disclosure:
`audit/prepublication-validation.md` and the `audit/ledger.md` Totals block.

---

## 3. Missing R1 release/stewardship artifacts — FAIL

Against the standard's *Release and stewardship* block:

| Standard requirement | State | Evidence |
|---|---|---|
| "A stable release is tagged and citable" | **absent** | `git tag -l` empty; `git ls-remote --tags origin` empty; `gh release list` returns nothing (exit 0) |
| "substantial releases receive a permanent archive or DOI when appropriate" | **absent** | no DOI, no Zenodo record; no `.zenodo.json` or `codemeta.json` |
| "The living repository identifies the archived release" | **absent** | `README.md:6` — "does not yet have a stable release or permanent archive" (honest, but the gate is unmet) |
| "A correction, withdrawal, or supersession policy is visible and prior public versions remain identifiable" | **PARTIAL** | `README.md:226` states intent — "will record material corrections or withdrawals in the public history" — but there is no `CORRECTIONS.md`, no versioning scheme, and no visible policy document. `audit/ledger.md` records withdrawn *claims* (E12-M4, E12-M10, E12-M12) but is an audit log, not a public correction policy |
| Preferred citation with version | **PARTIAL** | `README.md:233-242` gives a BibTeX `@misc` with no version field; no `CITATION.cff` |

Named artifacts, all confirmed absent from the tree: `ADMISSION.md`, `CITATION.cff`,
`CORRECTIONS.md`, `VERIFICATION.md`, `MANIFEST.sha256`. Also absent: `CHANGELOG.md`,
`requirements.txt` / `pyproject.toml`, `codemeta.json`, `.zenodo.json`.

### One further blocker for a frozen release, not on the artifact list

`paper/extremal-eigenvalues.tex:34` is `\date{\today}`. The paper's date is therefore
whatever day it was last compiled. This defeats "The paper, repository, and result
page carry consistent titles, author information, **dates**" and "Recorded outputs are
tied to the version of the code and data that produced them": any rebuild of the
tagged source produces a PDF that differs from the archived PDF, and the difference is
invisible in the source. A frozen, DOI-bearing release should pin this to a literal
date.

---

## 4. Tracked-file hygiene — PASS

All 71 tracked files were scanned (`git ls-files`).

| Check | Result |
|---|---|
| Placeholders (`TODO` / `FIXME` / `XXX` / `TBD` / `PLACEHOLDER` / `FILL IN` / `<INSERT` / `????`) | **none** |
| Credentials (private-key headers, `api_key`, `secret_key`, `password=`, `token=`, `AKIA…`, `ghp_…`, `sk-…`) | **none** |
| Absolute private paths (`/Users/<name>`, `/home/<name>`, local username, `/opt/local`, `.texlive`, `C:\Users`) | **one hit, and it is intentional**: `audit/ledger.md:169` writes `/Users/<local-user>/.texlive2021/...` — deliberately redacted, confirmed as such by the regression check at `audit/ledger.md:174` (E9-P7) |
| PDF metadata | `Author`, `Title`, `Subject`, `Keywords` all blank; no JavaScript, forms, encryption, or embedded files. Retains `/PTEX.Fullbanner` (`pdfTeX 3.141592653-2.6-1.40.22, TeX Live 2021/MacPorts`) and `CreationDate`/`ModDate` — the accepted fingerprint of `audit/ledger.md:170` (E9-P3) and `:499` (E12-P3). **No username or home path in the PDF.** |
| Tracked reference outputs `code/out/*.txt` | no absolute paths, no machine identifiers |
| Generated logs tracked? | **no** — `paper/*.aux`, `*.log`, `*.out` exist on disk but are untracked and ignored via `.gitignore:19-27`. This **closes the E9-P2 item** left OPEN at `audit/ledger.md:169` |
| Files that should be excluded but are not | **none found**. `.gitignore` correctly covers `.venv/` (`:2`), `__pycache__/` (`:4`), `.claude/` (`:13`), `tmp/` (`:16`), LaTeX intermediates (`:19-27`), and the local audit bundles (`:32`) |
| Untracked, unignored files that could be swept into a release commit | **none** — `git status --untracked-files=all` shows only the coordinating agent's three modified files |
| Relative markdown links | **all resolve.** Three apparent hits (`audit/reports/E5.md`, `proofs/E5-family.md` → `j`) were false positives from coefficient notation, verified in context at `proofs/E5-family.md:275`, `audit/reports/E5.md:107,127` |
| Probe side effects | no network, no `os.environ`, no subprocess in any `code/probe*.py`; `sys.executable` appears only at `code/run_all.py:189,281` and `code/test_run_all.py:59` — the pre-existing, accepted E9-P5 note (`audit/ledger.md:172`) |
| `tmp/` — the unattributed E12 working notes flagged at `audit/ledger.md:515-517` | **correctly ignored and untracked**; 8 PNG renders only |

No must-fix hygiene findings. The `sys.executable` echo is a transcript-hygiene note,
not a repository defect.

---

## 5. Cross-document agreement — FAIL

Comparing `README.md`, `code/REPRODUCE.md`, `code/run_all.py`, `AUDIT.md`,
`audit/prepublication-validation.md`, `audit/reports/reproduction.md`, and
`audit/ledger.md`:

| Dimension | Agree? | Detail |
|---|---|---|
| **Dependencies** | **PASS** | All say numpy + stdlib for `code/`, plus `scipy`/`mpmath` for two `audit/code/` scripts. Verified by import scan: `code/*.py` imports only `numpy` plus `hashlib, math, os, re, shutil, subprocess, sys, tempfile, time, fcntl, functools`; `audit/code/` adds `mpmath` and `scipy` exactly where documented (`code/REPRODUCE.md:65-67`, `audit/reports/reproduction.md:52-54`) |
| **Probe count** | **FAIL** | 9 (`AUDIT.md`, `prepublication-validation.md`, `reproduction.md`) vs 10 (`REPRODUCE.md`, `ledger.md:548`) vs 11 (`run_all.py`, `README.md`, `ledger.md:487`, observed) |
| **Expected summary line** | **FAIL** | `9/9` vs `10/10` vs actual `11/11` |
| **Commands** | **PASS** | Identical three-command recipe in `README.md:180-184` and `code/REPRODUCE.md:8-11`; both executed correctly |
| **Runtime** | **PARTIAL** | `~150 s` (`REPRODUCE.md:29`, `AUDIT.md:107`, `prepublication-validation.md:53`) vs `144.9 s` (`reproduction.md:35`) vs `195.8 s` / `196.5 s` at 10 probes (`ledger.md:182,417`) vs **186 s observed** at 11 probes |
| **Which probes get internal-FAIL scanning** | **FAIL** | `reproduction.md:16` says 1–4; `run_all.py:77` includes probe9 |
| **Proof-document count** | **FAIL** | "six" (`AUDIT.md:3`, `prepublication-validation.md:15`, `ledger.md:535`) vs seven files in `proofs/` |
| **PDF page count** | **FAIL** | 44 pp (`prepublication-validation.md:61`) vs 50 pp (`ledger.md:184,419`) vs **55** (`README.md:34`, `pdfinfo`) |
| **Stated limits of the numerics** | **PASS** | Consistent and candid throughout: `README.md:154-157`, `code/REPRODUCE.md:52-54`, `AUDIT.md:156-158`, `audit/ledger.md:16-18` all say numerics verify but do not prove, and that the asymptotic regime is unreachable |
| **Principal claim: abstract vs README vs paper** | **PASS** | `paper/extremal-eigenvalues.tex:39-84` (abstract) and `README.md:22-26,62-142` state materially the same result at the same strength, including the "encoding, not leverage" qualification and the sign-blindness scope limit (`tex:76-82` ↔ `README.md:134-142`) |
| **AI-agreement framing** | **PASS** | `README.md:174` and `README.md:222-226` both state that model agreement is not peer review — matches the standard |

---

## 6. Proposed manifest inclusion/exclusion policy — PASS (proposal only)

No hashes were computed and none are reported. The tree is live under the
coordinating agent's edits; any hash taken now would be invalid on arrival.

### Proposed scope

Hash exactly the tracked set at the frozen tag, computed from `git ls-files` at that
commit — nothing else.

**Include** (71 files at present count):

- `README.md`, `LICENSE`, `AUDIT.md`
- `paper/extremal-eigenvalues.tex` and `paper/extremal-eigenvalues.pdf` — the PDF is a
  build product but is the citable reading copy and must be pinned
- `proofs/*.md` (7)
- `code/*.py` (12, including `run_all.py` and `test_run_all.py`)
- `code/out/*.txt` (11) — these are evidence, not scratch output
- `audit/ledger.md`, `audit/prepublication-validation.md`, `audit/reports/*.md` (7),
  `audit/code/*.py` (23)
- the new R1 artifacts once written (`CITATION.cff`, `CORRECTIONS.md`,
  `VERIFICATION.md`, `ADMISSION.md`)
- `.gitignore` — include; it is part of the reproducibility contract

**Exclude** (already ignored; the manifest must not silently re-admit them):

- `.venv/`, `__pycache__/`, `*.py[cod]`
- `.claude/` (local agent settings)
- `tmp/` — **hard exclusion.** `audit/ledger.md:515-517` records that these working
  notes re-derive Hilberdink's Gram and trace identities without attribution; they
  must not reach a manifest or an archive
- `paper/*.aux`, `*.log`, `*.out`, `*.toc`, `*.bbl`, `*.blg`, `*.fls`,
  `*.fdb_latexmk`, `*.synctex.gz` — the LaTeX log in particular carries a real home
  path and toolchain fingerprint (`audit/ledger.md:169`)
- `audit/prepublication-*/` working bundles
- `.DS_Store`, `*.swp`, `*~`
- `MANIFEST.sha256` itself (self-exclusion)

### Three properties the manifest must state, or it will mislead

1. **It pins bytes, not rebuild determinism.** `paper/extremal-eigenvalues.pdf` cannot
   be regenerated byte-identically while `paper/extremal-eigenvalues.tex:34` is
   `\date{\today}`; pdfTeX also stamps `CreationDate` and `ModDate`. Say so, or fix
   the date first (recommended — see must-fix M6).
2. **`code/out/*.txt` are byte-pinned references, not byte-reproducible outputs.** Ten
   of the eleven embed wall-clock annotations; `code/run_all.py:92,98-100` normalizes
   them and compares numerics at `RTOL=1e-4` / `ATOL=1e-7`
   (`code/run_all.py:85-86`). A verifier who diffs regenerated output against a
   manifest hash will see a mismatch and must not read it as a failure.
   `VERIFICATION.md` should direct verifiers to `run_all.py`'s exit status, not to
   `sha256sum`, for the numerical layer.
3. **Pin the environment.** Record Python 3.9.x and NumPy 2.0.2 in the manifest header
   or in a `requirements.txt`. `README.md:182` currently installs unpinned `numpy`,
   which does not tie recorded outputs to the version that produced them.

---

## Must-fix findings, with proposed disposition

| # | Finding | Evidence | Proposed disposition |
|---|---|---|---|
| M1 | `code/REPRODUCE.md` states ten probes and `10/10`; internally contradicted by its own probe10 row | `REPRODUCE.md:13,16,26,32,36` vs `:50`, `run_all.py:68-72` | Rewrite counts to eleven; replace the sample block with the verbatim `11/11` output; update `~150s` to an observed figure with the measuring machine named |
| M2 | `AUDIT.md` claims 9/9 and six proof documents; no E12 or E9–E11 coverage | `AUDIT.md:3-6,105,107,123` | Bring current: eleven probes, seven proof documents, add an E12 row to the verification table, reference the E9–E12 ledger passes. README already flags this file at `:217-218` |
| M3 | `audit/reports/reproduction.md` is a stale execution record (9/9, 144.9 s) and misstates which probes get internal-FAIL scanning | `reproduction.md:3,16,35,50,59` vs `run_all.py:77` | Re-run and replace wholesale with the 11-probe record; correct "Probes 1–4" to "Probes 1–4 and 9" |
| M4 | `audit/prepublication-validation.md` states 9/9, six proof families, and "44 pp … text-identical to the tracked PDF" | `prepublication-validation.md:15,51-53,61` | Refresh to 11/11, seven families, 55 pp; re-verify or drop the text-identity assertion. **Not currently covered by README's disclosure** |
| M5 | `audit/ledger.md` Totals says 10/10, contradicting its own E12-C1 row | `ledger.md:548` vs `:487` | Correct Totals to 11/11 |
| M6 | `\date{\today}` makes the paper's date and the released PDF non-reproducible | `paper/extremal-eigenvalues.tex:34` | Pin to a literal release date before freezing; otherwise the tag, the archived PDF, and any rebuild disagree |
| M7 | No tag, no GitHub Release, no archive or DOI | `git tag -l`, `git ls-remote --tags origin`, `gh release list` all empty | Coordinating agent's call — release route, tag name, and archive target are reserved decisions |
| M8 | R1 stewardship artifacts absent | `ADMISSION.md`, `CITATION.cff`, `CORRECTIONS.md`, `VERIFICATION.md`, `MANIFEST.sha256` all absent | Author before the freeze; generate `MANIFEST.sha256` last, over the frozen tree, per section 6 |
| M9 | No public result page for this work | `https://jeff-kline.github.io/` lists only `p1mod4` and `geometric-difference-families` | The standard requires a uniform result page (Claim / Context / Evidence / Artifacts / Notes / Citation-and-version) before the item may be linked from the main collection |
| M10 | GitHub repository description is promotional and drops the paper's own qualification | `gh api repos/jeff-kline/extremal-eigenvalues` → "…develops the full extremal spectral theory…; new equivalences to the PNT" | Restate to match `README.md:97-98`; drop "full … theory" |

## Optional / should-fix findings

| # | Finding | Evidence | Disposition |
|---|---|---|---|
| O1 | `code/test_run_all.py` is tracked but undocumented in README and `REPRODUCE.md` | referenced only at `prepublication-validation.md:58`, `ledger.md:183,418` | Add a two-line section to `code/REPRODUCE.md` |
| O2 | No pinned dependency file | no `requirements.txt` / `pyproject.toml`; `README.md:182` installs bare `numpy` | Add `requirements.txt` with `numpy==2.0.2`, or record the tested Python/NumPy pair in `VERIFICATION.md` |
| O3 | `ledger.md:535` "60 … across the six documents" is ambiguous now that E12 exists | `ledger.md:535` | Reword to name the seven documents; the E12 tally is already separate |
| O4 | Harness prints `sys.executable`, exposing an interpreter path in shared transcripts | `run_all.py:281` | Pre-existing, accepted at `ledger.md:172` (E9-P5). Optional: print `sys.version` instead |
| O5 | PDF retains `/PTEX.Fullbanner` and build timestamps | `pdfinfo`; accepted at `ledger.md:170,499` | Optional scrub for a low-fingerprint archive artifact; interacts with M6 |
| O6 | `README.md:233-242` BibTeX has no version field | `README.md:233-242` | Add `version` once tagged; supersede with `CITATION.cff` |

---

## Scope and standing

This was a **process-separated AI audit, not peer review.** It is not independent
expert validation, and agreement between this lane and any prior agent is evidence
about a checking process, not a certificate of correctness — consistent with
`README.md:174`, `README.md:222-226`, and the public standard's own "Model agreement
is not described as independent peer review."

This lane redid no proof validation and no literature or novelty research. The
mathematical, prior-art, and novelty verdicts stand exactly as recorded in
`audit/ledger.md` — E9 `ADMIT-BOUNDED`, E10 priority `UNRESOLVED` / `PARK`, E12
`ADMIT` with novelty `UNCONFIRMED`. Nothing in this report revises them.

**Final file hashes remain invalid until the coordinating agent freezes the
candidate.** The working tree carries three in-flight modifications (`README.md`,
`paper/extremal-eigenvalues.tex`, `paper/extremal-eigenvalues.pdf`); no hash of any
file was computed or reported, and `MANIFEST.sha256` can only be generated against the
frozen, tagged commit.

The P1 / A1 / R1 verdict is reserved to the coordinating agent. This document is
draft input to that decision, not the decision.

**Verified reproducibility state at the time of this audit:** `.venv` NumPy 2.0.2;
`.venv/bin/python code/run_all.py` → `SUMMARY: 11/11 probes PASS  (total 186.1s)`;
exit 0; working tree unchanged by the harness.

---

## Addendum — tree changed under audit (recorded 2026-08-02, after this report was written)

The coordinating agent created four files at approximately **11:21** local time,
which is **after** the artifact-presence scan reported in section 3 and after the
harness run. The `git status` immediately following the write of this report differs
from every earlier `git status` in this audit:

```
## main...origin/main
 M README.md
 M paper/extremal-eigenvalues.pdf
 M paper/extremal-eigenvalues.tex
?? ADMISSION.md
?? CITATION.cff
?? CORRECTIONS.md
?? audit/PRIOR_WORK.md
?? audit/reports/opus-release-mechanics-draft.md
```

(The last entry is this report.) Re-checked artifact state at that moment:

| Artifact | Section 3 verdict | State after 11:21 |
|---|---|---|
| `ADMISSION.md` | absent | **PRESENT** (104 lines) |
| `CITATION.cff` | absent | **PRESENT** (24 lines) |
| `CORRECTIONS.md` | absent | **PRESENT** (47 lines) |
| `audit/PRIOR_WORK.md` | not enumerated | **PRESENT** (85 lines) |
| `VERIFICATION.md` | absent | **still ABSENT** |
| `MANIFEST.sha256` | absent | **still ABSENT** |

**Consequence for this report.** The three "absent" rows in section 3 for
`ADMISSION.md`, `CITATION.cff`, and `CORRECTIONS.md`, and their roll-up into
must-fix **M8**, were accurate when measured and are **superseded as of 11:21**. M8
now reduces to `VERIFICATION.md` and `MANIFEST.sha256`. The remaining section 3
findings are unaffected: no tag, no GitHub Release, no archive, and no DOI still hold
(`git tag -l`, `git ls-remote --tags origin`, and `gh release list` were all empty,
and the new `CORRECTIONS.md:12` itself records tag, commit, DOI, and date as
"Pending").

**This lane did not audit the four new files.** They postdate the frozen scope of this
draft, they are the coordinating agent's in-flight work, and auditing them would
require a fresh read-only pass. Recorded only as observed facts: `ADMISSION.md:7,9`
declare candidate version `0.1.0` and planned tag `v0.1.0`, and `ADMISSION.md:43`
independently records **R1 — FAIL**, which agrees with section 3 of this report.
`CITATION.cff:5` sets `version: 0.1.0`, which addresses optional finding **O6**.

The stale-count findings in section 2 (M1–M5), the `\date{\today}` finding (M6), and
the manifest policy in section 6 were re-confirmed against the tree as of the
timestamps in the command table and are unchanged by these additions. Nothing in this
addendum alters the standing caution that **final file hashes remain invalid until the
coordinating agent freezes the candidate** — the tree demonstrably moved during this
audit, which is itself the evidence for that caution.
