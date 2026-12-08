#!/usr/bin/env python3
"""
Prove ops/ship.py refuses a commit message GitHub would read as closing an
issue, unless --allow-close-keyword is given.

Found live, 2026-12-08: a PM check-in committed with the message "...cadence
fix #67 remains the only unblocked lever", and GitHub's own closing-keyword
matcher (close/closes/closed, fix/fixes/fixed, resolve/resolves/resolved
immediately before "#N") auto-closed issue #67 on push. The issue had not
been resolved; the live Routines it was about were never actually edited.
Nobody caught it until a later cycle noticed by hand. Reproduced directly
in an isolated sandbox repo here, driving the actual shipped ops/ship.py.

Run:  python ops/tests/test_ship_closing_keyword_guard.py
"""
from __future__ import annotations

import os
import shutil
import subprocess
import sys
import tempfile

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
SHIP = os.path.join(ROOT, "ops", "ship.py")
SYNC = os.path.join(ROOT, "ops", "sync_push.py")


def git(cwd, *a, check=True):
    p = subprocess.run(["git"] + list(a), cwd=cwd, capture_output=True, text=True)
    if check and p.returncode != 0:
        raise RuntimeError("git %s (in %s) failed: %s" % (" ".join(a), cwd, p.stderr))
    return p


def make_repo(base: str):
    repo = os.path.join(base, "repo")
    origin = os.path.join(base, "origin.git")
    os.makedirs(os.path.join(repo, "ops"))
    shutil.copy(SHIP, os.path.join(repo, "ops", "ship.py"))
    shutil.copy(SYNC, os.path.join(repo, "ops", "sync_push.py"))
    with open(os.path.join(repo, "README.md"), "w") as f:
        f.write("base\n")
    with open(os.path.join(repo, ".gitignore"), "w") as f:
        f.write("__pycache__/\n")
    git(repo, "init", "-q", "-b", "main")
    git(repo, "config", "user.email", "test@example.com")
    git(repo, "config", "user.name", "test")
    git(repo, "config", "gc.auto", "0")
    git(repo, "add", "-A")
    git(repo, "commit", "-q", "-m", "base")

    git(base, "init", "-q", "--bare", origin)
    git(origin, "config", "gc.auto", "0")
    git(repo, "remote", "add", "origin", origin)
    git(repo, "push", "-q", "origin", "main")
    return repo, origin


def origin_head(origin: str) -> str:
    p = subprocess.run(["git", "--git-dir", origin, "rev-parse", "main"],
                       capture_output=True, text=True)
    return p.stdout.strip()


def run_ship(repo: str, msg: str, extra=()) -> subprocess.CompletedProcess:
    return subprocess.run(
        [sys.executable, "ops/ship.py", "-m", msg, "--no-deploy", *extra],
        cwd=repo, capture_output=True, text=True, timeout=60)


def case_refuses_fix_keyword() -> str:
    """The exact live shape: "fix #N" inside a longer sentence."""
    with tempfile.TemporaryDirectory() as base:
        repo, origin = make_repo(base)
        before = origin_head(origin)
        with open(os.path.join(repo, "README.md"), "a") as f:
            f.write("change\n")

        r = run_ship(repo, "cadence fix #67 remains the only unblocked lever")

        after = origin_head(origin)
        if after != before:
            return "ship.py pushed a close-keyword commit to origin: %s -> %s" % (
                before, after)
        if r.returncode == 0:
            return "ship.py should refuse (exit nonzero); got exit 0: %r" % r.stdout
        if "REFUSING" not in r.stdout:
            return "refusal should say REFUSING: %r" % r.stdout
        return ""


def case_refuses_closes_resolved_variants() -> str:
    with tempfile.TemporaryDirectory() as base:
        repo, _ = make_repo(base)
        with open(os.path.join(repo, "README.md"), "a") as f:
            f.write("change\n")
        for msg in ["this closes #12 for good",
                    "resolved #3 after the owner replied",
                    "Fixes #99"]:
            r = run_ship(repo, msg)
            if r.returncode == 0:
                return "should refuse %r; got exit 0: %r" % (msg, r.stdout)
        return ""


def case_allows_safe_reference() -> str:
    """Referencing an issue without a closing keyword must still ship."""
    with tempfile.TemporaryDirectory() as base:
        repo, origin = make_repo(base)
        before = origin_head(origin)
        with open(os.path.join(repo, "README.md"), "a") as f:
            f.write("change\n")

        r = run_ship(repo, "see issue #67 for the still-open ask")

        after = origin_head(origin)
        if r.returncode != 0:
            return "safe reference should ship; exit=%d stderr=%r" % (
                r.returncode, r.stderr)
        if after == before:
            return "safe reference did not actually push"
        return ""


def case_refuses_preexisting_commit_body() -> str:
    """The real 2026-12-08 recurrence: a commit made with plain `git commit`
    (not through ship.py -m) whose multi-line BODY, not its subject, quotes
    the close-keyword pattern. ship.py is then called only to push it
    (no -m, since there is nothing left to stage), which must still refuse."""
    with tempfile.TemporaryDirectory() as base:
        repo, origin = make_repo(base)
        before = origin_head(origin)
        with open(os.path.join(repo, "README.md"), "a") as f:
            f.write("change\n")
        git(repo, "add", "-A")
        git(repo, "commit", "-q", "-m", "Guard against the keyword bug",
            "-m", "Issue #67 auto-closed because a message read "
                  "\"...cadence fix #67 remains the only unblocked lever\".")

        r = subprocess.run(
            [sys.executable, "ops/ship.py", "--no-deploy"],
            cwd=repo, capture_output=True, text=True, timeout=60)

        after = origin_head(origin)
        if after != before:
            return "ship.py pushed a close-keyword commit body to origin: %s -> %s" % (
                before, after)
        if r.returncode == 0:
            return "ship.py should refuse (exit nonzero); got exit 0: %r" % r.stdout
        if "REFUSING" not in r.stdout:
            return "refusal should say REFUSING: %r" % r.stdout
        return ""


def case_override_flag_allows_it() -> str:
    """--allow-close-keyword lets a genuine close through."""
    with tempfile.TemporaryDirectory() as base:
        repo, origin = make_repo(base)
        before = origin_head(origin)
        with open(os.path.join(repo, "README.md"), "a") as f:
            f.write("change\n")

        r = run_ship(repo, "fixes #67, routines repointed",
                     extra=("--allow-close-keyword",))

        after = origin_head(origin)
        if r.returncode != 0:
            return "override should ship; exit=%d stderr=%r" % (
                r.returncode, r.stderr)
        if after == before:
            return "override did not actually push"
        return ""


def main() -> int:
    cases = [
        ("refuses a mid-sentence 'fix #N'", case_refuses_fix_keyword),
        ("refuses closes/resolved/Fixes variants", case_refuses_closes_resolved_variants),
        ("allows a safe non-keyword reference", case_allows_safe_reference),
        ("refuses a pre-existing commit whose body hits the pattern",
         case_refuses_preexisting_commit_body),
        ("--allow-close-keyword lets a genuine close through", case_override_flag_allows_it),
    ]
    fails = []
    for name, fn in cases:
        msg = fn()
        if msg:
            fails.append("%s: %s" % (name, msg))

    if fails:
        print("FAIL: %d of %d cases" % (len(fails), len(cases)))
        for f in fails:
            print(" -", f)
        return 1
    print("PASS: %d of %d cases" % (len(cases), len(cases)))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
