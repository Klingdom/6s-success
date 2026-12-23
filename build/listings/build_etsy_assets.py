#!/usr/bin/env python3
"""Turn the finished print packs into the files an Etsy listing actually needs.

WHY THIS EXISTS
---------------
The packs in build/products are HTML with print CSS. That is the right source
format and the wrong delivery format: somebody who pays for a printable expects
a PDF that prints correctly on their own printer, not a web page they have to
open in a browser and hope prints the same way. This renders each chosen pack
through a headless browser, which honours the same print CSS the site uses, and
then measures the result rather than trusting it.

THE DEFECT THIS USED TO CORRECT ON THE WAY THROUGH
---------------------------------------------------
Nine 3.5in cards used to be 10.5in of content against a 0.4in page margin
leaving 10.2in of printable height: every pack overflowed by 0.3in and
Chromium pushed that strip onto a page of its own, so every second page of
every rendered pack was a near-empty sheet carrying three orphaned card
footers. Fixed upstream 2026-09-06 in `ops/build_catalog.py` itself (Phil's
own `9e7b1cd1`/`f2885908`: 0.3in/0.4in page margin, 3.4in cards), which is
where it belonged: the site edition and the marketplace edition read the same
source file and no longer need a separate override here. A `print_fix.css`
override used to sit on top of that, at slightly different values (0.25in
margin, 3.49in rows), which still produced the right page count but was a
second, silently divergent card size nobody had asked for; removed
2026-09-27 once the two were confirmed to render the same normalized text
and page counts either way (`MARKETPLACE-LISTINGS.md`'s own account of this
fix names removing it as "the honest next step").

WHAT IT DELIBERATELY DOES NOT DO
--------------------------------
Invent a mockup. No hands, no wooden table, no printer, no styled desk. Those
photos sell, we do not have them, and faking one is a claim about a physical
object that does not exist. The listing images here are rendered from the
finished PDF, so what the shopper sees is exactly the file they receive.

Run:  python build/listings/build_etsy_assets.py
"""
from __future__ import annotations

import os
import re
import shutil
import signal
import subprocess
import sys
import time
from pathlib import Path

import pymupdf

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
HERE = os.path.join(ROOT, "build", "listings")
OUT = os.path.join(HERE, "etsy")
TMP = os.path.join(OUT, "_tmp")

CARD_MARK = re.compile(r"\b\d+ / \d+\b")


def find_browser() -> str | None:
    """Locate a Chromium-family headless browser on whatever machine this
    runs on.

    Phil runs this on Windows, where Edge is Chromium underneath and takes
    the same --print-to-pdf flags. An operator sandbox has no Edge but often
    has a real Chromium (Playwright's own download, or a system package), and
    the render/audit logic here does not care which binary drew the PDF, so
    checking a short list beats hardcoding one path and leaving this whole
    file unrunnable anywhere but Phil's laptop. $ETSY_BROWSER overrides both.
    """
    override = os.environ.get("ETSY_BROWSER")
    if override and os.path.exists(override):
        return override
    candidates = [
        r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe",
        r"C:\Program Files\Microsoft\Edge\Application\msedge.exe",
        "/opt/pw-browsers/chromium",
    ]
    for c in candidates:
        if os.path.exists(c):
            return c
    for name in ("chromium", "chromium-browser", "google-chrome",
                 "google-chrome-stable"):
        found = shutil.which(name)
        if found:
            return found
    return None


# listing slug, source html, delivered file name
#
# L3-entryway (build/products/RP-ENTRYWAY.html -> 6S-Entryway-Pack.pdf) was
# withdrawn 2026-09-09: that SKU is the exact one ops/generated_products.py
# already excludes from the site's own paid catalogue because the free
# Entryway deck covers it. Selling it on Etsy is the same defect on a
# different channel. See MARKETPLACE-LISTINGS.md section 3.1 and
# build/listings/check_etsy.py's free_duplicate_skus(), which now fails any
# listing that repeats this shape.
#
# L2-kitchen (build/products/RP-KITCHEN.html -> 6S-Kitchen-Pack.pdf) was
# withdrawn 2026-09-23 for the identical reason: DECISIONS.md D-024 retired
# RP-KITCHEN from the site's own paid catalogue because the free 72-card
# Kitchen deck now covers it (and more per zone), the same day
# ops/build_kitchen_deck_pdf.py made that deck genuinely downloadable. See
# MARKETPLACE-LISTINGS.md section 3.1.
LISTINGS = [
    ("L1-whole-house", "build/6S-Whole-House-Print-Pack.html",
     "6S-Whole-House-Print-Pack.pdf"),
    ("L1-whole-house", "build/6S-Standards-Pack.html",
     "6S-Standards-Pack.pdf"),
    ("L4-moving-in", "build/products/KIT-MOVING-IN.html",
     "6S-Moving-In-Kit.pdf"),
    ("L5-holiday-hosting", "build/products/KIT-HOLIDAY-HOST.html",
     "6S-Holiday-Hosting-Kit.pdf"),
]

