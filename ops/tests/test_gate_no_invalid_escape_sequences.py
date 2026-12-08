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
    belief that they are fine.
    """
    import glob
    import io as _io
    bad = []
    for p in sorted(glob.glob(os.path.join(ROOT, "ops", "*.py"))):
        src = _io.open(p, encoding="utf-8", errors="replace").read()
        problem = P.check_invalid_escape_sequence(src, p)
        if problem:
            bad.append("%s: %s" % (os.path.basename(p), problem))
    check("real-repo-clean", not bad, bad)


if __name__ == "__main__":
    test_catches_the_real_regression_shape()
    test_passes_the_doubled_backslash_fix()
    test_passes_the_raw_string_fix()
    test_silent_on_files_with_no_escapes()
    test_does_not_flag_valid_escapes()
    test_real_repository_is_currently_clean()
    if FAILS:
        print("FAIL")
        for f in FAILS:
            print("  " + f)
        sys.exit(1)
    print("PASS  6 of 6 cases")
