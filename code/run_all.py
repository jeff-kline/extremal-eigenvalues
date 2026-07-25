#!/usr/bin/env python3
"""run_all.py -- one-command reproducibility harness.

Re-runs each of the 11 probes (probe1.py--probe8.py, probe8b.py, probe9.py,
probe10.py)
with the SAME Python
interpreter that is running this script, and checks that the numbers each
probe produces match the tracked reference output shipped in code/out/.

Why this is needed
-------------------
Each probe writes its result to code/out/probeN.txt, overwriting whatever is
already there.  Running the probes therefore mutates the tracked reference
files.  This harness protects the working tree by:

  1. backing up the existing code/out/probeN.txt before running the probe,
  2. running the probe as a subprocess (capturing stdout/stderr),
  3. comparing what the probe produced (either the file it wrote, or -- for
     the one probe that only prints to stdout -- the captured stdout) against
     the backed-up reference, using a numeric-tolerant comparison,
  4. restoring the original file from the backup, so `git status` is
     unchanged no matter how many times this script is run.

Comparison rule
----------------
Exact byte-for-byte comparison is too strict: the same computation run
through a different NumPy build/BLAS backend can differ in the last one or
two significant digits of a floating point number (this is ordinary
floating-point non-associativity, not a bug). So each line is split into
alternating "text" and "number" tokens. Non-numeric tokens must match
exactly (so labels, formatting, PASS/FAIL words, table headers, etc. are
checked exactly). Numeric tokens are parsed as floats and compared with a
combined relative+absolute tolerance:

    |a - b| <= atol + rtol * max(|a|, |b|)

Usage
-----
    python3 run_all.py            # run from anywhere; paths are derived
                                   # from this file's own location, so it
                                   # works from the repo root or from code/.

Exits 0 iff all 11 probes PASS, else exits 1.
"""
import hashlib
import math
import os
import re
import shutil
import subprocess
import sys
import tempfile
import time

try:
    import fcntl  # POSIX only (macOS/Linux); enables the cross-run lock below.
except ImportError:  # non-POSIX (e.g. Windows): degrade to no locking.
    fcntl = None

# ----------------------------------------------------------------------
# Paths -- resolved relative to this script's own location so the harness
# works whether invoked as `python code/run_all.py` (from the repo root)
# or as `python run_all.py` (from inside code/).
# ----------------------------------------------------------------------
CODE_DIR = os.path.dirname(os.path.abspath(__file__))
OUT_DIR = os.path.join(CODE_DIR, "out")

PROBES = [
    "probe1", "probe2", "probe3", "probe4",
    "probe5", "probe6", "probe7", "probe8", "probe8b", "probe9",
    "probe10",
]

# Probes 1-4 and 9 additionally print explicit internal PASS/FAIL verdict lines
# for their own sub-checks; for these we double-check that no internal
# FAIL slipped through, on top of the full-text tolerant diff below.
INTERNAL_VERDICT_PROBES = {"probe1", "probe2", "probe3", "probe4", "probe9"}

# Per-probe wall-clock timeout (seconds). probe1 alone takes ~15s; a few
# minutes of slack per probe is generous headroom for slower machines.
TIMEOUT_S = 900

# Numeric-comparison tolerance: tolerate last-digit jitter from differing
# NumPy/BLAS builds without masking real discrepancies.
RTOL = 1e-4
ATOL = 1e-7

# Matches a wall-clock timestamp the probes prepend to progress lines, e.g.
# "[  14.4s]" -- these are run-time measurements, not results, and will
# legitimately differ between runs/machines, so they are normalized out
# before comparison.
TIME_RE = re.compile(r"\[\s*\d+\.\d+s\]")

# Matches a floating point / integer / scientific-notation number token.
NUM_RE = re.compile(r"[-+]?\d+(?:\.\d+)?(?:[eE][-+]?\d+)?")


def normalize(line):
    """Strip wall-clock timing annotations that are expected to vary."""
    return TIME_RE.sub("[ TIME ]", line)


