#!/usr/bin/env python3
"""
Proves check_invalid_escape_sequence() catches the shape found 2026-12-08:
a plain (non-raw) string literal carrying a bare `\\d` or `\\*`, which
compiles today with a SyntaxWarning and a future Python version turns into
a SyntaxError. ops/rotate_status_metadata.py's own docstring had two such
literals, describing a regex in prose instead of running one; both are now
fixed by doubling the backslash.

Run:  python ops/tests/test_gate_no_invalid_escape_sequences.py
"""
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.insert(0, os.path.join(ROOT, "ops"))

import preflight as P                                             # noqa: E402
import cold_read_ledger as crl                                    # noqa: E402

FAILS = []


def check(name, cond, detail=""):
    if not cond:
        FAILS.append("%s %s" % (name, detail))


BUGGY = '''
def describe():
    """Dates look like \\d{4}-\\d{2}-\\d{2}."""
    return 1
'''

FIXED_DOUBLED_BACKSLASH = '''
def describe():
    """Dates look like \\\\d{4}-\\\\d{2}-\\\\d{2}."""
    return 1
'''

FIXED_RAW_STRING = '''
def describe():
    r"""Dates look like \\d{4}-\\d{2}-\\d{2}."""
    return 1
'''

NO_ESCAPES_AT_ALL = """
def describe():
    \"\"\"No backslashes here at all.\"\"\"
    return 1
"""

VALID_ESCAPES_ONLY = """
def describe():
    \"\"\"A real newline\\n and a real tab\\t are both valid escapes.\"\"\"
    return 1
"""


def test_catches_the_real_regression_shape():
    problem = P.check_invalid_escape_sequence(BUGGY)
    check("catches-buggy", problem is not None, repr(problem))


def test_passes_the_doubled_backslash_fix():
    problem = P.check_invalid_escape_sequence(FIXED_DOUBLED_BACKSLASH)
    check("passes-doubled-backslash-fix", problem is None, repr(problem))


def test_passes_the_raw_string_fix():
    problem = P.check_invalid_escape_sequence(FIXED_RAW_STRING)
    check("passes-raw-string-fix", problem is None, repr(problem))


def test_silent_on_files_with_no_escapes():
    problem = P.check_invalid_escape_sequence(NO_ESCAPES_AT_ALL)
    check("silent-no-escapes", problem is None, repr(problem))


def test_does_not_flag_valid_escapes():
    problem = P.check_invalid_escape_sequence(VALID_ESCAPES_ONLY)
    check("silent-valid-escapes", problem is None, repr(problem))


def test_real_repository_is_currently_clean():
    """The real fix: ops/rotate_status_metadata.py had this shape (twice)
    and is now fixed. Proves the gate reads live files, not a cached
    belief that they are fine. Repo-wide (every git-tracked *.py file),
    not just ops/*.py: the gate itself was broadened the same slot this
    test file was last touched, to close the non-recursive-glob blind
    spot ops/cold_read_ledger.py's LANES history already names three
    times over.
    """
    import io as _io
    bad = []
    for rel in sorted(crl.git_tracked_py_js()):
        if not rel.endswith(".py"):
            continue
        p = os.path.join(ROOT, rel)
        src = _io.open(p, encoding="utf-8", errors="replace").read()
        problem = P.check_invalid_escape_sequence(src, p)
        if problem:
            bad.append("%s: %s" % (rel, problem))
    check("real-repo-clean", not bad, bad)


def test_gate_itself_scans_outside_ops():
    """Proves gate_no_invalid_escape_sequences() does not stop at ops/*.py:
    plants a bad-escape file under photos/ (a real tracked lane per
    ops/cold_read_ledger.py's LANES, but outside the ops/ directory the
    gate's first version globbed), confirms the gate FAILs and names it,
    then confirms removing it passes again. Exercises the real gate
    function end to end, not just the pure check_invalid_escape_sequence()
    helper the other cases use.
    """
    import subprocess
    plant_rel = os.path.join("photos", "_test_gate_outside_ops_plant.py")
    plant_abs = os.path.join(ROOT, plant_rel)
    if os.path.exists(plant_abs):
        check("gate-outside-ops-no-stale-plant", False, "stale fixture present")
        return
    try:
        with open(plant_abs, "w", encoding="utf-8") as f:
            f.write(BUGGY)
        tracked = subprocess.run(
            ["git", "ls-files", plant_rel], cwd=ROOT,
            capture_output=True, text=True, timeout=15).stdout.strip()
        if not tracked:
            subprocess.run(["git", "add", "-N", plant_rel], cwd=ROOT,
                           capture_output=True, timeout=15)
        failures = []
        orig_fail = P.fail
        P.fail = lambda name, detail: failures.append((name, detail))
        try:
            P.gate_no_invalid_escape_sequences()
        finally:
            P.fail = orig_fail
        caught = any(plant_rel in detail or
                    os.path.basename(plant_rel) in detail
                    for _, detail in failures)
        check("gate-outside-ops-catches-plant", caught, failures)
    finally:
        subprocess.run(["git", "rm", "-f", "--quiet", "--ignore-unmatch",
                        plant_rel], cwd=ROOT, capture_output=True, timeout=15)
        if os.path.exists(plant_abs):
            os.remove(plant_abs)

    failures_after = []
    orig_fail = P.fail
    P.fail = lambda name, detail: failures_after.append((name, detail))
    try:
        P.gate_no_invalid_escape_sequences()
    finally:
        P.fail = orig_fail
    check("gate-outside-ops-clean-after-removal", not failures_after,
          failures_after)


if __name__ == "__main__":
    test_catches_the_real_regression_shape()
    test_passes_the_doubled_backslash_fix()
    test_passes_the_raw_string_fix()
    test_silent_on_files_with_no_escapes()
    test_does_not_flag_valid_escapes()
    test_real_repository_is_currently_clean()
    test_gate_itself_scans_outside_ops()
    if FAILS:
        print("FAIL")
        for f in FAILS:
            print("  " + f)
        sys.exit(1)
    print("PASS  7 of 7 cases")
