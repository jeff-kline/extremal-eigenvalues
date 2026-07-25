# Reproducing the numerical checks

Everything in `code/` runs on **NumPy only** plus the Python standard library.

## One command

```
python3 -m venv .venv
.venv/bin/pip install numpy
.venv/bin/python code/run_all.py
```

`run_all.py` re-runs all ten probes (`probe1.py`–`probe8.py`, `probe8b.py`,
and `probe9.py`), compares each
one's output against the tracked reference in `code/out/`, and prints a
`PASS`/`FAIL` line per probe followed by `SUMMARY: k/10 probes PASS`. It backs up
and restores `code/out/` so your working tree is left unchanged — the restore runs
in a per-probe `finally`, so even an interrupt (Ctrl-C) or unexpected error leaves
`code/out/` untouched — and it takes a repo-scoped exclusive lock so two runs
cannot race on the shared `code/out/` files (a second concurrent run exits with
status 2). The lock uses `fcntl`, so it is active on **macOS/Linux (POSIX)**; on
platforms without `fcntl` (e.g. Windows) the harness runs unlocked (as before) and
prints a note — run only one copy at a time there. It compares
numeric fields with a small tolerance so last-digit floating-point differences
between platforms/BLAS builds do not cause spurious failures. Exit status is 0
iff all ten pass. (The script's internal `TIMEOUT_S = 900` is a per-probe
safety ceiling for slow machines, not the expected runtime.)

Expected (~150s / ≈2.5 minutes total, measured wall-clock in a fresh venv):

```
run_all.py: reproducibility harness for 10 probes
...
[   ~9s] probe1   PASS -- internal verdict lines OK
...
SUMMARY: 10/10 probes PASS
```

## What each probe guards

| Probe | Result |
| --- | --- |
| `probe1`, `probe2` | smallest-eigenvalue asymptotics (C-EIG) |
| `probe3` | corrected eigenvector expansion (C-VEC) |
| `probe4` | Redheffer small-eigenvalue product |
| `probe5` | the `σ`-family |
| `probe6`, `probe7` | extreme singular values (real and complex `s`) |
| `probe8`, `probe8b` | singular vectors, the exact identity, spectrum trichotomy |
| `probe9` | Dirichlet-character determinant/inverse transfer, quadratic smallest singular value, and a complex-character extreme-value/minimal-pair/C10 control |
| `probe10` | Liouville-twist obstruction (bit-exact at real `s`), divisor/squarefree reciprocity, the surviving all-ones-row channel, and the calibration of `K_s` against its Haar mean and absolute floor |

Saved reference outputs are in `code/out/`. The numerics **verify**; they do not
prove — an asymptotic regime unreachable at any computable `n` cannot be checked
numerically.

## Independent verification layer

`audit/code/` holds independent, from-scratch checks written without reusing these
probes (see [`../AUDIT.md`](../AUDIT.md)). Run them from that directory, e.g.

```
.venv/bin/python audit/code/e1_charpoly.py
```

All use NumPy only, **except** `audit/code/e7_svd_growth.py` (also needs `mpmath`)
and `audit/code/e7_hilberdink_normgrowth.py` (also needs `scipy`). To run those
two: `.venv/bin/pip install scipy mpmath`.