def split_tokens(line):
    """Split a line into alternating (text, number, text, number, ...)."""
    text_parts = NUM_RE.split(line)
    num_parts = NUM_RE.findall(line)
    return text_parts, num_parts


def line_diff_reason(ref_line, gen_line, rtol=RTOL, atol=ATOL):
    """Return None if ref_line and gen_line match under numeric tolerance,
    else a short human-readable reason string."""
    ref_n = normalize(ref_line)
    gen_n = normalize(gen_line)

    ref_text, ref_nums = split_tokens(ref_n)
    gen_text, gen_nums = split_tokens(gen_n)

    if ref_text != gen_text:
        return "non-numeric text differs"
    if len(ref_nums) != len(gen_nums):
        return "different number of numeric fields"

    for a, b in zip(ref_nums, gen_nums):
        try:
            fa, fb = float(a), float(b)
        except ValueError:
            if a != b:
                return f"token mismatch {a!r} vs {b!r}"
            continue
        if math.isnan(fa) or math.isnan(fb):
            if not (math.isnan(fa) and math.isnan(fb)):
                return f"NaN mismatch {a!r} vs {b!r}"
            continue
        if math.isinf(fa) or math.isinf(fb):
            if fa != fb:
                return f"inf mismatch {a!r} vs {b!r}"
            continue
        if abs(fa - fb) > atol + rtol * max(abs(fa), abs(fb)):
            return f"numeric mismatch {fa!r} vs {fb!r} (tol {atol}+{rtol}*scale)"
    return None


def compare_text(reference, generated):
    """Compare two full text blobs line-by-line with numeric tolerance.
    Returns (ok: bool, reason: str)."""
    ref_lines = reference.splitlines()
    gen_lines = generated.splitlines()
    if len(ref_lines) != len(gen_lines):
        return False, (
            f"line count differs: reference has {len(ref_lines)}, "
            f"regenerated has {len(gen_lines)}"
        )
    for i, (r, g) in enumerate(zip(ref_lines, gen_lines), start=1):
        reason = line_diff_reason(r, g)
        if reason is not None:
            snippet_ref = r if len(r) <= 120 else r[:117] + "..."
            snippet_gen = g if len(g) <= 120 else g[:117] + "..."
            return False, (
                f"line {i}: {reason}\n"
                f"    reference : {snippet_ref}\n"
                f"    regenerated: {snippet_gen}"
            )
    return True, ""


def run_probe(name, backup_dir):
    """Run one probe end-to-end: backup reference, execute, compare,
    restore. Returns (passed: bool, reason: str)."""
    src = os.path.join(CODE_DIR, name + ".py")
    out_path = os.path.join(OUT_DIR, name + ".txt")
    backup_path = os.path.join(backup_dir, name + ".txt.bak")

    if not os.path.isfile(src):
        return False, f"probe source not found: {src}"

    had_reference = os.path.isfile(out_path)
    if had_reference:
        shutil.copy2(out_path, backup_path)
        with open(out_path, "r") as f:
            reference_text = f.read()
    else:
        reference_text = None

    t_start = time.time()
    try:
        try:
            proc = subprocess.run(
                [sys.executable, src],
                cwd=CODE_DIR,
                capture_output=True,
                text=True,
                timeout=TIMEOUT_S,
            )
        except subprocess.TimeoutExpired:
            return False, f"timed out after {TIMEOUT_S}s"

        if proc.returncode != 0:
            tail = proc.stderr.strip().splitlines()
            tail = "\n    ".join(tail[-10:]) if tail else "(no stderr)"
            return False, f"probe exited with code {proc.returncode}:\n    {tail}"

        # Determine what the probe actually produced this run: most probes
        # write code/out/probeN.txt themselves; probe8b only prints to stdout
        # (it has no OUT/file-writing code at all), so for it -- and for any
        # probe whose output file wasn't touched during this run -- fall back
        # to the captured stdout as the "generated" content.
        file_written_this_run = (
            os.path.isfile(out_path)
            and os.path.getmtime(out_path) >= t_start - 1.0
        )
        if file_written_this_run:
            with open(out_path, "r") as f:
                generated_text = f.read()
        else:
            generated_text = proc.stdout

        if reference_text is None:
            return False, "no tracked reference output to compare against"

        ok, reason = compare_text(reference_text, generated_text)

        if ok and name in INTERNAL_VERDICT_PROBES:
            if "FAIL" in generated_text:
                ok = False
                reason = "internal FAIL verdict found in probe output"
            else:
                pass_count = generated_text.count("PASS")
                reason = f"internal verdict lines OK ({pass_count} PASS, 0 FAIL)"

        return ok, reason
    finally:
        # Always restore the tracked reference -- even on KeyboardInterrupt or
        # any unexpected exception escaping the subprocess run or the
        # comparison -- so an interrupted run never leaves code/out/ modified.
        _restore(had_reference, backup_path, out_path)


