#!/usr/bin/env python3
"""
Generate the live executive dashboard from measured state.

Nothing here is hand-maintained. Every number is counted from the repository,
GitHub, or the product folders on disk, so the dashboard cannot drift from
reality the way a manually updated status file does.

Run:  python ops/dashboard.py
Writes:  EXECUTIVE-DASHBOARD-LIVE.md   (the at-a-glance read)
         ops/dashboard.html            (the same, styled, open in a browser)
         ops/state.json                (machine-readable, for trend tracking)
"""
import json, os, re, subprocess, glob, datetime, html, io, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
# Read from the in-repo content mirror, never an absolute local path. The nightly
# agent runs in the cloud with only a git checkout, so a Desktop path would
# silently produce zeros there and the dashboard would quietly lie.
CONTENT = os.path.join(ROOT, "content")
MASTER = os.path.join(CONTENT, "book")
DECKS = os.path.join(CONTENT, "decks")
MANUAL = os.path.join(CONTENT, "manual")
VIDEO = os.path.join(CONTENT, "video")

def sh(cmd, cwd=ROOT, timeout=60):
    try:
        return subprocess.run(cmd, cwd=cwd, capture_output=True, text=True,
                              shell=isinstance(cmd, str), timeout=timeout).stdout.strip()
    except Exception:
        return ""

def sh_checked(cmd, cwd=ROOT):
    """Like sh(), but a failed command reports None rather than "".

    git status --porcelain returns empty stdout both when the tree is
    genuinely clean and when the command fails outright (no repo, no
    origin/main ref to diff against, the exact "unrelated histories"
    checkout state this environment hits most cycles). sh() collapsed both
    into the same "", which let a git failure render as "clean and in
    sync" on the dashboard. Same rule as gh_token() below: unknown must be
    visible, not read as good news.
    """
    try:
        r = subprocess.run(cmd, cwd=cwd, capture_output=True, text=True,
                           shell=isinstance(cmd, str), timeout=60)
        return r.stdout.strip() if r.returncode == 0 else None
    except Exception:
        return None

def working_tree_status(clean, ahead):
    """Pure so gate_dashboard_working_tree can prove it without shelling out.

    clean and ahead are each either a real measurement or None (git could
    not answer). None must read as "could not be checked", never as
    "clean and in sync": that is the same failure direction the dashboard
    already refuses for GitHub issue counts and the live-links verdict.
    """
    if clean is None or ahead is None:
        return "could not be checked"
    return "clean, in sync" if clean and ahead == "0" else "uncommitted or unpushed work"

DASHBOARD_OWN_OUTPUT = {"EXECUTIVE-DASHBOARD-LIVE.md", "ops/dashboard.html",
                         "ops/state.json", "ops/NIGHTLY-LOG.md"}


def dashboard_citation_gap(real_commit_shas):
    """Pure so gate_dashboard_self_description_fresh can prove it without
    shelling out.

    real_commit_shas is the list of commit hashes landing strictly after
    the dashboard's own cited "Last commit" and up through the real current
    HEAD, already filtered down by the caller to commits that touch
    something outside DASHBOARD_OWN_OUTPUT. An empty list means either
    nothing has happened since the citation, or only a sibling
    dashboard-regeneration-and-log commit has, which is the one-commit lag
    dashboard.py cannot avoid (it cannot know the hash of the commit that
    will ship its own output before that commit exists). Anything else
    means real work landed with nobody rerunning this file to reflect it,
    which is the shape that recurred three times on 2026-10-02 (20:4x,
    21:4x, 22:2x), caught each time only by a human eyeballing the file
    against `git log`.
    """
    if not real_commit_shas:
        return None
    return ("%d real commit(s) landed after the dashboard's own cited "
            "commit with no regeneration since: %s"
            % (len(real_commit_shas),
               ", ".join(s[:9] for s in real_commit_shas[:5])))


def commits_total_text(commits_total):
    """Pure so gate_dashboard_shallow_commits can prove it without shelling out.

    A shallow clone's `git log --format=%h` only walks back to the shallow
    boundary, so counting its lines silently undercounts real history
    instead of failing loud: this environment's checkout is shallow on
    most cycles (issue #27) and produced "56 of 56 total" here today when
    the real total, confirmed by unshallowing, is 575. That reads as "all
    commits ever made are from the last 7 days," a false claim about the
    project's age that nobody asked for and nothing flagged. commits_total
    is None when a shallow clone could not be unshallowed (no egress to
    origin); the caller must not fall back to the shallow-truncated number
    in that case, same rule as working_tree_status above.
    """
    return str(commits_total) if commits_total is not None else "unknown (shallow clone, could not verify total)"

def commits_7d_text(commits_7d):
    """Pure so gate_dashboard_shallow_commits_7d can prove it without shelling out.

    Same shallow-boundary failure as commits_total_text above, one field over.
    `git log --since="7 days ago"` does not fail on a shallow clone either, it
    just stops counting at the shallow boundary, which for a checkout whose
    shallow depth lands inside the last 7 days produces a plausible, wrong,
    UNDERcount rather than an error. Found 2026-08-31 (cycle 18) as a single
    unreproduced "52" against a real 397, dismissed that day as a timing
    artifact; reproduced identically the next cycle (this one), same trigger
    every time: this reading is taken before dashboard.py's own unshallow
    attempt runs, one line below it in source, which only ever protected
    commits_total. commits_7d is None once a shallow clone could not be
    unshallowed, and the caller must not fall back to the truncated number.
    """
    return str(commits_7d) if commits_7d is not None else "unknown (shallow clone, could not verify)"

def social_units_text(social_units):
    """Pure so a gate can prove it without shelling out. See gate_dashboard_social_units_live."""
    return f"~{social_units:,} ready-to-publish units" if social_units is not None \
        else "not measured (corpus scan failed)"

def _carry_suffix(carried_from):
    """Shared wording for a video count this run could not measure itself.

    build/video/*.mp4 stopped being tracked in git on 2026-09-03 (commit
    6d0094dd, delivered to Phil's own Desktop instead), so a fresh checkout's
    local scan of build/video/<format>/ is now permanently empty regardless of
    how much has actually been rendered. Reporting that bare 0 would be the
    same hiding-finished-work shape already fixed for this exact family of
    line five times over, just arriving from a different direction (a change
    to where the file lives, not a missing dashboard feature). carried_from
    names when this count was last actually measured against real files, so a
    reader can tell "confirmed built, just not checkable from here" apart
    from "genuinely nothing rendered yet."
    """
    if not carried_from:
        return ""
    return (f" (carried forward from {carried_from}: build/video/*.mp4 is no "
            f"longer tracked in git, so this could not be measured here)")

def zone_video_line(built, total, wired, carried_from=None):
    """Pure so gate_dashboard_zone_videos can prove it without shelling out.

    A second, separate video product from video_shot/video_planned above.
    That tracker counts a scripted, long-form episode production (7 to 12
    minutes, six shorts each) which genuinely has not started. This counts
    the short vertical zone-reset clips ops/video_zone.py actually renders,
    matched by the same room/zone slug the renderer itself builds filenames
    from, not a raw file count that could include stale or orphaned output.
    Found 2026-09-01: the "Video" line read "0/114 episodes shot" the same
    cycle a real commit (a44335a) shipped and ffprobe-verified all 114 of
    these, and nothing on this page said a video asset of any kind existed,
    the copy-vs-control shape CLAUDE.md names, in the direction of hiding
    finished work rather than overclaiming it.
    """
    if total == 0:
        return "0/0, no zones to cover"
    if built == 0:
        return f"0/{total}, not yet rendered"
    state = "posted from the site" if wired else "rendered, not posted anywhere yet"
    return f"{built}/{total} short zone-reset videos, {state}{_carry_suffix(carried_from)}"

def zone_photo_video_line(built, total, wired, carried_from=None):
    """Pure so gate_dashboard_zone_photo_videos can prove it without shelling out.

    A third video product, distinct from both trackers above. ops/video_zone.py
    (typographic, all 114 built) and ops/video_zone_photo.py (photo-led, built
    from a zone's own approved hero picture) render the same script into two
    different formats; video_zone_photo.py's own docstring explains it replaces
    the typographic one now that most zones have a reviewed photograph. Found
    2026-09-02: nothing on this dashboard said the photo-led format existed at
    all, only 2 of it built (a sample), the same hiding-finished-work shape
    zone_video_line's own history names for the typographic format one cycle
    earlier. total is zones with an approved hero, the pool this format can
    ever cover, not all 114.
    """
    if total == 0:
        return "0/0, no zones with an approved photo yet"
    if built == 0:
        return f"0/{total} eligible, not yet rendered"
    state = "posted from the site" if wired else "rendered, not posted anywhere yet"
    return f"{built}/{total} eligible photo-led zone-reset videos, {state}{_carry_suffix(carried_from)}"

def zone_video_16x9_line(built, total, wired, carried_from=None):
    """Pure so gate_dashboard_zone_video_16x9_live can prove it without shelling out.

    A fourth video product, distinct from the three trackers above. Found
    2026-09-02: Phil's own commit 1daea3d5 rendered all 114 zone-reset clips a
    second time at 1920x1080 for YouTube specifically (the vertical format
    zone_video_line already tracks is built for Shorts, Reels and TikTok, and
    a vertical clip is the wrong shape for YouTube's own feed), ffprobe-verified,
    and nothing on this dashboard said the horizontal cut existed at all, the
    same hiding-finished-work shape zone_photo_video_line was added for one
    format earlier the same day. total is always all 114 zones, since every
    vertical clip has a horizontal counterpart by construction (both come from
    the same beats(), only the canvas differs).
    """
    if total == 0:
        return "0/0, no zones to cover"
    if built == 0:
        return f"0/{total}, not yet rendered"
    state = "posted from the site" if wired else "rendered, not posted anywhere yet"
    return f"{built}/{total} horizontal zone-reset videos for YouTube, {state}{_carry_suffix(carried_from)}"

def narrated_video_line(built, total, wired, carried_from=None):
    """Pure so gate_dashboard_narrated_videos_live can prove it without shelling out.

    A fifth video product, distinct from the four trackers above. Found
    2026-09-03: Phil's own commits (d377b09b, 80e25ea2, and the batch this
    operator found already running, ops/render_all_narrated.py) render each
    zone's short clip a third way, with real synthesised voice narration
    (edge_tts) and matching captions, replacing the silent captions-only cuts
    above rather than adding to them. Five of these (all Entryway zones) are
    already posted live on the real YouTube channel per commit 42264b13,
    the same commit that made the one earlier silent upload private; that
    posting fact is not checkable from here (no YouTube credential, the same
    wall every other tracker's "wired" already documents) and belongs in
    GOALS.md's hand-verified figure instead of this mechanical count. wired
    here means the same thing it means for every sibling tracker: linked
    from a page this repository serves, not "confirmed live on YouTube".
    total is all 114 zones, since the batch renders one at a time toward
    full coverage; built only counts a zone once both the vertical and the
    16x9 cut exist, since a lone half is not a postable pair.
    """
    if total == 0:
        return "0/0, no zones to cover"
    if built == 0:
        return f"0/{total}, not yet rendered"
    state = "posted from the site" if wired else "rendered, not posted anywhere yet"
    return f"{built}/{total} narrated zone-reset videos with real voice, {state}{_carry_suffix(carried_from)}"

def youtube_metadata_line(built, total):
    """Pure so gate_dashboard_youtube_metadata can prove it without shelling out.

    ops/build_youtube_metadata.py writes a title, description, tags and
    timestamp text for every zone video: the words are painted into the
    frames, so this file is the only thing a search index or a screen reader
    can read, the same reason ops/video_srt.py exists for the videos
    themselves. Found 2026-09-02, this operator, ranking ops/*.py by mentions
    in ops/NIGHTLY-LOG.md and finding this file at zero: it was added by
    Phil's own commit (d98d1ea) alongside ops/service_orders.py, runs clean
    and idempotent (verified: a second run reproduces all 114 files
    byte-identical), and nothing on this dashboard said it existed, the same
    hiding-finished-work shape already fixed four times this week for the
    videos, captions and social cards it sits beside. Posting still needs
    the same YouTube account only Phil can create (3.10's own wall); what
    was missing was the executive view knowing the upload-ready text exists
    at all.
    """
    if total == 0:
        return "0/0, no zones to cover"
    if built is None:
        return f"not measured this run, of {total} zones"
    if built == 0:
        return f"0/{total}, not yet written"
    return f"{built}/{total} zones, title/description/tags written, not posted anywhere yet"

def thumbnail_line(built, total):
    """Pure so gate_dashboard_thumbnails_live can prove it without shelling out.

    ops/build_thumbnails.py renders a designed 1280x720 thumbnail per zone
    video (room eyebrow, zone name, the six-S spine as the only brand mark),
    because a search-and-replace of youtube_upload.py's own commit history
    shows it reads exactly this directory when it uploads. Found 2026-09-04,
    ranking ops/*.py by mentions in ops/NIGHTLY-LOG.md: this file had exactly
    one, its own build commit, and was never given a dashboard line or a
    preflight gate the way every sibling video asset (the four cuts, the
    captions, the metadata, the social cards) already has. All 114 already
    built at the time this was written. No "wired" state the way the videos
    have: a thumbnail has no page of its own to embed in, it only matters at
    the moment of upload, the same reasoning social_pin_line already gives.
    """
    if total == 0:
        return "0/0, no zones to cover"
    if built is None:
        return f"not measured this run, of {total} zones"
    if built == 0:
        return f"0/{total}, not yet rendered"
    return f"{built}/{total} zones, YouTube thumbnail designed and ready"

def social_pin_line(built, total):
    """Pure so a gate can prove it without shelling out.

    ops/build_social_pins.py renders a static save-and-share card per zone
    for Pinterest and Instagram feed, named in GOALS.md itself as one of the
    two things under the traffic constraint that need no account to prepare
    (the other is SEO). These have no "wired" state the way the videos do,
    because a static card has no page to embed in; posting either needs the
    account only Phil can create, the same wall as 3.10. Counting both
    directories together (each build produces one of each) rather than two
    separate lines, since they are always built in the same pass and a
    split would just be two copies of the same number with different words.
    """
    if total == 0:
        return "0/0, no zones to cover"
    if built is None:
        return f"not measured this run, of {total} zones"
    if built == 0:
        return f"0/{total}, not yet rendered"
    return f"{built}/{total} zones, Pinterest and Instagram cards ready, not posted anywhere yet"

def top_owner_actions():
    """Re-derive OWNER-ACTIONS.md's own "Start here" ranked rows.

    Found 2026-09-19: the dashboard's "What needs you" section, the one
    place CLAUDE.md 24 says the owner should be able to read without
    inspecting dozens of files, listed the stale-deploy line and the
    GitHub decision queue, but never the three items OWNER-ACTIONS.md's
    own "Start here: 20 minutes, in this order" table ranks above
    everything else on that page ("If you only ever do three things from
    it, do these"), including YouTube authorisation, separately called
    "the biggest single lever on the business right now" there.
    ops/send_questions.py had the identical gap, fixed 2026-09-18
    (gate_send_questions_covers_top_owner_actions); this is the same
    "source corrected, artifact never re-derived" shape one document over.

    Parses the real committed OWNER-ACTIONS.md table fresh on every run
    (same regex gate_send_questions_covers_top_owner_actions already uses)
    rather than a frozen copy of today's three items, so a future
    re-ranking of that table changes this list too. Returns a list of
    (do, time, why_first_sentence) tuples, or [] if the table cannot be
    found, so a missing/renamed file reports nothing found rather than a
    stale prior list.
    """
    p = os.path.join(ROOT, "OWNER-ACTIONS.md")
    if not os.path.exists(p):
        return []
    src = io.open(p, encoding="utf-8").read()
    m = re.search(r"Start here.*?(\n\|[^\n]*\n\|[-\s|]*\n(?:\|[^\n]*\n)+)",
                  src, re.S)
    if not m:
        return []
    rows = [r for r in m.group(1).splitlines() if r.startswith("|")][1:]
    out = []
    for row in rows:
        if re.match(r"^\|[\s|:-]*$", row):
            continue  # the header separator row (|---|---|...|), not data
        cols = [c.strip() for c in row.strip("|").split("|")]
        if len(cols) < 4:
            continue
        do = cols[1].strip("*").strip()
        time_ = cols[2]
        why = cols[3]
        first_sentence = re.split(r"(?<=[.!?])\s", why.strip(), maxsplit=1)[0]
        out.append((do, time_, first_sentence))
    return out

