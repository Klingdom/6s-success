#!/usr/bin/env python3
"""Move OWNER-ACTIONS.md's item 4 ("Three affiliate applications are
stalled on you. Do not finish them yet.") closed Amazon-compliance
verification span into OWNER-ACTIONS-ARCHIVE.md, leaving the live hold
instruction ("do nothing until the T2 trigger fires") exactly as it
stands.

Found 2026-12-03, PM check-in (~21:1x slot): gate_living_docs_total_size_
tripwire warned OWNER-ACTIONS.md at 110278 bytes against its 110000-byte
ceiling. None of the existing owner-actions rotation gates (item15/
etsy, gemini_billing, item_history, item_1h, closed_items) touches item
4, because none of their rotations read it. One span inside item 4 is
the same already-settled, no-longer-cited-elsewhere shape those gates
were each built for: the Amazon Program Policies compliance table,
"Checked against Amazon's own Program Policies and Operating Agreement,
read directly today rather than remembered," dated 2026-09-03, plus the
2026-11-03 superseding note directly under it. It is a point-in-time
verification record, not a live instruction: the live ask for item 4 is
"do nothing until T2 fires," stated in the paragraph immediately above
this span and left untouched. When T2 fires and Amazon is actually
applied to, the archive still holds the full table to re-read.

Checked for citations before touching: `grep -rn` across `*.py` for the
table's own distinctive phrases ("unsuitable Site", "Program Policies
and Operating Agreement", "Special Links") finds none; `ops/affiliate.py`
only shares the AMAZON_SENTENCE constant, not this prose.

Deliberately NOT touched: the "Tracked... issue #61" line, the
programme-status table, the "IMPACT DECLINED US" / "Five programmes
route through Impact" paragraphs (already condensed once, 2026-11-13,
and still the live account of which three programmes remain stuck), the
"What is actually left, honestly" / "Why this matters" / "Why I cannot
do it" / "What to do" paragraphs, and the closing "What I could not
verify" paragraph about CJ/Rakuten/Impact's own prerequisites.

Usage:
    python ops/rotate_owner_actions_item4_affiliate.py --check
    python ops/rotate_owner_actions_item4_affiliate.py --apply
"""
import argparse
import datetime
import io
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OA_PATH = os.path.join(ROOT, "OWNER-ACTIONS.md")
ARCHIVE_PATH = os.path.join(ROOT, "OWNER-ACTIONS-ARCHIVE.md")

ARCHIVE_HEADER_FIRST_LINE = "# OWNER-ACTIONS.md archive"

# The Amazon compliance-check span, between the live "do nothing until
# T2" paragraph and the live "What I could not verify" paragraph.
A_START_AFTER = "knowingly, not a task this file is asking you to clear.\n\n"
A_END_BEFORE = "**What I could not verify, and am not guessing about:**"
A_REPLACEMENT = (
    "**Everything on our side of Amazon's bar was already built "
    "2026-09-03 and checked clean against Amazon's own Program Policies "
    "and Operating Agreement the same day** (original site, disclosure "
    "page, FTC block, no Special Links in delivered files, no Associate "
    "sentence displayed); archived %s by `ops/rotate_owner_actions_"
    "item4_affiliate.py`. Re-read the full compliance table there before "
    "actually applying, once T2 fires.\n\n")

# A WARNING-not-FAIL buffer, same reasoning as every sibling gate: this
# comfortably fits the replacement (currently ~450 bytes) plus normal
# whitespace drift from a future handoff note.
SIZE_BUFFER_BYTES = 300


def region_between(text: str, start_after: str, end_before: str):
    """Return (before, region, after). Raises ValueError if either anchor
    is missing, duplicated, or end_before does not follow start_after.
    """
    if text.count(start_after) != 1:
        raise ValueError("start anchor missing or duplicated: %r"
                          % start_after)
    if text.count(end_before) != 1:
        raise ValueError("end anchor missing or duplicated: %r" % end_before)
    start = text.find(start_after) + len(start_after)
    end = text.find(end_before, start)
    if end == -1:
        raise ValueError("end anchor does not follow start anchor")
    return text[:start], text[start:end], text[end:]


