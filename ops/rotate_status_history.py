#!/usr/bin/env python3
"""Move STATUS.md's superseded "Production Knowledge" and "Immediate Focus"
history into STATUS-ARCHIVE.md, keeping only the current statement live.

STATUS.md section 24 ("How to Update Status") already states the rule this
script enforces: "move historical detail to the appropriate long-term file.
Do not allow this document to become an archive." Nothing had ever carried
that rule out for either field. Section 30 ("Current Overall Assessment")
accumulated a chain of bold-prefixed paragraphs ("**Production Knowledge,
...", and under the older convention before that name existed, "**Prior
(...)" and "**Superseded entry, ..."), each one explicitly superseding the
entry right below it ("the gap below has reopened", "same standing limit as
every entry below"). Found 2026-10-23: 27 of these entries had piled up
back to 2026-09-24, 38KB of a 358KB file, read in full by every cycle's
STEP 1 and by every stale-claim gate that scans STATUS.md, for a field whose
own Final Rule says it must describe CURRENT reality, not history. The file
already has exactly this precedent once, by hand: STATUS-ARCHIVE.md's own
header records a 2026-09-17 move of section 1's history for the identical
reason ("does not cost every session 151 KB of superseded cycle notes").
This script makes that a repeatable, provable operation instead of a thing
someone remembers to do by hand, the same move ops/rotate_nightly_log.py
already made for ops/NIGHTLY-LOG.md.

Found again, same date, same section: the "Immediate Focus" field grew the
identical way but in a different shape. Rather than separate bold-prefixed
lines (newest first), every correction since 2026-09-02 was appended as a
plain sentence onto the SAME single line (oldest first), because the field
has no per-entry line break to anchor a new bold paragraph against. By
2026-10-23 that one line read 15KB, and every correction in it did nothing
but re-state the deploy-gap figure the Production Knowledge paragraph two
fields above already tracks ("THIS LINE NEVER CAUGHT UP WITH THE PRODUCTION
KNOWLEDGE PARAGRAPH ABOVE OR BLOCKER-001" is the chain's own words for it).
So this field's rotation is not "keep the newest line", it is "keep the
base statement, point at the field that already owns deploy-gap detail, and
archive every dated correction", handled by split_focus_line/
plan_rotation_focus below, a parallel but separately-shaped operation from
split_chain/plan_rotation above. Both write to the same STATUS-ARCHIVE.md.

Nothing is deleted. Entries move verbatim, in their existing order, into
STATUS-ARCHIVE.md: CLAUDE.md section 54 ("Failure Is Information") and
STATUS-ARCHIVE.md's own header both say the record must survive.

Only the two named fields under section 30 are touched. A single, explicitly
superseding chain, where only the newest entry is ever current, is a
different shape from ops/NIGHTLY-LOG.md's dated-but-independent entries
(which stay useful for a retention window), so the right cut here is "keep
the newest one live", not a calendar window.

Usage:
    python ops/rotate_status_history.py --check         report only, exit 1 if more than one Production Knowledge entry is live
    python ops/rotate_status_history.py --apply         rotate Production Knowledge now
    python ops/rotate_status_history.py --check-focus    report only, exit 1 if Immediate Focus carries a dated correction chain
    python ops/rotate_status_history.py --apply-focus    rotate Immediate Focus now
"""
import argparse
import io
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
STATUS_PATH = os.path.join(ROOT, "STATUS.md")
ARCHIVE_PATH = os.path.join(ROOT, "STATUS-ARCHIVE.md")

# The chain sits between these two fixed, single-occurrence lines in
# section 30. Both have been stable field names since the section was
# written; if either stops matching, this script refuses to guess rather
# than silently archiving the wrong block.
CHAIN_START_AFTER = "**Autonomous Execution Readiness:**"
CHAIN_END_BEFORE = "**Business Data Knowledge,"