def deck_readiness_line(cards_rendered, cards_total, pdf_shipped):
    """Pure so gate_dashboard_deck_readiness can prove it without shelling out.

    build/cards-rendered/ is a gitignored local build cache for the
    print-and-play PDF, empty on every fresh checkout until someone runs
    render_cards.py with a real Chromium on hand. Reading that as "0/N cards
    render clean" without context claims the print product is broken on
    every credential-less cloud cycle, when the real question, whether
    site/downloads/ already carries the built PDF, is a different one this
    run can answer directly from the repository. Same failure direction as
    every other field on this page: a plausible-looking bad number standing
    in for one this run did not actually measure. Only suppress the alarm
    when the PDF really is shipped; an unshipped, unrendered deck is still
    reported plainly, because then 0 really does mean nobody can print it.
    """
    # cards_total is None when the live gallery index could not be read (not
    # zero, not a guess): say so plainly rather than print the word "None"
    # into a sentence that reads like a measurement.
    if cards_rendered == 0 and pdf_shipped:
        total_text = f"{cards_total} cards" if cards_total is not None else "card count not measured"
        return (f"print PDF already built and shipped ({total_text}); "
                f"local render cache empty here, so 0 is not a regression")
    if cards_rendered == 0:
        total_text = str(cards_total) if cards_total is not None else "not measured"
        return f"{cards_rendered}/{total_text} cards render clean from the template layer"

    # Rendered fronts ARE the deck: preflight's gate_deck_count counts the
    # advertised card total exactly this way, because a card with text and no
    # rendered front is not a card anybody receives. cards_total is the gallery
    # index, which is a deliberate subset. Dividing one by the other produced
    # "88/72 cards render clean", a fraction reading over 100 percent and
    # comparing two different things.
    gallery = ""
    if cards_total is None:
        gallery = "; the gallery total was not measured this run"
    elif cards_total != cards_rendered:
        gallery = f"; the gallery publishes {cards_total} of them"
    return (f"{cards_rendered} cards render clean from the template "
            f"layer{gallery}")

def traffic_reading() -> tuple:
    """(measured: bool, line: str). Real visitors, or an honest statement that
    this run could not look.

    The deck has never carried a traffic number. It carries revenue, issues,
    commits and readiness, and the thing the whole business is currently
    constrained by was simply absent, so the one number that would tell Phil
    whether discovery is moving was the one number he could not see.

    Two rules here, both learned expensively.

    It reports PEOPLE, not events, and it separates automated traffic. Measured
    2026-09-08: of 878 recorded pageviews, 441 came from two sessions running at
    fifteen and ten pages a minute. Half the site's entire history is robots,
    and a headline that says 878 is wrong by a factor of two.

    And when it cannot read the database it says so, in those words. It must
    never print a zero or omit the row, because a missing number reads as no
    traffic and a zero reads as a measurement. This runs in CI, where there is
    no ssh key, so the unreadable path is the common one and has to be legible.

    Returning the bool alongside the line, rather than making the caller sniff
    the text for "not measured", is what let this call site carry a real
    reading forward (_carry_last_reading below) instead of a string match
    quietly breaking the day the wording changed.
    """
    try:
        sys.path.insert(0, os.path.join(ROOT, "ops"))
        import experiments as X
        f = X.gather()
    except Exception as e:                                    # noqa: BLE001
        return False, ("**not measured** (%s). No number here means nobody "
                "looked, not that nobody came." % str(e)[:80])
    if not getattr(f, "traffic", None):
        return False, ("**not measured** (%s). No number here means nobody "
                "looked, not that nobody came."
                % (str(getattr(f, "read_error", "")) or "analytics unreadable")[:80])
    t = f.traffic
    auto = t.get("automated_pageviews", 0)
    visits = t.get("visits")
    if visits is None:
        base = ("%d pageviews from %d visitors, %s to %s"
                % (t["pageviews"], t["visitors"], t["first"][:10], t["last"][:10]))
    else:
        base = ("%d pageviews from %d visitors across %d visits, %s to %s"
                % (t["pageviews"], t["visitors"], visits, t["first"][:10], t["last"][:10]))
    if not auto:
        return True, base
    return True, ("%s. **%d of those pageviews came from %d automated session(s)**, "
            "leaving %d from %d visitors. The remainder is not the same as "
            "strangers: it still includes Phil and any check run from a real "
            "browser."
            % (base, auto, t.get("automated_sessions", 0),
               t.get("human_pageviews", 0), t.get("human_visitors", 0)))


def traffic_line() -> str:
    """Back-compat wrapper: the line alone, for anything that only wants text."""
    return traffic_reading()[1]


# Marks the two known "this run could not look" phrasings (traffic_line's
# own and check_affiliate_trigger.verdict()'s own), used only to keep a
# pre-fix committed file's plain field from bootstrapping its own honest
# "not measured" text into a fake carried measurement. Never used to decide
# whether the CURRENT run measured; that always comes from the real
# measured/fired boolean, never a string match on this run's own text.
_UNMEASURED_MARK = re.compile(r"not measured|not evaluated", re.I)


def _carry_last_reading(prefix: str, measured: bool, line: str,
                         prev: dict, generated: str) -> dict:
    """Keep the last actually-measured reading when this run could not look.

    Generalises carry_forward() (above, revenue-specific) to any dashboard
    line that can honestly say "not measured": found needed 2026-09-14 when a
    session with a real ssh key measured traffic_line as "945 pageviews from
    74 visitors...", committed it, and the very next run in this same
    no-egress environment overwrote it with "**not measured** (no ssh key)."
    traffic_line() and affiliate_trigger had no carry-forward at all, so
    every credential-less cycle (the common case here) erased the prior
    cycle's real number, exactly the "one blind run poisons the well" bug
    carry_forward()'s own docstring already names and fixed for revenue.

    Persists the last MEASURED line under its own key, written only by a run
    that actually measured, so no run of blind cycles can erase it. Pure, so
    it can be tested without an ssh key or a live analytics database, which
    is the whole condition it exists to handle.

    Bootstraps from a committed state.json written before this function
    existed: such a file holds a real measurement in the plain field itself
    (no "_last_measured" sibling yet). Recognised as real only when it does
    not itself carry this same "could not measure" wording, the same way
    resolve_deploy_verdict()'s own "sibling" fallback reads an older file's
    nested "deploy" dict rather than assuming a fresh 0. Without this, the
    very first blind run after this fix ships would read the old field,
    find no "_last_measured" key, and discard a real reading anyway.
    """
    last_key, when_key, carried_key = (f"{prefix}_last_measured",
                                        f"{prefix}_measured_at",
                                        f"{prefix}_carried_from")
    if measured:
        return {prefix: line, last_key: line, when_key: generated,
                carried_key: None}
    last = prev.get(last_key)
    when = prev.get(when_key)
    if last is None:
        candidate = prev.get(prefix)
        if candidate and not _UNMEASURED_MARK.search(candidate):
            last, when = candidate, prev.get("generated")
    if not last:
        # Nothing measured yet, ever. Nothing to carry; show this run's own
        # honest "could not look", same as before this function existed.
        return {prefix: line, carried_key: None}
    return {prefix: ("%s (carried forward from %s; this run could not "
                     "measure it fresh: %s)" % (last, when or "an earlier run", line)),
            last_key: last, when_key: when or "", carried_key: when or "an earlier run"}


def _owner_actions_traffic_citation(path=None):
    """OWNER-ACTIONS.md's own "Last measured" header, when it names a direct
    database read, as (when, visitors, visits) or None.

    Found 2026-09-21: this dashboard's own traffic_reading() needs an ssh key
    this environment almost never has, so the common run carries forward its
    last successful read via _carry_last_reading. But a different session,
    with that key, re-measures straight into OWNER-ACTIONS.md/GOALS.md by
    hand (ops/traffic_query.sh, run on the VPS) without ever running this
    generator after, so state.json's own carried figure can sit stale behind
    a fresher, worse reading the owner-facing docs already show. Confirmed
    live that day: the deck carried 80 visitors/208 visits from 2026-09-20
    10:15 while OWNER-ACTIONS.md already carried a 2026-09-21 14:05 direct
    read of 76/190, the third straight weekly fall, for hours, with three
    separate cycles reporting the gap and none closing it.

    gate_owner_actions_last_measured_current (ops/preflight.py) already
    treats this exact header as a stable, load-bearing field; this reads the
    same line it does. Returns None on any parse miss (missing file, header
    reworded, or a "Last measured" that does not name a direct database
    read) so a future rewording degrades to "no citation found", never a
    wrong number.
    """
    p = path or os.path.join(ROOT, "OWNER-ACTIONS.md")
    if not os.path.exists(p):
        return None
    text = io.open(p, encoding="utf-8").read()
    # The citation lives somewhere inside the "Last measured" paragraph, not
    # necessarily on the header's own first line: found 2026-09-27, this
    # operator, reading dashboard._owner_actions_traffic_citation() cold.
    # The paragraph had grown a lead-in sentence about a different item
    # ("item 1 (YouTube) held and then CLEARED...") before the traffic
    # sentence, which now reads "Traffic figure below unchanged since
    # DATE UTC, when a direct database read gave N visitors/N visits/30
    # days" rather than the original "**Last measured:** DATE UTC, traffic
    # re-measured by a direct database read: N visitors/N visits/30 days"
    # this regex required word for word. Confirmed live: the real committed
    # file's own citation (57 visitors/144 visits, 2026-09-25 01:17) is
    # newer than state.json's carried reading (68/160, 2026-09-23), so the
    # dashboard should have preferred it and did not, silently, the exact
    # failure mode gate_dashboard_owner_actions_traffic_citation_current
    # exists to catch (that gate had the same paragraph-vs-first-line blind
    # spot, fixed alongside this). Widened to search the whole paragraph
    # for either phrasing, and to tolerate a line-wrapped "visits/30\ndays".
    para_m = re.search(r"\*\*Last measured:\*\*(.*?)(?:\n\n|\Z)", text, re.S)
    if not para_m:
        return None
    para = para_m.group(1)
    m = re.search(
        r"(\d{4}-\d{2}-\d{2}(?:\s+\d{2}:\d{2})?)\s*UTC,?\s*"
        r"(?:traffic re-measured by a direct database read:|"
        r"when a direct database read gave)\s*"
        r"(\d+)\s*visitors?/\s*(\d+)\s*visits?/\s*30\s+days",
        para, re.S)
    if not m:
        return None
    return m.group(1), int(m.group(2)), int(m.group(3))


def _prefer_owner_actions_traffic(carry_result: dict, attempted_line: str,
                                   citation) -> dict:
    """Prefer OWNER-ACTIONS.md's own citation over a stale carried reading,
    when it is honestly fresher.

    Pure (citation is already-extracted data, not a file read) so it can be
    proven without OWNER-ACTIONS.md or state.json. Never called when this
    run measured fresh itself: a live read always wins over any citation,
    however fresh that citation is. carry_result is whatever
    _carry_last_reading("traffic_line", ...) already produced; this only
    overrides it when citation's own timestamp sorts later than whatever
    carry_result carried (an unset carried-at loses to any real citation).
    """
    if citation is None:
        return carry_result
    cite_when, cite_visitors, cite_visits = citation
    carried_when = carry_result.get("traffic_line_measured_at") or ""
    if cite_when <= carried_when:
        return carry_result
    cite_line = "%d visitors across %d visits, 30 days" % (cite_visitors, cite_visits)
    return {
        "traffic_line": ("%s (OWNER-ACTIONS.md's own \"Last measured\" "
                         "header, a direct database read carried forward "
                         "from %s; this run could not measure it fresh: %s)"
                         % (cite_line, cite_when, attempted_line)),
        "traffic_line_last_measured": cite_line,
        "traffic_line_measured_at": cite_when,
        "traffic_line_carried_from": cite_when,
    }


def count_files(pattern, recursive=True):
    return len(glob.glob(pattern, recursive=recursive))

def read(p):
    try:
        return open(p, encoding="utf-8", errors="replace").read()
    except Exception:
        return ""

# ---------------------------------------------------------------- measure
now = datetime.datetime.now()
S = {"generated": now.strftime("%Y-%m-%d %H:%M")}

# Loaded once, up front, and reused by every carry-forward block below
# (deploy_verdict, live_links_verdict, revenue). A prior version loaded
# state.json separately in each block; the deploy_verdict block was added
# referencing a name (`_prev`) that a later block defined, which only ever
# worked by accident of load order and threw NameError once nothing later
# in the file happened to run first.
def _load_prev_state(path=None) -> dict:
    """The last regenerated state.json, tolerating one unreadable copy.

    A working-tree state.json that fails to parse is not evidence there is
    nothing to carry forward, it is evidence this run could not look, the
    exact distinction _carry_last_reading() itself exists to enforce for
    traffic_line and affiliate_trigger. Found 2026-09-15: merge commit
    d9893032 regenerated the dashboard while this exact file still held its
    own unresolved conflict markers, json.load() threw on the literal
    "<<<<<<<" text, the old bare `except: pass` below swallowed it, and
    every carry-forward field (traffic_line, affiliate_trigger,
    revenue_month, deploy_verdict, paying_customers) silently reset as if
    nothing had ever been measured, for every one of the 9 commits since,
    each one carrying nothing because the last real reading was already
    gone. Falling back to the last COMMITTED copy is never worse than the
    {} this used to fall back to: at worst it is one run behind, not zero
    runs of memory at all.

    path is only ever overridden by a test; every real caller reads the
    repository's own ops/state.json.
    """
    path = path or os.path.join(ROOT, "ops", "state.json")
    try:
        return json.load(io.open(path, encoding="utf-8"))
    except Exception:                                        # noqa: BLE001
        pass
    committed = sh("git show HEAD:ops/state.json")
    if committed:
        try:
            print("  ! working-tree ops/state.json did not parse; falling "
                  "back to the last committed copy so carry-forward fields "
                  "are not lost", file=sys.stderr)
            return json.loads(committed)
        except Exception:                                    # noqa: BLE001
            pass
    return {}


_prev = _load_prev_state()

# --- git / github
S["commit"] = sh("git rev-parse --short HEAD")
S["commit_msg"] = sh("git log -1 --format=%s")
# A shallow checkout (this environment's normal state, issue #27) makes
# `git log --format=%h` and `git log --since=...` both stop at the shallow
# boundary rather than fail, so a plain count silently understates real
# history instead of erroring. Try to unshallow first (best effort: origin
# is reachable whenever step 0 already worked, even on runs with no external
# network egress), BEFORE taking any commit count, not only the total: this
# exact bug shipped once already for commits_total alone (6.13) while
# commits_7d, computed here before that fix ran, kept reading straight off
# the still-shallow log every time. Only report a count once the repo is
# genuinely complete, never the truncated one.
#
# Found 2026-11-04, PM check-in: the default 60s sh() timeout flapped this
# unshallow between succeeding (a PM/operator session, no time pressure) and
# timing out (the hourly-brief workflow's own dashboard.py call), undoing a
# just-shipped fix within six minutes. The pack is ~2.1GB (`git count-objects
# -v`); 60s is not a safe budget for that over any network, so this one call
# gets a longer budget rather than the shared default.
if sh_checked("git rev-parse --is-shallow-repository") == "true":
    sh("git fetch --unshallow --quiet", timeout=240)
_repo_complete = sh_checked("git rev-parse --is-shallow-repository") == "false"
S["commits_7d"] = (
    len([l for l in sh('git log --since="7 days ago" --format=%h').splitlines() if l])
    if _repo_complete else None
)
S["commits_total"] = (
    len(sh("git log --format=%h").splitlines())
    if _repo_complete
    else None
)
# The traffic number, read here so a slow or unreachable analytics database
# delays only this row. See traffic_reading(): people rather than events, the
# automated share separated out, and an explicit "not measured" when it could
# not look, because a missing row reads as no traffic and a zero reads as a
# measurement. Carried forward via _carry_last_reading when this run could
# not measure it fresh, same reason revenue_month is: this environment has no
# ssh key on the common run, and without carrying, a real prior reading gets
# silently overwritten by that run's own honest ignorance.
_traffic_measured, _traffic_line_now = traffic_reading()
_traffic_carry = _carry_last_reading("traffic_line", _traffic_measured, _traffic_line_now,
                                      _prev, S["generated"])
if not _traffic_measured:
    _traffic_carry = _prefer_owner_actions_traffic(
        _traffic_carry, _traffic_line_now, _owner_actions_traffic_citation())
S.update(_traffic_carry)

# The affiliate trigger's current reading. On the deck rather than in preflight,
# because it is a number worth glancing at and not a warning worth repeating:
# PLAN-AFFILIATE-MONETISATION.md authorises one application when it fires, and
# gate_affiliate_trigger stays silent until it does. Carried forward the same
# way traffic_line is: check_affiliate_trigger.verdict()'s own "fired" return
# is None exactly when it could not evaluate, which is the honest measured/
# unmeasured signal, not a string prefix to sniff.
try:
    import check_affiliate_trigger as _T
    _aff_fired, _aff_line = _T.verdict(_T.reading())
    _aff_measured = _aff_fired is not None
except Exception as _e:                                          # noqa: BLE001
    _aff_measured = False
    _aff_line = ("not evaluated (%s). Not the same as not fired."
                % str(_e)[:70])
S.update(_carry_last_reading("affiliate_trigger", _aff_measured, _aff_line,
                              _prev, S["generated"]))

_git_status = sh_checked("git status --porcelain")
S["clean"] = (_git_status == "") if _git_status is not None else None
S["ahead"] = sh_checked("git rev-list --count origin/main..HEAD")

