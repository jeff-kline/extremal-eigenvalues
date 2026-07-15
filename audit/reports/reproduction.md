# Reproducibility

`code/run_all.py` is a one-command harness that re-runs all nine probes and checks
each against its tracked reference output in `code/out/`.

## Design

For each probe the harness:
1. backs up `code/out/probeN.txt`;
2. runs the probe as a subprocess with the same interpreter that runs the harness;
3. diffs the regenerated output against the backup — numeric fields with a combined
   relative/absolute tolerance (`1e-4` / `1e-7`) so last-digit BLAS jitter does not
   cause spurious failures, non-numeric text exactly;
4. restores the backup, leaving the working tree unchanged.

Probes 1–4 are additionally checked for the absence of any internal `FAIL` line.
`probe8b` prints to stdout only, which the harness handles. Exit status is nonzero
if any probe fails.

## Result

Executed on NumPy 2.0.2 / Python 3.9:

```
[   9.5s] probe1   PASS -- internal verdict lines OK (4 PASS, 0 FAIL)
[   3.1s] probe2   PASS -- internal verdict lines OK (4 PASS, 0 FAIL)
[  10.6s] probe3   PASS -- internal verdict lines OK (9 PASS, 0 FAIL)
[  14.9s] probe4   PASS -- internal verdict lines OK (0 PASS, 0 FAIL)
[  16.8s] probe5   PASS
[  28.8s] probe6   PASS
[  43.0s] probe7   PASS
[  10.4s] probe8   PASS
[   7.8s] probe8b  PASS

SUMMARY: 9/9 probes PASS  (total 144.9s)
```

`git status` confirmed the working tree was left unchanged afterward (no
modification to `code/out/`). (`probe4` emits no `PASS` token of its own, so its
internal-verdict line reads `0 PASS, 0 FAIL`; it passes on the full-text tolerant
diff, which is the primary check.)

## Dependencies

A static import scan of `code/*.py` shows the only third-party dependency is
**numpy**; every other import is standard-library (`math`, `os`, `time`,
`itertools`, `cmath`, `fractions`, `functools`, `subprocess`, `shutil`,
`tempfile`, `re`, `sys`). A fresh environment created with
`python -m venv .venv && .venv/bin/pip install numpy` therefore reproduces all
nine probes.

The independent audit scripts in `audit/code/` are also numpy + stdlib, except
`e7_svd_growth.py` (also `mpmath`, for high-precision constants) and
`e7_hilberdink_normgrowth.py` (also `scipy`, for a sparse-Lanczos norm estimate).

```
VERDICT
harness: code/run_all.py
probes reproduced: 9/9
dependency set: numpy 2.0.2 + Python stdlib (verified by import scan)
working tree left clean: yes
overall: REPRODUCIBLE
```
