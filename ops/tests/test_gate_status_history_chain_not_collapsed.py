#!/usr/bin/env python3
"""
Prove gate_status_history_chain_not_collapsed() can actually warn when
STATUS.md's "Production Knowledge" or "BLOCKER-001" chain has its
superseded entries glued onto one physical line/paragraph via the
"Prior state, kept because the shape recurs: " handoff phrase (the real
shape found live 2026-11-02, which left ops/rotate_status_history.py's
own --check reporting "CLEAN" on a 13-entry, never-rotated chain), and
stays silent once each chain holds a single, unglued entry. A gate that
cannot go red is theatre (ops/preflight.py's own stated rule).

Run:  python ops/tests/test_gate_status_history_chain_not_collapsed.py
"""
import io
import os
import sys
import tempfile

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.insert(0, os.path.join(ROOT, "ops"))

import preflight                                          # noqa: E402

DELIM = "Prior state, kept because the shape recurs: "

PK_ANCHOR_START = "**Autonomous Execution Readiness:** FULL.\n"
PK_ANCHOR_END = "**Business Data Knowledge,** fine.\n"

B1_HEADING = ("## BLOCKER-001: Production State Verifiable Only From "
              "a Session With Real Access")
B1_END = "## BLOCKER-002: Live Business Data Established, Not Yet a Live Feed"


def _doc(pk_line: str, blocker1_span: str) -> str:
    return (
        "# STATUS.md\n\n"
        + PK_ANCHOR_START + "\n"
        + pk_line + "\n\n"
        + PK_ANCHOR_END + "\n\n"
        + B1_HEADING + "\n\n"
        + blocker1_span + "\n\n"
        + B1_END + "\n\nmore.\n"
    )


PK_GLUED = ("**Production Knowledge, CONFIRMED CURRENT 2026-11-02.** "
            "Newest entry. " + DELIM +
            "**Production Knowledge, CONFIRMED CURRENT 2026-11-01.** "
            "Older entry.")
PK_SINGLE = "**Production Knowledge, CONFIRMED CURRENT 2026-11-02.** Newest entry."

B1_GLUED = ("**CONFIRMED CURRENT 2026-11-02.** Newest entry. " + DELIM +
            "**STRUCTURALLY FIXED 2026-11-01.** Older entry.")
B1_SINGLE = "**CONFIRMED CURRENT 2026-11-02.** Newest entry."

# The real shape found live 2026-12-11: the handoff phrase's own noun had
# drifted away from "state" ("Prior paragraph," for Production Knowledge,
# "Prior entry," for BLOCKER-001), silently defeating a gate hardcoded to
# the single literal "Prior state, kept because the shape recurs: ".
DELIM_PARAGRAPH = "Prior paragraph, kept because the shape recurs: "
DELIM_ENTRY = "Prior entry, kept because the shape recurs: "

PK_GLUED_DRIFTED = ("**Production Knowledge, CORRECTED 2026-12-10.** "
                     "Newest entry. " + DELIM_PARAGRAPH +
                     "**Production Knowledge, CORRECTED 2026-12-04.** "
                     "Older entry.")

B1_GLUED_DRIFTED = ("**CLOSED 2026-12-10.** Newest entry. " + DELIM_ENTRY +
                     "**REOPENED 2026-12-04.** Older entry.")

# The real shape found live 2026-11-15: the delimiter put at the very
# START of a table row's Evidence/Notes cell (ahead of the live entry)
# with a second bold entry glued straight onto the first, no delimiter
# between them. split_table_row_chain() refuses this outright (it is
# not merely a glued-but-parseable chain like PK/BLOCKER-001 above), so
# this is the real regression case for the table-row half of the gate.
TABLE_CELL_BROKEN = (DELIM + "**CORRECTED 2026-11-14.** Older entry text. "
                     "**CORRECTED AGAIN 2026-11-15.** Newest entry text.")
TABLE_CELL_FIXED = ("**CORRECTED AGAIN 2026-11-15.** Newest entry text. "
                    + DELIM + "**CORRECTED 2026-11-14.** Older entry text.")


def _table_doc(pk_line: str, blocker1_span: str, public_cell: str) -> str:
    base = _doc(pk_line, blocker1_span)
    table = (
        "\n\n| Area | Status | Evidence / Notes |\n"
        "|---|---|---|\n"
        "| Public website | LIVE | " + public_cell + " |\n"
        "| Production traceability | Tracked | " + TABLE_CELL_FIXED
        + " |\n"
    )
    return base + table


def _run_gate(tmp, text):
    io.open(os.path.join(tmp, "STATUS.md"), "w",
            encoding="utf-8").write(text)
    old_root = preflight.ROOT
    preflight.ROOT = tmp
    preflight.FAIL, preflight.WARN = [], []
    try:
        preflight.gate_status_history_chain_not_collapsed()
        return list(preflight.FAIL), list(preflight.WARN)
    finally:
        preflight.ROOT = old_root


