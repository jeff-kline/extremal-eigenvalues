# Reproducing the numerical checks

Everything in `code/` uses NumPy and the Python standard library. The release
candidate was tested with Python 3.9.6 and NumPy 2.0.2; `requirements.txt` pins
that NumPy version.

## One command

```sh
python3 -m venv .venv
.venv/bin/pip install -r requirements.txt
.venv/bin/python code/run_all.py
```

`run_all.py` runs eleven probes: `probe1.py` through `probe8.py`, `probe8b.py`,
`probe9.py`, and `probe10.py`. It compares each result with the tracked reference
in `code/out/`, then restores that reference even after an interruption or error.
On macOS and Linux, a repository-scoped lock prevents concurrent harness runs
from racing on those files. Numeric fields are compared with a small tolerance
to allow harmless platform and BLAS variation. Exit status is zero only when all
eleven probes pass.

The complete suite took 181–186 seconds in two release-candidate runs on the
tested Darwin/Python 3.9.6/NumPy 2.0.2 environment. Slower machines may take
longer; the internal 900-second limit applies separately to each probe.

```text
run_all.py: reproducibility harness for 11 probes
...
SUMMARY: 11/11 probes PASS
```

## What each probe guards

| Probe | Result |
| --- | --- |
| `probe1`, `probe2` | smallest-eigenvalue asymptotics (C-EIG) |
| `probe3` | corrected eigenvector expansion (C-VEC) |
| `probe4` | Redheffer small-eigenvalue product |
| `probe5` | the `σ`-family |
| `probe6`, `probe7` | extreme singular values for real and complex `s` |
| `probe8`, `probe8b` | singular vectors, the exact identity, and the spectrum trichotomy |
| `probe9` | fixed-character determinant/inverse transfer and bounded quadratic/complex-character controls |
| `probe10` | Liouville-twist obstruction, reciprocity, and calibration of `K_s` |

Saved outputs contain timing fields and are therefore not expected to be
byte-identical after regeneration. The harness normalizes timing and performs the
intended comparison. Numerics verify the tested cases; they do not prove an
asymptotic statement.

## Harness regression checks

```sh
.venv/bin/python code/test_run_all.py
```

This checks restoration after interruption and refusal of a concurrent run.

## Independent verification layer

`audit/code/` contains from-scratch checks that do not import the project probes.
For example:

```sh
.venv/bin/python audit/code/e1_charpoly.py
```

For the full optional audit environment, install:

```sh
.venv/bin/pip install -r requirements-audit.txt
```

`audit/code/e7_svd_growth.py` uses mpmath.
`audit/code/e7_hilberdink_normgrowth.py` and `audit/code/e12_twist.py` use SciPy.
