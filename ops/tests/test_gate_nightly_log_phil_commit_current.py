#!/usr/bin/env python3
"""
Prove ops/preflight.py's gate_nightly_log_phil_commit_current() (via its pure
logic, nightly_log_phil_commit_mismatch()) can actually fail when the newest
ops/NIGHTLY-LOG.md entry claims a stale "last Phil commit" hash, and stays
clean on every honest shape.

Found live 2026-12-17 (~09:4x slot): the newest entries at 07:1x, 07:4x, 08:1x
and 09:1x each wrote "last real Phil commit still `43624a9c1` (2026-11-01),
now 46 days of owner silence", even though Phil had committed `bf36e65af`
("Pause owner status emails at Phil's request") on 2026-12-16, and an earlier
cycle the same day had already found that commit and retired the "46 days"
framing. Four consecutive entries regressed back to the stale claim anyway.
Nothing mechanical checked for it until this gate.

Run:  python ops/tests/test_gate_nightly_log_phil_commit_current.py
"""
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.insert(0, os.path.join(ROOT, "ops"))

import preflight                                               # noqa: E402

REAL_LATEST = "bf36e65af4b9ae62aaeade3c47cbc868c4221908"


def entry(body: str) -> str:
    return "## 2026-12-17, scheduled operator cycle: %s\n\nHANDOFF-FILES: none\n" % body


def main() -> int:
    fails = []

    # 1. The real live shape: cites a stale hash, with backticks.
    log = entry("Last real Phil commit still `43624a9c1` (2026-11-01), "
                 "now 46 days of owner silence.")
    problem = preflight.nightly_log_phil_commit_mismatch(log, REAL_LATEST)
    if not problem or "43624a9c1" not in problem or REAL_LATEST[:9] not in problem:
        fails.append("stale backticked hash did not fire: %r" % problem)

    # 2. Same claim, no backticks: must still fire.
    log_no_ticks = entry("Last real Phil commit still 43624a9c1 (2026-11-01), "
                          "46 days silent.")
    problem = preflight.nightly_log_phil_commit_mismatch(log_no_ticks, REAL_LATEST)
    if not problem:
        fails.append("stale hash without backticks did not fire: %r" % problem)

    # 3. The correct, current hash cited: must NOT fire.
    good_log = entry("Last real Phil commit still `bf36e65af` (2026-12-16), "
                      "already actioned.")
    problem = preflight.nightly_log_phil_commit_mismatch(good_log, REAL_LATEST)
    if problem:
        fails.append("correct current hash wrongly fired: %r" % problem)

    # 4. "none from Phil since `<hash>`" is a different claim (about issue
    #    comments, not the commit log) and should not be read as a
    #    "last Phil commit" assertion at all, even when the hash is stale.
    since_log = entry("Re-pulled all 31 open issues live: none from Phil "
                       "since `43624a9c1`.")
    problem = preflight.nightly_log_phil_commit_mismatch(since_log, REAL_LATEST)
    if problem:
        fails.append("'none from Phil since' wrongly read as a last-commit "
                     "claim: %r" % problem)

    # 5. No mention of a Phil commit at all: must NOT fire.
    plain_log = entry("Closed one due backlog rotation, nothing else.")
    problem = preflight.nightly_log_phil_commit_mismatch(plain_log, REAL_LATEST)
    if problem:
        fails.append("entry with no Phil-commit mention wrongly fired: %r"
                     % problem)

    # 6. The stale claim sits in an OLDER entry, not the newest: must NOT
    #    fire, since only the newest entry's own claim is checked.
    two_entries = entry("Closed one due rotation, nothing else.") + "\n" + \
        entry("Last real Phil commit still `43624a9c1` (2026-11-01).")
    problem = preflight.nightly_log_phil_commit_mismatch(two_entries, REAL_LATEST)
    if problem:
        fails.append("stale claim in an older entry wrongly fired: %r" % problem)

    # 7. actual_latest_hash unknown (git call failed in a sandbox): must
    #    NOT fire, since there is nothing honest to compare against.
    problem = preflight.nightly_log_phil_commit_mismatch(log, None)
    if problem:
        fails.append("unknown actual hash wrongly fired: %r" % problem)

    if fails:
        print("FAIL:")
        for f in fails:
            print(" -", f)
        return 1
    print("OK: 7/7 cases")
    return 0


if __name__ == "__main__":
    sys.exit(main())