# Goes into every listing. A printable that arrives without printing
# instructions is where the one star reviews come from: the buyer prints at
# Fit to Page, the cards come out 96% of trading card size, and the sleeves
# they already own no longer fit.
INSTRUCTIONS = ("build/listings/print-instructions.html",
                "How-to-print-these-cards.pdf")


def render(browser, src_rel, dest):
    """Render one HTML to PDF as-is: the source's own print CSS is correct
    (see the module docstring for why no override is layered on top any more).

    Found 2026-11-13, this cycle, while this exact gate was observed hanging
    live (idle Chromium zygote/renderer/gpu children, 0% CPU, surviving every
    retry below): every other headless-Chrome caller in this repository
    (ops/render_cards.py, ops/prerender_shop.py, ops/video_zone.py,
    ops/build_thumbnails.py, ops/build_social_pins.py, ops/product_links.py)
    was moved 2026-11-13 onto ops/browser.py's isolated_profile(), which
    found that THIS sandbox's own Chromium (/opt/pw-browsers/chromium, the
    only browser an operator sandbox has) hangs outright the moment an
    explicit --user-data-dir is passed, file:// included, five clean runs
    with the flag omitted against three straight hangs with it present.
    This function was never migrated: it still built its own
    tempfile.TemporaryDirectory()-backed --user-data-dir by hand below, so
    it carried the identical bug and every stall every prior cycle logged
    against this gate as "network-bound" on 6s-success.com was, at least in
    part, this, not the network: a direct curl to 6s-success.com fails fast
    with a proxy refusal in under a second, it does not spend minutes with
    Chrome's child processes idle at 0% CPU. Edge, on Phil's own Windows
    machine, still gets an isolated throwaway profile (it has a real default
    profile worth not touching); the sandbox binary gets none, exactly as
    isolated_profile() already decided for every other caller.
    """
    html = open(os.path.join(ROOT, src_rel), encoding="utf-8").read()
    tmp_html = os.path.join(TMP, os.path.basename(src_rel))
    with open(tmp_html, "w", encoding="utf-8") as fh:
        fh.write(html)
    url = "file:///" + os.path.abspath(tmp_html).replace(os.sep, "/")
    # Every other headless-Chrome caller in this repository (render_cards.py,
    # prerender_shop.py, video_zone.py, build_thumbnails.py, build_social_
    # pins.py, product_links.py) passes its own --user-data-dir; this one
    # did not, until 2026-09-13. That was a real bug (a shared profile lock
    # between rapid successive launches) but not the one actually failing
    # CI, which kept failing after that fix landed.
    #
    # The real cause, found the same day after two diagnostic-only commits:
    # this used to add --no-sandbox only when `os.geteuid() == 0`, on the
    # theory that root (this operator's own sandbox, a container) was the
    # only place needing it. GitHub's own ubuntu-24.04 runner executes as
    # the unprivileged `runner` user, so that condition was always false
    # there and --no-sandbox was never added on the one machine that
    # actually needed it. Reproduced directly: running the real Chromium
    # binary as root with --no-sandbox omitted refuses outright ("Running as
    # root without --no-sandbox is not supported") and writes no PDF, the
    # exact "no PDF produced" shape CI reported; passing the flag fixes it.
    # This script only ever renders its own local file:// HTML, never
    # remote or user-supplied content, so the isolation --no-sandbox gives
    # up buys nothing here. Added unconditionally on non-Windows instead of
    # re-deriving who needs it from who is running it.
    #
    # A separate, real shape also showed up across CI's diagnostic pushes:
    # the third or fourth headless-Chrome invocation in one busy CI job
    # occasionally produced no PDF with a clean exit and no stderr, while
    # the first two invocations in the same job and every single real
    # single-render production run never failed. That is a transient
    # resource limit on a shared runner, not a wrong flag, and the
    # --no-sandbox fix above does not by itself rule it out recurring on a
    # busier runner. Kept the retry rather than assuming one fix explains
    # both symptoms.
    #
    # Found 2026-09-13, later the same day, after every fix above landed and
    # the CI job finally completed inside its 20-minute budget for the first
    # time: gate_etsy_pdfs_current's own test (test_gate_etsy_pdfs_current.py
    # case 1, a genuinely current listing) still failed once on GitHub's
    # runner, never once locally. That run's own cleanup log named a live
    # orphaned chrome plus two chrome_crashpad_handler processes even with
    # the process-group kill above in place, meaning at least one prior
    # render in the same job left survivors the group kill did not reach
    # (crashpad is designed to detach and can setsid() itself before a
    # SIGKILL arrives, moving itself out of the very group being killed).
    # Nine listing renders in one preflight call, plus this same script's own
    # fixture invoked repeatedly by the test suite step right after, is a lot
    # of Chrome launches for one job to accumulate leaked processes against.
    # Widened 3 to 5 attempts the same cycle, then found the real cost of
    # that: gate_tests()'s own 900s per-test-file budget got taken down by
    # this exact retry loop's worst case across several real-render test
    # cases (run 909: TimeoutExpired, uncaught, crashed gate_tests itself).
    # Retries are no longer what protects correctness here either way:
    # gate_etsy_pdfs_current now treats exhausted retries against unchanged
    # content as UNCHECKED, not a false FAIL (found the same day, after this
    # widening). Back to 3, which is enough to smooth a single transient
    # stall without compounding into a second, worse timeout two layers up.
    ops_dir = os.path.join(ROOT, "ops")
    sys.path.insert(0, ops_dir)
    try:
        import browser as B
    finally:
        sys.path.remove(ops_dir)
    for attempt in range(3):
        profile_flags, cleanup_profile = B.isolated_profile(browser)
        try:
            # Found 2026-09-13, watching this gate hang past its own CI job's
            # 20-minute timeout on GitHub's runner while a local run of the
            # same script finished in 11 seconds flat. This was the one
            # headless-Chrome caller in the whole repository still on old
            # "--headless" with capture_output=True; every sibling
            # (ops/render_cards.py, ops/prerender_shop.py, and
            # ops/build_manual_print.py's own --print-to-pdf measure(),
            # doing the exact same operation this function does) already
            # uses "--headless=new" and DEVNULL streams. Old headless mode
            # is documented to sometimes leave a renderer/zygote child
            # holding the stdout/stderr pipe open after the parent exits,
            # which hangs subprocess.run() on the read even though the PDF
            # itself was already written; capture_output=True is also just
            # dead weight here, since neither stream was ever read. Matched
            # the already-proven convention rather than inventing a new one.
            #
            # Found 2026-09-13, later the same day again, after headless=new,
            # no-sandbox, DEVNULL and process-group cleanup were all already
            # in place and CI still needed 300+ seconds for a job that runs
            # in 11 seconds flat locally, uncontended: added
            # --disable-dev-shm-usage on the theory that a renderer starved
            # of /dev/shm on a memory-constrained runner sits rather than
            # crashes. Reverted the same day, still later: the very next CI
            # run carrying that flag (run 901, commit d911694a) did not stop
            # at the 300s outer bound gate_etsy_pdfs_current already enforces
            # (verified working the run before, 898, which finished in
            # 14m34s with that bound intact) — it ran the full 20 minutes
            # and was cancelled by the job's own ceiling instead, with TWO
            # orphaned python3 processes plus chrome/crashpad still alive at
            # cleanup, meaning even the outer timeout's SIGKILL did not
            # reap the child in time. Forcing a 76-page render's backing
            # store onto disk-backed /tmp instead of tmpfs is a plausible
            # way to put Chrome into an uninterruptible disk-I/O wait, which
            # SIGKILL cannot clear until the syscall returns; that would
            # explain a process still alive well past every timeout meant
            # to kill it. Not proven from here (no live access to inspect
            # the actual runner's process state), but the timing correlation
            # is exact: the one CI run with this flag is the one run that
            # broke a previously-working bound. Reverting is the smaller,
            # safer move; if the original /dev/shm hang recurs without it,
            # that needs real runner-level memory evidence, not another
            # blind flag.
            flags = ([browser, "--headless=new", "--disable-gpu",
                      "--no-pdf-header-footer"] + profile_flags +
                     ["--print-to-pdf=" + dest, url])
            if os.name != "nt":
                flags.insert(1, "--no-sandbox")
            # Found 2026-09-13, reading the job's own cleanup log after a run
            # that carried every fix above still got cancelled at the 20
            # minute mark with zero competing jobs left: GitHub's own
            # "Terminate orphan process" lines named a live "chrome" and TWO
            # live "chrome_crashpad_handler" processes still running at
            # cleanup time. subprocess.run(timeout=90)'s own TimeoutExpired
            # handling calls Popen.kill(), which signals only the direct
            # child PID; Chrome's crashpad handler is deliberately designed
            # to detach from its parent so it can report a crash even after
            # the browser dies, so killing the top process leaves it (and
            # anything else that escaped the process tree) running. Every
            # timed-out attempt was therefore leaking a live Chrome plus
            # crashpad pair rather than actually stopping anything, and
            # those survivors kept consuming the runner's CPU and memory
            # across every subsequent attempt and render, which is why nine
            # renders times three retries could exhaust a 20 minute budget
            # even at 90s per attempt: most attempts were never fast, they
            # were fighting an ever-growing pile of processes this script
            # itself had failed to kill. Launch in a new session (a new
            # process group headed by the direct child) and, on timeout,
            # kill the whole group, not just the one PID that started it.
            posix = os.name != "nt"
            proc = subprocess.Popen(flags, stdout=subprocess.DEVNULL,
                                     stderr=subprocess.DEVNULL,
                                     start_new_session=posix)
            try:
                # 90s here, not the 600s proportioned for the largest pack,
                # is a second, independent line of defense: a real render of
                # that same pack measured at 2.6s uncontended, so even heavy
                # contention from other concurrent CI jobs leaves enormous
                # margin, and a genuine hang from any future cause now fails
                # this attempt fast so the retry loop below can actually
                # retry instead of being the thing that runs out the whole
                # job's 20-minute clock.
                proc.wait(timeout=90)
            except subprocess.TimeoutExpired:
                if posix:
                    # Kill the whole process group this session started,
                    # not just the one PID Popen itself tracks: that PID is
                    # Chrome's own launcher, which forwards to a separate
                    # browser process, which is what actually forks the
                    # crashpad handler that escaped a plain proc.kill().
                    try:
                        os.killpg(os.getpgid(proc.pid), signal.SIGKILL)
                    except ProcessLookupError:
                        pass
                else:
                    proc.kill()
                proc.wait()
        finally:
            cleanup_profile()
        # Found 2026-09-13, the very next CI run after adding the retry
        # above: a plain os.path.exists(dest) check accepted a killed or
        # still-writing Chrome's own empty/partial file as success, so a
        # genuinely stale-content run got reported as current instead of
        # retried. Chrome opens the destination before it has anything to
        # write, so existence alone proves nothing; a real render is never
        # a handful of bytes.
        if os.path.exists(dest) and os.path.getsize(dest) > 1024:
            _stabilize_pdf_dates(dest)
            return
        time.sleep(attempt + 1)