# The inline handoff phrase that glues a superseded entry onto the SAME
# physical line/paragraph as its replacement, defeating split_chain()/
# split_blocker1_chain() below (each expects one entry per line/paragraph).
# The noun in the middle has drifted at least four times across this
# file's different sections and over time ("Prior state,", "Prior entry,",
# "Prior paragraph,", "Prior confirmation,"), each drift silently
# defeating a consumer that had the phrase hardcoded to one noun
# (ops/preflight.py's deploy_gap_count_problem() was fixed for this
# 2026-12-10; gate_status_history_chain_not_collapsed(), the gate built
# to detect exactly this shape, was not, and missed both "Prior entry,"
# in BLOCKER-001 and "Prior paragraph," in Production Knowledge for
# weeks as a result, found 2026-12-11). This is the one place the pattern
# is defined; anything that needs to detect or react to the glue phrase
# should import it from here rather than keep its own copy.
CHAIN_GLUE_RE = re.compile(r"Prior \w+, kept because the shape recurs:\s*")

ARCHIVE_HEADER_FIRST_LINE = "# STATUS.md archive"
# Entries use several bold-label conventions adopted at different times
# ("**Production Knowledge, ...", "**Prior (...)", "**Superseded entry,
# ...", and a few bare "**WIDENED ...**"/"**REOPENED ...**" from before any
# label convention existed). All of them open with a bold run, so that is
# the one thing this checks; the anchors already bound the span tightly
# enough that anything in it is a chain entry by construction.
_ENTRY_LINE_RE = re.compile(r"^\*\*\S")


def split_chain(text: str):
    """Return (before, chain_lines, after) where chain_lines is the list
    of non-blank entry lines between the two anchors, in file order
    (newest first, matching the rest of STATUS.md). Raises ValueError if
    either anchor is missing or appears more than once, or if a non-
    blank, non-entry line is found inside the span (refuse to guess
    rather than archive something this script was not built to read).
    """
    start_idx = text.find(CHAIN_START_AFTER)
    if start_idx == -1:
        raise ValueError("anchor not found: %r" % CHAIN_START_AFTER)
    if text.find(CHAIN_START_AFTER, start_idx + 1) != -1:
        raise ValueError("anchor appears more than once: %r"
                          % CHAIN_START_AFTER)
    end_idx = text.find(CHAIN_END_BEFORE, start_idx)
    if end_idx == -1:
        raise ValueError("anchor not found: %r" % CHAIN_END_BEFORE)
    if text.find(CHAIN_END_BEFORE, end_idx + 1) != -1:
        raise ValueError("anchor appears more than once: %r"
                          % CHAIN_END_BEFORE)

    # The anchor only matches the bold label itself; the rest of that same
    # line (its value) is not part of the chain and must be skipped too.
    rest_of_line_end = text.find("\n", start_idx + len(CHAIN_START_AFTER))
    if rest_of_line_end == -1:
        raise ValueError("no newline after %r" % CHAIN_START_AFTER)

    before = text[:rest_of_line_end]
    span = text[rest_of_line_end:end_idx]
    after = text[end_idx:]

    lines = [ln for ln in span.split("\n") if ln.strip()]
    for ln in lines:
        if not _ENTRY_LINE_RE.match(ln):
            raise ValueError("unrecognised line inside the chain, "
                              "refusing to guess: %r" % ln[:80])
    return before, lines, after


def plan_rotation(text: str):
    """Keep the newest (first) chain entry live, archive the rest.
    Returns (new_status_text, archived_entries_in_original_order).
    Pure function of its input; does no I/O, so directly testable.
    """
    before, lines, after = split_chain(text)
    if len(lines) <= 1:
        return text, []
    keep, archived = lines[0], lines[1:]
    new_text = before + "\n\n" + keep + "\n\n" + after
    return new_text, archived


# BLOCKER-001's own chain is a third shape, found 2026-10-23 while reading
# it to decide whether its own stale-citation gates (status_blocker001.py's
# neighbours above) needed a fourth sibling for the chain's size, not just
# its content. Unlike the two chains above, which are newest-first with one
# entry per physical line, BLOCKER-001 is appended to, oldest first, one
# paragraph group per correction, and an entry can itself span more than
# one paragraph (its opening paragraph bold, continuation paragraphs plain,
# e.g. the very first entry's "What was actually behind: four room decks."
# aside). The rule that holds across all 97 entries found today: a new
# entry starts exactly where a paragraph's own text opens with a bold run;
# every paragraph until the next one that does is a continuation of the
# entry before it. Confirmed by reconstructing the whole section from the
# entries this rule finds and diffing byte for byte against the original
# before trusting it with --apply-blocker1.
BLOCKER1_HEADING = ("## BLOCKER-001: Production State Verifiable Only From "
                     "a Session With Real Access")
