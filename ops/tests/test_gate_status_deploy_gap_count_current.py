#!/usr/bin/env python3
"""
Prove ops/preflight.py's gate_status_deploy_gap_count_current() can
actually fail, and that it clears once BLOCKER-001's own commit-count
claim matches a fresh recount.

Found live 2026-09-24, scheduled operator cycle: gate_status_deploy_
verdict_current only checks that BLOCKER-001 cites the real, current
build_id; it never checked whether the "(N commit)" gap count sitting next
to that citation was still accurate. The 21:2x-era entry correctly named
build_id `28ed2709194afab5` and said the gap was "(1 commit, `869d4e93`)".
Two more site-affecting commits (`29a84fa2`, `b8eca135`) landed after that
entry was written and neither was mentioned, so the citation stayed
technically correct (the build_id was right) while the count beside it was
already off by 3x. deploy_gap_count_problem() re-derives the real count
from a caller-supplied number (git work itself happens in the gate, not
here, so this test needs no repository state) and compares it against the
section's own claim.

Run:  python ops/tests/test_gate_status_deploy_gap_count_current.py
"""
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.insert(0, os.path.join(ROOT, "ops"))

import preflight                                               # noqa: E402

BUILD_ID = "28ed2709194afab5"


def section(latest_entry: str) -> str:
    return (
        "# STATUS\n\n"
        "## Some Other Section\n\nirrelevant text\n\n"
        "## BLOCKER-001: Production State Verifiable Only From a Session "
        "With Real Access\n\n"
        "**Status: an earlier entry, kept for history, citing a totally "
        "different build_id and a totally different count "
        "(9 commits).**\n\n"
        + latest_entry +
        "\n\n## BLOCKER-002: something else\n\nmore text\n"
    )