_PDF_DATE = re.compile(
    rb"(/(?:Creation|Mod)Date \(D:)(\d{14})([+-]\d{2}'\d{2}'\))")
_PDF_CHROME_VERSION = re.compile(rb"(HeadlessChrome/)(\d+(?:\.\d+){3})")
_PDF_SKIA_VERSION = re.compile(rb"(Skia/PDF m)(\d+)")


def _zero_version_digits(match):
    return match.group(1) + re.sub(rb"\d", b"0", match.group(2))


def _stabilize_pdf_dates(dest) -> None:
    """Zero out the wall-clock CreationDate/ModDate Chrome's PDF writer
    stamps on every render, and the Chrome/Skia version numbers it also
    embeds.

    Found 2026-11-18: gate_generator_ownership and gate_etsy_pdfs_current
    both diff this script's output byte-for-byte against what is committed,
    and Chrome's headless --print-to-pdf stamps a fresh CreationDate and
    ModDate on every single render even when every rendered page is
    pixel-identical to the last run. That turned an unchanged source into a
    same-byte-count, different-content "defect" on every preflight pass that
    happened to re-render these PDFs, confirmed directly: opening the
    working-tree copy and the committed HEAD copy showed every metadata
    field identical except these two. Many prior cycles (ops/NIGHTLY-LOG.md)
    correctly diagnosed this as non-determinism, not real drift, and
    discarded the diff with `git checkout --`; this closes it at the source
    instead, so there is nothing left to discard.

    Found again 2026-12-23: the date fix alone was not enough. This
    sandbox's headless Chrome auto-updated from m158 to m159 since the
    2026-11-18 fix, and Chrome stamps its own version into two more fields
    on every render: `/Creator (Mozilla/5.0 ... HeadlessChrome/159.0.0.0
    Safari/537.36)` and `/Producer (Skia/PDF m159)`. All 7 of this script's
    committed PDFs came out exactly 2 bytes different from HEAD (confirmed
    byte-for-byte, nothing else moved), both diffs a single digit in one of
    these two fields. The same gate failure will recur every time this
    sandbox's Chrome build updates unless the version digits are zeroed the
    same way the date digits already are.

    Patches the raw bytes rather than re-saving through pymupdf: a first
    attempt did that and traded one non-determinism for another, pymupdf's
    own saveIncr()/save() each stamp a fresh random /ID on every write
    (confirmed by diffing two renders of the identical source), and this
    file never carried an /ID before either tool touched it. The date
    string's digit run is always exactly 14 characters
    ("D:YYYYMMDDHHMMSS"), so zeroing the digits in place changes nothing
    about file length or any byte offset elsewhere in the PDF. Same
    constraint for the version numbers: each digit is replaced with a zero
    digit one-for-one, never removed or added, so the digit run's length,
    and every byte offset after it, stays exactly as it was.
    """
    data = Path(dest).read_bytes()
    patched = _PDF_DATE.sub(rb"\g<1>00000000000000\g<3>", data)
    patched = _PDF_CHROME_VERSION.sub(_zero_version_digits, patched)
    patched = _PDF_SKIA_VERSION.sub(_zero_version_digits, patched)
    if patched != data:
        Path(dest).write_bytes(patched)


