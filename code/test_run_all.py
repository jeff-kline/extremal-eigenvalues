#!/usr/bin/env python3
"""test_run_all.py -- regression test for the run_all.py hardening.

Checks the two robustness properties of the reproducibility harness:

  P1  An interrupt/exception mid-probe still restores code/out/ (the restore is
      in a per-probe finally). We run probe1 for real, then raise
      KeyboardInterrupt from a patched compare_text -- i.e. after the probe has
      already rewritten code/out/probe1.txt -- and assert the tracked reference
      is restored byte-for-byte.

  P2  A second concurrent harness invocation is refused (exit status 2) while a
      first holds the repo-scoped lock. Skipped automatically on non-POSIX
      platforms that lack fcntl (where locking degrades to a no-op by design).

Paths are derived from this file's location, so it runs from any checkout on
macOS/Linux:  python code/test_run_all.py   (exit 0 iff both checks pass).
"""
import hashlib
import os
import subprocess
import sys
import tempfile

CODE_DIR = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, CODE_DIR)
import run_all  # noqa: E402


def test_p1_restore_on_interrupt():
    out = os.path.join(run_all.OUT_DIR, "probe1.txt")
    before = hashlib.sha256(open(out, "rb").read()).hexdigest()

    orig = run_all.compare_text
    run_all.compare_text = lambda *a, **k: (_ for _ in ()).throw(KeyboardInterrupt())
    bd = tempfile.mkdtemp(prefix="test_run_all_")
    interrupted = False
    try:
        run_all.run_probe("probe1", bd)
    except KeyboardInterrupt:
        interrupted = True
    finally:
        run_all.compare_text = orig

    after = hashlib.sha256(open(out, "rb").read()).hexdigest()
    ok = interrupted and before == after
    print(f"[P1] interrupt mid-probe -> restored={before == after} "
          f"interrupted={interrupted}: {'PASS' if ok else 'FAIL'}")
    return ok


def test_p2_concurrent_refused():
    if run_all.fcntl is None:
        print("[P2] fcntl unavailable (non-POSIX); locking is a no-op here: SKIP")
        return True
    held = run_all._acquire_exclusive_lock()
    try:
        child = subprocess.run(
            [sys.executable, "-c",
             "import sys; sys.path.insert(0, %r); import run_all; "
             "run_all._acquire_exclusive_lock(); print('GOT-LOCK')" % CODE_DIR],
            capture_output=True, text=True,
        )
        ok = child.returncode == 2 and "GOT-LOCK" not in child.stdout
        print(f"[P2] second concurrent run -> rc={child.returncode} (expect 2): "
              f"{'PASS' if ok else 'FAIL'}")
        return ok
    finally:
        run_all.fcntl.flock(held.fileno(), run_all.fcntl.LOCK_UN)
        held.close()


def main():
    results = [test_p1_restore_on_interrupt(), test_p2_concurrent_refused()]
    ok = all(results)
    print("OVERALL:", "PASS" if ok else "FAIL")
    sys.exit(0 if ok else 1)


if __name__ == "__main__":
    main()
