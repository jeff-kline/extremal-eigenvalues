# Reproducibility report

`code/run_all.py` runs eleven numerical probes and checks each against its
tracked reference output in `code/out/`.

## Design

For each probe, the harness:

1. backs up the tracked reference output;
2. runs the probe with the harness's Python interpreter;
3. compares nonnumeric text exactly and numeric fields with relative tolerance
   `1e-4` and absolute tolerance `1e-7`;
4. restores the tracked reference in a `finally` block.

Probes 1–4 and 9 are also checked for internal `FAIL` verdicts. A POSIX file lock
prevents two harness runs from writing the reference files concurrently. The
separate `code/test_run_all.py` script exercises interruption recovery and lock
refusal.

## Release-candidate result

Coordinating run, Python 3.9.6 and NumPy 2.0.2 on Darwin 25.5.0:

```text
[  14.7s] probe1   PASS -- internal verdict lines OK (4 PASS, 0 FAIL)
[   5.2s] probe2   PASS -- internal verdict lines OK (4 PASS, 0 FAIL)
[  15.3s] probe3   PASS -- internal verdict lines OK (9 PASS, 0 FAIL)
[  23.8s] probe4   PASS -- internal verdict lines OK (0 PASS, 0 FAIL)
[  25.6s] probe5   PASS
[  30.5s] probe6   PASS
[  40.4s] probe7   PASS
[  13.5s] probe8   PASS
[  10.3s] probe8b  PASS
[   0.4s] probe9   PASS -- internal verdict lines OK (7 PASS, 0 FAIL)
[   1.3s] probe10  PASS

SUMMARY: 11/11 probes PASS  (total 181.1s)
```

A process-separated AI release-mechanics lane reran the same command with the
same NumPy version and obtained `11/11` in 186.1 seconds. This is corroborating
process evidence, not independent peer review. Both runs left `code/out/`
unchanged.

## Dependencies and interpretation

The project probes use NumPy plus the standard library. The tested dependency is
`numpy==2.0.2`, pinned in `requirements.txt`. Three optional audit scripts also use
SciPy or mpmath, pinned separately in `requirements-audit.txt` and documented in
`code/REPRODUCE.md`.

The tracked outputs include elapsed-time annotations. Their manifest hashes pin
the release's reference bytes; regenerated outputs need not have the same hashes.
The reproducibility verdict is instead the harness's tolerant comparison and exit
status.

```text
VERDICT
harness: code/run_all.py
probes reproduced: 11/11
tested environment: Python 3.9.6, NumPy 2.0.2, Darwin 25.5.0
working tree changed by harness: no
overall: REPRODUCIBLE WITH STATED TOLERANCES
```
