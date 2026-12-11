#!/usr/bin/env python3
"""
Prove ops/preflight.py's gate_room_guide_mining_diminishing_returns() (and its
pure helper, room_guide_mining_diminishing_returns()) correctly tells apart a
room-guide keyword-scorer state with real work left from one that is
genuinely exhausted site-wide.

Found live 2026-11-12: two scheduled cycles a few hours apart reached
opposite verdicts on the same question ("keep mining BACKLOG-2026-09-07.md
section 2's FORMAT_WORDS/also-called/off-topic-context lane, or stop") from
the same underlying data, because the answer was re-derived by hand each
time rather than checked mechanically. This gate makes it mechanical; this
test proves it can actually fail before it ever gets the chance to pass.

Run:  python ops/tests/test_gate_room_guide_mining_diminishing_returns.py
"""
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.insert(0, os.path.join(ROOT, "ops"))

import preflight                                               # noqa: E402


def _room(name, gap=0, shortfall=0.0):
    return {"room": name, "gap": [{"query": "x"}] * gap, "shortfall": shortfall}


def _full_room(name, gap_queries=(), partial_queries=(), on_topic_rows=10):
    """A score_room()-shaped result, full enough for discount_cited()."""
    gap = [{"query": q} for q in gap_queries]
    partial = [{"query": q} for q in partial_queries]
    uncovered = len(gap) + len(partial)
    return {
        "room": name, "has_guide": True, "total_routed_rows": on_topic_rows,
        "on_topic_rows": on_topic_rows, "gap": gap, "partial": partial,
        "covered_count": on_topic_rows - uncovered, "uncovered_count": uncovered,
        "shortfall": (uncovered / on_topic_rows) if on_topic_rows else 0.0,
    }


def main() -> int:
    fails = []

    # 1. Empty input: nothing to say.
    problem = preflight.room_guide_mining_diminishing_returns([])
    if problem:
        fails.append("empty results wrongly warned: %r" % problem)

    # 2. A real gap row anywhere: must NOT warn, real work remains.
    results = [_room("Garage", gap=1, shortfall=0.14),
               _room("Kitchen", gap=0, shortfall=0.07)]
    problem = preflight.room_guide_mining_diminishing_returns(results)
    if problem:
        fails.append("a real gap row wrongly warned: %r" % problem)

    # 3. 0 gap everywhere, but one room's shortfall is over the line: must
    #    NOT warn, that room still has a meaningful partial tier.
    results = [_room("Garage", gap=0, shortfall=0.22),
               _room("Kitchen", gap=0, shortfall=0.07)]
    problem = preflight.room_guide_mining_diminishing_returns(results)
    if problem:
        fails.append("a real 22%% shortfall wrongly warned: %r" % problem)

    # 4. 0 gap everywhere, every shortfall at or under the line: must warn,
    #    by name, naming the worst room and its figure.
    results = [_room("Garage", gap=0, shortfall=0.14),
               _room("Kitchen", gap=0, shortfall=0.07)]
    problem = preflight.room_guide_mining_diminishing_returns(results)
    if not problem:
        fails.append("an exhausted state did not warn")
    else:
        if "Garage" not in problem or "14%" not in problem:
            fails.append("warning did not name the worst room/figure: %r" % problem)
        if "gap" not in problem.lower():
            fails.append("warning did not mention gap rows: %r" % problem)

    # 5. Exactly at the 15% default line: still counts as exhausted (<=, not <).
    results = [_room("Garage", gap=0, shortfall=0.15)]
    problem = preflight.room_guide_mining_diminishing_returns(results)
    if not problem:
        fails.append("a shortfall exactly at the line did not warn")

    # 6. The wrapper against a real but synthetic gap result, via the real
    #    keyword-demand files but a monkeypatched score_room, proves the
    #    wiring itself, not just the shared pure function.
    import room_guide_underperformance as rgu
    real_score_room = rgu.score_room
    try:
        rgu.score_room = lambda us, gl, room: _room(room, gap=1, shortfall=0.5)
        preflight.FAIL, preflight.WARN = [], []
        preflight.gate_room_guide_mining_diminishing_returns()
        if preflight.WARN:
            fails.append("wrapper warned despite a monkeypatched real gap: %r"
                         % preflight.WARN)
    finally:
        rgu.score_room = real_score_room

    # 7. The real committed keyword-demand files, as they stand today
    #    (every room already independently confirmed 0 gap, worst under
    #    15%): the real wrapper must warn, proving today's actual state is
    #    the exhausted one this gate exists to name.
    preflight.FAIL, preflight.WARN = [], []
    preflight.gate_room_guide_mining_diminishing_returns()
    if not preflight.WARN:
        fails.append("the real committed files did not warn; either the "
                     "lane has genuinely stopped being exhausted (good "
                     "news, update this test) or the wrapper is broken")

    # 8. discount_cited(): every row cited -> shortfall drops to 0, nothing
    #    left to mine. Found live 2026-12-11: the weekly harvest nudged a
    #    room's raw shortfall over the line on rows every one of which
    #    candidate_history.py already cites as investigated and declined.
    result = rgu.discount_cited(
        _full_room("Family Room", partial_queries=["cited a", "cited b"]),
        history=lambda q: {"strength": "strong"})
    if result["shortfall"] != 0.0 or result["gap"] or result["partial"]:
        fails.append("discount_cited did not clear fully-cited rows: %r" % result)

    # 9. discount_cited(): one row uncited -> that row alone survives, the
    #    cited one does not, proving this discounts selectively rather
    #    than all-or-nothing.
    result = rgu.discount_cited(
        _full_room("Family Room", partial_queries=["cited", "not cited"]),
        history=lambda q: None if q == "not cited" else {"strength": "strong"})
    if [p["query"] for p in result["partial"]] != ["not cited"]:
        fails.append("discount_cited did not discount selectively: %r" % result)
    if result["shortfall"] != 0.1:
        fails.append("discount_cited shortfall wrong after partial discount: %r"
                     % result["shortfall"])

    # 10. The wrapper's retry path end to end: a synthetic room with 0 gap
    #     but a shortfall over the line must still warn once every row
    #     behind that figure is cited, and must still stay silent if even
    #     one of those rows is genuinely uncited (real work may remain).
    import candidate_history as ch
    real_score_room, real_search_history = rgu.score_room, ch.search_history
    try:
        rgu.score_room = lambda us, gl, room: _full_room(
            room, partial_queries=["needle-zz-unique-a", "needle-zz-unique-b"],
            on_topic_rows=4)
        ch.search_history = lambda q: {"strength": "strong"}
        preflight.FAIL, preflight.WARN = [], []
        preflight.gate_room_guide_mining_diminishing_returns()
        if not preflight.WARN:
            fails.append("wrapper stayed silent though every over-the-line "
                         "row was cited")

        ch.search_history = lambda q: None if q == "needle-zz-unique-b" else {"strength": "strong"}
        preflight.FAIL, preflight.WARN = [], []
        preflight.gate_room_guide_mining_diminishing_returns()
        if preflight.WARN:
            fails.append("wrapper warned despite one genuinely uncited "
                         "over-the-line row: %r" % preflight.WARN)
    finally:
        rgu.score_room = real_score_room
        ch.search_history = real_search_history

    if fails:
        print("FAIL (%d):" % len(fails))
        for f in fails:
            print("  - %s" % f)
        return 1
    print("test_gate_room_guide_mining_diminishing_returns: all cases pass")
    return 0


if __name__ == "__main__":
    sys.exit(main())
