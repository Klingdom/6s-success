#!/usr/bin/env python3
"""
Prove preflight.deploy_gap_material_commits() reads the real tree diff,
not just whether commits touched site/ or Dockerfile.

Found live 2026-12-10, scheduled operator cycle, reading rather than
trusting a PM check-in's own "2 commits pending" claim (STATUS.md
BLOCKER-001, GitHub issue #68, OWNER-ACTIONS.md item 26): `git log`
correctly named two real commits that each touched
site/home-office-deck.html and site/build-id.txt, but the two were an
exact round trip, one accidentally reverting an asset fingerprint to a
stale value, the next fixing it straight back. `git diff
verdict_commit..HEAD -- site/ Dockerfile` was completely empty against
the real repository: the tree at HEAD was byte-identical to the tree
already confirmed deployed, so there was nothing to redeploy at all.
The old implementation only ever listed commits that touched those
paths, which is a count, not a read of the actual content (CLAUDE.md
5c), and it could not tell a round trip from a real pending change.

This test does not depend on this repository's own history, which keeps
moving: it builds a disposable git repo with exactly this shape (a
commit that changes a watched path, a second commit that reverts it
byte-for-byte) and proves the function returns no gap for the round
trip, while still returning the real commit for a genuine, un-reverted
change to the same path.

Run:  python ops/tests/test_deploy_gap_material_commits.py
"""
import os
import shutil
import subprocess
import sys
import tempfile

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.insert(0, os.path.join(ROOT, "ops"))

import preflight                                               # noqa: E402


def run(repo, *args):
    subprocess.run(["git"] + list(args), cwd=repo, check=True,
                    capture_output=True, text=True)


def commit(repo, msg):
    run(repo, "commit", "--quiet", "-m", msg)
    return subprocess.run(
        ["git", "rev-parse", "HEAD"], cwd=repo,
        capture_output=True, text=True, check=True,
    ).stdout.strip()


def main() -> int:
    fails = []
    tmp = tempfile.mkdtemp(prefix="deploy_gap_test_")
    try:
        run(tmp, "init", "--quiet", "-b", "main")
        run(tmp, "config", "user.email", "test@example.com")
        run(tmp, "config", "user.name", "Test")
        os.makedirs(os.path.join(tmp, "site"))

        with open(os.path.join(tmp, "site", "page.html"), "w") as f:
            f.write("original\n")
        run(tmp, "add", "-A")
        base = commit(tmp, "base")

        # A real change: must be reported.
        with open(os.path.join(tmp, "site", "page.html"), "w") as f:
            f.write("changed\n")
        run(tmp, "add", "-A")
        real_change = commit(tmp, "real change")

        got = _call_in(tmp, base)
        if got != [real_change]:
            fails.append(
                "genuine site/ change: expected [%s], got %r"
                % (real_change, got))

        # A round trip on top: reverts page.html back to "original" byte
        # for byte. git log still lists two commits touching site/, but
        # the real tree at HEAD now matches `base` exactly.
        with open(os.path.join(tmp, "site", "page.html"), "w") as f:
            f.write("original\n")
        run(tmp, "add", "-A")
        commit(tmp, "revert back")

        got = _call_in(tmp, base)
        if got != []:
            fails.append(
                "round trip (two real commits, zero net diff): expected "
                "[], got %r (counting commits instead of reading the "
                "tree diff would wrongly report a pending gap here)"
                % got)

        # Confirm the raw commit-counting behaviour this guards against
        # really would have found two commits here, so the test is
        # proving something real, not a vacuous pass.
        raw = subprocess.run(
            ["git", "log", "--format=%H", "%s..HEAD" % base, "--", "site/"],
            cwd=tmp, capture_output=True, text=True, check=True,
        ).stdout.splitlines()
        if len(raw) != 2:
            fails.append(
                "test setup did not produce the intended shape: expected "
                "git log to list 2 commits touching site/ for the round "
                "trip, got %d" % len(raw))
    finally:
        shutil.rmtree(tmp, ignore_errors=True)

    if fails:
        print("FAIL")
        for f in fails:
            print(" -", f)
        return 1
    print("PASS: 3 checks")
    return 0


def _call_in(repo, verdict_commit):
    """Run the real function against a different working tree, since
    preflight.ROOT is fixed at import time to this repository's own
    checkout."""
    import unittest.mock as mock
    with mock.patch.object(preflight, "ROOT", repo):
        return preflight.deploy_gap_material_commits(verdict_commit)


if __name__ == "__main__":
    sys.exit(main())