def main() -> int:
    fails = []

    # 1. Both chains glued (the real shape found live) must warn for
    #    each field by name, not fail.
    with tempfile.TemporaryDirectory() as tmp:
        f1, w1 = _run_gate(tmp, _doc(PK_GLUED, B1_GLUED))
    if f1:
        fails.append("gate should WARN, not FAIL, on glued chains: %r" % f1)
    joined = " ".join(msg for _, msg in w1)
    if "Production Knowledge" not in joined:
        fails.append("gate did not name Production Knowledge for a glued "
                      "chain: %r" % w1)
    if "BLOCKER-001" not in joined:
        fails.append("gate did not name BLOCKER-001 for a glued chain: %r"
                      % w1)
    if len(w1) != 2:
        fails.append("expected exactly one warning per glued field, got "
                      "%r" % w1)

    # 2. Only Production Knowledge glued, BLOCKER-001 clean: warns once,
    #    names the right field.
    with tempfile.TemporaryDirectory() as tmp:
        f2, w2 = _run_gate(tmp, _doc(PK_GLUED, B1_SINGLE))
    if f2:
        fails.append("gate should WARN, not FAIL: %r" % f2)
    if len(w2) != 1 or "Production Knowledge" not in w2[0][1]:
        fails.append("expected exactly one Production Knowledge warning, "
                      "got %r" % w2)

    # 3. Both chains already rotated to a single, unglued entry: silent.
    with tempfile.TemporaryDirectory() as tmp:
        f3, w3 = _run_gate(tmp, _doc(PK_SINGLE, B1_SINGLE))
    if f3 or w3:
        fails.append("gate fired on properly rotated chains: fail=%r "
                      "warn=%r" % (f3, w3))

    # 4. A missing anchor (section restructured) is a silent skip for
    #    that field, not a crash, matching split_chain's own ValueError
    #    contract.
    broken = _doc(PK_SINGLE, B1_SINGLE).replace(
        "**Autonomous Execution Readiness:** FULL.", "rewritten")
    with tempfile.TemporaryDirectory() as tmp:
        try:
            f4, w4 = _run_gate(tmp, broken)
        except Exception as e:                                # noqa: BLE001
            fails.append("gate crashed on a missing PK anchor instead of "
                          "skipping: %r" % e)

    # 5. A missing STATUS.md is a silent no-op, not a crash.
    with tempfile.TemporaryDirectory() as tmp:
        old_root = preflight.ROOT
        preflight.ROOT = tmp
        preflight.FAIL, preflight.WARN = [], []
        try:
            preflight.gate_status_history_chain_not_collapsed()
        except Exception as e:                                # noqa: BLE001
            fails.append("gate crashed with no STATUS.md present: %r" % e)
        finally:
            preflight.ROOT = old_root

    # 6. A malformed Production Status table-row cell (the real 2026-
    #    11-15 shape: delimiter opening the cell, second entry glued on
    #    with no delimiter before it) must warn by row name, not fail,
    #    and not be silently swallowed the way gate_status_production_
    #    table_rows_not_oversized's own try/except ValueError: continue
    #    would swallow it.
    with tempfile.TemporaryDirectory() as tmp:
        f6, w6 = _run_gate(tmp, _table_doc(PK_SINGLE, B1_SINGLE,
                                            TABLE_CELL_BROKEN))
    if f6:
        fails.append("gate should WARN, not FAIL, on a malformed table "
                      "row: %r" % f6)
    joined6 = " ".join(msg for _, msg in w6)
    if "Public website" not in joined6:
        fails.append("gate did not name the malformed table row: %r" % w6)

    # 7. Both table rows properly shaped (newest entry unmarked, older
    #    entries after the delimiter): silent.
    with tempfile.TemporaryDirectory() as tmp:
        f7, w7 = _run_gate(tmp, _table_doc(PK_SINGLE, B1_SINGLE,
                                            TABLE_CELL_FIXED))
    if f7 or w7:
        fails.append("gate fired on properly shaped table rows: fail=%r "
                      "warn=%r" % (f7, w7))

    # 8. No Production Status table present at all (row not found) is a
    #    silent skip, not a crash, matching split_table_row_chain's own
    #    "row not found" ValueError contract.
    with tempfile.TemporaryDirectory() as tmp:
        try:
            f8, w8 = _run_gate(tmp, _doc(PK_SINGLE, B1_SINGLE))
        except Exception as e:                                # noqa: BLE001
            fails.append("gate crashed with no Production Status table "
                          "present instead of skipping: %r" % e)
        else:
            if f8 or w8:
                fails.append("gate fired with no Production Status table "
                              "present: fail=%r warn=%r" % (f8, w8))

    # 9. The handoff phrase's noun drifted away from "state" (the real
    #    2026-12-11 shape): must still warn for each field by name, not
    #    silently read as clean the way the literal-string gate did.
    with tempfile.TemporaryDirectory() as tmp:
        f9, w9 = _run_gate(tmp, _doc(PK_GLUED_DRIFTED, B1_GLUED_DRIFTED))
    if f9:
        fails.append("gate should WARN, not FAIL, on drifted-noun glued "
                      "chains: %r" % f9)
    joined9 = " ".join(msg for _, msg in w9)
    if "Production Knowledge" not in joined9:
        fails.append("gate did not name Production Knowledge for a "
                      "drifted-noun ('Prior paragraph,') glued chain: %r"
                      % w9)
    if "BLOCKER-001" not in joined9:
        fails.append("gate did not name BLOCKER-001 for a drifted-noun "
                      "('Prior entry,') glued chain: %r" % w9)
    if len(w9) != 2:
        fails.append("expected exactly one warning per drifted-noun "
                      "glued field, got %r" % w9)

    if fails:
        print("FAIL (%d):" % len(fails))
        for f in fails:
            print(" -", f)
        return 1
    print("PASS: 9/9 cases ok.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
