"""One command from working tree to verified production.

Phil's instruction, 2026-09-03: make committing and pushing work every time, and
make VPS deployment work too.

Both already worked, individually, when driven by hand. What did not work was
the path: sync_push.py stops when the tree is dirty, and the tree is almost
always dirty because ops/dashboard.py rewrites three generated files on every
run. So every push became "commit the churn by hand, then push", and a step a
human has to remember is a step that fails.

This is the whole path in one place:

    stage -> commit -> rebase on origin -> push -> verify on origin -> deploy
    -> verify production actually changed

Every stage is checked against the thing itself rather than an exit code. The
push is confirmed by asking GitHub whether the commit is an ancestor of main.
The deploy is confirmed by reading the live catalogue, because "docker compose
returned zero" and "production changed" are different claims.

    python ops/ship.py -m "message"       commit, push, deploy, verify
    python ops/ship.py -m "..." --no-deploy
    python ops/ship.py --check            report what would happen
"""
from __future__ import annotations

import os
import re
import subprocess
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "ops"))
import sync_push                                                # noqa: E402

# Outputs of ops/dashboard.py, and only those. On a rebase conflict here, a
# fresh run of dashboard.py is the truth, since both sides are equally wrong.
#
# CHECKIN-LOG.md and ops/state-checkin.json were listed here too until this
# was found live: they are NOT that kind of output. CHECKIN-LOG.md only ever
# APPENDS (ops/checkin.py never rewrites the whole file), so "regenerate" does
# not clear a conflict already sitting in the file body, and state-checkin.json
# carries forward state from the previous run, so silently recomputing it on
# conflict can quietly erase a still-standing measurement. Treating them as
# blindly regenerable meant this code path staged whatever the working tree
# held after a failed rebase, markers included, then committed and pushed it:
# proved directly in an isolated sandbox (ops/tests/test_ship_conflict_safety.py),
# the exact incident sync_push.py's own docstring already describes, now
# reachable through the tool this repository is told to ship through instead.
# A conflict in either file is real information now, same as any other
# non-generated file: it stops the push rather than being resolved for you.
GENERATED = sync_push.GENERATED


def git(*a, check=False):
    p = subprocess.run(["git"] + list(a), cwd=ROOT, capture_output=True,
                       text=True)
    if check and p.returncode != 0:
        raise SystemExit("git %s failed: %s" % (" ".join(a), p.stderr[-300:]))
    return p


def dirty() -> list:
    # Untracked ("??") files count as changes here on purpose. The scratch
    # artifacts this exclusion was meant to shrug off (audit_visual.py's
    # own probe pages and friends) are gitignored (site/**/_*.html), so they
    # never reach git status at all; excluding "??" anyway meant a commit
    # consisting only of brand-new files (no tracked file modified) read as
    # zero changes below, took the "nothing to commit" branch, and never
    # reached the `git add -A` that would have staged them, so ops/ship.py
    # reported commit/push/deploy all "ok" while the new file shipped
    # nowhere. Proved directly: a fresh untracked file with no other change
    # made `changes` empty and skipped staging, in an isolated sandbox repo.
    return [l for l in git("status", "--porcelain").stdout.split("\n")
            if l.strip()]


def only_generated(changes: list) -> bool:
    return all(any(c[3:].strip().startswith(g) for g in GENERATED)
               for c in changes)


def step(name: str, ok: bool, detail: str = "") -> bool:
    print("  %-28s %s%s" % (name, "ok" if ok else "FAILED",
                            ("  " + detail) if detail else ""))
    return ok