# A failed API call must never render as "zero open issues". GitHub outages are
# common and an empty result read as all-clear is the most dangerous possible
# failure direction for a dashboard.
#
# The `gh` CLI is not installed in every environment this script runs in (the
# cloud sandbox has GitHub access only through the REST API and a token in
# GH_TOKEN/GITHUB_TOKEN), so issues are fetched directly rather than shelling
# out to a binary that may not exist.
def gh_token():
    """Env first, then the gh CLI's own keyring.

    The dashboard reported "GitHub unreachable, issue counts UNKNOWN" on a
    machine where gh was logged in and a push had just succeeded seconds
    earlier. It was not unreachable: nothing had asked. Reporting UNKNOWN when
    the answer is one subprocess away is worse than not having the panel, since
    "nothing is blocked on you" and "I did not look" read the same on a
    dashboard and mean opposite things.
    """
    t = os.environ.get("GH_TOKEN") or os.environ.get("GITHUB_TOKEN")
    if t:
        return t
    try:
        import subprocess
        r = subprocess.run(["gh", "auth", "token"], capture_output=True,
                           text=True, timeout=20)
        return r.stdout.strip() or None
    except Exception:
        return None


def _gh_issues_once(state, token):
    import urllib.request
    req = urllib.request.Request(
        f"https://api.github.com/repos/klingdom/6s-success/issues"
        f"?state={state}&per_page=100",
        headers={"Authorization": f"Bearer {token}",
                 "Accept": "application/vnd.github+json",
                 "User-Agent": "6s-dashboard"})
    with urllib.request.urlopen(req, timeout=20) as r:
        data = json.loads(r.read().decode("utf-8", "replace"))
    # A malformed or error body (GitHub returns a JSON *object* like
    # {"message": "..."} on rate-limit/auth failure, and a transient
    # proxy hiccup was once observed to return a bare "{}") must not be
    # read as "zero issues": iterating a dict yields its string keys,
    # which silently survived the "pull_request" filter below and
    # rendered a real 2-P0/5-decision open-issue count as a false
    # all-clear "0 open issues" dashboard. Only a genuine list is data.
    if not isinstance(data, list):
        return None
    # the issues endpoint also returns pull requests; exclude them
    return [i for i in data if "pull_request" not in i]


def gh_issues(state):
    """Fetch the issue list, defended against two independently observed
    failure shapes, not just one.

    The isinstance guard above catches a non-list body. It does not catch
    the shape found afterward, in this same sandbox, on the same repo,
    within the same second: a syntactically valid but WRONG empty list,
    genuinely `[]`/200, alternating with a correct 7-item answer on
    immediate retries (X-Ratelimit-Remaining moved by 1 between calls, so
    these are two real, different upstream responses, not one cached
    reply). A dashboard that reports "0 open issues" from whichever of
    those two answers happened to land first is exactly the false
    all-clear this file exists to prevent.

    GitHub issues do not appear and vanish within a second of each other,
    so of any two readings taken moments apart, the one naming MORE open
    issues is the one to trust: a flaky read can only under-report (miss
    real issues), never invent ones that do not exist. Retry up to three
    times and keep the longest valid list seen; a real, sustained zero
    still reports as zero once nothing longer turns up.
    """
    import time
    token = gh_token()
    if not token:
        return None
    best = None
    saw_any_success = False
    for attempt in range(3):
        try:
            result = _gh_issues_once(state, token)
        except Exception:
            result = None
        if result is not None:
            saw_any_success = True
            if best is None or len(result) > len(best):
                best = result
        if attempt < 2:
            time.sleep(0.5)
    if not saw_any_success:
        return None
    return best

# Zone imagery. Counted off the pages themselves rather than off the number of
# images generated, because an image that exists and an image a reader can see
# are different facts, and only the second one is worth a dashboard row. The
# gap between them is deliberate: images that failed review are held back.
# Is any of this reaching a customer? Every product row above is measured off
# the repository, which is the correct place to measure "is it built" and the
# wrong place to answer "can somebody see it". Those were the same number for
# most of this project's life and stopped being the same the moment a build
# sat undeployed. ops/verify_deploy.py said 10 of 10 checks passed on a site
# serving a build from weeks earlier: every check was true and none of them
# asked this question.
try:
    sys.path.insert(0, os.path.join(ROOT, "ops"))
    import deploy_freshness
    S["deploy"] = deploy_freshness.check()
except Exception as e:                                       # noqa: BLE001
    # Say which of the two things went wrong. The first version of this caught
    # everything and reported "6s-success.com could not be reached", when what
    # had actually happened was a NameError in this file: sys was never
    # imported. A dashboard that turns its own bug into a claim about the
    # outside world is the exact failure this row was added to prevent.
    S["deploy"] = {"verdict": "unknown", "reachable": None, "assets": [],
                   "stale_assets": 0, "checked_assets": 0,
                   "error": f"{type(e).__name__}: {e}", "probes": []}
S["deploy_verdict"] = S["deploy"]["verdict"]


def resolve_deploy_verdict(deploy: dict, prev: dict, generated: str,
                           marker: dict | None = None,
                           repo_build_id: str | None = None) -> dict:
    """Keep a carried-forward deploy verdict's numbers matching its claim.

    The same rule live_links already has (resolve_live_links_verdict), and
    for the same reason. A run without egress cannot see production, reports
    "unknown", and used to write that over a "stale" a measuring run had
    established an hour earlier -- fixed once already for the verdict word
    itself. This is the same bug one layer under it: the carried verdict
    stayed "stale" correctly, but deploy["stale_assets"]/["checked_assets"]
    still came from *this* run's own unmeasured 0/0 default, so the
    generated dashboard read "Production is serving an older build: 0 of 0
    assets on the live homepage differ" -- a verdict and a supporting number
    disagreeing on the same line, which CLAUDE.md's own rule treats as a P0
    trust defect, not a polish item. Found 2026-08-31 by reading that exact
    sentence rather than trusting the "stale" word next to it.

    Two sessions write this same state.json (issue 6.2's collision rule), and
    only one of them may be running this fix at a given moment, so the flat
    deploy_stale_assets/deploy_checked_assets keys this function writes are
    not the only place a real number can come from: a run that measured for
    real but predates this fix only ever recorded it inside the nested
    "deploy" dict. Falling back to that nested dict, rather than to this
    run's own unmeasured default, is what makes the fix hold across both
    sessions rather than only the one that has it.

    Pure, mirroring resolve_live_links_verdict(), so preflight can prove it
    with synthetic inputs.

    2026-09-14 addition: ops/deploy.py is the only file in this repository
    that ever runs with real SSH access to production, and it used to prove
    a real deploy live and then say nothing durable about it. A session that
    deployed, confirmed current, and then (same pass) edited another file
    moved the repo's own build id on again before ever rerunning this file,
    so the next egress-less run carried forward whatever deploy_last_verdict
    prev happened to hold from BEFORE that deploy -- "stale" -- and had no
    way to tell a deploy that never happened apart from one that happened an
    hour ago and was immediately one file behind again. deploy.py now writes
    ops/deploy-verdict.json the moment it confirms a build live; `marker` is
    that file's parsed content (or None), `repo_build_id` is this run's own
    read of site/build-id.txt. Only trusted when newer than what prev already
    recorded, so an old marker can never overwrite a fresher real measurement
    or a fresher carry.
    """
    def _carried_counts():
        """The last real asset counts, from wherever they still survive.

        Shared by every carry-forward branch below (marker or plain), so
        none of them can repeat the 2026-08-31 bug: a carried verdict word
        next to this run's own unmeasured 0/0, on the exact line CLAUDE.md
        treats as a P0 trust defect.
        """
        prev_deploy = prev.get("deploy") or {}
        if "deploy_stale_assets" in prev:
            return prev["deploy_stale_assets"], prev["deploy_checked_assets"]
        if prev_deploy.get("verdict") not in (None, "unknown"):
            return (prev_deploy.get("stale_assets", deploy["stale_assets"]),
                    prev_deploy.get("checked_assets", deploy["checked_assets"]))
        return deploy["stale_assets"], deploy["checked_assets"]

    if deploy["verdict"] != "unknown":
        return {"deploy_verdict": deploy["verdict"],
                "deploy_last_verdict": deploy["verdict"],
                "deploy_verified_at": generated,
                "deploy_carried": False,
                "deploy_stale_assets": deploy["stale_assets"],
                "deploy_checked_assets": deploy["checked_assets"]}
    if marker and marker.get("verdict") == "current" and marker.get("build_id"):
        marker_time = marker.get("checked_at") or ""
        prev_time = prev.get("deploy_verified_at") or ""
        # >= , not >: once this marker has been carried into prev's own
        # deploy_verified_at, a strict > would treat it as no longer "new"
        # and silently drop back to a plain carry with no marker_note on
        # the very next regeneration, even though nothing had changed and
        # no fresher measurement had occurred. Found live, the first time
        # this ran twice in a row: the note appeared once, then vanished.
        # A genuinely fresher independent measurement (live or a newer
        # marker) always sets prev_time strictly ahead of this static
        # marker_time on its own, so >= never lets a stale marker win.
        if marker_time and marker_time >= prev_time:
            _, checked = _carried_counts()
            if marker["build_id"] == repo_build_id:
                return {"deploy_verdict": "current",
                        "deploy_last_verdict": "current",
                        "deploy_verified_at": marker_time,
                        "deploy_carried": True,
                        "deploy_marker_source": True,
                        "deploy_stale_assets": 0,
                        "deploy_checked_assets": checked}
            stale, checked = _carried_counts()
            short_m, short_r = marker["build_id"][:16], (repo_build_id or "unknown")[:16]
            return {"deploy_verdict": "stale",
                    "deploy_last_verdict": "stale",
                    "deploy_verified_at": marker_time,
                    "deploy_carried": True,
                    "deploy_marker_source": True,
                    "deploy_stale_assets": stale,
                    "deploy_checked_assets": checked,
                    "deploy_marker_note":
                        (f"A session with real access confirmed production "
                         f"current at {marker_time} (build {short_m}). The "
                         f"repository has since moved to build {short_r}, "
                         f"not yet redeployed, so this gap is whatever "
                         f"changed since that confirmation, not an unknown "
                         f"backlog.")}
    last_verdict = prev.get("deploy_last_verdict")
    if not last_verdict:
        return {"deploy_verdict": "unknown",
                "deploy_carried": False,
                "deploy_stale_assets": deploy["stale_assets"],
                "deploy_checked_assets": deploy["checked_assets"]}
    stale, checked = _carried_counts()
    return {"deploy_verdict": last_verdict,
            "deploy_last_verdict": last_verdict,
            "deploy_verified_at": prev.get("deploy_verified_at", "an earlier run"),
            "deploy_carried": True,
            "deploy_stale_assets": stale,
            "deploy_checked_assets": checked}


def resolve_deploy_reachable(deploy: dict, prev: dict, deploy_verdict: str,
                              deploy_carried: bool):
    """Keep the nested deploy["reachable"] from contradicting a carried verdict.

    resolve_deploy_verdict() above already protects the flat deploy_verdict/
    deploy_stale_assets/deploy_checked_assets keys from a run that could not
    reach production. It never touches the raw nested S["deploy"] dict
    ops/deploy_freshness.check() returns, so a run with no egress wrote its
    own unmeasured "reachable": False straight into the committed
    ops/state.json, right next to a correctly carried "current" verdict and
    0 stale assets -- the exact copy-and-control disagreement CLAUDE.md
    treats as a P0 trust defect, one key over from the bug that function
    already fixed.

    Found 2026-10-18, PM check-in (17:1x): a session with real production
    access had confirmed reachable:true; this sandbox's own regeneration,
    minutes later, was about to overwrite it with reachable:false purely
    because this sandbox has no VPS egress, with no conflict and no new
    commit forcing the regeneration at all. Caught and discarded by hand
    (`git checkout --`) before it was ever committed, because no gate
    existed to catch it. This is that gate's pure logic.

    Pure, mirroring resolve_deploy_verdict() itself, so preflight can prove
    it with synthetic inputs.
    """
    if not deploy_carried:
        return deploy.get("reachable")
    if deploy_verdict == "unknown":
        return deploy.get("reachable")
    prev_reachable = (prev.get("deploy") or {}).get("reachable")
    if prev_reachable is not None:
        return prev_reachable
    return deploy_verdict in ("current", "stale")


def resolve_deploy_assets(deploy: dict, prev: dict, deploy_carried: bool) -> list:
    """Keep the nested deploy["assets"] table from being blanked by a run with no egress.

    Same bug class as resolve_deploy_reachable() just above, one key over
    again: that function protects the nested "reachable" flag, this one
    protects the nested per-asset list (path/live-hash/local-hash) that
    ops/deploy_freshness.check() only ever populates when it actually
    reached production. Nothing in this codebase currently renders this
    list's contents (the dashboard's own prose reads the flat, already-
    protected deploy_checked_assets/deploy_stale_assets counts instead), but
    state.json is committed and read by more than this file, and an egress-
    less run silently overwriting 13 real, hashed rows with an empty list
    right next to a correctly carried "13 of 13 current" verdict is the same
    copy-and-control disagreement CLAUDE.md treats as a P0 trust defect,
    just one layer deeper than the sentence a reader sees today.

    Found 2026-12-10, reproduced live by this cycle's own regeneration after
    an earlier PM check-in (~12:4x slot) had already hit it once and
    reverted by hand with no gate to stop a repeat. This is that gate's
    pure logic, mirroring resolve_deploy_reachable() itself.
    """
    if not deploy_carried:
        return deploy.get("assets", [])
    if deploy.get("assets"):
        return deploy["assets"]
    prev_assets = (prev.get("deploy") or {}).get("assets")
    if prev_assets:
        return prev_assets
    return deploy.get("assets", [])


def zone_photo_deploy_note(zone_photos_undeployed, zone_pages_with_image):
    """The photography half of the standing 'Redeploy the site' owner note.

    Pure, so a gate can prove it with synthetic inputs rather than trusting
    the git diff that produces zone_photos_undeployed.

    Found 2026-10-09: the owner note used to claim "no zone page carries
    its photograph yet" unconditionally, any time deploy_verdict == "stale".
    That stayed true for three cycles after the 2026-10-09T05:32:43Z
    confirmed deploy, which already shipped the zone photographs (confirmed
    by reading the verdict's own commit directly: it already carried
    site/assets/zones/*.jpg and the zone-hero markup); the three commits
    since then (a sitemap dedup, a canonical-link fix, a cron-cadence fix)
    never touched a zone page or a zone asset. The note kept telling the
    owner a real, finished piece of customer-facing work was still waiting
    on them, when it had already shipped. zone_photos_undeployed is None
    when the verdict's own commit could not be resolved (shallow history,
    no marker); treated the same as True, the cautious direction, since
    "cannot tell" must never read as "confirmed live."

    Returns (clause, tail): `clause` fits after "...homepage differ from
    this repository, " and `tail` is an optional trailing sentence (empty
    when there is none).
    """
    if zone_photos_undeployed is False:
        return (f"and zone photography already matches the last confirmed "
                f"deploy ({zone_pages_with_image} zone pages carrying their "
                f"reviewed picture); this gap is elsewhere.", "")
    return ("and no zone page carries its photograph yet.",
            f" Until then {zone_pages_with_image} reviewed pictures and "
            f"every fix since the last deploy reach nobody.")


def _load_deploy_marker():
    p = os.path.join(ROOT, "ops", "deploy-verdict.json")
    try:
        with open(p, encoding="utf-8") as f:
            return json.load(f)
    except Exception:
        return None


def _repo_build_id_for_marker():
    p = os.path.join(ROOT, "site", "build-id.txt")
    try:
        return read(p).strip() or None
    except Exception:
        return None


S.update(resolve_deploy_verdict(S["deploy"], _prev, S["generated"],
                                marker=_load_deploy_marker(),
                                repo_build_id=_repo_build_id_for_marker()))
S["deploy"]["reachable"] = resolve_deploy_reachable(
    S["deploy"], _prev, S["deploy_verdict"], S["deploy_carried"])
S["deploy"]["assets"] = resolve_deploy_assets(
    S["deploy"], _prev, S["deploy_carried"])

try:
    import check_live_links
    S["live_links_verdict"] = check_live_links.check()["verdict"]
except Exception:                                            # noqa: BLE001
    S["live_links_verdict"] = "unknown"

def resolve_live_links_verdict(verdict: str, prev: dict, generated: str) -> dict:
    """Keep a CONFIRMED "dead" live-links verdict when this run could not check.

    Pure, mirroring carry_forward() below, so ops/preflight.py can prove it
    with synthetic inputs. Confirmed 2026-08-31: a run with no Stripe
    credential silently overwrote a same-day CONFIRMED "dead" verdict with
    "unknown", and status_of() treats "unknown" as materially better than
    "dead" (YELLOW instead of RED), so a real, still-open payment outage
    stopped reading as RED the moment a credential-less cloud cycle ran next,
    with nothing about production having actually changed.

    Only "dead" is ever carried forward, never "ok": a stale "confirmed
    working" claim is its own trust problem, so an unmeasured run that was
    not previously dead stays honestly "unconfirmed" rather than borrowing
    old good news.
    """
    if verdict == "unknown":
        if prev.get("live_links_last_verdict") == "dead":
            when = prev.get("live_links_verified_at") or "an earlier run"
            return {"live_links_verdict": "dead",
                    "live_links_last_verdict": "dead",
                    "live_links_verified_at": when,
                    "live_links_carried_from": when}
        return {"live_links_carried_from": None}
    if verdict in ("dead", "ok"):
        return {"live_links_last_verdict": verdict,
                "live_links_verified_at": generated,
                "live_links_carried_from": None}
    return {"live_links_carried_from": None}