BLOCKER1_END_BEFORE = "## BLOCKER-002:"
_PARA_SPLIT_RE = re.compile(r"(\n[ \t]*\n)")
_ISO_TIMESTAMP_RE = re.compile(r"\b\d{4}-\d{2}-\d{2}T\d{2}:\d{2}:\d{2}Z\b")


def _entry_timestamps(entry: str):
    """Every ISO-8601 UTC timestamp embedded in one BLOCKER-001 entry,
    in the order they appear. Entries routinely cite a real
    `ops/deploy-verdict.json` confirmation time this way, which is the
    only machine-checkable signal of when an entry's claim was actually
    measured; the entry's own prose date ("2026-11-20, PM check-in
    (~23:1x slot)") is free text, not reliably sortable.
    """
    return _ISO_TIMESTAMP_RE.findall(entry)


def assert_blocker1_chain_order(entries):
    """Refuse rather than guess when this chain's own embedded
    timestamps contradict the oldest-first file order plan_rotation_
    blocker1 assumes.

    Found 2026-11-20: a run of same-day corrections had started
    prepending each new paragraph at the TOP of the chain instead of
    appending at the bottom (each new one marked "Prior entry," on the
    paragraph it pushed down), the opposite of this chain's documented
    oldest-first convention. Run blind, --apply-blocker1 kept
    entries[-1] (the file's last paragraph, a 17:13:53Z confirmation)
    as "newest" and archived the real newest entry (23:17:32Z, the one
    that actually matched HEAD), leaving STATUS.md citing a stale
    build as current: a real regression caught before it was pushed by
    comparing the kept entry's own timestamp against the other four,
    not by trusting file position. This check makes that mistake
    impossible to apply silently a second time: it walks the entries
    in their assumed oldest-first order and raises the moment a later
    entry's latest timestamp is earlier than an earlier entry's,
    instead of archiving on a guess. Entries with no embedded timestamp
    are skipped (nothing to check them against), so a hand-written
    entry with no citation does not block rotation on its own.

    Proof this can fail: ops/tests/test_rotate_status_history.py builds
    a chain whose entries are newest-first (today's real shape) and
    asserts this raises ValueError, then confirms a genuinely oldest-
    first chain (every timestamp non-decreasing) passes silently.
    """
    prev_ts = prev_idx = None
    for i, entry in enumerate(entries):
        stamps = _entry_timestamps(entry)
        if not stamps:
            continue
        ts = max(stamps)
        if prev_ts is not None and ts < prev_ts:
            raise ValueError(
                "BLOCKER-001 chain is not oldest-first: entry %d's own "
                "latest timestamp (%s) is earlier than entry %d's (%s). "
                "Refusing to guess which entry is actually newest; fix "
                "the chain's order by hand before retrying "
                "--apply-blocker1." % (i, ts, prev_idx, prev_ts))
        prev_ts, prev_idx = ts, i


