#!/usr/bin/env python3
"""Prepend a dated entry to ops/NIGHTLY-LOG.md at the correct position.

ops/NIGHTLY-LOG.md's own header says "newest first", and
gate_nightly_log_ordering() in preflight.py enforces it, but nothing before
this script actually wrote the file: every cycle has hand-edited it. The
same mistake has recurred across many unrelated cycles (first found
2026-09-05, again 2026-09-18, 2026-09-29, 2026-10-03, 2026-10-10): the
operating prompt's STEP 1 says to read "the last four entries", a session
reads that as the physical end of the file (the natural reading, and the
one a plain `tail` gives), concludes today has not started yet, and
APPENDS its own entry there instead of prepending it to the top, burying
a real cycle's findings behind the entire legacy history. Each time, a
later preflight --deep run (or a failed CI check) has had to catch it and
a cycle has had to hand-fix it. Root cause before a sixth retelling: this
script removes the hand-edit step, so there is no "end of the file" to
misread in the first place. Use it instead of editing the file directly.

Usage:
    python ops/nightly_log.py --title "2026-10-10, PM check-in (...)" --handoff none --body-file /tmp/entry.md
    python ops/nightly_log.py --title "..." --handoff "ops/foo.py,ops/bar.py" --body "**Did:** ..."
    echo "**Did:** ..." | python ops/nightly_log.py --title "..." --handoff none

--title is the heading text without the leading "## ". The body is
written as-is below it, with one blank line in between and a trailing
blank line before the next entry.

--handoff is required: the cold-read candidate(s), if any, this entry is
handing to the next cycle, comma-separated, or the literal "none". It is
written as its own canonical "HANDOFF-FILES:" line, which
cold_read_handoff_stale_files() in ops/preflight.py reads directly instead
of guessing at free-text phrasing ("**Next:**", "Handing to the
operator:", and the nine other variants that gate needed incremental
patches for between 2026-09-25 and 2026-10-10, documented in its own
docstring). Requiring this flag means every future entry states its
handoff unambiguously because the generator demands it, not because a
human remembered to phrase it in a way a regex could still recognise.
"""
import argparse
import datetime as dt
import io
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
LOG_PATH = os.path.join(ROOT, "ops", "NIGHTLY-LOG.md")

HEADER_FIRST_LINE = "# Nightly log"
HEADER_THIRD_PREFIX = "One entry per unattended pass"

_DATE_RE = re.compile(r"\d{4}-\d{2}-\d{2}")


def stamp_real_date(title: str) -> str:
    """Replace any YYYY-MM-DD in title with today's real UTC date.

    Added 2026-12-20 as a preventive measure, not a fix for a live
    defect: no mislabeled entry was actually found in ops/NIGHTLY-LOG.md
    when this was written (a `tail` read of the file, which is
    newest-first, surfaces its oldest not-yet-archived entries and can
    look like a run of stale dates at a glance; that misreading is the
    exact thing gate_nightly_log_ordering()'s own docstring already
    documents happening once for append order, and it is why this
    docstring does not cite a specific incident here). The title text is
    the one thing a cycle supplies from memory instead of fact, so this
    trusts the generator's clock over the caller's string: a date-shaped
    token in the title, if present, is overwritten with the real date
    regardless of what was passed in. A title with no date-shaped token
    is left alone (some entries never included one).
    """
    real = dt.datetime.now(dt.timezone.utc).date().isoformat()
    if _DATE_RE.search(title):
        return _DATE_RE.sub(real, title, count=1)
    return title


def prepend_entry(path: str, title: str, body: str) -> str:
    """Insert '## <title>\\n\\n<body>\\n' directly below the file's
    three-line header, ahead of every existing entry. Returns the new
    file text; does not write it (callers write it, so this stays
    testable against a string without touching disk).
    """
    text = io.open(path, encoding="utf-8").read()
    lines = text.split("\n")
    if len(lines) < 3 or not lines[0].startswith(HEADER_FIRST_LINE) \
            or not lines[2].startswith(HEADER_THIRD_PREFIX):
        raise ValueError(
            "ops/NIGHTLY-LOG.md's header does not match the expected "
            "three-line shape ('%s', blank, '%s...'); refusing to guess "
            "where the top is. Fix the header, or prepend this one entry "
            "by hand and fix the generator after." % (
                HEADER_FIRST_LINE, HEADER_THIRD_PREFIX))
    header = "\n".join(lines[:3])
    rest = "\n".join(lines[3:]).lstrip("\n")
    title = title.strip()
    if title.startswith("## "):
        title = title[3:].strip()
    body = body.strip("\n")
    entry = "## %s\n\n%s\n" % (title, body)
    return header + "\n\n" + entry + "\n" + rest