S.update(resolve_live_links_verdict(S["live_links_verdict"], _prev, S["generated"]))


def _load_link_retirement_refusals():
    """ops/stripe_catalog.py's own record of a designed-in refusal: a real
    --apply run found a payment link still charging a retired price and
    correctly would not deactivate it, because the live site could not be
    read or was still serving it (REVIEW-COMMERCE-2026-09-07.md C17).

    Before this, the only trace of that window was a print() in a terminal
    nobody was watching after the run ended. Read the same way
    _load_deploy_marker() reads its own companion file: absent or unreadable
    means nothing to report, not a problem, since most cycles never run
    stripe_catalog.py --apply at all.
    """
    p = os.path.join(ROOT, "ops", "link-retirement-refused.json")
    try:
        with open(p, encoding="utf-8") as f:
            data = json.load(f)
        return data.get("refused") or [], data.get("generated")
    except Exception:
        return [], None


S["link_retirement_refused"], S["link_retirement_refused_at"] = \
    _load_link_retirement_refusals()


def resolve_video_count(prefix: str, built: int, prev: dict, generated: str) -> dict:
    """Carry forward a last-known rendered count when this run cannot see it.

    Same shape as resolve_deploy_verdict/resolve_live_links_verdict, and for
    a directly analogous reason. build/video/*.mp4 stopped being tracked in
    git on 2026-09-03 (commit 6d0094dd; captions and metadata stayed
    tracked, only the heavy render output moved to Phil's own Desktop), so a
    fresh checkout's own scan of build/video/<format>/ now finds 0 every
    time, regardless of how much has actually been rendered. This exact
    sandbox measured 114/114, 2/110, 114/114 and 75/114 across the four video
    formats less than an hour before that commit landed; a scan run minutes
    later reporting "0/114, not yet rendered" for all four would be the same
    hiding-finished-work defect already fixed five times for this family of
    dashboard line, just caused by a change in git storage policy instead of
    a missing feature.

    Only ever carries forward a POSITIVE count, the asymmetry
    resolve_live_links_verdict already applies to "dead": an unmeasured run
    must never manufacture progress nobody has verified, only preserve
    progress that was. A fresh scan that finds real files always wins,
    unconditionally, so rendering more on Phil's own machine and running the
    dashboard there still reports the true, larger number.
    """
    key_built, key_verified = f"{prefix}_built", f"{prefix}_verified_at"
    if built > 0:
        return {key_built: built, key_verified: generated, f"{prefix}_carried_from": None}
    prev_built = prev.get(key_built) or 0
    if prev_built > 0:
        return {key_built: prev_built,
                key_verified: prev.get(key_verified) or "an earlier run",
                f"{prefix}_carried_from": prev.get(key_verified) or "an earlier run"}
    return {key_built: 0, key_verified: generated, f"{prefix}_carried_from": None}

S["zone_pages_with_image"] = len(
    [f for f in glob.glob(os.path.join(ROOT, "site", "zones", "*.html"))
     if 'id="zone-hero"' in io.open(f, encoding="utf-8").read()])

def _verdict_commit_for_marker(marker):
    """Which commit the marker's confirmation actually covers.

    Mirrors preflight.verdict_resolved_commit (not imported, to keep this
    module's own git calls next to its own sh() helper). Prefers the
    marker's own recorded "commit" field (ops/deploy.py has written this
    directly since 2026-11-24); falls back to the old build_id text
    search, which understates the real commit whenever a later commit
    left site/build-id.txt's bytes unchanged, for a marker written before
    that fix. None if the marker has no build_id/commit or the string
    predates this checkout's visible history.
    """
    marker = marker or {}
    commit = marker.get("commit")
    if commit:
        return commit
    build_id = marker.get("build_id")
    if not build_id:
        return None
    out = sh(["git", "log", "-S%s" % build_id, "--format=%H", "--",
              "site/build-id.txt"])
    hashes = [ln.strip() for ln in out.splitlines() if ln.strip()]
    return hashes[-1] if hashes else None

_verdict_commit = _verdict_commit_for_marker(_load_deploy_marker())
if _verdict_commit:
    # --name-only alone is too broad: a582ca34..HEAD touches 117 zone
    # pages with a 2-line canonical-link fragment fix (unrelated commit,
    # confirmed by reading the actual diff before trusting this), which
    # would have misread as "zone photography undeployed" again under a
    # different cause than the one this function was written to fix.
    # Must match an actual added/removed hero or jpg-asset line, not
    # merely a changed file under either path.
    _zone_diff = sh(["git", "diff", _verdict_commit, "HEAD", "--",
                      "site/zones/", "site/assets/zones/"])
    S["zone_photos_undeployed"] = bool(re.search(
        r'^[+-].*(zone-hero|assets/zones/[^"]*\.jpg)', _zone_diff, re.M))
else:
    # Cannot resolve the verdict's own commit (shallow history, no marker):
    # None, not False, so the cautious "no zone page carries its
    # photograph yet" wording below stays the default rather than being
    # silently read as "confirmed already live."
    S["zone_photos_undeployed"] = None

open_issues = gh_issues("open")
S["issues_available"] = open_issues is not None
S["issues"] = open_issues or []
S["open_issues"] = len(S["issues"])
S["open_p0"] = len([i for i in S["issues"] if any(l["name"] == "P0" for l in i.get("labels", []))])
S["blocked_art"] = len([i for i in S["issues"] if any(l["name"] == "blocked-on-art" for l in i.get("labels", []))])
S["needs_phil"] = len([i for i in S["issues"] if any(l["name"] == "decision" for l in i.get("labels", []))])

closed_issues = gh_issues("closed")
S["closed_issues"] = len(closed_issues) if closed_issues is not None else None

# --- revenue (the honest number)
#
# These were hardcoded to 0.0 from the day this script was written, which was
# true then and stopped being true on 2026-08-21 when the first sale landed.
# A dashboard that types its headline figure is not a dashboard, and this one
# went on printing a zero next to real money in the Stripe account.
#
# Now measured from Stripe, with three distinct states rather than two: a
# figure, or None meaning the source could not be read. None is NOT zero, and
# is rendered as "not measured" rather than as a dollar amount, because a
# missing credential reporting as $0 looks exactly like a business with no
# customers. CLAUDE.md section 25.
S["revenue_target"] = 20000.0


def _stripe_charges(since: int | None = None):
    """(gross, distinct payers, count) from CHARGES, or (None, None, None).

    IT USED TO COUNT CHECKOUT SESSIONS, AND COULD NOT SEE MONEY.
    ------------------------------------------------------------
    Both revenue readers asked /v1/checkout/sessions for sessions whose
    payment_status is "paid". Measured 2026-09-10 against the live account:
    100 checkout sessions exist, every single one is "unpaid" and "expired",
    and not one falls within an hour of the real charge.

    Meanwhile /v1/charges holds ch_3U722U6OlZmKL8mF1Hooe, $19.00, succeeded,
    2026-08-21. That is the one sale this business has ever made, and the
    dashboard's revenue row could not see it and never would have. Revenue is
    the number this whole repository is pointed at, and the instrument was
    reading a place the money does not land.

    A Payment Link's session is created when somebody opens the link and
    expires whether or not they pay; the charge is the record of payment. So
    this reads charges, nets off refunds, and counts distinct payers by the
    billing email on the charge.
    """
    key = os.environ.get("STRIPE_SECRET_KEY", "").strip()
    if not key:
        path = os.path.join(ROOT, ".env.secrets")
        if os.path.exists(path):
            for line in open(path, encoding="utf-8"):
                if line.startswith("STRIPE_SECRET_KEY="):
                    key = line.split("=", 1)[1].strip().strip('"').strip("'")
    if not key:
        return None, None, None

    import urllib.request
    url = "https://api.stripe.com/v1/charges?limit=100"
    if since is not None:
        url += "&created[gte]=%d" % since
    try:
        req = urllib.request.Request(url,
                                     headers={"Authorization": "Bearer " + key})
        data = json.load(urllib.request.urlopen(req, timeout=20))["data"]
    except Exception:                                            # noqa: BLE001
        return None, None, None

    ok = [c for c in data if c.get("status") == "succeeded" and c.get("paid")]
    gross = sum((c.get("amount_captured") or c.get("amount") or 0)
                - (c.get("amount_refunded") or 0) for c in ok) / 100.0
    who = {(c.get("billing_details") or {}).get("email") for c in ok}
    return gross, len(who - {None}), len(ok)


def _stripe_month():
    """Revenue and distinct payers for the current calendar month, or None."""
    now = datetime.datetime.now(datetime.timezone.utc)
    since = int(now.replace(day=1, hour=0, minute=0, second=0,
                            microsecond=0).timestamp())
    gross, payers, _ = _stripe_charges(since)
    return gross, payers


def _stripe_all_time():
    """Gross and paid-session count since the account existed, or (None, None).

    WHY THIS EXISTS
    ---------------
    _stripe_month() measures the CURRENT CALENDAR MONTH, which is correct and
    was labelled correctly on the deck as "Revenue this month". The console
    summary line was not labelled: it printed "revenue $0 of $20,000 target"
    with no window at all.

    On 2026-09-10 that line made me tell Phil, repeatedly, that revenue was
    zero. It is not. There has been one sale, $19 gross on 2026-08-21, and
    STATUS.md's own measured row has said so the whole time. September
    month-to-date genuinely is $0, so nothing was wrong with the number; the
    sentence around it was wrong, and it was wrong in the direction that makes
    a business look deader than it is.

    So the summary now carries both, and this is the second figure. One sale is
    not traction and nobody should read it as traction, but "no stranger has
    ever bought" and "one stranger bought once" are different sentences, and the
    second one is true.
    """
    gross, _payers, count = _stripe_charges(None)
    return gross, count


S["revenue_month"], S["paying_customers"] = _stripe_month()
S["revenue_all_time"], S["sales_all_time"] = _stripe_all_time()
# Is the site actually reachable by a member of the public? This is measured
# from outside rather than assumed, because for weeks the honest answer was no
# while every local check passed. A parked domain answers 200 on every path, so
# the test that matters is that an unknown path 404s and the body is ours.
#
# Returns True (confirmed serving our site), False (confirmed not, e.g. still
# parked), or None (could not determine). None matters on its own: this script
# can run inside a sandboxed agent environment whose outbound network policy
# blocks the request before it ever reaches the real internet, which looks
# identical to a network error but proves nothing about production. Folding
# that into False would report a live site as down.
def site_live():
    import urllib.request, urllib.error
    try:
        req = urllib.request.Request("https://6s-success.com/",
                                     headers={"User-Agent": "6s-dashboard"})
        with urllib.request.urlopen(req, timeout=15) as r:
            body = r.read(40000).decode("utf-8", "replace")
    except urllib.error.HTTPError:
        return False  # a real HTTP error response, so the request did land
    except Exception:
        return None   # DNS failure, timeout, or this environment's own proxy denying egress
    if "6S Success" not in body or "Parked Domain" in body:
        return False
    try:
        urllib.request.urlopen(urllib.request.Request(
            "https://6s-success.com/does-not-exist-dashboard-probe",
            headers={"User-Agent": "6s-dashboard"}), timeout=15)
        return False          # a 200 here means a catch-all, not our site
    except urllib.error.HTTPError as e:
        return e.code == 404
    except Exception:
        return None

S["site_live"] = site_live()

# Measured, not asserted. This was previously `... and False`, which hardcoded a
# NO behind an expression that looked like a measurement. It happened to be the
# right answer, which is the dangerous kind of wrong: the day a checkout went
# live the dashboard would still have said the business cannot take money.
# A payment route exists when a page, or the catalog data a page renders from,
# actually reaches a payment processor. Stripe Payment Links (buy.stripe.com)
# live in assets/js/data.js as product "buy" URLs, not as an embedded checkout
# script in the HTML, so both the pages and the catalog data must be scanned.
PROCESSORS = ("js.stripe.com", "checkout.stripe.com", "buy.stripe.com",
              "paypal.com/sdk", "lemonsqueezy.com", "gumroad.com",
              "checkout.square", "snipcart")
_payment_scan_files = (glob.glob(os.path.join(ROOT, "site", "*.html")) +
                        glob.glob(os.path.join(ROOT, "site", "assets", "js", "*.js")))
S["can_take_payment"] = any(p in read(f) for f in _payment_scan_files for p in PROCESSORS)
S["email_list"] = 0

# How many catalog items actually resolve to a live payment link, read from the
# same file the site renders from. This replaced a hardcoded "two consulting
# packages, the book and the manual still cannot be bought" sentence that went
# stale the moment more Payment Links went live, and kept asserting the old
# count without anything re-checking it against the catalog it described.
_catalog_path = os.path.join(ROOT, "site", "assets", "js", "data.js")
S["catalog_total"] = None
S["catalog_buyable"] = None
S["catalog_buyable_names"] = []
S["catalog_unbuyable_names"] = []
_cat_text = read(_catalog_path)
_cat_match = re.search(r"window\.CATALOG\s*=\s*(\[.*?\n\]);", _cat_text, re.S)
if _cat_match:
    try:
        _catalog = json.loads(_cat_match.group(1))
        S["catalog_total"] = len(_catalog)
        for item in _catalog:
            name = item.get("name", item.get("sku", "unnamed"))
            has_buy = bool(item.get("buy"))
            is_free = item.get("price") == 0
            if has_buy or is_free:
                S["catalog_buyable_names"].append(name)
            else:
                S["catalog_unbuyable_names"].append(name)
        S["catalog_buyable"] = len(S["catalog_buyable_names"])
    except Exception as exc:                                   # noqa: BLE001
        # Swallowing this used to leave catalog_buyable at None, and the
        # constraint line below renders it straight into a sentence: the
        # owner's dashboard would have read "can take money for None of None
        # catalog items". Not silent, but worse than silent, because it looks
        # like a measurement. Record why, and let the renderer say plainly
        # that it could not be read.
        S["catalog_error"] = "%s: %s" % (type(exc).__name__, exc)

# --- product readiness
# Every one of these globbed site/*.html before, which only sees the 17 files
# directly in site/ and silently skips the 143 zone, room, and article pages
# living in subdirectories, the highest volume templates on the site. That
# undercounted the page total nine-fold and, worse, undercounted dead links,
# disconnected forms, and stray em dashes on those 143 pages as zero instead
# of not-scanned, which reads as clean when it was never checked at all.
#
# Found live 2026-09-27: this glob had no exclusion for the probe/fixture
# pages several ops/tests/*.py files write under site/ (_visual_probe.html,
# _audit_catalog_fixture_<pid>.html, _quest_flow_probe.html, etc.), cleaned
# up in a finally block but real for as long as the writing test is mid-run.
# A dashboard.py run whose window overlaps a concurrent preflight's own
# gate_tests() catches one mid-existence and silently counts it as a real
# page: caught live when this same run's forms_dead and site_pages both
# came back inflated, committed, then proven wrong by RISKS.md's own stale-
# citation gate. .gitignore's own site/**/_*.html pattern already states
# the rule this file should have followed from the start: no real page
# starts with an underscore. Excluded here now, broadly, unlike
# audit_pages.py's deliberately narrower _is_probe() (which must still
# catch _audit_link_fixture.html, a full valid page its own test exists to
# require a finding on): a page-quality auditor needs to tell a probe
# shell apart from a real page by shape, but a counter has no reason to
# count a gitignored non-page at all.
_all_site_html = [
    p for p in glob.glob(os.path.join(ROOT, "site", "**", "*.html"), recursive=True)
    if not os.path.basename(p).startswith("_")
]
site_pages = len(_all_site_html)
S["site_pages"] = site_pages


def _count_dead_links(files):
    # href="#" is only a dead link if nothing ever gives it a real target.
    # A card like the Home Quest renders its href with JavaScript right
    # before the element is shown, so id="c-zone-link" href="#" in the
    # template is a placeholder waiting on a script, not a broken link a
    # visitor could ever click. Checking whether the id is set with .href
    # somewhere in the site's own scripts tells the two apart, in either of
    # two shapes: the direct $("#id").href = ... , and $("#id") first
    # assigned to a variable that is then .href-set later (quest.js's own
    # watch-video row, which also toggles .hidden on the same reference).
    js_text = "".join(read(j) for j in
                       glob.glob(os.path.join(ROOT, "site", "assets", "js", "*.js")))
    total = 0
    for f in files:
        for tag in re.findall(r'<a\b[^>]*href="#"[^>]*>', read(f)):
            m = re.search(r'\bid="([^"]+)"', tag)
            if not m:
                total += 1
                continue
            eid = m.group(1)
            if ('#%s").href' % eid) in js_text:
                continue
            var_m = re.search(
                r'\b(?:var|let|const)\s+(\w+)\s*=\s*\$\("#%s"\)' % re.escape(eid),
                js_text)
            if var_m and re.search(r'\b%s\.href\s*=' % re.escape(var_m.group(1)),
                                    js_text):
                continue
            total += 1
    return total


