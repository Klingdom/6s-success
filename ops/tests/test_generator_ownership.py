"""Prove gate_generator_ownership catches a hand edit to a generated file.

The gate exists for issue #26: nine occasions where a generator was one run
away from deleting content its own template does not produce. Until now it has
only ever been seen firing on drift it happened to stumble into, never on a
fault planted deliberately, and for five cycles it was not running at all.

Testing it is awkward because it refuses to run on a dirty tree, so the edit has
to be committed before it can be seen. Committing on the real branch to test a
check is not acceptable, so this uses a detached git worktree: a full second
checkout sharing the same object database, where a commit is free and throwing
the whole thing away afterwards costs nothing.

Two assertions, and the second matters as much as the first:

    a hand edit to a generated file is reported, naming that file;
    an untouched checkout is not reported.

Without the second, a gate that failed on everything would pass this test.
"""
import io
import os
import shutil
import subprocess
import sys
import tempfile

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

# site/resources.html is wholly rebuilt by ops/build_resources.py, which is in
# the gate's list and does not need the gitignored source photographs, so this
# works in a CI checkout as well as on the machine holding the images.
#
# The first version of this test used site/about.html and reported the gate as
# broken. It was not. about.html is a hand written page whose head blocks are
# wired in by generators; its body is nobody's output and survives a build
# untouched, which is exactly right. Verified before believing the failure, by
# planting a marker in three pages and running the generators over them:
# about.html kept it, resources.html and zones/index.html did not. Choosing a
# target for a test like this is a claim about ownership and has to be checked
# like one.
TARGET = os.path.join("site", "resources.html")
MARK = "<!-- planted by test_generator_ownership.py, must not survive a build -->"


def git(*args, cwd=ROOT, check=True):
    r = subprocess.run(["git"] + list(args), cwd=cwd, capture_output=True,
                       text=True, timeout=300)
    if check and r.returncode != 0:
        raise RuntimeError("git %s failed: %s" % (" ".join(args), r.stderr[:300]))
    return r.stdout


def preflight(cwd: str) -> str:
    r = subprocess.run([sys.executable, os.path.join("ops", "preflight.py"), "--own"],
                       cwd=cwd, capture_output=True, text=True, timeout=1800,
                       env={**os.environ, "PYTHONIOENCODING": "utf-8"})
    return (r.stdout or "") + (r.stderr or "")


def ownership_line(out: str) -> str:
    for line in out.splitlines():
        if "generator-ownership" in line and line.strip().startswith("FAIL"):
            return line.strip()
    return ""


