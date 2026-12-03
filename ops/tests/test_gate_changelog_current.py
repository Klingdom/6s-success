#!/usr/bin/env python3
"""
Prove ops/preflight.py's gate_changelog_current() can actually fail, and
that it does not fire on an ordinary short lag.

Found 2026-09-12: CHANGELOG.md's own "Last updated" line read 2026-08-17,
26 days behind roughly 40 shipped items, silent the whole time despite its
own section 102 promising updates per material change and a weekly review.
Backfilled with real entries (section 105); this gate is the mechanical
backstop so the same silence cannot recur unnoticed.

Run:  python ops/tests/test_gate_changelog_current.py
"""
import datetime as dt
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.insert(0, os.path.join(ROOT, "ops"))

import preflight                                               # noqa: E402


def main() -> int:
    fails = []
    today = dt.date(2026, 9, 12)

    # 1. 30 days stale: past the 21-day threshold, must report a gap.
    text_stale = "**Last updated:** 2026-08-13"
    gap = preflight.changelog_staleness(text_stale, today)
    if gap != 30:
        fails.append("30-day case: expected gap 30, got %r" % (gap,))

    # 2. 10 days stale: an ordinary short lag between deliberate updates,
    #    must not read as the same defect a 30-day silence is.
    text_fresh = "**Last updated:** 2026-09-02"
    gap2 = preflight.changelog_staleness(text_fresh, today)
    if gap2 != 10:
        fails.append("10-day case: expected gap 10, got %r" % (gap2,))

    # 3. Exactly at the boundary (21 days): the gate itself treats this as
    #    not-yet-stale (> 21, not >= 21), so the pure function must still
    #    return the real number and let gate_changelog_current's own
    #    comparison decide.
    text_boundary = "**Last updated:** 2026-08-22"
    gap3 = preflight.changelog_staleness(text_boundary, today)
    if gap3 != 21:
        fails.append("boundary case: expected gap 21, got %r" % (gap3,))

    # 4. Missing date entirely: must return None, never a fabricated number.
    gap4 = preflight.changelog_staleness("no date here", today)
    if gap4 is not None:
        fails.append("missing-date case: expected None, got %r" % (gap4,))

    # 5. Reproduce the real 2026-09-12 bug directly against a frozen copy
    #    of the pre-fix line, to prove this shape actually fails loudly.
    pre_fix_text = "**Last updated:** 2026-08-17"
    real_gap = preflight.changelog_staleness(pre_fix_text, today)
    if real_gap is None or real_gap <= 21:
        fails.append(
            "real pre-fix date (2026-08-17) should read as stale against "
            "2026-09-12, got gap=%r" % (real_gap,))

    # 6. The live file itself must parse.
    live_path = os.path.join(ROOT, "CHANGELOG.md")
    live_text = open(live_path, encoding="utf-8").read()
    if not re.search(r"\*\*Last updated:\*\*\s*\d{4}-\d{2}-\d{2}", live_text):
        fails.append("live CHANGELOG.md has no parseable 'Last updated' line")

    # 7-10. changelog_latest_entry_date / changelog_entry_mismatch: the
    # defect found 2026-12-03. Commit f4a72075b (2026-11-19) bumped
    # CHANGELOG.md's 'Last updated' line from 2026-10-28 to 2026-11-19 and
    # claimed 4 new CHG entries in its own commit message and
    # ops/NIGHTLY-LOG.md, but the diff it actually shipped touched only
    # the date line; gate_changelog_current stayed silent on that false
    # date for two weeks because it only ever checked the prose line
    # against the calendar, never against the file's own entries.

    # 7. A single-date entry: the latest date is just that date.
    one = ("## CHG-2026-0001: x\n\n**Date:** 2026-10-27 **Category:** X "
           "**Type:** FIXED\n")
    d = preflight.changelog_latest_entry_date(one)
    if d != dt.date(2026, 10, 27):
        fails.append("single-date entry: expected 2026-10-27, got %r" % (d,))

    # 8. An 'X to Y' range: the latest date is the range's end, not start.
    ranged = ("## CHG-2026-0024: x\n\n**Date:** 2026-10-14 to 2026-10-27 "
              "**Category:** X **Type:** FIXED\n")
    d2 = preflight.changelog_latest_entry_date(ranged)
    if d2 != dt.date(2026, 10, 27):
        fails.append("ranged entry: expected end date 2026-10-27, got %r"
                      % (d2,))

    # 9. Reproduce the real bug directly: 'Last updated' says 2026-11-19
    #    (the false bump) but the file's own last entry only reaches
    #    2026-10-27. Must read as a large positive mismatch, not silent.
    faked = ("**Last updated:** 2026-11-19\n\n"
              "## CHG-2026-0024: x\n\n**Date:** 2026-10-14 to 2026-10-27 "
              "**Category:** X **Type:** FIXED\n")
    gap9 = preflight.changelog_entry_mismatch(faked, dt.date(2026, 12, 3))
    if gap9 != 23:
        fails.append("bare date-bump case: expected mismatch 23, got %r"
                      % (gap9,))

    # 10. An honest file, where 'Last updated' matches the latest entry's
    #     own date, must not read as a mismatch.
    honest = ("**Last updated:** 2026-10-27\n\n"
               "## CHG-2026-0024: x\n\n**Date:** 2026-10-14 to 2026-10-27 "
               "**Category:** X **Type:** FIXED\n")
    gap10 = preflight.changelog_entry_mismatch(honest, dt.date(2026, 12, 3))
    if gap10 != 0:
        fails.append("honest case: expected mismatch 0, got %r" % (gap10,))

    if fails:
        print("FAIL")
        for f in fails:
            print(" -", f)
        return 1
    print("PASS: 10 checks")
    return 0


if __name__ == "__main__":
    sys.exit(main())