def audit(pdf_path):
    """Measure the PDF. Returns pages, page sizes, card count, near-empty pages."""
    doc = pymupdf.open(pdf_path)
    sizes = set()
    cards = 0
    junk = 0
    for page in doc:
        sizes.add((round(page.rect.width / 72, 2), round(page.rect.height / 72, 2)))
        text = page.get_text()
        found = len(CARD_MARK.findall(text))
        cards += found
        if len(text.strip()) < 120 and found == 0:
            junk += 1
    pages = doc.page_count
    doc.close()
    return pages, sizes, cards, junk


def preview(pdf_path, pages, dest, cols, width=2000, height=1500):
    """Lay selected PDF pages on a neutral card, generously margined so that
    whatever aspect ratio the marketplace crops the thumbnail to, the content
    survives the crop."""
    doc = pymupdf.open(pdf_path)
    count = len(pages)
    rows = (count + cols - 1) // cols
    margin = int(width * 0.07)
    gap = int(width * 0.022)
    cell_w = (width - 2 * margin - gap * (cols - 1)) / cols
    cell_h = (height - 2 * margin - gap * (rows - 1)) / rows
    scale = min(cell_w / 8.5, cell_h / 11.0)
    page_w = 8.5 * scale
    page_h = 11.0 * scale

    canvas = pymupdf.open()
    sheet = canvas.new_page(width=width, height=height)
    sheet.draw_rect(pymupdf.Rect(0, 0, width, height), color=None,
                    fill=(0.937, 0.906, 0.839))
    x0 = (width - (cols * page_w + (cols - 1) * gap)) / 2
    y0 = (height - (rows * page_h + (rows - 1) * gap)) / 2
    for i, pno in enumerate(pages):
        row, col = divmod(i, cols)
        x = x0 + col * (page_w + gap)
        y = y0 + row * (page_h + gap)
        rect = pymupdf.Rect(x, y, x + page_w, y + page_h)
        sheet.draw_rect(rect + (4, 4, 4, 4), color=None, fill=(0.78, 0.75, 0.70))
        sheet.show_pdf_page(rect, doc, pno)
    sheet.get_pixmap(dpi=150).save(dest)
    canvas.close()
    doc.close()