S["dead_links"] = _count_dead_links(_all_site_html)
S["legal_pages"] = sum(1 for p in ("privacy", "terms", "accessibility", "disclaimer")
                       if os.path.exists(os.path.join(ROOT, "site", p + ".html")))
S["forms_dead"] = sum(read(f).count('onsubmit="return false"') for f in _all_site_html)

# --- book
ch = sorted(set(glob.glob(os.path.join(MASTER, "*hapter*", "chapter_*_final.html"))))
S["chapters"] = len(ch)
S["chapters_with_disclaimer"] = sum(1 for f in ch if "six-s-disclaimer" in read(f))
S["chapters_no_photos"] = sum(1 for f in ch if read(f).count("<img") == 0)
S["front_matter"] = os.path.exists(os.path.join(MASTER, "6S-Success-Front-Matter", "FRONT_MATTER.md"))

# Is there a file a retailer would actually accept? A finished manuscript is not
# a sellable product until it is packaged, has a cover, and carries a byline.
epub = os.path.join(ROOT, "build", "6S-Success-Home-Edition.epub")
S["epub_built"] = os.path.exists(epub)
S["epub_mb"] = round(os.path.getsize(epub) / 1048576, 2) if S["epub_built"] else 0
# Three states, not two. "No cover" and "could not open the file to look" are
# different facts and only one of them is a reason not to publish a book.
S["epub_has_cover"] = None          # None means nobody could check
# The book's own word count, quoted to Phil in ops/status_report.py and
# ops/status_pdf.py as a measured fact. Found 2026-09-25: status_report.py
# hand-typed 261,876, never once recomputed since it was written, while
# gate_kdp_word_count_current already recomputes the same EPUB independently
# and gets 271,362, 3.6% higher, the same "source corrected, artifact never
# re-derived" shape this repository's own gates already catch for epub_mb
# and epub_has_cover just above. None means nobody could check, same
# three-state convention as epub_has_cover, never collapsed to a guess.
S["book_words"] = None
if S["epub_built"]:
    import zipfile
    try:
        with zipfile.ZipFile(epub) as _z:
            S["epub_has_cover"] = "EPUB/images/cover.jpg" in _z.namelist()
    except Exception:                                         # noqa: BLE001
        S["epub_has_cover"] = None
    try:
        import posixpath
        from xml.etree import ElementTree as _ET
        with zipfile.ZipFile(epub) as _z:
            _cx = _ET.fromstring(_z.read("META-INF/container.xml"))
            _opf_path = _cx.find(
                ".//{urn:oasis:names:tc:opendocument:xmlns:container}"
                "rootfile").get("full-path")
            _opf = _ET.fromstring(_z.read(_opf_path))
            _opfns = "{http://www.idpf.org/2007/opf}"
            _base = posixpath.dirname(_opf_path)
            _words = 0
            for _it in _opf.find(_opfns + "manifest"):
                if _it.get("media-type") != "application/xhtml+xml":
                    continue
                _full = posixpath.normpath(
                    posixpath.join(_base, _it.get("href")))
                _raw = _z.read(_full).decode("utf-8", "replace")
                _words += len(re.findall(r"[A-Za-z']+",
                                         re.sub(r"<[^>]+>", " ", _raw)))
            S["book_words"] = _words
    except Exception:                                         # noqa: BLE001
        S["book_words"] = None

# The inverse defect, sitting in the next line. read() returns "" for a file
# that is not there, so a missing front matter file found zero unfilled fields
# and counted as clean. An absent document is not a finished one, and this is
# the same "I did not look" reported as "I found nothing" that has now cost
# this project four separate fixes.
_fm_path = os.path.join(MASTER, "6S-Success-Front-Matter", "FRONT_MATTER.md")
S["front_matter_readable"] = os.path.exists(_fm_path)
fm_text = read(_fm_path)
S["front_matter_blanks"] = (
    len(re.findall(r"\[[A-Z][A-Z /]{3,}\]", fm_text))
    if S["front_matter_readable"] else None)

S["book_sellable"] = bool(
    S["epub_built"] and S["epub_has_cover"] is True
    and S["front_matter_blanks"] == 0)
# Distinguishable from "not sellable": nobody could establish either way.
S["book_checkable"] = (S["epub_has_cover"] is not None
                       and S["front_matter_blanks"] is not None)

# --- decks
deck_dir = DECKS
S["deck_rooms"] = len([d for d in glob.glob(os.path.join(deck_dir, "*Deck")) if os.path.isdir(d)])
# Whether the deck sources are on this machine at all. They live outside the
# repository, so a run without them measures zero rooms and would report that
# as a fact about the product rather than about its own environment. Same rule
# as build/heroes and the Stripe credential: could not look is not zero.
S["decks_visible"] = os.path.isdir(deck_dir)
# Images are gitignored from the mirror by design, so counting them here would
# report a false zero. Report "not in repo" rather than a number that is wrong.
S["deck_images"] = None
# The canon count read the deck's HTML documents and nothing else, and
# reported zero for weeks while sixteen six_s_lesson lines in the card text
# corpus carried the rejected term and rendered it onto finished cards. A count
# of the wrong files is indistinguishable on a dashboard from a clean result,
# so the corpus the renderer actually reads is counted too.
sio = 0
for f in glob.glob(os.path.join(deck_dir, "**", "*.html"), recursive=True):
    if any(k in os.path.basename(f) for k in ("Card_List", "Master_Proof", "Master_Plan", "Room_Deck_Plan")):
        sio += read(f).count("Set in Order")
for f in (glob.glob(os.path.join(ROOT, "ops", "cardtext", "*.json"))
          + glob.glob(os.path.join(ROOT, "build", "*cardtext.json"))):
    sio += read(f).count("Set in Order")
S["set_in_order_live"] = sio

# Cards that actually render, counted off the rendered files rather than off
# the corpus, because 88 cards of text and 71 cards you can print are
# different facts and only the second one can be sold.
S["cards_rendered"] = len(glob.glob(os.path.join(ROOT, "build", "cards-rendered",
                                                 "*-front.png")))
# The withheld total, not a stale hardcoded 88: issue #29 withheld 16 defective
# codes from the live gallery on 2026-08-30, so 88 has not been the true count
# since then. Read the live gallery's own index rather than carry the old
# number, the same "the control layer disagreed with itself" trap gate_deck_count
# exists to catch, one level up on the dashboard rather than in preflight.
_gallery_index = os.path.join(ROOT, "site", "assets", "cards", "entryway", "index.json")
try:
    S["cards_total"] = len(json.load(open(_gallery_index, encoding="utf-8"))["cards"])
except Exception:                                                # noqa: BLE001
    # Found live 2026-09-26: this used to fall back to a hardcoded 88, the
    # exact stale number the comment above already explains is wrong (the
    # real count has been 72 since issue #29). A number that looks measured
    # is worse than a crash here, the same "could not check is not zero"
    # contract this file already keeps for epub_has_cover and book_words.
    S["cards_total"] = None  # gallery index unreadable; not measured, not a guess
# The rendered count above is a local build cache (build/cards-rendered/),
# gitignored and rebuilt only when someone runs render_cards.py with a real
# Chromium on hand. It reads 0 in this sandbox every run regardless of whether
# the print-and-play PDF it feeds is actually shipped, which is a different,
# already-answered question: does site/downloads/ carry the built PDF right
# now. Reporting a bare "0/72" without that context reads as the print product
# being broken when it is not, the same copy-vs-control shape CLAUDE.md names
# as a P0 trust defect elsewhere on this exact deck (issue #29).
S["cards_pdf_shipped"] = os.path.exists(
    os.path.join(ROOT, "site", "downloads", "6S-Entryway-Deck-PrintAndPlay.pdf"))

# The control layer enforces the house style but was never measured against it.
ctrl = glob.glob(os.path.join(ROOT, "*.md")) + glob.glob(os.path.join(ROOT, "claude", "**", "*.md"), recursive=True) + glob.glob(os.path.join(ROOT, "retro", "*.md"))
S["ctrl_files"] = len(ctrl)
S["ctrl_em"] = sum(read(f).count("—") for f in ctrl)
S["ctrl_en"] = sum(read(f).count("–") for f in ctrl)
S["site_em"] = sum(read(f).count("—") for f in _all_site_html)

# --- micro zones (the spine)
mz = os.path.join(MANUAL, "source", "content.json")
try:
    c = json.load(open(mz, encoding="utf-8"))
    S["rooms"] = len(c["rooms"])
    S["zones"] = sum(len(r["zones"]) for r in c["rooms"])
except Exception:
    S["rooms"] = S["zones"] = 0

# A bare literal (9) sat here with no derivation, the one number in this
# section not measured, contradicting this file's own header. Derive it: a
# real zone counts as deck-covered when some card corpus carries a "ZONE
# CARD" whose title exact-matches that zone's real name (case-insensitive),
# the same standard used to certify Kitchen's own KZ-001..007 against
# content.json in BACKLOG-2026-09-07.md row B1. Exact match, not fuzzy:
# Entryway's own EM-* zone cards predate the current 114-zone spine and use
# a different naming scheme (e.g. "Key Station", "Backpack Station") that
# does not stand for any of the room's 5 real zones, so most of them
# correctly do not count here even though the deck itself is shipped.
_zone_card_titles = set()
for _cf in (glob.glob(os.path.join(ROOT, "build", "*cardtext.json"))
            + glob.glob(os.path.join(ROOT, "ops", "cardtext", "*.json"))):
    try:
        _cd = json.load(open(_cf, encoding="utf-8"))
    except Exception:                                             # noqa: BLE001
        continue
    _cd_cards = _cd if isinstance(_cd, list) else _cd.get("cards", [])
    for _card in _cd_cards:
        if "ZONE CARD" in str(_card.get("type", "")).upper():
            _zone_card_titles.add(str(_card.get("title", "")).strip().lower())
S["zones_with_deck"] = sum(
    1 for _r in c.get("rooms", []) for _z in _r["zones"]
    if _z["zone"].strip().lower() in _zone_card_titles
) if S["zones"] else 0

# --- content corpus
S["social_files"] = len(glob.glob(os.path.join(MASTER, "**", "*.md"), recursive=True))
try:
    import corpus_index as _ci
    _rows, _, _ = _ci.build_index()
    S["social_units"] = sum(r["units"] for r in _rows if r["ready"])
except Exception:
    # 2,600 was hand typed once from an audit and never re-counted, the exact
    # stale-number shape this week's other gates already caught in the report
    # scripts. None, not a guessed number, if the live scan cannot run.
    S["social_units"] = None
vt = glob.glob(os.path.join(VIDEO, "*tracker*.csv"))
S["video_planned"] = 0
S["video_shot"] = 0
if vt:
    import csv as _csv
    with open(vt[0], encoding="utf-8-sig", newline="") as fh:
        _rows = list(_csv.DictReader(fh))
    S["video_planned"] = len(_rows)
    S["video_shot"] = sum(1 for r in _rows if (r.get("status_shot") or "").strip().lower() not in ("", "not started"))

# The short vertical zone-reset clips are a different product from the
# tracker above (see zone_video_line's own docstring): match by the exact
# slug ops/video_zone.py builds filenames from, so a stale or unrelated file
# in the same folder cannot inflate the count. video_zone.zone_slug() is the
# one real implementation (backlog 6.59); every video/social tracker below
# calls it rather than keeping its own copy.
import video_zone as _VZ

ZONE_VIDEO_DIR = os.path.join(ROOT, "build", "video", "zones")
S["zone_videos_total"] = S["zones"]
S["zone_videos_built"] = 0
if S["zones"]:
    try:
        for _r in c["rooms"]:
            for _z in _r["zones"]:
                _fp = os.path.join(
                    ZONE_VIDEO_DIR,
                    f"{_VZ.zone_slug(_r['room'], _z['zone'])}.mp4")
                if os.path.exists(_fp) and os.path.getsize(_fp) > 50_000:
                    S["zone_videos_built"] += 1
    except Exception:
        S["zone_videos_built"] = 0
# Checked directly rather than assumed: these clips are built for posting to
# social video platforms (vertical, captions-only, muted-first), not for
# site embedding, but nothing has posted them anywhere either, so "wired"
# here means "linked from a page this repository serves," the one thing this
# run can actually check.
S.update(resolve_video_count("zone_videos", S["zone_videos_built"], _prev, S["generated"]))
S["zone_videos_wired"] = bool(S["zone_videos_built"]) and any(
    "video/zones" in read(f) for f in _all_site_html)

# Photo-led format: eligible pool is zones with an approved hero (the same
# zone_pages_with_image count computed above), not all 114, since a zone with
# no reviewed picture can never produce one of these.
ZONE_PHOTO_VIDEO_DIR = os.path.join(ROOT, "build", "video", "zones-photo")
S["zone_photo_videos_total"] = S["zone_pages_with_image"]
S["zone_photo_videos_built"] = 0
if S["zones"]:
    try:
        for _r in c["rooms"]:
            for _z in _r["zones"]:
                _fp = os.path.join(
                    ZONE_PHOTO_VIDEO_DIR,
                    f"{_VZ.zone_slug(_r['room'], _z['zone'])}.mp4")
                if os.path.exists(_fp) and os.path.getsize(_fp) > 50_000:
                    S["zone_photo_videos_built"] += 1
    except Exception:
        S["zone_photo_videos_built"] = 0
S.update(resolve_video_count("zone_photo_videos", S["zone_photo_videos_built"], _prev, S["generated"]))
S["zone_photo_videos_wired"] = bool(S["zone_photo_videos_built"]) and any(
    "video/zones-photo" in read(f) for f in _all_site_html)

# Horizontal 16:9 cut of the same clips, for YouTube specifically. Every
# vertical clip has a matching horizontal one by construction (both render
# from the same beats()), so the eligible pool is all 114 zones, same as the
# vertical tracker, not the photo-led tracker's smaller approved-hero pool.
ZONE_VIDEO_16X9_DIR = os.path.join(ROOT, "build", "video", "zones-16x9")
S["zone_videos_16x9_total"] = S["zones"]
S["zone_videos_16x9_built"] = 0
if S["zones"]:
    try:
        for _r in c["rooms"]:
            for _z in _r["zones"]:
                _fp = os.path.join(
                    ZONE_VIDEO_16X9_DIR,
                    f"{_VZ.zone_slug(_r['room'], _z['zone'])}.mp4")
                if os.path.exists(_fp) and os.path.getsize(_fp) > 50_000:
                    S["zone_videos_16x9_built"] += 1
    except Exception:
        S["zone_videos_16x9_built"] = 0
S.update(resolve_video_count("zone_videos_16x9", S["zone_videos_16x9_built"], _prev, S["generated"]))
S["zone_videos_16x9_wired"] = bool(S["zone_videos_16x9_built"]) and any(
    "video/zones-16x9" in read(f) for f in _all_site_html)

# Narrated cut: real voice (edge_tts) and matching captions, a third render
# of the same script. A zone counts as built only once both the vertical and
# the 16x9 cut exist here, since a lone half is not a postable pair, the same
# rule social_pins_built already applies to its own paired surfaces.
ZONE_VIDEO_NARRATED_DIR = os.path.join(ROOT, "build", "video", "zones-narrated")
S["narrated_videos_total"] = S["zones"]
S["narrated_videos_built"] = 0
if S["zones"]:
    try:
        for _r in c["rooms"]:
            for _z in _r["zones"]:
                _base = _VZ.zone_slug(_r['room'], _z['zone'])
                _vert = os.path.join(ZONE_VIDEO_NARRATED_DIR, f"{_base}.mp4")
                _wide = os.path.join(ZONE_VIDEO_NARRATED_DIR, f"{_base}-16x9.mp4")
                if (os.path.exists(_vert) and os.path.getsize(_vert) > 50_000
                        and os.path.exists(_wide) and os.path.getsize(_wide) > 50_000):
                    S["narrated_videos_built"] += 1
    except Exception:
        S["narrated_videos_built"] = 0
S.update(resolve_video_count("narrated_videos", S["narrated_videos_built"], _prev, S["generated"]))
S["narrated_videos_wired"] = bool(S["narrated_videos_built"]) and any(
    "video/zones-narrated" in read(f) for f in _all_site_html)

# Static Pinterest/Instagram cards: no source photo, no Desktop dependency
# and no browser format decision needed, the same reasoning video_zone.py
# gives for being fully typographic. A zone counts as built only once both
# surfaces exist for it, since ops/build_social_pins.py always renders the
# pair together and a lone half would be a partial, unusable asset.
PIN_DIR = os.path.join(ROOT, "build", "social", "pinterest")
IG_DIR = os.path.join(ROOT, "build", "social", "instagram")
S["social_pins_total"] = S["zones"]
S["social_pins_built"] = 0
if S["zones"]:
    try:
        for _r in c["rooms"]:
            for _z in _r["zones"]:
                _name = f"{_VZ.zone_slug(_r['room'], _z['zone'])}.png"
                if (os.path.exists(os.path.join(PIN_DIR, _name))
                        and os.path.exists(os.path.join(IG_DIR, _name))):
                    S["social_pins_built"] += 1
    except Exception:                                            # noqa: BLE001
        # Found live 2026-09-26, the same shape already fixed for cards_total
        # above this cycle: a mid-loop failure used to collapse whatever this
        # run had already counted down to a bare 0, which social_pin_line()
        # then prints as "not yet rendered", a false claim that finished work
        # does not exist. None means this run could not check, not zero.
        S["social_pins_built"] = None