def plan_rotation(text: str, today: str = None):
    """Pure function. Returns (new_text, archived_blocks)."""
    today = today or datetime.date.today().isoformat()
    archived_blocks = []

    before, region, after = region_between(text, A_START_AFTER, A_END_BEFORE)
    if region.strip().startswith("**Everything on our side of Amazon's "
                                  "bar is now built"):
        archived_blocks.append(("Item 4, the Amazon compliance-check "
                                 "table", region.strip()))
        text = before + (A_REPLACEMENT % today) + after

    return text, archived_blocks


def format_archive_blocks(archived_blocks, today: str) -> str:
    parts = []
    for label, content in archived_blocks:
        parts.append("### %s, archived %s\n\n%s" % (label, today, content))
    return "\n\n".join(parts)


def apply_archive(archived_region: str, existing_archive_text) -> str:
    """Same prepend-above-existing-content shape as the sibling rotation
    scripts, so repeated rotations of different spans keep extending one
    growing archive instead of reordering it.
    """
    block = archived_region.strip() + "\n"
    if existing_archive_text:
        if not existing_archive_text.startswith(ARCHIVE_HEADER_FIRST_LINE):
            raise ValueError("OWNER-ACTIONS-ARCHIVE.md does not start with "
                              "the expected header; refusing to guess.")
        marker = "\n---\n"
        at = existing_archive_text.find(marker)
        if at == -1:
            raise ValueError("OWNER-ACTIONS-ARCHIVE.md has no '---' "
                              "divider after its header; refusing to guess.")
        head = existing_archive_text[:at + len(marker)]
        tail = existing_archive_text[at + len(marker):]
        return head + "\n" + block + "\n" + tail.lstrip("\n")
    header = (ARCHIVE_HEADER_FIRST_LINE + "\n\n"
              "> Historical entries moved here by "
              "ops/rotate_owner_actions_item4_affiliate.py. Nothing here "
              "was edited on the way over; CLAUDE.md section 54 says the "
              "record must survive.\n\n---\n")
    return header + "\n" + block + "\n"


def region_sizes(text: str):
    """Bytes of live content still sitting in the span, for the
    preflight gate. Raises ValueError if the anchor is missing.
    """
    _, region_a, _ = region_between(text, A_START_AFTER, A_END_BEFORE)
    return (len(region_a.strip().encode("utf-8")),)


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--check", action="store_true")
    ap.add_argument("--apply", action="store_true")
    args = ap.parse_args()

    if not (args.check or args.apply):
        print("pass --check or --apply")
        return 2

    text = io.open(OA_PATH, encoding="utf-8").read()
    today = datetime.date.today().isoformat()
    try:
        new_text, archived_blocks = plan_rotation(text, today)
    except ValueError as e:
        print("CANNOT ROTATE: %s" % e)
        return 1

    if not archived_blocks:
        print("CLEAN: item 4's closed narrative is already rotated.")
        return 0

    total = sum(len(c.encode("utf-8")) for _, c in archived_blocks)
    print("%d archivable block(s), %d bytes total:" %
          (len(archived_blocks), total))
    for label, content in archived_blocks:
        print("  - %s (%d bytes)" % (label, len(content.encode("utf-8"))))

    if args.check:
        return 1

    existing_archive_text = None
    if os.path.exists(ARCHIVE_PATH):
        existing_archive_text = io.open(ARCHIVE_PATH, encoding="utf-8").read()
    archive_block = format_archive_blocks(archived_blocks, today)
    new_archive_text = apply_archive(archive_block, existing_archive_text)

    oa_tmp = OA_PATH + ".tmp"
    io.open(oa_tmp, "w", encoding="utf-8").write(new_text)
    os.replace(oa_tmp, OA_PATH)

    archive_tmp = ARCHIVE_PATH + ".tmp"
    io.open(archive_tmp, "w", encoding="utf-8").write(new_archive_text)
    os.replace(archive_tmp, ARCHIVE_PATH)

    print("APPLIED: %d bytes archived to %s" % (total, ARCHIVE_PATH))
    return 0


if __name__ == "__main__":
    sys.exit(main())
