#!/usr/bin/env python3
"""
Prove ops/preflight.py's newest_nightly_log_entry_date_stale() catches a
newest ops/NIGHTLY-LOG.md entry whose heading date does not match the
real date, and prove ops/nightly_log.py's stamp_real_date() fixes that
class of mistake at the source.

Both were added 2026-12-20 as a preventive measure: no mislabeled entry
was actually found live in the committed log (see each function's own
docstring). This tests the pure logic with synthetic text, so it never
touches the real committed log.

Run:  python ops/tests/test_gate_nightly_log_date_current.py
"""
import datetime as dt
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.insert(0, os.path.join(ROOT, "ops"))

import preflight                                               # noqa: E402
import nightly_log                                              # noqa: E402

HEADER = "# Nightly log\n\nOne entry per unattended pass, newest first.\n\n"


def main() -> int:
    fails = []
    f = preflight.newest_nightly_log_entry_date_stale
    now = dt.datetime(2026, 12, 20, 2, 30, tzinfo=dt.timezone.utc)

    # 1. The real defect shape: newest entry dated 15 days stale.
    log = HEADER + (
        "## PM check-in, 2026-12-05 (~02:4x slot)\n\n"
        "HANDOFF-FILES: none\n\nNothing new.\n"
    )
    if f(log, now) is None:
        fails.append("a newest entry dated 15 days stale should be "
                      "flagged")

    # 2. Newest entry dated today: fine.
    log_today = HEADER + (
        "## PM check-in, 2026-12-20 (~02:4x slot)\n\n"
        "HANDOFF-FILES: none\n\nNothing new.\n"
    )
    if f(log_today, now) is not None:
        fails.append("a newest entry dated today should not be flagged")

    # 3. Newest entry one day off (UTC midnight edge): tolerated.
    log_yesterday = HEADER + (
        "## PM check-in, 2026-12-19 (~23:5x slot)\n\n"
        "HANDOFF-FILES: none\n\nNothing new.\n"
    )
    if f(log_yesterday, now) is not None:
        fails.append("a newest entry one day off should be tolerated")

    # 4. Newest entry with no date token at all: nothing to check.
    log_no_date = HEADER + (
        "## PM check-in (~02:4x slot)\n\nHANDOFF-FILES: none\n\n"
        "Nothing new.\n"
    )
    if f(log_no_date, now) is not None:
        fails.append("a newest entry with no date token should not be "
                      "flagged")

    # 5. stamp_real_date() fixes a wrong date in a --title string.
    import unittest.mock as mock
    with mock.patch("nightly_log.dt") as fake_dt:
        fake_dt.datetime.now.return_value = now
        fake_dt.timezone = dt.timezone
        stamped = nightly_log.stamp_real_date(
            "PM check-in, 2026-12-05 (~02:4x slot)")
    if stamped != "PM check-in, 2026-12-20 (~02:4x slot)":
        fails.append("stamp_real_date() should overwrite a wrong date "
                      "with the real one, got %r" % stamped)

    # 6. stamp_real_date() leaves a title with no date token alone.
    unstamped = nightly_log.stamp_real_date("PM check-in (~02:4x slot)")
    if unstamped != "PM check-in (~02:4x slot)":
        fails.append("stamp_real_date() should leave a title with no "
                      "date token unchanged, got %r" % unstamped)

    if fails:
        print("FAIL")
        for fmsg in fails:
            print("  -", fmsg)
        return 1
    print("OK  newest_nightly_log_entry_date_stale / stamp_real_date: "
          "6/6 cases pass")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
