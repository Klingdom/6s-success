#!/usr/bin/env python3
"""Move OWNER-ACTIONS.md's item 22 ("Turn on the photos API, and choose
whether it may look at photos") closed frontend-built paragraph into
OWNER-ACTIONS-ARCHIVE.md, leaving the live two-decisions ask exactly as
it stands.

Found 2026-12-07, scheduled operator cycle: gate_living_docs_total_size_
tripwire warned OWNER-ACTIONS.md at 112299 bytes against its 110000-byte
ceiling, and every existing owner-actions rotation gate (item1/item4/
item15/item_1h/item23/gemini_billing/item_history) reported CLEAN, so
none of their rotations touches item 22. One span inside item 22 is the
same already-settled, no-longer-live shape those gates were each built
for: the "frontend now exists, 2026-10-15" paragraph is a point-in-time
closed finding, fully duplicated in PHOTOS-API.md's own "Status" line
and "Found and fixed" section (checked directly: PHOTOS-API.md lines
4-5 and 105-110 state the same facts). The live ask for item 22 is the
two numbered decisions ("Deploy it?" / "Let it analyze images?")
immediately above this span, which stay untouched.

Checked for citations before touching: the paragraph's own closing
sentence already says "Full account in PHOTOS-API.md", so nothing reads
this prose as its only source.

Deliberately NOT touched: the "Tracked... issue #56" line, the "Built...
independently security-reviewed" paragraph, the "independent review...
has now happened" paragraph (the live security account), the two
numbered decisions, and the closing "Said plainly" paragraph (the live
post-deploy-diligence caveat).

Usage:
    python ops/rotate_owner_actions_item22_photos.py --check
    python ops/rotate_owner_actions_item22_photos.py --apply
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

# The closed frontend-built span, between the live "Said plainly" caveat
# and item 23's own heading.
P_START_AFTER = ("against a deployed instance, so the usual post-deploy "
                  "diligence (watch logs\nand spend for the first real "
                  "days of traffic) still applies once you deploy.\n\n")
P_END_BEFORE = "### 23. Reduce the autonomous cadence"
P_REPLACEMENT = (
    "**The frontend this item asked for was built 2026-10-15** "
    "(`site/photo-check.html`, renders every model field with "
    "`textContent`, never `innerHTML`; deliberately unlinked and "
    "noindexed until decision 1 above is taken). Full account in "
    "`PHOTOS-API.md`; closed-finding prose archived %s by `ops/rotate_"
    "owner_actions_item22_photos.py`.\n\n")

# A WARNING-not-FAIL buffer, same reasoning as every sibling gate: this
# comfortably fits the replacement (currently ~370 bytes) plus normal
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

    before, region, after = region_between(text, P_START_AFTER, P_END_BEFORE)
    if region.strip().startswith("**The frontend this item's own note "
                                  "asked for now exists"):
        archived_blocks.append(("Item 22, the frontend-built paragraph",
                                 region.strip()))
        text = before + (P_REPLACEMENT % today) + after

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
              "ops/rotate_owner_actions_item22_photos.py. Nothing here "
              "was edited on the way over; CLAUDE.md section 54 says the "
              "record must survive.\n\n---\n")
    return header + "\n" + block + "\n"


def region_sizes(text: str):
    """Bytes of live content still sitting in the span, for the
    preflight gate. Raises ValueError if the anchor is missing.
    """
    _, region_a, _ = region_between(text, P_START_AFTER, P_END_BEFORE)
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
        print("CLEAN: item 22's closed narrative is already rotated.")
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