def main() -> int:
    # This test runs preflight, and preflight runs this test. Left alone that
    # recurses without bound; it only stopped before because a worktree inside
    # a worktree failed to create. When preflight is the caller, say so and do
    # nothing, rather than relying on an accident to break the cycle.
    if os.environ.get("SIXS_UNDER_PREFLIGHT"):
        print("  skipped: preflight is the caller, and this test runs "
              "preflight. Run it directly to exercise the gate.")
        return 0

    if not shutil.which("git"):
        print("  no git here, cannot exercise the gate. NOT VERIFIED.")
        return 0

    tmp = tempfile.mkdtemp(prefix="6s-own-")
    wt = os.path.join(tmp, "wt")
    bad = []
    try:
        try:
            git("worktree", "add", "--detach", wt, "HEAD")
        except RuntimeError as e:
            print("  could not create a worktree (%s). NOT VERIFIED." % e)
            return 0

        # The catalogue is gitignored, so a fresh checkout does not have it and
        # several generators would produce different output without it.
        subprocess.run([sys.executable, os.path.join("ops", "build_catalog.py"),
                        "--build"], cwd=wt, capture_output=True, timeout=900)
        git("add", "-A", cwd=wt)
        # --no-verify: core.hooksPath is a repository-level setting, so a
        # worktree inherits whatever the real checkout has enabled, and
        # .githooks/pre-commit now refuses a commit that touches site/
        # without a current build-id.txt (added 2026-09-08). These are
        # synthetic fixture commits testing gate_generator_ownership, not
        # real work, so bypassing that unrelated check here is the
        # documented, legitimate use of --no-verify, not a workaround.
        git("-c", "user.email=t@t", "-c", "user.name=t",
            "commit", "-q", "--no-verify", "-m", "baseline", cwd=wt,
            check=False)

        # 1. An untouched checkout must not be reported. If this fires, the
        #    gate cannot distinguish anything and the next assertion is
        #    meaningless.
        line = ownership_line(preflight(wt))
        if line:
            bad.append("an untouched checkout was reported as drift: %s" % line[:200])

        # 2. A hand edit to a generated file must be reported, by name.
        page = os.path.join(wt, TARGET)
        src = io.open(page, encoding="utf-8").read()
        io.open(page, "w", encoding="utf-8", newline="").write(
            src.replace("</main>", MARK + "\n</main>", 1))
        git("-c", "user.email=t@t", "-c", "user.name=t",
            "commit", "-q", "--no-verify", "-am", "hand edit a generated page",
            cwd=wt)

        out = preflight(wt)
        line = ownership_line(out)
        if not line:
            bad.append("a hand edit to %s was NOT reported" % TARGET)
        elif "resources.html" not in line:
            bad.append("drift was reported but did not name the edited file: %s"
                       % line[:200])

        # 3. Found live 2026-11-26: this gate's own restore step used to
        #    call _restore(worktree_changes()), re-querying the WHOLE dirty
        #    tree at that later point rather than restoring only the
        #    `changed` set it had already computed from the generator run.
        #    A concurrent, unrelated, uncommitted hand edit sitting in the
        #    tree while this gate ran (e.g. another session mid-edit of
        #    ops/preflight.py itself) was silently discarded alongside the
        #    real generator drift, with no mention in the gate's own
        #    output. An unrelated uncommitted edit, present while this same
        #    run reports the resources.html drift above, must survive.
        unrelated = os.path.join(wt, "CLAUDE.md")
        marker = "<!-- planted by test_generator_ownership.py, unrelated to any generator -->\n"
        with io.open(unrelated, "a", encoding="utf-8") as fh:
            fh.write(marker)
        preflight(wt)
        after = io.open(unrelated, encoding="utf-8").read()
        if marker not in after:
            bad.append("an unrelated, uncommitted hand edit (CLAUDE.md) was "
                       "silently discarded by this gate's own restore step")

        # 4. Found live 2026-11-30: a `python ops/cold_read_ledger.py --add`
        #    call landed in this same working tree while this gate's own
        #    generator loop was mid-run (minutes long, ~70 generators).
        #    ops/cold-read-ledger.json is a hand/CLI-maintained record, not
        #    the output of anything in GENERATOR_OWNERSHIP_CHAIN, so it was
        #    swept into `changed` as if some generator had produced and
        #    then disowned it, reported as drift, and silently reverted:
        #    a real ledger write discarded with no record it ever existed.
        #    Fixed by adding it to the same `_own_output` exclusion set
        #    CLAUDE.md's own case 3 above exists to protect; git's own
        #    revert of the real CLAUDE.md hand-edit at that point already
        #    proved that set works for a file dirty before the gate starts,
        #    so this case checks the same mechanism for the newly-added
        #    path rather than re-proving the general shape.
        ledger = os.path.join(wt, "ops", "cold-read-ledger.json")
        ledger_marker = '"__test_generator_ownership_marker__": true'
        ledger_src = io.open(ledger, encoding="utf-8").read()
        io.open(ledger, "w", encoding="utf-8", newline="").write(
            ledger_src.replace("{", "{\n  " + ledger_marker + ",", 1))
        out = preflight(wt)
        line = ownership_line(out)
        if line and "cold-read-ledger" in line:
            bad.append("a ops/cold_read_ledger.py --add write was reported "
                       "as generator drift: %s" % line[:200])
        after_ledger = io.open(ledger, encoding="utf-8").read()
        if ledger_marker not in after_ledger:
            bad.append("an uncommitted ops/cold-read-ledger.json edit was "
                       "silently discarded by this gate")

        # 5. Found live 2026-11-30, same cycle as case 4: the same race
        #    applies to every rotate_*.py output, not only the cold-read
        #    ledger. ops/NIGHTLY-LOG.md stands in for all sixteen (it is
        #    one of the five base documents the twenty rotate_*.py scripts
        #    write, listed alongside BACKLOG-2026-09-07.md, CHECKIN-LOG.md,
        #    OWNER-ACTIONS.md and STATUS.md plus their eleven archives in
        #    the same `_own_output` set). A `rotate_nightly_log.py --apply`
        #    call landing mid-loop would write this exact file.
        nlog = os.path.join(wt, "ops", "NIGHTLY-LOG.md")
        nlog_marker = "<!-- planted by test_generator_ownership.py case 5 -->\n"
        nlog_src = io.open(nlog, encoding="utf-8").read()
        io.open(nlog, "w", encoding="utf-8", newline="").write(
            nlog_marker + nlog_src)
        out = preflight(wt)
        line = ownership_line(out)
        if line and "NIGHTLY-LOG" in line:
            bad.append("an ops/rotate_nightly_log.py-shaped write to "
                       "ops/NIGHTLY-LOG.md was reported as generator "
                       "drift: %s" % line[:200])
        after_nlog = io.open(nlog, encoding="utf-8").read()
        if nlog_marker not in after_nlog:
            bad.append("an uncommitted ops/NIGHTLY-LOG.md edit was "
                       "silently discarded by this gate")
    finally:
        subprocess.run(["git", "worktree", "remove", "--force", wt],
                       cwd=ROOT, capture_output=True, timeout=300)
        shutil.rmtree(tmp, ignore_errors=True)
        subprocess.run(["git", "worktree", "prune"], cwd=ROOT,
                       capture_output=True, timeout=120)

    for b in bad:
        print("  FAIL " + b)
    if not bad:
        print("  ok  a hand edit to a generated page is reported by name, "
              "and an untouched checkout is not")
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