# YouTube upload text: title, description, tags and timestamps, one JSON per
# zone. Same slug function as the video trackers above, since it names
# itself after the same room/zone pair.
YOUTUBE_META_DIR = os.path.join(ROOT, "build", "video", "youtube")
S["youtube_metadata_total"] = S["zones"]
S["youtube_metadata_built"] = 0
if S["zones"]:
    try:
        for _r in c["rooms"]:
            for _z in _r["zones"]:
                _fp = os.path.join(
                    YOUTUBE_META_DIR,
                    f"{_VZ.zone_slug(_r['room'], _z['zone'])}.json")
                if os.path.exists(_fp) and os.path.getsize(_fp) > 100:
                    S["youtube_metadata_built"] += 1
    except Exception:                                            # noqa: BLE001
        # Same fix as social_pins_built above: a mid-loop failure must not
        # collapse into a bare 0, which youtube_metadata_line() would then
        # print as "not yet written" even if most of the 114 files exist.
        S["youtube_metadata_built"] = None

# YouTube thumbnails: one designed 1280x720 PNG per zone, named by the same
# canonical slug the video trackers above use.
THUMB_DIR = os.path.join(ROOT, "build", "video", "thumbnails")
S["thumbnails_total"] = S["zones"]
S["thumbnails_built"] = 0
if S["zones"]:
    try:
        for _r in c["rooms"]:
            for _z in _r["zones"]:
                _fp = os.path.join(
                    THUMB_DIR, f"{_VZ.zone_slug(_r['room'], _z['zone'])}.png")
                if os.path.exists(_fp) and os.path.getsize(_fp) > 100:
                    S["thumbnails_built"] += 1
    except Exception:                                            # noqa: BLE001
        # Same fix as social_pins_built above: a mid-loop failure must not
        # collapse into a bare 0, which thumbnail_line() would then print as
        # "not yet rendered" even if most of the 114 files exist.
        S["thumbnails_built"] = None

# ---------------------------------------------------------------- assess
def status_of(revenue_month, can_take_payment, live_links_verdict,
              issues_available, open_p0, live_links_carried_from=None,
              link_retirement_refused=None):
    """Pure so ops/preflight.py can call it with synthetic inputs and prove
    it escalates, without re-running this module's own side effects."""
    if not revenue_month and not can_take_payment:
        return "RED", "No route from customer intent to payment exists."
    if live_links_verdict == "dead":
        if live_links_carried_from:
            return "RED", (f"Live payment links were last confirmed "
                            f"deactivated in Stripe on {live_links_carried_from}; "
                            f"this run has no Stripe credential to reverify, so "
                            f"treat the outage as still open until a session with "
                            f"real access says otherwise.")
        return "RED", "Live payment links are confirmed deactivated in Stripe: the repository can take money, the live site cannot."
    if link_retirement_refused:
        skus = ", ".join(r["sku"] for r in link_retirement_refused)
        return "RED", (f"{len(link_retirement_refused)} live payment link(s) "
                        f"still charge a RETIRED price and could not be "
                        f"deactivated ({skus}): a customer clicking one pays "
                        f"the wrong amount right now. Deploy the live site "
                        f"or restore Stripe access, then rerun "
                        f"stripe_catalog.py --apply.")
    if not issues_available:
        return "YELLOW", "Could not reach GitHub, so issue counts are UNKNOWN, not zero."
    if open_p0:
        return "YELLOW", f"{open_p0} P0 items still open."
    return "GREEN", "Operating normally."

S["overall"], S["overall_why"] = status_of(
    S["revenue_month"], S["can_take_payment"], S.get("live_links_verdict"),
    S["issues_available"], S["open_p0"], S.get("live_links_carried_from"),
    S.get("link_retirement_refused"))
# Precision matters here. The forms are no longer silent: they hand the reader a
# prefilled message so their intent survives. What is still missing is a provider,
# so nothing is stored, nothing is automatic, and no list is being built.
if S["site_live"] is False:
    _reach = " And 6s-success.com does not serve the site, so none of it is reachable."
elif S["site_live"] is None:
    _reach = (" Whether 6s-success.com reaches the site could not be checked from "
              "this run's network, so treat public reachability as unverified, not confirmed.")
else:
    _reach = ""
if S["can_take_payment"] and S["catalog_total"] is not None:
    _unbuyable = S["catalog_unbuyable_names"]
    if _unbuyable:
        _still = (" Still not buyable: " + ", ".join(_unbuyable) + ".")
    else:
        _still = " Every catalog item is either buyable or free."
    _money = (
        f"The site can take money for {S['catalog_buyable']} of "
        f"{S['catalog_total']} catalog items, each a live Stripe Payment Link "
        f"or a real free download.{_still}"
        if S.get("catalog_buyable") is not None else
        "How many catalog items can take money is UNKNOWN: the catalogue "
        f"could not be read ({S.get('catalog_error', 'reason not recorded')}). "
        "That is not a count of zero.")
    S["constraint"] = (
        _money + f" All {S['forms_dead']} forms still "
        "hand off to email by hand instead of capturing a list." + _reach +
        " The widened catalog has not moved revenue because almost nobody is "
        "arriving at the site yet. Discovery, not what can be bought, is the "
        "constraint now.")
elif S["can_take_payment"]:
    S["constraint"] = (
        "The site can take money for at least one product, a live Stripe "
        "Payment Link was found, but the catalog file could not be read to "
        f"measure how many. All {S['forms_dead']} forms still hand off to "
        "email by hand instead of capturing a list." + _reach)
else:
    S["constraint"] = ("The business cannot accept money. Checkout is staged and there is no "
                       f"payment processor anywhere in the site. All {S['forms_dead']} forms now "
                       "hand off to email by hand, which keeps a visitor's intent but stores "
                       "nothing and builds no list." + _reach +
                       " Nothing else moves revenue until this does.")

# Two agents regenerate this file, and only one of them can reach the network.
# The cloud operator's sandbox has no Stripe credential and no egress, so its
# run correctly reports "not measured", and committing that overwrites a figure
# the laptop measured an hour earlier. The committed dashboard was alternating
# between $19 and "not measured" every cycle, which reads as the business
# losing its revenue and getting it back.
#
# So an unmeasured run carries the last measured value forward and says when it
# was taken, instead of erasing it. "None is not zero" was right and this is the
# same rule facing the other way: an absent answer must not delete a known one.
# (_prev is loaded once, near the top of this file, and reused here.)

def carry_forward(now: dict, prev: dict) -> dict:
    """Keep a figure this run could not measure, and say where it came from.

    A pure function on two dicts so it can be tested without a Stripe
    credential, which is the whole situation it exists to handle.

    The first version carried the PREVIOUS run's revenue_month, which works
    once and then fails silently: the cloud operator has no Stripe credential,
    so its run wrote "not measured", and the next unmeasured run had nothing
    left to carry. One blind run poisoned the well for every run after it, and
    the dashboard went back to reporting no revenue for a business that has
    taken a payment.

    So the last MEASURED value is persisted under its own key, with the date
    it was taken. That key is only ever written by a run that actually
    measured, so no number of blind runs can erase it.
    """
    out = {}
    measured = now.get("revenue_month")

    if measured is not None:
        # This run knows. Record it as the standing answer.
        out["revenue_last_measured"] = measured
        out["revenue_measured_at"] = now.get("generated", "")
        out["revenue_carried_from"] = None
        # The customer count comes from the same Stripe read, so it is known
        # exactly when revenue is, and it needs the same standing answer.
        # Without this the deck showed "$19" of revenue above "None" paying
        # customers on every run without a credential: revenue carried and the
        # count did not, so the two headline figures contradicted each other.
        out["customers_last_measured"] = now.get("paying_customers")
        out["customers_measured_at"] = now.get("generated", "")
        return out

    # This run does not know. Prefer the standing answer, and fall back to the
    # previous run's live figure only if no standing answer exists yet.
    last = prev.get("revenue_last_measured")
    when = prev.get("revenue_measured_at") or prev.get("generated")
    if last is None:
        last, when = prev.get("revenue_month"), prev.get("generated")

    if last is None:
        return {"revenue_carried_from": None}

    # `last` measured a PRIOR calendar month's revenue. Found live
    # 2026-10-02: the last real Stripe read was 2026-09-30 21:07 ($0 for
    # September), and every credential-less run since, the first of them
    # on 2026-10-02 itself, carried that same $0 forward unchanged into
    # October and rendered it as "revenue $0 of $20,000 target this
    # month", a sentence that claims October has been checked and is
    # zero when nobody has checked October at all. Carrying a NUMBER
    # across a month boundary is not the same bug carry_forward() was
    # built to fix (a credential gap erasing a real reading); it is a
    # different failure in the same family, a measurement answering a
    # question nobody asked it. The standing answer (revenue_last_measured)
    # is still kept, so a later run, or a reader who follows the date, can
    # see the true last-known figure; it is just not relabelled as this
    # month's.
    now_month = (now.get("generated") or "")[:7]
    last_month = (when or "")[:7]
    if now_month and last_month and now_month != last_month:
        out["revenue_last_measured"] = last
        out["revenue_measured_at"] = when or ""
        out["revenue_carried_from"] = None
        out["revenue_prior_month_only"] = when or "an earlier run"
        carried_c = prev.get("customers_last_measured")
        if carried_c is not None:
            out["customers_last_measured"] = carried_c
            out["customers_measured_at"] = prev.get("customers_measured_at", when or "")
        return out

    out["revenue_month"] = last
    out["revenue_last_measured"] = last
    out["revenue_measured_at"] = when or ""
    out["revenue_carried_from"] = when or "an earlier run"

    # This used to write out["customers"], a key nothing anywhere reads. The
    # deck renders S["paying_customers"], which was never carried, so a run
    # without a Stripe credential reported carried revenue beside a customer
    # count of None. Carried under the key that is actually read.
    carried_c = prev.get("customers_last_measured")
    if carried_c is not None:
        out["paying_customers"] = carried_c
        out["customers_last_measured"] = carried_c
        out["customers_measured_at"] = prev.get("customers_measured_at", when or "")
        out["customers_carried_from"] = (
            prev.get("customers_measured_at") or when or "an earlier run")
    return out


def carry_forward_all_time(now: dict, prev: dict) -> dict:
    """Keep the all-time revenue/sale count when this run could not measure it.

    revenue_all_time and sales_all_time (_stripe_all_time() above) are
    append-only historical facts, not a figure scoped to a window that
    resets, so unlike revenue_month there is no month-boundary question
    here: the last known figure is still true on every later run, at worst
    understated by a sale nobody has read yet.

    Found live 2026-10-13: _stripe_all_time() returns (None, None) on any
    run without a Stripe credential, the common case in this sandbox, and
    nothing carried that figure forward, so a committed "$19 all time from
    1 sale" regressed to null/"all time not measured" on the very next
    credential-less run (confirmed in a real `git diff` of ops/state.json
    after running this generator with no STRIPE_SECRET_KEY set). That is
    the identical "a business looks deader than it is" regression
    _stripe_all_time()'s own docstring was written to prevent on this exact
    figure, just reopened one layer over: carry_forward() above and
    _carry_last_reading() elsewhere in this file already protect
    revenue_month/paying_customers and traffic_line/affiliate_trigger from
    this same shape of bug; revenue_all_time/sales_all_time had never been
    taught it.
    """
    all_time = now.get("revenue_all_time")
    if all_time is not None:
        return {"revenue_all_time_last_measured": all_time,
                "sales_all_time_last_measured": now.get("sales_all_time"),
                "revenue_all_time_measured_at": now.get("generated", ""),
                "revenue_all_time_carried_from": None}

    last = prev.get("revenue_all_time_last_measured")
    sales = prev.get("sales_all_time_last_measured")
    when = prev.get("revenue_all_time_measured_at") or prev.get("generated")
    if last is None:
        # Bootstrap from a committed file written before this fix existed:
        # such a file holds the real figure in the plain field itself, with
        # no "_last_measured" sibling yet.
        last = prev.get("revenue_all_time")
        sales = prev.get("sales_all_time")
        when = prev.get("generated")

    if last is None:
        return {"revenue_all_time_carried_from": None}

    return {"revenue_all_time": last, "sales_all_time": sales,
            "revenue_all_time_last_measured": last,
            "sales_all_time_last_measured": sales,
            "revenue_all_time_measured_at": when or "",
            "revenue_all_time_carried_from": when or "an earlier run"}


S.update(carry_forward(S, _prev))
S.update(carry_forward_all_time(S, _prev))

def _cat_gap() -> str:
    """How much of the shop is missing from production, if it can be measured.

    "Every payment link is dead" was true and still understated it. The live
    site serves 10 products; this repository holds 159. It is not the same shop
    with broken buttons, it is a much smaller shop, and the reader deserves to
    know the deploy restores 149 things as well as the ability to charge for
    them. Silent when it cannot be measured, because an absent number must not
    read as a small gap.
    """
    try:
        sys.path.insert(0, os.path.join(ROOT, "ops"))
        from check_live_links import catalogue_sizes
        live, repo = catalogue_sizes()
    except Exception:                                         # noqa: BLE001
        return ""
    if live is None or not repo or live >= repo:
        return ""
    miss = repo - live
    return (f" The live catalogue is also {live} product"
            f"{'' if live == 1 else 's'} against {repo} here, so {miss} "
            f"thing{'' if miss == 1 else 's'} we sell "
            f"{'is' if miss == 1 else 'are'} not on the site at all: the "
            f"deploy is not only about the dead links.")


# The constraint sentences above all describe the repository, where the
# catalogue is correct and every link works. On 2026-08-30 that produced "the
# site can take money for 158 of 159 items" on a day when all six payment
# links the live site served were deactivated in Stripe and the business could
# not take a dollar. A dashboard's single most prominent sentence has to be
# about the thing the reader thinks it is about, which is the website.
#
# Read S["deploy_verdict"], not S["deploy"]["verdict"]. The former is
# resolve_deploy_verdict()'s carried-forward result, computed above and
# already correct: it keeps "stale" alive across a run with no egress. The
# latter is only ever this run's own unmeasured probe, "unknown" on every
# sandbox without egress, which is every cloud run. Found 2026-09-14: the
# committed dashboard's own state.json read deploy_verdict "stale" while
# this sentence still said "Discovery... is the constraint now", because
# this condition checked the wrong field and so could never fire from a
# session that could not itself reach the site, silently dropping a known,
# still-open, real production outage from the single most prominent line
# on the page. gate_dashboard_constraint_reflects_carried_deploy proves it.
if S.get("deploy_verdict") == "stale" or S.get("live_links_verdict") == "dead":
    _ll_note = (f" Last confirmed {S['live_links_carried_from']}; this run has "
                f"no Stripe credential to reverify, so this is not new "
                f"information, only a reminder that nothing has cleared it."
                if S.get("live_links_carried_from") else "")
    # Composed, not concatenated. Appending the repository sentence produced a
    # paragraph that said production cannot take money and then, two sentences
    # later, that the site can take money for 158 of 159 items, and closed by
    # naming discovery as the constraint instead of the outage it opened with.
    _repo_ready = ""
    if S["can_take_payment"] and S["catalog_total"] is not None:
        _repo_ready = (f" Waiting behind that deploy: {S['catalog_buyable']} of "
                       f"{S['catalog_total']} catalogue items in this "
                       f"repository are buyable, each a live Stripe Payment "
                       f"Link or a real free download.")
    # Two different failures share this branch and they need different
    # sentences. On 2026-09-01 the links were restored but the deploy was
    # still stale, and the single sentence asserted both, so the deck read
    # "can take money: yes" in a cell and "PRODUCTION CANNOT TAKE MONEY" in
    # the paragraph below it. A stale narrative outliving the fact it
    # described is worse than no narrative, because the reader trusts it.
    if S.get("live_links_verdict") == "dead":
        S["constraint"] = ("PRODUCTION CANNOT TAKE MONEY. Every payment link "
                           "the live site serves is deactivated in Stripe, so "
                           "anybody clicking buy reaches a dead link. The "
                           "repository's links are all active, so redeploying "
                           "fixes it."
                           + _ll_note + _cat_gap() + _repo_ready
                           + " Nothing else about the business matters until "
                             "this one button is pressed." + _reach)
    else:
        _marker_note = ((" " + S["deploy_marker_note"])
                        if S.get("deploy_marker_note") else "")
        S["constraint"] = ("PRODUCTION IS SERVING AN OLD BUILD. The live site "
                           "can take money, and every payment link it serves "
                           "is active in Stripe, but it is running a build "
                           "from before most of this work existed."
                           + _marker_note + _cat_gap() + _repo_ready
                           + " One deploy moves all of it to the customer."
                           + _reach)

