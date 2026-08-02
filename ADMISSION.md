# Admission record

**Current verdict:** NOT YET ADMITTED

**Release state:** CANDIDATE

**Candidate version:** 0.1.0

**Planned tag:** `v0.1.0`

**Permanent archive:** Not yet created

This is the live gate record for the first stable release. Admission will mean
that the project passed its defined prior-work, consistency, reproducibility,
and archive checks against one frozen commit. It will not mean peer review, a
correctness certificate, or proof of global novelty.

## Standard applied

Jeff Kline, [“A Public Standard for This
Work”](https://jeff-kline.github.io/posts/research-program/index.html), version
0.4 draft, published August 1, 2026.

## Archive route

**Selected route:** Zenodo GitHub integration.

- The repository owner must enable `jeff-kline/extremal-eigenvalues` in Zenodo
  before the GitHub Release is created.
- The candidate contains no DOI because the integration mints it only after the
  GitHub Release.
- No separate manual Zenodo deposit may be created for this version.
- Before the GitHub Release, the public GitHub tag zipball must be downloaded
  twice and pinned with matching bytes. A separate deterministic `git archive`
  will also be generated twice, but it is not the provider byte-identity target.

## Gate status

| Gate | Status | Evidence and remaining work |
|---|---|---|
| P1 — prior work and credit | PASS | Known mechanisms, bounded source-negative findings, and supply limits are separated in `audit/PRIOR_WORK.md` and aligned with the local claim surfaces. |
| A1 — claim and artifact consistency | PASS | Local prose, proof/parameter checks, reproduction records, candidate metadata, and the live GitHub description agree materially. |
| R1 — release and stewardship | FAIL | Candidate verification, correction policy, CFF, and the complete 80-file manifest pass locally. The immutable tag, public archive, DOI, result page, and provider byte-identity checks do not yet exist. |

## Principal claim and evidence boundary

- **Proved here:** the two 2020 conjectures are settled—C-EIG is proved with a
  rate, while C-VEC is disproved and replaced; the paper also proves the stated
  interpolation, extreme-SVD, character-transfer, and obstruction results.
- **Cited inputs:** classical prime-number-theorem estimates, the 2020 matrix
  identities, Redheffer dominant-root results, and Hilberdink's section-norm
  theorem.
- **Exact computation:** determinant, inverse, characteristic-polynomial,
  kernel, and finite matrix identities where exact arithmetic is practical.
- **Floating-point computation:** representative finite cases and asymptotic
  trends; these do not replace proofs.
- **Open/conjectural:** the limit laws explicitly labeled as conjectures, the
  punctured-line research target, conductor-uniform character estimates,
  distinctness of character-family singular spectra, and the twist-constant
  questions stated in the paper.

## Supply-first assessment

Odd-prime Legendre characters form a strong independent source supply, and the
paper proves one uniform transfer theorem for every fixed nonprincipal
character. The parameter image is infinite in conductor and in the naturally
indexed matrices. Spectral inequivalence is not proved, global novelty remains
unresolved, and the construction creates no new matrix dimensions. See
`audit/PRIOR_WORK.md`.

## External-action ownership and authorization boundary

| Action | Current owner / authority |
|---|---|
| Local edits and tests | Coordinating Codex agent, within this checkout |
| Review-branch push | User; not authorized or assigned yet |
| Default-branch update | User; not authorized or assigned yet |
| Public tag | User; not authorized or assigned yet |
| GitHub Release | User; not authorized or assigned yet |
| Zenodo integration/portal | User only; agent will not open or authenticate to the portal |
| Result-site update | User; not authorized or assigned yet |

Permission for one action will not imply permission for any later action. The
coordinating agent must stop at the execution checkpoint and obtain explicit
authority before the first public mutation.

## State transitions

| State | Condition | Status |
|---|---|---|
| DRAFT → CANDIDATE | P1 and A1 pass; pre-freeze R1 artifacts and checks pass; claims are frozen. | Passed August 2, 2026 |
| CANDIDATE → TAGGED | One clean audited commit; author/committer/tagger inspected; immutable semantic tag created. | Not started |
| TAGGED → ARCHIVED | Exact tagged provider artifact is public; DOI and record metadata verified. | Not started |
| ARCHIVED → ADMITTED | Provider bytes match the pinned GitHub zipball; living metadata is reconciled; all gates pass. | Not started |

## Named residual risks

- Novelty is bounded by the recorded corpus and its access limits.
- Global priority remains unresolved beyond the bounded corpus recorded in the
  prior-work audit.
- Tag, archive, DOI, result page, and post-publication metadata remain pending.
- The release is not stable or citable until the tag and public archive have
  been verified.
