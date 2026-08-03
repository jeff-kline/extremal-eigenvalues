# Admission record

**Current verdict: ADMITTED**

**Release state:** ADMITTED

**Version:** 0.1.0

**Tag:** `v0.1.0`

**Tagged commit:** `77f01e07c08db048a96dbcb136456b008d01a504`

**Version DOI:** [10.5281/zenodo.21764114](https://doi.org/10.5281/zenodo.21764114)

**Concept DOI:** [10.5281/zenodo.21764113](https://doi.org/10.5281/zenodo.21764113)

This is the live gate record for the first stable release. The project passed
its defined prior-work, consistency, reproducibility, archive, and public-
listing checks against one frozen commit. Admission does not mean peer review,
a correctness certificate, or proof of global novelty.

## Standard applied

Jeff Kline, [“A Public Standard for This
Work”](https://jeff-kline.github.io/posts/research-program/index.html), version
0.4 draft, published August 1, 2026.

## Archive route

**Selected route:** Zenodo GitHub integration.

- The repository owner enabled `jeff-kline/extremal-eigenvalues` in Zenodo; no
  separate manual deposit was created.
- GitHub Release `v0.1.0` triggered Zenodo record `21764114`.
- Two canonical GitHub API zipball downloads and Zenodo's published file are
  byte-identical: 947,730 bytes, SHA-256
  `fb74afee03c81b5263fae3c89d3e2aa5293a0c6cb1aba65c8b1ef6d2e2e8b84f`.
- Two secondary `git archive` files are byte-identical: 945,416 bytes, SHA-256
  `77c16c642a9207fcd048d2000bfe636ad2733fe3df8849ba16b258ef5d0ccd1b`.
- The web `/archive/refs/tags/` ZIP is a third valid tagged representation and
  is not the provider-identity target; its SHA-256 is
  `c7e52f57eb2809a3c10aaac6ce979742f1b719b285042b7ecdf482325c798741`.

## Gate status

| Gate | Status | Evidence and remaining work |
|---|---|---|
| P1 — prior work and credit | PASS | Known mechanisms, bounded source-negative findings, and supply limits are separated in `audit/PRIOR_WORK.md` and aligned with the local claim surfaces. |
| A1 — claim and artifact consistency | PASS | Local prose, proof/parameter checks, reproduction records, candidate metadata, and the live GitHub description agree materially. |
| R1 — release and stewardship | PASS | Reproduction, integrity, hygiene, stewardship, tag, archive, DOI, metadata, provider byte identity, and the public result listing all pass. |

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
| Default-branch update | Candidate commit pushed with explicit user authorization; this admission commit requires separate authorization before push |
| Public tag | Completed with explicit user authorization |
| GitHub Release | Completed with explicit user authorization |
| Zenodo integration/portal | User enabled integration; agent used public read-only APIs only |
| Result-site update | Completed with explicit user authorization; live site commit `cba52dd560027ed343431befaa51bff84bc1de07` verified |

Permission for one action will not imply permission for any later action. The
coordinating agent must stop at the execution checkpoint and obtain explicit
authority before the first public mutation.

## State transitions

| State | Condition | Status |
|---|---|---|
| DRAFT → CANDIDATE | P1 and A1 pass; pre-freeze R1 artifacts and checks pass; claims are frozen. | Passed August 2, 2026 |
| CANDIDATE → TAGGED | One clean audited commit; author/committer/tagger inspected; immutable semantic tag created. | Passed August 2, 2026 |
| TAGGED → ARCHIVED | Exact tagged provider artifact is public; DOI and record metadata verified. | Passed August 2, 2026 |
| ARCHIVED → ADMITTED | Provider bytes match the canonical GitHub API zipball; living metadata and the public result listing are reconciled; all gates pass. | Passed August 2, 2026 |

## Named residual risks

- Novelty is bounded by the recorded corpus and its access limits.
- Global priority remains unresolved beyond the bounded corpus recorded in the
  prior-work audit.
- The immutable tag retains honest prepublication “release candidate” wording
  and omits the DOI; the living branch supplies the active archive metadata.