def revenue_customers_display(S: dict) -> dict:
    """Render revenue_pct/revenue_text/customers_text from the state dict.

    A pure function (CLAUDE.md step 10b) so the exact rendering contract can
    be proved with synthetic inputs, the same way carry_forward() above is
    tested without a Stripe credential.

    None is not zero. A source that could not be read renders as unknown, and
    the gauge needle is parked rather than pointed at a figure nobody measured.
    """
    out = {}
    if S.get("revenue_month") is None:
        out["revenue_pct"] = None
        if S.get("revenue_prior_month_only"):
            # A real figure exists, just not for the current calendar month:
            # say so, rather than either hiding it or relabelling it as this
            # month's.
            out["revenue_text"] = (
                "not measured this month, no Stripe credential in this "
                "environment (last known monthly figure: $%s, measured %s)"
                % (f"{S['revenue_last_measured']:,.0f}", S["revenue_prior_month_only"]))
        else:
            out["revenue_text"] = "not measured, no Stripe credential in this environment"
        # Same bug as revenue, one field over: a carried customer count exists
        # (set by the cross-month branch of carry_forward() above) but was
        # never read here, so the deck said "not measured" beside a revenue
        # figure that itself said "last known: $X", the exact contradiction
        # the customer carry-forward was built to stop (see carry_forward()'s
        # own comment). Found cold-reading this file, 2026-10-03.
        if S.get("customers_last_measured") is not None:
            out["customers_text"] = (
                "not measured this month (last known: %s, measured %s)"
                % (S["customers_last_measured"], S.get("customers_measured_at", "")))
        else:
            out["customers_text"] = "not measured"
    else:
        out["revenue_pct"] = round(S["revenue_month"] / S["revenue_target"] * 100, 1)
        out["revenue_text"] = (f"${S['revenue_month']:,.0f} of "
                             f"${S['revenue_target']:,.0f} target "
                             f"({out['revenue_pct']}%)"
                             + (f", carried forward from {S['revenue_carried_from']} "
                                f"because this run could not reach Stripe"
                                if S.get("revenue_carried_from") else ""))
        out["customers_text"] = ("not measured" if S.get("paying_customers") is None
                               else str(S["paying_customers"]))
    return out


S.update(revenue_customers_display(S))
pct = S["revenue_pct"] or 0

# ---------------------------------------------------------------- render
def bar(p, w=28):
    f = int(round(p / 100 * w))
    return "#" * f + "." * (w - f)

def money_line() -> str:
    v = S.get("live_links_verdict")
    if v == "dead":
        base = "**NO**, live payment links are deactivated in Stripe"
        if S.get("live_links_carried_from"):
            base += (f" (last confirmed {S['live_links_carried_from']}, not "
                      f"reverified this run: no Stripe credential here)")
        return base
    if v == "unknown" and S["can_take_payment"] and S["catalog_total"] is not None:
        return (f"repository says yes ({S['catalog_buyable']} of "
                f"{S['catalog_total']} catalog items), **unconfirmed on the "
                f"live site**: no Stripe credential in this environment to "
                f"check the links a visitor actually hits")
    if S["can_take_payment"] and S["catalog_total"] is not None:
        return (f"yes, confirmed live, {S['catalog_buyable']} of "
                f"{S['catalog_total']} catalog items")
    return "yes" if S["can_take_payment"] else "**NO**"

def _take_money_cell() -> str:
    """What the deck's headline cell should say about taking money.

    can_take_payment only means "these pages contain a payment link", which is
    a fact about the repository. The cell is labelled "Can take money", which
    every reader takes as a fact about the live site. During this outage it
    read "yes" three lines under a RED banner saying the live site cannot take
    money, which is the deck contradicting itself on the single number that
    matters most.
    """
    if not S["can_take_payment"]:
        return "no"
    v = S.get("live_links_verdict")
    if v == "dead":
        return "not live"
    if v == "ok":
        return "yes"
    return "unverified"


md = f"""# 6S Success: Live Executive Dashboard

> Generated {S['generated']} by `ops/dashboard.py`. Every figure is measured, not typed.
> Do not hand-edit. Re-run the script instead.

## The 60-second read

| | |
|---|---|
| **Overall** | **{S['overall']}** {S['overall_why']} |
| **Revenue this month** | **{S['revenue_text']}** |
| | `{bar(pct)}` |
| **Paying customers** | {S['customers_text']} |
| **Email list** | {S['email_list']} |
| **Can the site take money?** | {money_line()} |

### The one constraint

{S['constraint']}

---

## Where the work stands

| Stream | State |
|---|---|
| Traffic | {S['traffic_line']} |
| Affiliate | {S['affiliate_trigger']} |
| Open issues | {(str(S['open_issues']) + f" ({S['open_p0']} P0, {S['blocked_art']} blocked on art, {S['needs_phil']} need your call)") if S['issues_available'] else "**UNKNOWN** (GitHub unreachable at generation time)"} |
| Closed to date | {S['closed_issues'] if S['closed_issues'] is not None else "UNKNOWN"} |
| Commits (7 days) | {commits_7d_text(S['commits_7d'])} of {commits_total_text(S['commits_total'])} total |
| Working tree | {working_tree_status(S['clean'], S['ahead'])} |
| Last commit | `{S['commit']}` {S['commit_msg'][:60]} |

## Product readiness

| Product | Measured state |
|---|---|
| Website | {S['site_pages']} pages, {S['dead_links']} dead links, {S['legal_pages']}/4 legal pages, {S['forms_dead']} disconnected forms |
| Book | {S['chapters']}/50 chapters, {S['chapters_with_disclaimer']}/50 carry the safety notice, {S['chapters_no_photos']} have no photographs, front matter {'drafted' if S['front_matter'] else 'MISSING'} |
| Book, sellable? | {'YES' if S['book_sellable'] else ('NOT CHECKABLE HERE' if not S['book_checkable'] else 'NO')} EPUB {'built ' + str(S['epub_mb']) + ' MB' if S['epub_built'] else 'NOT BUILT'}, cover {'yes' if S['epub_has_cover'] is True else ('unreadable' if S['epub_has_cover'] is None else 'NO')}, {S['front_matter_blanks'] if S['front_matter_blanks'] is not None else 'front matter not found, so unfilled fields are unknown'} unfilled front-matter fields |
| Micro zones | {S['rooms']} rooms, {S['zones']} zones (the spine every product shares) |
| Card decks | {S['deck_rooms']}/20 rooms, {S['zones_with_deck']}/{S['zones']} zones covered (card art lives outside the repo) |
| Entryway deck | {deck_readiness_line(S['cards_rendered'], S['cards_total'], S['cards_pdf_shipped'])} |
| Zone imagery | {S['zone_pages_with_image']}/{S['zones']} zone pages carry a reviewed picture ({'live' if S['deploy_verdict'] == 'current' else 'BUILT, NOT DEPLOYED' if S['deploy_verdict'] == 'stale' else 'deployment unknown'}) |
| Canon defects | {S['set_in_order_live']} live uses of the rejected term "Set in Order" |
| Social corpus | {social_units_text(S['social_units'])}, unused |
| Video | {S['video_shot']}/{S['video_planned']} episodes shot |
| Zone reset videos | {zone_video_line(S['zone_videos_built'], S['zone_videos_total'], S['zone_videos_wired'], S.get('zone_videos_carried_from'))} |
| Zone reset videos, photo-led | {zone_photo_video_line(S['zone_photo_videos_built'], S['zone_photo_videos_total'], S['zone_photo_videos_wired'], S.get('zone_photo_videos_carried_from'))} |
| Zone reset videos, 16:9 for YouTube | {zone_video_16x9_line(S['zone_videos_16x9_built'], S['zone_videos_16x9_total'], S['zone_videos_16x9_wired'], S.get('zone_videos_16x9_carried_from'))} |
| Zone reset videos, narrated | {narrated_video_line(S['narrated_videos_built'], S['narrated_videos_total'], S['narrated_videos_wired'], S.get('narrated_videos_carried_from'))} |
| Social cards, Pinterest and Instagram | {social_pin_line(S['social_pins_built'], S['social_pins_total'])} |
| YouTube upload text | {youtube_metadata_line(S['youtube_metadata_built'], S['youtube_metadata_total'])} |
| YouTube thumbnails | {thumbnail_line(S['thumbnails_built'], S['thumbnails_total'])} |

## What needs you

"""
# A stale deployment goes above the decision queue, because it is the one item
# that makes every other piece of finished work worth nothing until it is done,
# and because it is the one step this system cannot take itself: the redeploy
# lives behind the owner's hPanel.
if S["deploy_verdict"] == "stale":
    _photo_clause, _photo_tail = zone_photo_deploy_note(
        S.get("zone_photos_undeployed"), S["zone_pages_with_image"])
    md += (f"- **Deploy pending, no action needed from you.** Production is serving "
           f"an older build: {S['deploy_stale_assets']} of {S['deploy_checked_assets']} "
           f"assets on the live homepage differ from this repository, "
           f"{_photo_clause} Since 2026-11-01 the redeploy itself is automatic "
           f"(`.github/workflows/deploy.yml`, fired once `Publish site image` "
           f"finishes for the same push); this just means that pipeline has not "
           f"caught up to the latest commit yet. If this line is still here more "
           f"than an hour after a content push, the automatic pipeline itself has "
           f"stalled and is worth a look.{_photo_tail}\n")

# The three items OWNER-ACTIONS.md's own "Start here" table ranks above
# everything else on that page go next, above the decision queue: they are
# not decisions, they are single steps that unblock real finished work
# (YouTube uploads, Search Console data, the Stripe checkout description).
for do, time_, why in top_owner_actions():
    md += f"- **{do}** ({time_}). {why}\n"

if not S["issues_available"]:
    md += ("- **UNKNOWN.** GitHub could not be reached when this was generated, so the\n"
           "  decision queue could not be read. That is not the same as nothing being\n"
           "  blocked. Re-run `python ops/dashboard.py` once GitHub responds.\n")
elif S["needs_phil"]:
    for i in S["issues"]:
        if any(l["name"] == "decision" for l in i.get("labels", [])):
            md += f"- **#{i['number']}** {i['title']}\n"
else:
    md += "- Nothing is blocked on you right now.\n"

md += f"""
## Open issues

| # | Title | Labels |
|---|---|---|
"""
for i in S["issues"]:
    md += f"| {i['number']} | {i['title']} | {', '.join(l['name'] for l in i.get('labels', []))} |\n"

# Guarded: gate_dashboard_severity in preflight.py imports this module just
# for status_of(), a pure function defined above. Before this guard, that
# import alone ran every line below it too, silently overwriting the three
# generated files with a fresh timestamp on every preflight run and dirtying
# a tree preflight itself had just confirmed clean.
if __name__ == "__main__":
    open(os.path.join(ROOT, "EXECUTIVE-DASHBOARD-LIVE.md"), "w", encoding="utf-8").write(md)

# --- html -------------------------------------------------------------------
# The HTML deliberately carries no <!doctype>, <html> or <body> wrapper. Browsers
# render it fine without one, and leaving it out means this exact file can also be
# published as a hosted artifact, which wraps the fragment itself. One file, read
# locally at the desk or on a phone from bed, with no second copy to drift.
import math

def esc(x): return html.escape(str(x))

# The six-S ramp doubles as the severity ramp. That is not decoration: the whole
# method runs chaos to calm, so a business measured against its own method should
# be read on its own gauge.
S1, S2, S3, S4, S5, S6 = "#CB4B36", "#BC4B2A", "#D98A2B", "#DDA63A", "#6E8B5B", "#4E7A57"
TONE = {"crit": S1, "warn": S4, "good": S6, "idle": "var(--mute)"}
SEVERITY = {"RED": "crit", "YELLOW": "warn", "GREEN": "good"}

def chip(text, tone):
    return f'<span class="chip {tone}">{esc(text)}</span>'