def split_blocker1_chain(text: str):
    """Return (before, entries, after). `entries` is the list of entry
    texts found between the two section headings, in file order (oldest
    first, this section's own growth direction, the opposite of
    split_chain's newest-first convention above). Raises ValueError if
    either heading is missing, appears more than once, or the span does
    not open on a bold paragraph (refuse to guess at a shape this was
    not built to read).
    """
    start_idx = text.find(BLOCKER1_HEADING)
    if start_idx == -1:
        raise ValueError("heading not found: %r" % BLOCKER1_HEADING)
    if text.find(BLOCKER1_HEADING, start_idx + 1) != -1:
        raise ValueError("heading appears more than once: %r"
                          % BLOCKER1_HEADING)
    heading_line_end = text.find("\n", start_idx)
    if heading_line_end == -1:
        raise ValueError("no newline after %r" % BLOCKER1_HEADING)
    end_idx = text.find(BLOCKER1_END_BEFORE, heading_line_end)
    if end_idx == -1:
        raise ValueError("heading not found: %r" % BLOCKER1_END_BEFORE)
    if text.find(BLOCKER1_END_BEFORE, end_idx + 1) != -1:
        raise ValueError("heading appears more than once: %r"
                          % BLOCKER1_END_BEFORE)

    before = text[:heading_line_end + 1]
    span = text[heading_line_end + 1:end_idx]
    after = text[end_idx:]

    parts = _PARA_SPLIT_RE.split(span)
    paras = parts[0::2]
    if not paras or not paras[0].strip():
        raise ValueError("span is empty or has no first paragraph")
    if not paras[0].strip().startswith("**"):
        raise ValueError("first paragraph is not a bold entry start, "
                          "refusing to guess: %r" % paras[0][:80])

    bounds = []                        # list of (start_para_idx, end_para_idx)
    cur_start = None
    for i, p in enumerate(paras):
        if not p.strip():
            continue
        if p.strip().startswith("**"):
            if cur_start is not None:
                bounds.append((cur_start, i - 1))
            cur_start = i
    if cur_start is not None:
        bounds.append((cur_start, len(paras) - 1))

    entries = ["".join(parts[2 * a:2 * b + 1]).strip() for a, b in bounds]

    # Prove the split is lossless before handing it to a caller: the
    # entries plus the separators between them must reconstruct `span`
    # exactly. A failure here means the paragraph rule above does not
    # hold for this text, and this function must refuse rather than let
    # a caller archive something it cannot show round-trips.
    recon_pieces = []
    for i, (a, b) in enumerate(bounds):
        recon_pieces.append("".join(parts[2 * a:2 * b + 1]))
        if i < len(bounds) - 1:
            recon_pieces.append(parts[2 * b + 1])
    if "".join(recon_pieces) != span:
        raise ValueError("entry split did not reconstruct the span "
                          "exactly, refusing to guess")

    return before, entries, after


def plan_rotation_blocker1(text: str):
    """Keep the newest (last, this section's own order) entry live,
    archive the rest. Returns (new_status_text, archived_entries_newest_
    first), or (text, []) if there is nothing to rotate. Pure function
    of its input; does no I/O.
    """
    before, entries, after = split_blocker1_chain(text)
    if len(entries) <= 1:
        return text, []
    assert_blocker1_chain_order(entries)
    keep, archived_oldest_first = entries[-1], entries[:-1]
    new_text = before + "\n" + keep + "\n\n" + after
    # STATUS-ARCHIVE.md's own header promises newest-first throughout,
    # matching every other chain this script archives; this chain's own
    # order is oldest-first, so reverse here rather than make
    # apply_archive() guess which convention its caller used.
    archived = list(reversed(archived_oldest_first))
    return new_text, archived


# Section 4's Production Status table grew the identical defect a fourth
# way. "Public website" and "Production traceability" are both markdown
# table rows, so the whole history has to live in one physical line (a
# table cell cannot hold a newline), unlike every chain above. The
# convention adopted for both rows is still newest-first, one bold entry
# per correction, but instead of a line break between entries the chain
# uses its own literal separator, TABLE_CHAIN_MARKER, repeated verbatim
# before every entry after the first. Found 2026-10-24, the exact gap
# named by name in the 13:4x PM check-in's own handoff: 20 superseded
# entries each, 17551 and 8978 bytes, no gate watching either row's size.
#
# Found 2026-11-16: section 6's GitHub Status table has a fifth row,
# "Repository hygiene", carrying the identical shape (4 pipes, the same
# TABLE_CHAIN_MARKER, newest entry first) and the identical defect: it
# had grown to 3578 bytes of stacked "N issues" corrections with nothing
# rotating it, one direct contributor to gate_living_docs_total_size_
# tripwire's STATUS.md warning. Added here rather than built as a sixth,
# near-duplicate gate/rotate pair, since the existing mechanism already
# generalises over row_label and needed no change to handle it.
TABLE_ROW_LABELS = ("Public website", "Production traceability",
                     "Repository hygiene")
TABLE_CHAIN_MARKER = "Prior state, kept because the shape recurs: "