def _restore(had_reference, backup_path, out_path):
    """Put code/out/probeN.txt back exactly as it was before this run."""
    if had_reference:
        shutil.copy2(backup_path, out_path)
    elif os.path.isfile(out_path):
        # The probe created a file that wasn't tracked before; remove it
        # so the working tree is left exactly as found.
        os.remove(out_path)


def _acquire_exclusive_lock():
    """Take a non-blocking, repo-scoped exclusive lock so two concurrent
    harness runs cannot race on the shared code/out/ files (each backs up and
    restores them, so overlap could restore stale content). Returns the open
    lock handle (held for the process lifetime); exits(2) if another run holds
    it. On non-POSIX platforms without fcntl (e.g. Windows), locking is skipped
    (returns None) and the harness runs unlocked, as it did before this guard."""
    if fcntl is None:
        print("note: fcntl unavailable (non-POSIX); running without the "
              "concurrency lock -- do not run two copies at once.", file=sys.stderr)
        return None
    lock_path = os.path.join(
        tempfile.gettempdir(),
        "run_all_" + hashlib.sha256(CODE_DIR.encode("utf-8")).hexdigest()[:16] + ".lock",
    )
    lock_file = open(lock_path, "w")
    try:
        fcntl.flock(lock_file.fileno(), fcntl.LOCK_EX | fcntl.LOCK_NB)
    except OSError:
        lock_file.close()
        print(
            f"another run_all.py already holds the lock ({lock_path}); refusing to\n"
            f"run concurrently because all probes share code/out/. Wait for the other\n"
            f"run to finish, or use a separate checkout.",
            file=sys.stderr,
        )
        sys.exit(2)
    return lock_file


def main():
    print(f"run_all.py: reproducibility harness for {len(PROBES)} probes")
    print(f"interpreter: {sys.executable}")
    try:
        import numpy
        print(f"numpy: {numpy.__version__}")
    except ImportError:
        print("FATAL: numpy is not importable in this interpreter", file=sys.stderr)
        sys.exit(1)
    print(f"probes directory: {os.path.basename(CODE_DIR)}/ (resolved from this script's location)")
    print()

    lock_file = _acquire_exclusive_lock()
    backup_dir = tempfile.mkdtemp(prefix="run_all_backup_")
    results = []
    t0 = time.time()
    try:
        for name in PROBES:
            t_probe = time.time()
            ok, reason = run_probe(name, backup_dir)
            dt = time.time() - t_probe
            status = "PASS" if ok else "FAIL"
            print(f"[{dt:6.1f}s] {name:8s} {status} -- {reason}")
            results.append((name, ok))
    finally:
        shutil.rmtree(backup_dir, ignore_errors=True)
        if lock_file is not None:
            fcntl.flock(lock_file.fileno(), fcntl.LOCK_UN)
            lock_file.close()

    total_dt = time.time() - t0
    n_pass = sum(1 for _, ok in results if ok)
    n_total = len(results)
    print()
    print(f"SUMMARY: {n_pass}/{n_total} probes PASS  (total {total_dt:.1f}s)")

    if n_pass != n_total:
        failed = ", ".join(name for name, ok in results if not ok)
        print(f"FAILED: {failed}", file=sys.stderr)
        sys.exit(1)
    sys.exit(0)


if __name__ == "__main__":
    main()