def gauge(pct, size=340):
    """The friction gauge, the brand's signature mark, pointing at revenue.

    Zero revenue puts the needle hard left, in the red. That is the honest
    picture and it should look like the honest picture.
    """
    cx = cy = size / 2
    r = size / 2 - 26
    seg, gap = 180 / 6, 1.6
    parts = []
    for k, col in enumerate((S1, S2, S3, S4, S5, S6)):
        a0, a1 = 180 + k * seg + gap, 180 + (k + 1) * seg - gap
        x0, y0 = cx + r * math.cos(math.radians(a0)), cy + r * math.sin(math.radians(a0))
        x1, y1 = cx + r * math.cos(math.radians(a1)), cy + r * math.sin(math.radians(a1))
        parts.append(f'<path d="M{x0:.1f} {y0:.1f} A{r:.1f} {r:.1f} 0 0 1 {x1:.1f} {y1:.1f}" '
                     f'fill="none" stroke="{col}" stroke-width="22"/>')
    a = math.radians(180 + max(0.0, min(100.0, pct)) * 1.8)
    nx, ny = cx + r * 0.66 * math.cos(a), cy + r * 0.66 * math.sin(a)
    # Butt cap, not round: a round cap puts a dot on the needle tip and the whole
    # thing reads as a slider someone can drag rather than a reading.
    parts.append(f'<line x1="{cx:.1f}" y1="{cy:.1f}" x2="{nx:.1f}" y2="{ny:.1f}" '
                 f'stroke="var(--ink)" stroke-width="7"/>')
    parts.append(f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="12" fill="var(--ink)"/>')
    return (f'<svg class="gauge" viewBox="0 0 {size} {size/2+22:.0f}" role="img" '
            f'aria-label="Revenue gauge, {pct} percent of the twenty thousand dollar target">'
            + "".join(parts) + "</svg>")

def book_sellable_detail(epub_built, epub_mb, epub_has_cover, front_matter_blanks):
    """The 'Book, sellable' readiness row's detail text.

    Pure so gate_dashboard_deck_readiness can prove it directly. Found live
    2026-09-26: this used to write 'cover embedded/missing' and 'N unfilled
    front-matter fields' straight from epub_has_cover/front_matter_blanks,
    collapsing None (could not check, a real state this file already keeps
    apart from True/False everywhere else, e.g. lines 1290/1299 above) into
    the same text as a checked, genuinely missing cover or a checked, empty
    front matter file. The readiness column right next to this text already
    got this right ('not checkable here' when book_checkable is False); the
    detail sentence beside it did not, so the row could read a state and its
    own explanation as contradicting each other the day either check failed.
    """
    if not epub_built:
        return "not packaged"
    cover = ("embedded" if epub_has_cover is True
             else "unreadable" if epub_has_cover is None else "missing")
    blanks = (str(front_matter_blanks) if front_matter_blanks is not None
              else "not measured")
    return f"EPUB {epub_mb} MB, cover {cover}, {blanks} unfilled front-matter fields"

# Readiness, each row given a state a person can read at a glance rather than a
# number they have to interpret.
ready = [
    ("Website", f"{S['site_pages']} pages, {S['dead_links']} dead links, {S['legal_pages']}/4 legal pages, "
                f"{S['forms_dead']} forms hand off to email, 0 reach a provider",
     ("good", "LIVE") if S["site_live"] is True else
     (("crit", "domain parked") if S["site_live"] is False else ("warn", "unverified this run"))),
    ("Book, written", f"{S['chapters']}/50 chapters, {S['chapters_with_disclaimer']}/50 carry the safety notice",
     ("good", "complete") if S["chapters"] == 50 else ("warn", "in progress")),
    ("Book, sellable", book_sellable_detail(S["epub_built"], S["epub_mb"],
                                            S["epub_has_cover"], S["front_matter_blanks"]),
     ("good", "ready") if S["book_sellable"]
     else (("idle", "not checkable here") if not S["book_checkable"]
           else ("warn", "blocked on #3"))),
    ("Micro zones", f"{S['rooms']} rooms, {S['zones']} zones, the spine every product shares",
     ("good", "complete")),
    ("Card decks",
     (f"{S['deck_rooms']}/20 rooms, {S['zones_with_deck']}/{S['zones']} zones, "
      f"card art not in repo") if S["decks_visible"] else
     (f"the deck sources are not on this machine, so rooms were not counted; "
      f"{S['zones_with_deck']}/{S['zones']} zones have a deck by name"),
     (("warn", f"{S['deck_rooms']} of 20 rooms") if S["decks_visible"]
      else ("idle", "not measured here"))),
    ("Entryway deck", deck_readiness_line(S['cards_rendered'], S['cards_total'], S['cards_pdf_shipped']),
     ("good", "printable") if (S["cards_rendered"] > 60 or (S["cards_rendered"] == 0 and S["cards_pdf_shipped"]))
     else ("warn", "partial")),
    ("Deployment", {"current": "production serves this repository",
                    "stale": f"production is serving an older build, "
                             f"{S['deploy_stale_assets']} of "
                             f"{S['deploy_checked_assets']} assets differ",
                    "unknown": ("the freshness check could not run: "
                                + S["deploy"]["error"]) if S["deploy"].get("error")
                               else "6s-success.com could not be reached, so "
                                    "freshness was not measured"}[S["deploy_verdict"]],
     {"current": ("good", "live"), "stale": ("crit", "behind"),
      "unknown": ("idle", "not measured")}[S["deploy_verdict"]]),
    ("Zone imagery", f"{S['zone_pages_with_image']}/{S['zones']} zone pages carry a reviewed picture",
     ("good", "shipping") if S["zone_pages_with_image"] > S["zones"] * 0.8
     else ("warn", "partial")),
    ("Social corpus", social_units_text(S['social_units']), ("idle", "unused")),
    ("Video", f"{S['video_shot']} of {S['video_planned']} episodes shot",
     ("good", "on air") if S["video_shot"] else ("idle", "not started")),
    ("Zone reset videos",
     zone_video_line(S['zone_videos_built'], S['zone_videos_total'], S['zone_videos_wired'], S.get('zone_videos_carried_from')),
     ("good", "posted") if S["zone_videos_wired"]
     else (("warn", "not posted") if S["zone_videos_built"] else ("idle", "not started"))),
    ("Zone reset videos, photo-led",
     zone_photo_video_line(S['zone_photo_videos_built'], S['zone_photo_videos_total'], S['zone_photo_videos_wired'], S.get('zone_photo_videos_carried_from')),
     ("good", "posted") if S["zone_photo_videos_wired"]
     else (("warn", "not posted") if S["zone_photo_videos_built"] else ("idle", "not started"))),
    ("Zone reset videos, 16:9 for YouTube",
     zone_video_16x9_line(S['zone_videos_16x9_built'], S['zone_videos_16x9_total'], S['zone_videos_16x9_wired'], S.get('zone_videos_16x9_carried_from')),
     ("good", "posted") if S["zone_videos_16x9_wired"]
     else (("warn", "not posted") if S["zone_videos_16x9_built"] else ("idle", "not started"))),
    ("Zone reset videos, narrated",
     narrated_video_line(S['narrated_videos_built'], S['narrated_videos_total'], S['narrated_videos_wired'], S.get('narrated_videos_carried_from')),
     ("good", "posted") if S["narrated_videos_wired"]
     else (("warn", "not posted") if S["narrated_videos_built"] else ("idle", "not started"))),
    ("Social cards, Pinterest and Instagram",
     social_pin_line(S['social_pins_built'], S['social_pins_total']),
     ("idle", "not measured") if S["social_pins_built"] is None
     else (("warn", "not posted") if S["social_pins_built"] else ("idle", "not started"))),
    ("YouTube upload text",
     youtube_metadata_line(S['youtube_metadata_built'], S['youtube_metadata_total']),
     ("idle", "not measured") if S["youtube_metadata_built"] is None
     else (("warn", "not posted") if S["youtube_metadata_built"] else ("idle", "not started"))),
    ("YouTube thumbnails",
     thumbnail_line(S['thumbnails_built'], S['thumbnails_total']),
     ("idle", "not measured") if S["thumbnails_built"] is None
     else (("warn", "not posted") if S["thumbnails_built"] else ("idle", "not started"))),
    ("House style", f"control layer {S.get('ctrl_em',0)} em and {S.get('ctrl_en',0)} en dashes across "
                    f"{S.get('ctrl_files',0)} files, published site {S.get('site_em',0)}",
     ("warn", "control layer breaks it") if S.get("ctrl_em", 0) else ("good", "clean")),
]
ready_rows = "".join(
    f'<tr><th scope="row">{esc(n)}</th><td>{esc(detail)}</td>'
    f'<td class="st">{chip(lbl, tone)}</td></tr>' for n, detail, (tone, lbl) in ready)

# GitHub's own label colours, so a label looks the same here as in the issue list.
def labels_of(i):
    return "".join(
        f'<span class="lab" style="--lc:#{esc(l.get("color") or "888888")}">{esc(l["name"])}</span>'
        for l in i.get("labels", []))

if S["issues_available"]:
    issue_rows = "".join(
        f'<tr><td class="num">#{esc(i["number"])}</td><td>{esc(i["title"])}</td>'
        f'<td class="st">{labels_of(i)}</td></tr>' for i in S["issues"]) or \
        '<tr><td colspan="3">No open issues.</td></tr>'
else:
    issue_rows = ('<tr><td colspan="3"><b>UNKNOWN.</b> GitHub could not be reached, so the '
                  'queue could not be read. That is not the same as nothing being open.</td></tr>')

if not S["issues_available"]:
    needs = ('<li><b>Unknown.</b> GitHub was unreachable when this was generated, so the '
             'decision queue could not be read. Re-run <code>python ops/dashboard.py</code>.</li>')
elif S["needs_phil"]:
    needs = "".join(f'<li><b>#{esc(i["number"])}</b> {esc(i["title"])}</li>' for i in S["issues"]
                    if any(l["name"] == "decision" for l in i.get("labels", [])))
else:
    needs = "<li>Nothing is blocked on you right now.</li>"

owner_actions_html = "".join(
    f'<li><b>{esc(do)}</b> ({esc(time_)}). {esc(why)}</li>'
    for do, time_, why in top_owner_actions())
needs = owner_actions_html + needs

if S["deploy_verdict"] == "stale":
    _photo_clause, _photo_tail = zone_photo_deploy_note(
        S.get("zone_photos_undeployed"), S["zone_pages_with_image"])
    needs = (f'<li><b>Deploy pending, no action needed from you.</b> Production is '
             f'serving an older build: {S["deploy_stale_assets"]} of '
             f'{S["deploy_checked_assets"]} assets on the live homepage '
             f'differ from this repository, {esc(_photo_clause)} Since 2026-11-01 '
             f'the redeploy itself is automatic (<code>.github/workflows/deploy.yml</code>, '
             f'fired once <code>Publish site image</code> finishes for the same push); '
             f'this just means that pipeline has not caught up to the latest commit yet. '
             f'If this line is still here more than an hour after a content push, the '
             f'automatic pipeline itself has stalled and is worth a '
             f'look.{esc(_photo_tail)}</li>') + needs

tone = SEVERITY[S["overall"]]

CSS = """
:root{
  --paper:#F7F2E9; --panel:#FBF7EF; --ink:#2B2622; --soft:#6A625A; --mute:#8C8478;
  --line:#E2D8C4; --line-2:#D9CDB8; --accent:#BC4B2A; --wash:#F2EADC;
  --crit:#CB4B36; --warn:#B07A18; --good:#4E7A57;
}
@media (prefers-color-scheme: dark){
  :root:not([data-theme="light"]){
    --paper:#1A272E; --panel:#22323C; --ink:#EDE4D2; --soft:#A9B7BE; --mute:#7E8F97;
    --line:#33474F; --line-2:#3E555E; --accent:#DDA63A; --wash:#1F2E36;
    --crit:#E4735F; --warn:#DDA63A; --good:#8FB37C;
  }
}
:root[data-theme="dark"]{
  --paper:#1A272E; --panel:#22323C; --ink:#EDE4D2; --soft:#A9B7BE; --mute:#7E8F97;
  --line:#33474F; --line-2:#3E555E; --accent:#DDA63A; --wash:#1F2E36;
  --crit:#E4735F; --warn:#DDA63A; --good:#8FB37C;
}
*{box-sizing:border-box}
body{margin:0;background:var(--paper);color:var(--ink);
  font:400 17px/1.6 "Newsreader",Georgia,"Times New Roman",serif;
  -webkit-font-smoothing:antialiased}
.wrap{max-width:1000px;margin:0 auto;padding:0 22px 96px;
  display:flex;flex-direction:column;gap:14px}
h1{font-family:"Fraunces",Georgia,serif;font-weight:600;letter-spacing:-.02em;
  font-size:clamp(32px,6vw,52px);line-height:1.04;margin:44px 0 0;text-wrap:balance}
h2{font-family:"Fraunces",Georgia,serif;font-weight:600;letter-spacing:-.015em;
  font-size:clamp(20px,3vw,25px);margin:40px 0 0;text-wrap:balance}
.eyebrow{font:600 11px/1 "Inter",system-ui,sans-serif;letter-spacing:.18em;
  text-transform:uppercase;color:var(--soft);margin:0}
p{margin:0}
a{color:var(--accent)}

/* the status band: the one thing that must read from across the room */
.band{display:flex;flex-wrap:wrap;align-items:center;gap:22px 30px;
  background:var(--panel);border:1px solid var(--line);border-radius:16px;
  padding:26px 30px;margin-top:10px}
.band .verdict{font:700 46px/1 "Inter",system-ui,sans-serif;letter-spacing:-.02em}
.band .why{flex:1 1 260px;min-width:220px;color:var(--soft);font-size:17px}
.crit .verdict,.chip.crit,.lead.crit b{color:var(--crit)}
.warn .verdict,.chip.warn{color:var(--warn)}
.good .verdict,.chip.good{color:var(--good)}

/* revenue, told on the brand's own gauge */
.money{display:grid;grid-template-columns:minmax(0,320px) 1fr;gap:8px 36px;
  align-items:center;background:var(--panel);border:1px solid var(--line);
  border-radius:16px;padding:22px 30px}
.gauge{width:100%;height:auto;display:block}
.money .fig{font:700 clamp(40px,7vw,62px)/1 "Inter",system-ui,sans-serif;
  letter-spacing:-.03em;font-variant-numeric:tabular-nums}
.money .of{color:var(--soft);font-size:16px;margin-top:6px}
@media(max-width:720px){.money{grid-template-columns:1fr;text-align:center}}

.grid{display:grid;grid-template-columns:repeat(auto-fit,minmax(148px,1fr));
  gap:10px}
.cell{background:var(--panel);border:1px solid var(--line);border-radius:13px;
  padding:15px 17px}
.cell b{display:block;font:600 27px/1.1 "Inter",system-ui,sans-serif;
  letter-spacing:-.02em;font-variant-numeric:tabular-nums}
.cell span{display:block;margin-top:7px;font:500 11px/1.35 "Inter",system-ui,sans-serif;
  letter-spacing:.1em;text-transform:uppercase;color:var(--soft)}

.lead{background:var(--panel);border-left:4px solid var(--accent);
  border-radius:0 13px 13px 0;padding:20px 26px}
.lead p{color:var(--ink)}

.scroll{overflow-x:auto;border:1px solid var(--line);border-radius:13px;
  background:var(--panel)}
table{width:100%;border-collapse:collapse;
  font:400 15px/1.5 "Inter",system-ui,sans-serif;font-variant-numeric:tabular-nums}
th,td{text-align:left;padding:12px 16px;border-bottom:1px solid var(--line);
  vertical-align:top}
tbody tr:last-child th,tbody tr:last-child td{border-bottom:0}
thead th{font:600 10.5px/1 "Inter",system-ui,sans-serif;letter-spacing:.13em;
  text-transform:uppercase;color:var(--soft);background:var(--wash);
  border-bottom:1px solid var(--line-2)}
tbody th{font-weight:600;white-space:nowrap}
td.num{font-weight:600;color:var(--soft);white-space:nowrap}
td.st{white-space:nowrap}

.chip{display:inline-block;font:600 11.5px/1 "Inter",system-ui,sans-serif;
  letter-spacing:.06em;text-transform:uppercase;padding:6px 10px;border-radius:99px;
  border:1px solid currentColor}
.chip.idle{color:var(--mute)}
.lab{display:inline-block;margin:0 5px 4px 0;padding:5px 9px;border-radius:99px;
  font:600 11px/1 "Inter",system-ui,sans-serif;letter-spacing:.04em;
  color:var(--ink);border:1px solid #0000;
  background:color-mix(in srgb,var(--lc) 26%,transparent);
  box-shadow:inset 0 0 0 1px color-mix(in srgb,var(--lc) 55%,transparent)}

ul.needs{margin:0;padding:0;list-style:none;display:flex;flex-direction:column;gap:9px}
ul.needs li{background:var(--panel);border:1px solid var(--line);border-radius:11px;
  padding:13px 17px;font:400 16px/1.5 "Inter",system-ui,sans-serif}
ul.needs b{color:var(--accent)}
code{font:500 13.5px/1 ui-monospace,SFMono-Regular,Menlo,monospace;
  background:var(--wash);padding:2px 6px;border-radius:5px}
footer{color:var(--mute);font:400 13.5px/1.6 "Inter",system-ui,sans-serif;
  margin-top:34px;border-top:1px solid var(--line);padding-top:16px}
"""

doc = (
    '<meta charset="utf-8">\n'
    '<title>6S Success Command Deck</title>\n'
    '<meta name="viewport" content="width=device-width,initial-scale=1">\n'
    '<link rel="preconnect" href="https://fonts.googleapis.com">\n'
    '<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>\n'
    '<link rel="stylesheet" href="https://fonts.googleapis.com/css2?'
    'family=Fraunces:opsz,wght@9..144,600&family=Inter:wght@400;500;600;700'
    '&family=Newsreader:wght@400;500&display=swap">\n'
    f"<style>{CSS}</style>\n"
    f'<div class="wrap">\n'
    f'<h1>Command deck</h1>\n'
    f'<p class="eyebrow">Generated {esc(S["generated"])} &middot; every figure measured, none typed</p>\n'

    f'<div class="band {tone}">'
    f'<div class="verdict">{esc(S["overall"])}</div>'
    f'<p class="why">{esc(S["overall_why"])}</p>'
    f'</div>\n'

    f'<div class="money">'
    f'<div>{gauge(pct)}</div>'
    f'<div><div class="fig">{("$%s" % format(S["revenue_month"], ",.0f")) if S["revenue_month"] is not None else "not measured"}</div>'
    f'<p class="of">of the ${S["revenue_target"]:,.0f} monthly target, '
    f'{S["revenue_pct"] if S["revenue_pct"] is not None else "unknown"}%. The needle sits where the money is, on the same gauge '
    f'the method uses to read a room.</p></div>'
    f'</div>\n'

    f'<div class="grid">'
    f'<div class="cell"><b>{S["customers_text"]}</b><span>Paying customers</span></div>'
    f'<div class="cell"><b>{S["email_list"]}</b><span>Email list</span></div>'
    f'<div class="cell"><b>{_take_money_cell()}</b><span>Can take money</span></div>'
    f'<div class="cell"><b>{S["open_p0"] if S["issues_available"] else "?"}</b><span>Open P0</span></div>'
    f'<div class="cell"><b>{S["needs_phil"] if S["issues_available"] else "?"}</b><span>Need your call</span></div>'
    f'<div class="cell"><b>{commits_7d_text(S["commits_7d"])}</b><span>Commits, 7 days</span></div>'
    f'</div>\n'

    f'<h2>The one constraint</h2>\n'
    f'<div class="lead {tone}"><p>{esc(S["constraint"])}</p></div>\n'

    f'<h2>What needs you</h2>\n'
    f'<ul class="needs">{needs}</ul>\n'

    f'<h2>Product readiness</h2>\n'
    f'<div class="scroll"><table>'
    f'<thead><tr><th>Product</th><th>Measured state</th><th>Reads as</th></tr></thead>'
    f'<tbody>{ready_rows}</tbody></table></div>\n'

    f'<h2>Open issues</h2>\n'
    f'<div class="scroll"><table>'
    f'<thead><tr><th>#</th><th>Title</th><th>Labels</th></tr></thead>'
    f'<tbody>{issue_rows}</tbody></table></div>\n'

    f'<footer>Last commit <code>{esc(S["commit"])}</code> {esc(S["commit_msg"])}. '
    f'{commits_7d_text(S["commits_7d"])} commits in seven days, {commits_total_text(S["commits_total"])} in total. '
    f'Working tree {working_tree_status(S["clean"], S["ahead"])}. '
    f'{esc(str(S["closed_issues"])) if S["closed_issues"] is not None else "An unknown number of"} issues closed to date. '
    f'Regenerate with <code>python ops/dashboard.py</code>.</footer>\n'
    f'</div>'
)

if __name__ == "__main__":
    open(os.path.join(ROOT, "ops", "dashboard.html"), "w", encoding="utf-8").write(doc)
    json.dump(S, open(os.path.join(ROOT, "ops", "state.json"), "w", encoding="utf-8"),
              indent=1, default=str)
    # The window, in the sentence. See _stripe_all_time(): the unlabelled version
    # of this line had me telling Phil revenue was zero when the true statement is
    # one $19 sale, in August, and none this month.
    if S.get("revenue_all_time") is not None:
        S["revenue_text"] = (S["revenue_text"] + " this month; $%s all time from "
                             "%d sale(s)"
                             % (f"{S['revenue_all_time']:,.0f}",
                                S.get("sales_all_time") or 0))
    elif S.get("revenue_month") is not None:
        S["revenue_text"] = S["revenue_text"] + " this month; all time not measured"

    print(f"{S['overall']} | revenue {S['revenue_text']} | "
          f"P0 {S['open_p0'] if S['issues_available'] else 'UNKNOWN'} | "
          f"need-you {S['needs_phil'] if S['issues_available'] else 'UNKNOWN'} | "
          f"commits7d {commits_7d_text(S['commits_7d'])}")
    print("wrote EXECUTIVE-DASHBOARD-LIVE.md, ops/dashboard.html, ops/state.json")