def split_table_row_chain(text: str, row_label: str):
    """Return (before, entries, after) for one Production Status table
    row's third column (Evidence / Notes), identified by its first
    column's exact label. `entries` is the list of chain entries in file
    order (newest first, the same convention split_chain uses). Raises
    ValueError if the row is missing, appears more than once, is not
    shaped as a 3-column table row with exactly 4 pipes (refuse to guess
    at a row carrying a literal `|` in its own prose), or its third
    column does not open on a bold entry.
    """
    row_marker = "\n| %s |" % row_label
    start_idx = text.find(row_marker)
    if start_idx == -1:
        raise ValueError("row not found: %r" % row_label)
    if text.find(row_marker, start_idx + 1) != -1:
        raise ValueError("row appears more than once: %r" % row_label)
    line_start = start_idx + 1
    line_end = text.find("\n", line_start)
    if line_end == -1:
        raise ValueError("row has no terminating newline: %r" % row_label)
    line = text[line_start:line_end]
    pipes = [i for i, ch in enumerate(line) if ch == "|"]
    if len(pipes) != 4:
        raise ValueError("row %r does not have exactly 4 pipes (3 "
                          "columns), refusing to guess" % row_label)
    p2, p3 = pipes[2], pipes[3]
    cell_start = line_start + p2 + 1
    cell_end = line_start + p3
    before = text[:cell_start]
    cell = text[cell_start:cell_end]
    after = text[cell_end:]

    entries = cell.split(TABLE_CHAIN_MARKER)
    if not entries or not entries[0].strip().startswith("**"):
        raise ValueError("row %r's cell does not open on a bold entry, "
                          "refusing to guess" % row_label)
    for e in entries[1:]:
        if not e.strip().startswith("**"):
            raise ValueError("row %r has an entry not opening bold right "
                              "after the chain marker, refusing to guess"
                              % row_label)
    return before, entries, after


def plan_rotation_table_row(text: str, row_label: str):
    """Keep the newest (first) entry live in the named table row, archive
    the rest. Returns (new_status_text, archived_entries_newest_first),
    or (text, []) if there is nothing to rotate. Pure function of its
    input; does no I/O.
    """
    before, entries, after = split_table_row_chain(text, row_label)
    if len(entries) <= 1:
        return text, []
    keep, archived = entries[0], entries[1:]
    new_cell = " " + keep.strip() + " "
    new_text = before + new_cell + after
    # Already newest-first, the same order split_chain's archived list
    # uses, so no reversal needed here (unlike plan_rotation_blocker1,
    # whose source chain is oldest-first).
    return new_text, archived


def plan_rotation_table_rows(text: str, row_labels=TABLE_ROW_LABELS):
    """Apply plan_rotation_table_row to each row in turn, feeding each
    row's own output forward as the next row's input so both edits land
    in one pass. Returns (new_status_text, archived_entries_newest_first)
    with every row's archived entries concatenated in `row_labels` order.
    """
    archived_all = []
    for label in row_labels:
        text, archived = plan_rotation_table_row(text, label)
        archived_all.extend(archived)
    return text, archived_all


FOCUS_LABEL = "**Immediate Focus:**"

# Every dated correction on the Immediate Focus line opens with one of
# these verbs immediately followed by a date (plain "2026-10-09", or with
# a time component: "2026-10-01T11:2x", "2026-10-03T15:43:15Z"). The verb
# plus the date digits is the one thing every correction has in common;
# matching only that much, rather than the free-text label after it
# ("SCHEDULED OPERATOR", "PM CHECK-IN (23:4x SLOT)", ...), is what keeps
# this from needing to be taught every new label this file invents.
FOCUS_MARKER_RE = re.compile(
    r"\b(?:UPDATED|CORRECTED|WIDENED|NARROWED|CLOSED(?: AGAIN)?|"
    r"SUPERSEDED|RE-CONFIRMED|REOPENED) \d{4}-\d{2}-\d{2}"
)