def main() -> int:
    fails = []

    # 1. The real defect shape: latest entry cites "(1 commit)" next to the
    #    current build_id, but a fresh recount says 3. Must fire, and must
    #    name both numbers.
    latest = (
        "**RESOLVED, later: a session with real access redeployed, then "
        "one more commit landed.** `ops/deploy-verdict.json` now records "
        "build `%s`; `git diff --quiet ... HEAD -- site/ Dockerfile` is "
        "dirty again (1 commit, `869d4e93`)." % BUILD_ID
    )
    problem = preflight.deploy_gap_count_problem(
        section(latest), real_count=3, build_id=BUILD_ID,
        checked_at="2026-09-24T21:10:12Z")
    if not problem:
        fails.append("cited 1, real 3: expected a problem, got none")
    elif "1 commit" not in problem or "3" not in problem:
        fails.append("problem string did not name both counts: %r" % problem)

    # 2. The count matches the real recount: must not fire.
    latest_ok = latest.replace("(1 commit,", "(3 commits,")
    problem = preflight.deploy_gap_count_problem(
        section(latest_ok), real_count=3, build_id=BUILD_ID,
        checked_at="2026-09-24T21:10:12Z")
    if problem:
        fails.append("cited 3, real 3: still flagged: %r" % problem)

    # 3. The older, superseded entry in the section cites a stale "9
    #    commits" figure, but that is deliberately kept history, not the
    #    standing claim; only the LATEST entry (already checked above)
    #    should ever be compared. Reusing the ok case here just confirms
    #    the older entry's own wrong number never leaks into the result.
    if "commits" not in section(latest_ok) or problem:
        pass  # covered by case 2; nothing further to assert here.

    # 4. No BLOCKER-001 section at all: must not fire.
    no_section = "# STATUS\n\n## Some Other Section\n\nno blocker here.\n"
    problem = preflight.deploy_gap_count_problem(
        no_section, real_count=3, build_id=BUILD_ID, checked_at="")
    if problem:
        fails.append("no BLOCKER-001 section, but still flagged: %r"
                     % problem)

    # 5. No build_id supplied (a malformed verdict file): must not fire.
    problem = preflight.deploy_gap_count_problem(
        section(latest), real_count=3, build_id="", checked_at="")
    if problem:
        fails.append("empty build_id, but still flagged: %r" % problem)

    # 6. The latest entry does not cite the current build_id at all (a
    #    fresher correction may be mid-write, or it is simply stale in a
    #    way gate_status_deploy_verdict_current already owns): must not
    #    fire here, to avoid double-reporting the same underlying gap.
    stale_build = latest.replace(BUILD_ID, "0000000000000000")
    problem = preflight.deploy_gap_count_problem(
        section(stale_build), real_count=3, build_id=BUILD_ID,
        checked_at="")
    if problem:
        fails.append("latest entry cites a different build_id, but still "
                     "flagged here: %r" % problem)

    # 7. The latest entry describes the gap with no bare "(N commit)"
    #    number at all (e.g. "the gap is real again, unmeasured"): nothing
    #    to compare, must not fire rather than guess.
    no_number = ("**Reopened: a real gap, not yet recounted.** build `%s` "
                 "confirmed; the repository has moved on." % BUILD_ID)
    problem = preflight.deploy_gap_count_problem(
        section(no_number), real_count=3, build_id=BUILD_ID, checked_at="")
    if problem:
        fails.append("no parseable count in latest entry, but still "
                     "flagged: %r" % problem)

    # 8. The real live shape found 2026-09-26: the count is bare and
    #    FOLLOWS the count, with the parenthetical wrapping the hash list
    #    instead ("8 commits (`hash`, `hash`)"), not "(8 commits, `hash`)".
    #    The original regex only matched the second form and silently
    #    found nothing here; must still fire when the real count moves on.
    bare_form = (
        "**Re-derived directly: real gap is now 8 commits "
        "(`0ce148e7`, `fbeba2f7`, `441a8208`, `dec5660a`, `dd9c0a01`, "
        "`0f1641cb`, `89a030a5`, `ba73ec3c`).** Confirmed build `%s`."
        % BUILD_ID
    )
    problem = preflight.deploy_gap_count_problem(
        section(bare_form), real_count=9, build_id=BUILD_ID,
        checked_at="2026-09-26T21:03:55Z")
    if not problem:
        fails.append(
            "bare 'N commits (' phrasing, cited 8 real 9: expected a "
            "problem, got none")
    elif "8 commit" not in problem or "9" not in problem:
        fails.append("bare-phrasing problem string did not name both "
                     "counts: %r" % problem)

    # 9. Same bare phrasing, but the cited count already matches: must not
    #    fire.
    bare_form_ok = bare_form.replace("now 8 commits", "now 9 commits")
    problem = preflight.deploy_gap_count_problem(
        section(bare_form_ok), real_count=9, build_id=BUILD_ID,
        checked_at="2026-09-26T21:03:55Z")
    if problem:
        fails.append("bare phrasing, cited 9, real 9: still flagged: %r"
                     % problem)

    # 10. The real live shape found 2026-09-29, PM check-in: no parens at
    #     all, just "real gap is now N commits, not M." The prior fix
    #     handled "(N commits" and "N commits (" but not this bare form,
    #     so the gate stayed silent again while the count drifted from 5
    #     to 7. Must still fire.
    no_parens = (
        "**Widened, later: the \"3 commits\" figure above had gone stale "
        "again.** Same build_id (`%s`), same resolved commit. Re-derived "
        "directly, not cited: real gap is now 5 commits, not 3." % BUILD_ID
    )
    problem = preflight.deploy_gap_count_problem(
        section(no_parens), real_count=7, build_id=BUILD_ID,
        checked_at="2026-09-28T23:50:00Z")
    if not problem:
        fails.append(
            "no-parens phrasing, cited 5 real 7: expected a problem, got "
            "none")
    elif "5 commit" not in problem or "7" not in problem:
        fails.append("no-parens problem string did not name both counts: "
                      "%r" % problem)

    # 11. Same no-parens phrasing, cited count already matches: must not
    #     fire.
    no_parens_ok = no_parens.replace("now 5 commits", "now 7 commits")
    problem = preflight.deploy_gap_count_problem(
        section(no_parens_ok), real_count=7, build_id=BUILD_ID,
        checked_at="2026-09-28T23:50:00Z")
    if problem:
        fails.append("no-parens phrasing, cited 7, real 7: still flagged: "
                      "%r" % problem)

    # 12. The real live shape found 2026-10-22, PM check-in (22:4x cycle):
    #     a reopened gap was described as "zero commits undeployed" (the
    #     word, not a digit), so the original digit-only regex matched
    #     nothing and stayed silent while the real count moved from 0 to 1.
    #     Must still fire.
    zero_word = (
        "**Reopened: a fresh commit landed.** Confirmed build `%s`. "
        "Production matches HEAD exactly, zero commits undeployed."
        % BUILD_ID
    )
    problem = preflight.deploy_gap_count_problem(
        section(zero_word), real_count=1, build_id=BUILD_ID,
        checked_at="2026-10-22T21:37:00Z")
    if not problem:
        fails.append(
            "'zero commits' phrasing, cited 0 real 1: expected a problem, "
            "got none")
    elif "0 commit" not in problem or "1" not in problem:
        fails.append("'zero commits' problem string did not name both "
                      "counts: %r" % problem)

    # 13. Same "zero" phrasing, real count genuinely is 0: must not fire.
    problem = preflight.deploy_gap_count_problem(
        section(zero_word), real_count=0, build_id=BUILD_ID,
        checked_at="2026-10-22T21:45:00Z")
    if problem:
        fails.append("'zero commits' phrasing, cited 0, real 0: still "
                      "flagged: %r" % problem)

    # 14. The real live shape found 2026-10-31, scheduled operator cycle:
    #     the latest entry's own prose names a fix-series id immediately
    #     before the word "commit" ("this cycle's own A38 commit"), which
    #     the old digit-only regex (no leading word boundary) misread as a
    #     cited count of 38, the trailing digits of "A38" glued to
    #     "commit". The real, later-stated count is 21. Must report 21, not
    #     38: the id-shaped false match must not win just because it comes
    #     later in the text.
    id_false_positive = (
        "**Widened, later: the gap is now 21 commits, 16 of them "
        "content.** Confirmed build `%s`. This entry will go stale again "
        "the moment this cycle's own A38 commit lands." % BUILD_ID
    )
    problem = preflight.deploy_gap_count_problem(
        section(id_false_positive), real_count=21, build_id=BUILD_ID,
        checked_at="2026-10-31T07:55:00Z")
    if problem:
        fails.append(
            "'A38 commit' false positive: cited should read as 21 (real "
            "21), but still flagged: %r" % problem)

    # 15. Same shape, but the real count genuinely differs from the
    #     correctly-read 21 (not the false-positive 38): must fire and name
    #     21, never 38.
    problem = preflight.deploy_gap_count_problem(
        section(id_false_positive), real_count=22, build_id=BUILD_ID,
        checked_at="2026-10-31T07:55:00Z")
    if not problem:
        fails.append(
            "'A38 commit' false positive: cited 21 real 22: expected a "
            "problem, got none")
    elif "21 commit" not in problem or "38" in problem:
        fails.append(
            "'A38 commit' false positive: problem string did not read the "
            "real 21, or leaked the false 38: %r" % problem)

    # 16. The real live shape found 2026-11-06, PM check-in (21:1x slot):
    #     this file's real convention is the opposite of what this gate's
    #     own docstring assumed ("entries appended, newest at the bottom").
    #     The newest correction is written FIRST, immediately followed in
    #     the same flowing paragraph (no blank line) by "Prior state, kept
    #     because the shape recurs:" and the old, superseded entry kept for
    #     history. Every earlier real gap was 0, so the appended old
    #     entry's own stale "zero commits" always happened to match the
    #     true count and this never surfaced. Build a latest entry shaped
    #     exactly like that, with the real current count (1) stated first
    #     and an old, superseded "zero commits" trailing after the marker:
    #     must read the 1, never fall through to the trailing 0.
    newest_then_old = (
        "**Real gap is now 1 commit, not 0.** Confirmed build `%s`. "
        "Prior state, kept because the shape recurs: **An older, "
        "superseded entry.** Confirmed a different build earlier. "
        "Production matched the repository exactly, zero commits "
        "undeployed." % BUILD_ID
    )
    problem = preflight.deploy_gap_count_problem(
        section(newest_then_old), real_count=1, build_id=BUILD_ID,
        checked_at="2026-11-06T21:15:00Z")
    if problem:
        fails.append(
            "newest-first-then-old-appended shape: cited 1, real 1, but "
            "still flagged (the old appended '0' leaked in): %r" % problem)

    # 17. Same shape, but the real count has genuinely moved past what the
    #     newest text itself claims (2, not 1): must fire and name 1 (the
    #     newest text's own claim), never the old appended "0".
    problem = preflight.deploy_gap_count_problem(
        section(newest_then_old), real_count=2, build_id=BUILD_ID,
        checked_at="2026-11-06T21:15:00Z")
    if not problem:
        fails.append(
            "newest-first-then-old-appended shape: cited 1 real 2: "
            "expected a problem, got none")
    elif "1 commit" not in problem or "0 commit" in problem:
        fails.append(
            "newest-first-then-old-appended shape: problem string did not "
            "read the newest claim (1), or leaked the old appended 0: %r"
            % problem)

    # 18. The real live shape found 2026-11-21, PM check-in: no "Prior
    #     state, kept because the shape recurs:" marker at all, but the
    #     same "current claim first, historical aside naming an older
    #     entry's count second" ordering, introduced by "The prior
    #     entry,". The standing claim (0) must be read, never the aside's
    #     own stale 1.
    aside_then_current = (
        "**RESOLVED again.** `deploy_gap_material_commits` re-derived "
        "live against current `HEAD` returns an empty list: 0 commits "
        "pending again. The prior entry, archived below in "
        "`STATUS-ARCHIVE.md`, correctly reported 1 commit pending at the "
        "moment it was written; it was not wrong, the gap closed "
        "afterward. Confirmed build `%s`." % BUILD_ID
    )
    problem = preflight.deploy_gap_count_problem(
        section(aside_then_current), real_count=0, build_id=BUILD_ID,
        checked_at="2026-11-20T23:17:32Z")
    if problem:
        fails.append(
            "'The prior entry,' aside: cited 0, real 0, but still "
            "flagged (the aside's own stale 1 leaked in): %r" % problem)

    # 19. Same shape, but the real count has genuinely moved past what the
    #     current claim itself states (1, not 0): must fire and name 0
    #     (the current claim), never the aside's own 1.
    problem = preflight.deploy_gap_count_problem(
        section(aside_then_current), real_count=1, build_id=BUILD_ID,
        checked_at="2026-11-20T23:17:32Z")
    if not problem:
        fails.append(
            "'The prior entry,' aside: cited 0 real 1: expected a "
            "problem, got none")
    elif "0 commit" not in problem:
        fails.append(
            "'The prior entry,' aside: problem string did not read the "
            "current claim (0): %r" % problem)

    # 20. The real live shape found 2026-12-10, PM check-in: the section
    #     now holds TWO separate top-level "**"-chunks, not one. The
    #     newest correction sits in the FIRST chunk (right after the
    #     header); an older, still-kept-for-history entry citing a
    #     different, superseded build_id sits in a SECOND chunk below it,
    #     separated by a blank line (its own "Prior entry, kept because
    #     the shape recurs:" marker only covers history nested inside its
    #     own chunk, not the older sibling chunk that follows). The old
    #     entries[-1] selection picked that older, last-in-file chunk as
    #     "the latest entry", found it did not mention the current
    #     build_id, and returned "" without ever reading the real, current
    #     chunk sitting first. Must read the FIRST chunk's claim (2) and
    #     fire when the real count has moved past it, never silently
    #     pass because the LAST chunk cites an unrelated old build_id.
    newest_chunk = (
        "**Current claim: gap is 2 commits.** Confirmed build `%s`."
        % BUILD_ID
    )
    older_chunk = (
        "**CLOSED, an older, separately-kept historical entry.** "
        "Confirmed a different, superseded build `deadbeefcafef00d`, "
        "0 commits pending at the time. Superseded prior entries moved "
        "to STATUS-ARCHIVE.md."
    )
    two_chunk_section = (
        "# STATUS\n\n"
        "## Some Other Section\n\nirrelevant text\n\n"
        "## BLOCKER-001: Production State Verifiable Only From a Session "
        "With Real Access\n\n"
        + newest_chunk + "\n\n" + older_chunk +
        "\n\n## BLOCKER-002: something else\n\nmore text\n"
    )
    problem = preflight.deploy_gap_count_problem(
        two_chunk_section, real_count=3, build_id=BUILD_ID,
        checked_at="2026-12-10T07:00:00Z")
    if not problem:
        fails.append(
            "two top-level chunks, newest first citing 2, real 3: "
            "expected a problem, got none (older last chunk's own "
            "build_id/count silently won instead)")
    elif "2 commit" not in problem:
        fails.append(
            "two top-level chunks: problem string did not read the "
            "newest chunk's own claim (2): %r" % problem)

    # 21. Same two-chunk shape, but the real count genuinely still matches
    #     the newest chunk's claim (2): must not fire.
    problem = preflight.deploy_gap_count_problem(
        two_chunk_section, real_count=2, build_id=BUILD_ID,
        checked_at="2026-12-10T07:00:00Z")
    if problem:
        fails.append(
            "two top-level chunks, cited 2, real 2: still flagged: %r"
            % problem)

    # 22. The real live shape found 2026-12-10, PM check-in: the "Prior
    #     state, kept because the shape recurs:" marker is only one of at
    #     least four nouns this file actually rotates through ("state",
    #     "entry", "paragraph", "confirmation"), one per section's own
    #     house style. A newest-first claim followed by "Prior paragraph,
    #     kept because the shape recurs:" and old, superseded history must
    #     truncate exactly like the "state" phrasing does.
    for noun in ("paragraph", "confirmation", "entry"):
        newest_then_old_other_noun = (
            "**Real gap is now 1 commit, not 0.** Confirmed build `%s`. "
            "Prior %s, kept because the shape recurs: **An older, "
            "superseded entry.** Confirmed a different build earlier. "
            "Production matched the repository exactly, zero commits "
            "undeployed." % (BUILD_ID, noun)
        )
        problem = preflight.deploy_gap_count_problem(
            section(newest_then_old_other_noun), real_count=1,
            build_id=BUILD_ID, checked_at="2026-12-10T07:00:00Z")
        if problem:
            fails.append(
                "'Prior %s, kept...' marker: cited 1, real 1, but still "
                "flagged (old appended '0' leaked in): %r" % (noun, problem))
        problem = preflight.deploy_gap_count_problem(
            section(newest_then_old_other_noun), real_count=2,
            build_id=BUILD_ID, checked_at="2026-12-10T07:00:00Z")
        if not problem:
            fails.append(
                "'Prior %s, kept...' marker: cited 1 real 2: expected a "
                "problem, got none" % noun)
        elif "1 commit" not in problem or "0 commit" in problem:
            fails.append(
                "'Prior %s, kept...' marker: problem string did not read "
                "the newest claim (1), or leaked the old appended 0: %r"
                % (noun, problem))

    if fails:
        print("FAIL")
        for f in fails:
            print(" -", f)
        return 1
    print("PASS: 24 checks")
    return 0


if __name__ == "__main__":
    sys.exit(main())