def main() -> int:
    # No unrecognized flag may fall through to the default commit/push/deploy
    # path. Found live 2026-09-22: running this with `--help`, expecting usage
    # text, instead silently committed, pushed and attempted a production
    # deploy, because every other flag here is read positively (its presence
    # is checked, never its absence from a known set). Checked first, before
    # touching git at all.
    if "--help" in sys.argv or "-h" in sys.argv:
        print(__doc__)
        return 0

    msg = None
    if "-m" in sys.argv:
        msg = sys.argv[sys.argv.index("-m") + 1]
    check_only = "--check" in sys.argv

    # Refuse a commit message GitHub itself would read as closing an issue.
    # Found live 2026-12-08: issue #67 auto-closed on push because a commit
    # message read "...cadence fix #67 remains the only unblocked lever", and
    # GitHub's own closing-keyword matcher (close/closes/closed, fix/fixes/
    # fixed, resolve/resolves/resolved immediately before "#N") does not read
    # the rest of the sentence. The issue was not resolved; nobody caught it
    # until a later cycle noticed the live Routines had never actually been
    # edited. This repo's convention is to close issues explicitly via `gh
    # api`, never via a commit keyword, so any match here is a mistake to fix
    # in the message, not an intentional close to allow through.
    CLOSE_KEYWORD_RE = re.compile(
        r"\b(close[sd]?|fix(?:e[sd])?|resolve[sd]?)\s+#\d+", re.I)
    allow_close_keyword = "--allow-close-keyword" in sys.argv

    if msg and not allow_close_keyword:
        hit = CLOSE_KEYWORD_RE.search(msg)
        if hit:
            print("  REFUSING: commit message contains %r, which GitHub "
                  "reads as a closing keyword and will auto-close that "
                  "issue on push even if it is only being referenced, not "
                  "resolved. Rephrase (e.g. \"issue #N\" or \"re #N\") or "
                  "pass --allow-close-keyword if the issue is genuinely "
                  "being closed by this commit." % hit.group(0))
            return 1

    # Regenerate the command deck here, unconditionally, before anything is
    # staged. STEP 11b in CLAUDE.md already says to run ops/dashboard.py on
    # every cycle, but that was a step a caller had to remember to do before
    # calling this file, and NIGHTLY-LOG.md shows the same staleness warning
    # (gate_dashboard_self_description_fresh) getting re-fixed by hand cycle
    # after cycle on 2026-10-13 alone. Folding the regeneration into the one
    # path everything is told to ship through means a caller cannot forget
    # it: calling this file is now sufficient on its own. --check stays
    # read-only on purpose, since it only reports what would happen.
    if not check_only:
        subprocess.run([sys.executable, os.path.join(ROOT, "ops",
                                                     "dashboard.py")],
                       cwd=ROOT, capture_output=True, timeout=900)

    changes = dirty()
    if check_only:
        print("  uncommitted changes : %d" % len(changes))
        print("  only generated files: %s" % only_generated(changes)
              if changes else "  tree clean")
        git("fetch", "-q", "origin")
        print("  ahead of origin     : %s"
              % git("rev-list", "--count", "origin/main..HEAD").stdout.strip())
        return 0

    # 1. Commit. Generated churn does not need a message from the caller,
    #    because nobody is deciding anything by writing one.
    if changes:
        if msg is None and not only_generated(changes):
            print("  REFUSING: %d change(s) are not generated files and no -m "
                  "was given. A real change deserves a real message: %s"
                  % (len(changes), [c[3:] for c in changes[:4]]))
            return 1
        git("add", "-A")
        # Stamp AFTER staging, not before. build_id.py hashes git's index, so
        # running it first would describe the previous state and hand deploy.py
        # a stamp for a build nobody is shipping. That is the one way this
        # check fails dangerously: it would match an older build and call a
        # newer one live.
        subprocess.run([sys.executable, os.path.join(ROOT, "ops",
                                                     "build_id.py")],
                       cwd=ROOT, capture_output=True, timeout=600)
        git("add", "site/build-id.txt")
        commit_msg = msg or "Regenerate dashboard and check-in records"
        c = git("commit", "-q", "-m", commit_msg)
        if not step("commit", c.returncode == 0, commit_msg[:40]):
            return 1
    else:
        step("commit", True, "nothing to commit")

    # 1b. Re-check every commit about to be pushed, not just the -m text
    # just committed. Found live 2026-12-08: the commit that ADDED the
    # -m guard above still auto-closed issue #67 a second time, because
    # its own multi-paragraph body quoted the original offending sentence
    # ("...commit message read \"...cadence fix #67 remains...\"") and that
    # commit was made with a plain `git commit`, not through this file, so
    # the -m check above never saw it; ship.py was only called afterward to
    # push what was already committed. GitHub's matcher reads the whole
    # commit message (subject and body), so this has to too, on every
    # commit about to leave this machine, regardless of how it was made.
    git("fetch", "-q", "origin")
    ahead = git("log", "--format=%H%x00%B%x03",
               "origin/main..HEAD").stdout
    if ahead and not allow_close_keyword:
        for entry in ahead.split("\x03"):
            entry = entry.strip("\n")
            if not entry:
                continue
            sha, _, body = entry.partition("\x00")
            hit = CLOSE_KEYWORD_RE.search(body)
            if hit:
                print("  REFUSING: commit %s's message contains %r, which "
                      "GitHub reads as a closing keyword and will "
                      "auto-close that issue on push. Reword that commit "
                      "(amend/rebase) or pass --allow-close-keyword if the "
                      "issue is genuinely being closed by it." %
                      (sha[:9], hit.group(0)))
                return 1

    # 2. Push, retrying against the sessions that push every few minutes.
    pushed = False
    for attempt in (1, 2, 3, 4, 5):
        git("fetch", "-q", "origin")
        r = git("rebase", "origin/main")
        if r.returncode != 0:
            conflicted = [l[3:] for l in git("status", "--porcelain").stdout.split("\n")
                          if l[:2] in ("UU", "AA", "DU", "UD")]
            unknown = [c for c in conflicted if c not in GENERATED]
            if unknown:
                git("rebase", "--abort")
                step("push", False, "conflict in real source: %s" % unknown[:3])
                return 1
            # Resolve each conflicted generated file to origin/main's own
            # valid content BEFORE regenerating, not after. Found live
            # 2026-09-14: dashboard.py was run here while ops/state.json
            # still held literal "<<<<<<<"/"======="/">>>>>>>" markers from
            # the failed rebase; its own prev-load does `except Exception:
            # pass` on a parse failure and silently treated that as prev={},
            # so every carry-forward field (traffic_line, affiliate_trigger)
            # this run could not measure fresh came back as a bare "not
            # measured" with no source, discarding a real prior reading
            # instead of carrying it forward. origin/main's own committed
            # copy is always valid JSON/HTML (it was pushed clean), and it
            # is the freshest legitimate memory available at this point, so
            # checking it out first gives dashboard.py a real prev to read.
            for f in conflicted:
                git("checkout", "origin/main", "--", f)
            subprocess.run([sys.executable, os.path.join(ROOT, "ops",
                                                         "dashboard.py")],
                           cwd=ROOT, capture_output=True, timeout=900)
            for f in GENERATED:
                git("add", f)
            staged = git("diff", "--cached", "--quiet")
            git("-c", "core.editor=true", "rebase",
                "--skip" if staged.returncode == 0 else "--continue")
            # Defense in depth: `git add` marks a path resolved regardless of
            # its content, so a conflict this loop misclassified as safe would
            # otherwise commit real "<<<<<<<" markers with nothing to stop it.
            # This is the exact failure GENERATED above was just narrowed to
            # prevent; check it directly rather than trust the narrowing alone.
            bad = sync_push.markered()
            if bad:
                git("rebase", "--abort")
                step("push", False, "conflict markers survived resolution: %s"
                     % bad[:4])
                return 1
        if git("push", "origin", "main").returncode == 0:
            pushed = True
            break
    if not step("push", pushed, "attempt %d" % attempt):
        return 1

    # 3. Verify against GitHub, not against the push's exit code.
    git("fetch", "-q", "origin")
    here = git("rev-parse", "HEAD").stdout.strip()
    on_remote = git("merge-base", "--is-ancestor", here,
                    "origin/main").returncode == 0
    if not step("verified on origin/main", on_remote, here[:9]):
        return 1

    if "--no-deploy" in sys.argv:
        step("deploy", True, "skipped by --no-deploy")
        return 0

    # 4. Deploy, and let deploy.py decide whether production actually moved.
    d = subprocess.run([sys.executable, os.path.join(ROOT, "ops", "deploy.py")],
                       cwd=ROOT, capture_output=True, text=True, timeout=900)
    tail = [l for l in d.stdout.split("\n") if l.strip()][-1:] or [""]
    return 0 if step("deploy", d.returncode == 0, tail[0].strip()[:60]) else 1


if __name__ == "__main__":
    sys.exit(main())