def split_focus_line(text: str):
    """Return (before, base_statement, dated_entries, after) for the
    single-line "Immediate Focus" field.

    Unlike split_chain above, this field has no per-entry line break: the
    base statement and every dated correction since sit on one physical
    line, oldest first. dated_entries is returned in that same oldest-
    first order. Raises ValueError if the label is missing, appears more
    than once, or has no newline to its own end (refuse to guess).
    """
    start_idx = text.find(FOCUS_LABEL)
    if start_idx == -1:
        raise ValueError("anchor not found: %r" % FOCUS_LABEL)
    if text.find(FOCUS_LABEL, start_idx + 1) != -1:
        raise ValueError("anchor appears more than once: %r" % FOCUS_LABEL)
    value_start = start_idx + len(FOCUS_LABEL)
    line_end = text.find("\n", value_start)
    if line_end == -1:
        raise ValueError("no newline after %r" % FOCUS_LABEL)

    before = text[:start_idx]
    value = text[value_start:line_end]
    after = text[line_end:]

    # A correction marker only starts a new entry when it opens a new
    # sentence. The base statement's own opening clause ("UNCHANGED IN
    # SUBSTANCE SINCE 2026-09-02, RE-CONFIRMED 2026-09-15: ...") also
    # matches FOCUS_MARKER_RE on "RE-CONFIRMED 2026-09-15", but that one
    # is introduced by a comma, not a sentence boundary, so it is not a
    # real entry; every genuine entry is preceded by sentence-ending
    # punctuation (".", "\"", ")") once trailing whitespace is stripped.
    matches = [m for m in FOCUS_MARKER_RE.finditer(value)
               if value[:m.start()].rstrip()[-1:] in (".", "\"", ")")]
    base = value[:matches[0].start()].strip() if matches else value.strip()
    entries = []
    for i, m in enumerate(matches):
        seg_end = matches[i + 1].start() if i + 1 < len(matches) else len(value)
        entry = value[m.start():seg_end].strip()
        if entry:
            entries.append(entry)
    return before, base, entries, after


def _focus_entry_for_archive(entry: str) -> str:
    """Format one dated correction for STATUS-ARCHIVE.md, bolding its
    "VERB date, label:" header the same way the Production Knowledge
    entries already bold theirs, so both read the same way in the
    archive. Falls back to an unbolded line if no ": " header boundary
    is found, rather than guessing at one.
    """
    marker = ": "
    at = entry.find(marker)
    if at == -1:
        return "**Immediate Focus** -- %s" % entry
    header, rest = entry[:at], entry[at + len(marker):]
    return "**Immediate Focus, %s:** %s" % (header, rest)


def plan_rotation_focus(text: str, replacement_tail: str):
    """Keep the base statement live, with `replacement_tail` appended in
    place of the dated correction chain, and archive every dated entry
    verbatim (reformatted only to bold its own header, never its
    content), oldest first -- this field's own natural order, the
    opposite of the Production Knowledge chain's newest-first convention
    above. Returns (new_status_text, archived_entries), or (text, []) if
    there is nothing to rotate. Pure function of its input; does no I/O.
    """
    before, base, entries, after = split_focus_line(text)
    if not entries:
        return text, []
    new_line = "%s %s %s" % (FOCUS_LABEL, base.rstrip(), replacement_tail)
    new_text = before + new_line + after
    # entries is oldest-first (this field's own order); STATUS-ARCHIVE.md's
    # own header promises newest-first throughout, matching the Production
    # Knowledge entries apply_archive() already writes, so reverse here
    # rather than make apply_archive() guess which convention its caller used.
    archived = [_focus_entry_for_archive(e) for e in reversed(entries)]
    return new_text, archived


def apply_archive(archived_entries, existing_archive_text: str | None) -> str:
    """Prepend the newly-archived entries (still newest-first) above
    whatever the archive file already holds, the same "new material on
    top" shape ops/rotate_nightly_log.py uses, so repeated runs keep
    extending the same history rather than reordering it.
    """
    new_block = "\n\n".join(archived_entries)
    if existing_archive_text:
        if not existing_archive_text.startswith(ARCHIVE_HEADER_FIRST_LINE):
            raise ValueError("STATUS-ARCHIVE.md does not start with the "
                              "expected header; refusing to guess.")
        # Keep the existing header and separator rule exactly as they are;
        # insert the new block right after the first "---" divider.
        marker = "\n---\n"
        at = existing_archive_text.find(marker)
        if at == -1:
            raise ValueError("STATUS-ARCHIVE.md has no '---' divider "
                              "after its header; refusing to guess.")
        head = existing_archive_text[:at + len(marker)]
        tail = existing_archive_text[at + len(marker):]
        return head + "\n" + new_block + "\n\n" + tail.lstrip("\n")
    header = (ARCHIVE_HEADER_FIRST_LINE + "\n\n"
              "> Historical entries moved here by "
              "ops/rotate_status_history.py, newest first. Nothing here "
              "was edited on the way over.\n\n---\n")
    return header + "\n" + new_block + "\n"