def word_budget_for(title: str) -> int:
    """The operating prompt's own stated word budget for an entry with
    this title: 120 for a "PM check-in" (OWNER-ACTIONS.md item 24's exact
    text), 250 for everything else (the scheduled-operator default, STEP
    10). Matches gate_nightly_log_entries_not_overlong()'s own 750-word
    (3x) tripwire in spirit, but checked here, at the moment of writing,
    instead of only after the fact in preflight: that gate's own docstring
    says it is "deliberately generous" so a single dense entry does not
    trip it, which is the right call for a post-hoc FAIL/WARN, but it also
    means 43 entries ran 3 to 16 times over budget before anyone noticed,
    because nothing surfaced the real 250/120 number until long after the
    entry was already committed. This cannot block a write (the prompt
    still has to finish the cycle), only tell the one person who can
    still shorten it, at the one moment that is still possible.
    """
    return 120 if "pm check-in" in title.lower() else 250


def warn_if_overlong(title: str, body: str) -> None:
    """Print a stderr warning if body (the prose, not the trailing
    HANDOFF-FILES line) runs past word_budget_for(title). Never raises or
    blocks the write; this is advisory only, same as the preflight gate it
    front-runs.
    """
    prose = body.split("\nHANDOFF-FILES:", 1)[0]
    word_count = len(prose.split())
    budget = word_budget_for(title)
    if word_count > budget:
        print(
            "WARNING: this entry is %d words, over its %d-word budget "
            "(STEP 10 / OWNER-ACTIONS.md item 24). Consider trimming "
            "before this is pushed; preflight will only warn about it "
            "once it is already 3x over." % (word_count, budget),
            file=sys.stderr)


def format_handoff(raw: str) -> str:
    """Turn --handoff's raw value into the canonical 'HANDOFF-FILES:' line
    cold_read_handoff_stale_files() in ops/preflight.py parses literally,
    removing the free-text guessing that line's own docstring documents
    ten separate incremental fixes for. 'none' (any case, or blank) means
    no cold-read candidate is being handed off this entry. Otherwise each
    comma-separated item is wrapped in backticks (stripping any the
    caller already supplied), matching the naming convention this log's
    own prose has always used.
    """
    raw = raw.strip()
    if not raw or raw.lower() == "none":
        return "HANDOFF-FILES: none"
    items = [p.strip().strip("`") for p in raw.split(",")]
    items = [p for p in items if p]
    if not items:
        return "HANDOFF-FILES: none"
    return "HANDOFF-FILES: " + ", ".join("`%s`" % p for p in items)


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    ap.add_argument("--title", required=True,
                     help="Heading text, without the leading '## '.")
    ap.add_argument("--handoff", required=True,
                     help="Cold-read candidate(s) this entry hands off, "
                          "comma-separated, or 'none'. Written as a "
                          "canonical 'HANDOFF-FILES:' line.")
    ap.add_argument("--body", help="Entry body text.")
    ap.add_argument("--body-file",
                     help="Read the entry body from this file instead of "
                          "--body.")
    args = ap.parse_args()
    if args.body_file:
        body = io.open(args.body_file, encoding="utf-8").read()
    elif args.body is not None:
        body = args.body
    else:
        body = sys.stdin.read()
    if not body.strip():
        print("Refusing to prepend an empty entry body.", file=sys.stderr)
        return 1
    title = stamp_real_date(args.title)
    if title != args.title:
        print("Corrected the date in --title from %r to %r (see "
              "stamp_real_date's docstring)." % (args.title, title),
              file=sys.stderr)
    body = body.rstrip("\n") + "\n\n" + format_handoff(args.handoff) + "\n"
    warn_if_overlong(title, body)
    new_text = prepend_entry(LOG_PATH, title, body)
    # Write-then-rename so a crash mid-write cannot truncate the real log.
    tmp_path = LOG_PATH + ".tmp"
    io.open(tmp_path, "w", encoding="utf-8").write(new_text)
    os.replace(tmp_path, LOG_PATH)
    print("Prepended %r to %s" % (args.title, LOG_PATH))
    return 0


if __name__ == "__main__":
    sys.exit(main())