def _regenerate_sources() -> None:
    """Rebuild every HTML file LISTINGS reads before rendering any of them.

    Found 2026-09-15: `9ff67ac8` rebuilt the Kitchen, Moving-In and Holiday
    Hosting PDFs and gate_etsy_pdfs_current went green, then failed on the
    same three listings again the very next run, with content.json
    unchanged in between. Root cause: this script only ever reads whatever
    already sits at build/products/*.html and build/6S-Whole-House-Print-
    Pack.html on disk (render() calls `open(...)`, never a generator); it
    never regenerates them itself. build/products/ is gitignored, so
    nothing commits its freshness and nothing enforces it either. Whoever
    ran the rebuild had a stale build/products/RP-KITCHEN.html already on
    disk (from before some earlier content.json edit) and rendered that,
    which produced a PDF that satisfied the gate's before/after diff
    without actually catching up to content.json. The gate's own fix
    message ("Run: python build/listings/build_etsy_assets.py") could not
    have prevented this, because running it was exactly what produced the
    stale fix. Regenerating the three real sources here, every run, closes
    the gap the same way issue #26's other generator-chaining fixes did.
    """
    ops_dir = os.path.join(ROOT, "ops")
    sys.path.insert(0, ops_dir)
    try:
        import build_printpack
        import build_standards
        import build_catalog
        assert build_printpack.main() == 0, "build_printpack.py failed"
        assert build_standards.main() == 0, "build_standards.py failed"
        build_catalog.build_all(build_catalog.catalogue(build_catalog.load()))
    finally:
        sys.path.remove(ops_dir)
        for m in ("build_printpack", "build_standards", "build_catalog"):
            sys.modules.pop(m, None)