FOCUS_REPLACEMENT_TAIL = (
    "FOR CURRENT DEPLOY STATUS SEE THE PRODUCTION KNOWLEDGE PARAGRAPH "
    "ABOVE AND `BLOCKER-001`, NOT THIS LINE. ROTATED 2026-10-23, SCHEDULED "
    "OPERATOR, BY `ops/rotate_status_history.py --apply-focus`: THE DATED "
    "CORRECTION CHAIN THAT USED TO SIT HERE (2026-09-30 THROUGH 2026-10-23) "
    "DID NOTHING BUT RE-STATE THAT SAME DEPLOY FIGURE AND NEVER CAUGHT UP "
    "WITH IT; MOVED VERBATIM TO `STATUS-ARCHIVE.md`."
)


def _write_rotated(new_status_text: str, archived, status_text: str) -> None:
    """Shared write path for both --apply and --apply-focus: archive
    first, then the live file, so a crash between the two writes leaves
    an entry duplicated rather than lost.
    """
    existing_archive_text = None
    if os.path.exists(ARCHIVE_PATH):
        existing_archive_text = io.open(ARCHIVE_PATH, encoding="utf-8").read()
    new_archive_text = apply_archive(archived, existing_archive_text)

    archive_tmp = ARCHIVE_PATH + ".tmp"
    io.open(archive_tmp, "w", encoding="utf-8").write(new_archive_text)
    os.replace(archive_tmp, ARCHIVE_PATH)

    status_tmp = STATUS_PATH + ".tmp"
    io.open(status_tmp, "w", encoding="utf-8").write(new_status_text)
    os.replace(status_tmp, STATUS_PATH)

    print("Moved %d entries (%d bytes) to %s."
          % (len(archived),
             len(status_text.encode("utf-8"))
             - len(new_status_text.encode("utf-8")),
             ARCHIVE_PATH))


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    ap.add_argument("--check", action="store_true",
                     help="Production Knowledge: report whether rotation "
                          "is due; makes no changes.")
    ap.add_argument("--apply", action="store_true",
                     help="Production Knowledge: rotate now, keep the "
                          "newest entry live, archive the rest.")
    ap.add_argument("--check-focus", action="store_true",
                     help="Immediate Focus: report whether a dated "
                          "correction chain has grown on the line; makes "
                          "no changes.")
    ap.add_argument("--apply-focus", action="store_true",
                     help="Immediate Focus: rotate now, keep the base "
                          "statement live, archive every dated correction.")
    ap.add_argument("--check-blocker1", action="store_true",
                     help="BLOCKER-001: report whether its chain has grown "
                          "past one live entry; makes no changes.")
    ap.add_argument("--apply-blocker1", action="store_true",
                     help="BLOCKER-001: rotate now, keep the newest entry "
                          "live, archive the rest.")
    ap.add_argument("--check-table-rows", action="store_true",
                     help="Production Status table: report whether the "
                          "Public website / Production traceability rows "
                          "have grown past one live entry each; makes no "
                          "changes.")
    ap.add_argument("--apply-table-rows", action="store_true",
                     help="Production Status table: rotate both rows now, "
                          "keep the newest entry live in each, archive "
                          "the rest.")
    args = ap.parse_args()
    modes = (args.check, args.apply, args.check_focus, args.apply_focus,
              args.check_blocker1, args.apply_blocker1,
              args.check_table_rows, args.apply_table_rows)
    if sum(bool(m) for m in modes) != 1:
        ap.error("pass exactly one of --check, --apply, --check-focus, "
                  "--apply-focus, --check-blocker1, --apply-blocker1, "
                  "--check-table-rows, --apply-table-rows")

    status_text = io.open(STATUS_PATH, encoding="utf-8").read()

    if args.check or args.apply:
        try:
            _, chain_lines, _ = split_chain(status_text)
        except ValueError as exc:
            print("REFUSING: %s" % exc)
            return 2
        if args.check:
            if len(chain_lines) > 1:
                print("DUE: %d entries live, only the newest should stay; "
                      "%d would move to %s on --apply."
                      % (len(chain_lines), len(chain_lines) - 1,
                         ARCHIVE_PATH))
                return 1
            print("CLEAN: %d entry live. Nothing to rotate." % len(chain_lines))
            return 0
        # --apply
        new_status_text, archived = plan_rotation(status_text)
        if not archived:
            print("Already down to the newest entry; no change made.")
            return 0
        _write_rotated(new_status_text, archived, status_text)
        print("STATUS.md keeps 1 Production Knowledge entry live.")
        return 0

    if args.check_focus or args.apply_focus:
        try:
            _, _, entries, _ = split_focus_line(status_text)
        except ValueError as exc:
            print("REFUSING: %s" % exc)
            return 2
        if args.check_focus:
            if entries:
                print("DUE: %d dated correction(s) live on the Immediate "
                      "Focus line; they would move to %s on --apply-focus."
                      % (len(entries), ARCHIVE_PATH))
                return 1
            print("CLEAN: no dated corrections on the Immediate Focus line.")
            return 0
        # --apply-focus
        new_status_text, archived = plan_rotation_focus(
            status_text, FOCUS_REPLACEMENT_TAIL)
        if not archived:
            print("No dated corrections on the Immediate Focus line; no "
                  "change made.")
            return 0
        _write_rotated(new_status_text, archived, status_text)
        print("Immediate Focus line kept to its base statement.")
        return 0

    if args.check_blocker1 or args.apply_blocker1:
        try:
            _, entries, _ = split_blocker1_chain(status_text)
        except ValueError as exc:
            print("REFUSING: %s" % exc)
            return 2
        if args.check_blocker1:
            if len(entries) > 1:
                try:
                    assert_blocker1_chain_order(entries)
                except ValueError as exc:
                    print("REFUSING: %s" % exc)
                    return 2
                print("DUE: %d entries live, only the newest should stay; "
                      "%d would move to %s on --apply-blocker1."
                      % (len(entries), len(entries) - 1, ARCHIVE_PATH))
                return 1
            print("CLEAN: %d entry live. Nothing to rotate." % len(entries))
            return 0
        # --apply-blocker1
        new_status_text, archived = plan_rotation_blocker1(status_text)
        if not archived:
            print("Already down to the newest entry; no change made.")
            return 0
        _write_rotated(new_status_text, archived, status_text)
        print("STATUS.md's BLOCKER-001 keeps 1 entry live.")
        return 0

    # --check-table-rows or --apply-table-rows
    due = {}
    for label in TABLE_ROW_LABELS:
        try:
            _, entries, _ = split_table_row_chain(status_text, label)
        except ValueError as exc:
            print("REFUSING (%s): %s" % (label, exc))
            return 2
        due[label] = entries
    if args.check_table_rows:
        total_extra = sum(len(e) - 1 for e in due.values() if len(e) > 1)
        if total_extra:
            for label, entries in due.items():
                if len(entries) > 1:
                    print("DUE (%s): %d entries live, only the newest "
                          "should stay." % (label, len(entries)))
            print("%d entries total would move to %s on "
                  "--apply-table-rows." % (total_extra, ARCHIVE_PATH))
            return 1
        print("CLEAN: 1 entry live in each of %s. Nothing to rotate."
              % ", ".join(TABLE_ROW_LABELS))
        return 0
    # --apply-table-rows
    new_status_text, archived = plan_rotation_table_rows(status_text)
    if not archived:
        print("Already down to the newest entry in each row; no change "
              "made.")
        return 0
    _write_rotated(new_status_text, archived, status_text)
    print("STATUS.md's Production Status table keeps 1 entry live in "
          "each of %s." % ", ".join(TABLE_ROW_LABELS))
    return 0


if __name__ == "__main__":
    sys.exit(main())
