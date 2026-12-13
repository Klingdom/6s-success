#!/usr/bin/env python3
"""
Prove gate_owner_actions_start_here_refs_valid() can actually fail on a
"Start here" table row that points to a fuller account "below" when no
such account exists, and stays silent once every "below" reference
resolves to a real "### <id>." section. A gate that cannot go red is
theatre (ops/preflight.py's own stated rule).

Run:  python ops/tests/test_gate_owner_actions_start_here_refs_valid.py
"""
import io
import os
import sys
import tempfile

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.insert(0, os.path.join(ROOT, "ops"))

import preflight  # noqa: E402

TABLE_HEADER = (
    "### Start here: 20 minutes, in this order\n\n"
    "Some prose.\n\n"
    "| # | Do | Time | Why it is first |\n"
    "|---|---|---|---|\n"
)


def _run_gate(tmp, oa_text):
    io.open(os.path.join(tmp, "OWNER-ACTIONS.md"), "w",
            encoding="utf-8").write(oa_text)
    path = os.path.join(tmp, "OWNER-ACTIONS.md")
    preflight.FAIL, preflight.WARN = [], []
    preflight.gate_owner_actions_start_here_refs_valid(path=path)
    return list(preflight.FAIL), list(preflight.WARN)


def main() -> int:
    fails = []
    GATE = "owner-actions-start-here-dangling-refs"

    # 1. A row pointing "below" to an item with no "### <id>." section
    #    anywhere in the file must FAIL.
    dangling_text = (
        "# Owner actions\n\n"
        + TABLE_HEADER
        + "| **99z** | Fake test item | 2 min | Full account at item "
        "`99z` below. |\n\n"
        "### 1. A real, unrelated item.\nSome body text.\n"
    )
    with tempfile.TemporaryDirectory() as tmp:
        fails1, _ = _run_gate(tmp, dangling_text)
    if not any(g == GATE for g, _ in fails1):
        fails.append("gate did not FAIL on a row pointing below to a "
                      "nonexistent section: %r" % (fails1,))

    # 2. The same row, once a matching "### 99z." section genuinely
    #    exists, stays silent.
    resolved_text = (
        "# Owner actions\n\n"
        + TABLE_HEADER
        + "| **99z** | Fake test item | 2 min | Full account at item "
        "`99z` below. |\n\n"
        "### 99z. The real section this row points at.\nSome body text.\n"
    )
    with tempfile.TemporaryDirectory() as tmp:
        fails2, _ = _run_gate(tmp, resolved_text)
    if fails2:
        fails.append("gate FAILed once the pointed-at section genuinely "
                      "exists: %r" % (fails2,))

    # 3. "below" used as ordinary prose, not a table-row pointer (outside
    #    the Start-here table entirely), must not be mistaken for a
    #    dangling reference.
    no_table_text = "# Owner actions\n\nSome text that says below here.\n"
    with tempfile.TemporaryDirectory() as tmp:
        fails3, _ = _run_gate(tmp, no_table_text)
    if fails3:
        fails.append("gate FAILed on a file with no Start-here table at "
                      "all: %r" % (fails3,))

    # 4. A row that resolves against a strikethrough ("~~99z.") closed
    #    section still counts as resolved, matching how real closed items
    #    (e.g. "### ~~1a. ...~~ DONE BY PHIL") are written in this file.
    struck_text = (
        "# Owner actions\n\n"
        + TABLE_HEADER
        + "| **99z** | Fake test item | 2 min | Full account at item "
        "`99z` below. |\n\n"
        "### ~~99z. Done already.~~ DONE BY PHIL.\n"
    )
    with tempfile.TemporaryDirectory() as tmp:
        fails4, _ = _run_gate(tmp, struck_text)
    if fails4:
        fails.append("gate FAILed on a row resolved by a struck-through "
                      "closed section: %r" % (fails4,))

    # 5. No OWNER-ACTIONS.md at all: must not crash.
    with tempfile.TemporaryDirectory() as tmp:
        preflight.FAIL, preflight.WARN = [], []
        try:
            preflight.gate_owner_actions_start_here_refs_valid(
                path=os.path.join(tmp, "OWNER-ACTIONS.md"))
        except Exception as exc:  # noqa: BLE001
            fails.append("gate crashed with no OWNER-ACTIONS.md present: "
                          "%r" % (exc,))

    # 6. The real committed file passes clean.
    real_path = os.path.join(ROOT, "OWNER-ACTIONS.md")
    if os.path.exists(real_path):
        preflight.FAIL, preflight.WARN = [], []
        preflight.gate_owner_actions_start_here_refs_valid(path=real_path)
        if preflight.FAIL:
            fails.append("the real committed OWNER-ACTIONS.md has a "
                         "dangling 'below' reference: %r" % (preflight.FAIL,))

    if fails:
        print("FAIL:")
        for f in fails:
            print(" -", f)
        return 1
    print("PASS: 6/6")
    return 0


if __name__ == "__main__":
    sys.exit(main())