def main():
    browser = find_browser()
    if not browser:
        print("FAIL: no headless Chromium-family browser found (checked Edge "
              "on Windows, Playwright's Chromium, and PATH). Set $ETSY_BROWSER "
              "to a binary that supports --headless --print-to-pdf.")
        return 1
    _regenerate_sources()
    shutil.rmtree(TMP, ignore_errors=True)
    os.makedirs(TMP, exist_ok=True)

    rows = []
    for slug, src, pdfname in LISTINGS:
        ddir = os.path.join(OUT, slug, "files")
        idir = os.path.join(OUT, slug, "listing-images")
        os.makedirs(ddir, exist_ok=True)
        os.makedirs(idir, exist_ok=True)
        dest = os.path.join(ddir, pdfname)
        render(browser, src, dest)
        if not os.path.exists(dest) or os.path.getsize(dest) <= 1024:
            print("FAIL: no PDF produced for " + slug + " from " + src)
            return 1
        pages, sizes, cards, junk = audit(dest)
        rows.append((slug, pdfname, pages, cards, junk, sizes,
                     os.path.getsize(dest)))

        stem = os.path.join(idir, os.path.splitext(pdfname)[0])
        preview(dest, [0], stem + "-1-first-page.png", 1)
        if pages >= 4:
            preview(dest, [0, 1, 2, 3], stem + "-2-four-sheets.png", 4)
        preview(dest, [pages - 1], stem + "-3-last-page.png", 1)

    for slug in sorted({s for s, _, _ in LISTINGS}):
        dest = os.path.join(OUT, slug, "files", INSTRUCTIONS[1])
        render(browser, INSTRUCTIONS[0], dest)
        pages, sizes, cards, junk = audit(dest)
        rows.append((slug, INSTRUCTIONS[1], pages, cards, junk, sizes,
                     os.path.getsize(dest)))

    shutil.rmtree(TMP, ignore_errors=True)

    header = "listing".ljust(20) + "delivered file".ljust(34)
    header += "pages".rjust(6) + "cards".rjust(7) + "junk".rjust(6) + "  bytes"
    print(header)
    for slug, pdfname, pages, cards, junk, sizes, nbytes in rows:
        print(slug.ljust(20) + pdfname.ljust(34) + str(pages).rjust(6)
              + str(cards).rjust(7) + str(junk).rjust(6)
              + "  " + format(nbytes, ",") + "  " + str(sorted(sizes)))

    problems = []
    for slug, pdfname, pages, cards, junk, sizes, nbytes in rows:
        if sizes != {(8.5, 11.0)}:
            problems.append(slug + "/" + pdfname + ": not US Letter, " + str(sizes))
        if junk:
            problems.append(slug + "/" + pdfname + ": " + str(junk)
                            + " near-empty pages")
        if nbytes > 20 * 1024 * 1024:
            problems.append(slug + "/" + pdfname + ": over 20 MB, check the "
                            "marketplace per-file size cap")
    if problems:
        print("")
        print("FAIL")
        for problem in problems:
            print("   " + problem)
        return 1
    print("")
    print("Every deliverable is US Letter with no near-empty pages. The page "
          "and card counts above are measured from the finished PDF, so the "
          "listing copy can quote them.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
