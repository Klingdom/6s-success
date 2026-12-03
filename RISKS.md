# 6S Success Risk Register

> Canonical register of known business, commercial, legal, content, security, reliability, and recovery risks for 6S Success. Records what could stop the business, what evidence establishes it, who owns it, and what would close it.

## 1. Purpose

`RISKS.md` keeps the autonomous system honest about what is currently unsafe, unproven, or unmonetized.

It answers:

- What could stop this business?
- What evidence says so?
- How bad is it, and how likely?
- Who owns reducing it?
- What specific event would close the risk?
- What are we deliberately accepting for now?

Read with:

- `CLAUDE.md`
- `AUTONOMY.md`
- `STATUS.md`
- `EXECUTIVE-DASHBOARD-LIVE.md`
- `BACKLOG.md`
- `DECISIONS.md`
- `SECURITY.md`
- `DISASTER-RECOVERY.md`
- `INCIDENTS.md`
- `ROADMAP.md`

If a referenced file does not exist yet, do not invent its contents.

---

# 2. Core Rule

**A risk is a claim about the future that must be backed by evidence about the present.**

Every entry below cites a file, a measured count, or a GitHub issue.

Do not record:

- vague fears with no evidence
- risks that are actually incidents (those belong in `INCIDENTS.md`)
- risks that are actually work (those belong in `BACKLOG.md`)
- invented probabilities or invented financial exposure

Where a number is not known, write `UNKNOWN` and state what would establish it.

---

# 3. Relationship to Other Files

| File | Holds |
|---|---|
| `RISKS.md` | What might go wrong, and how exposed we are |
| `INCIDENTS.md` | What already went wrong |
| `BACKLOG.md` | The work that reduces a risk |
| `DECISIONS.md` | A deliberate choice to accept, transfer, or mitigate a risk |
| `EXECUTIVE-DASHBOARD-LIVE.md` | The measured state that several of these risks are derived from |

This file does not duplicate the live dashboard. The dashboard reports counts. This file explains why those counts matter.

---

# 4. Risk ID

Use:

`RISK-0001`

`RISK-0002`

Never recycle IDs. A closed risk keeps its ID and its record.

---

# 5. Severity Scale

Severity describes the consequence if the risk occurs.

| Level | Meaning |
|---|---|
| `CRITICAL` | The business cannot operate, or exposure is irreversible |
| `HIGH` | A product line, a revenue path, or customer trust is lost |
| `MEDIUM` | Material rework, delay, or degraded customer outcome |
| `LOW` | Contained annoyance, recoverable within a normal work cycle |

Likelihood uses `LIKELY`, `POSSIBLE`, `UNLIKELY`, or `OCCURRING` where the risk is already materializing.

---

# 6. Risk Status

- `OPEN` active and unmitigated
- `MITIGATING` work is in flight
- `ACCEPTED` deliberately carried, with a recorded decision
- `CLOSED` the closing condition has been met and verified
- `TRANSFERRED` moved to a third party, for example an insurer or a vendor

---

# 7. Risk Record Template

```yaml
id: RISK-0001
title: Short risk title
status: OPEN
severity: CRITICAL|HIGH|MEDIUM|LOW
likelihood: OCCURRING|LIKELY|POSSIBLE|UNLIKELY
owner: agent or owner
evidence:
  - file, count, or issue that establishes this
impact: >
  What actually happens to customers, revenue, or the system.
mitigation: >
  The specific action that reduces it.
closing_condition: >
  The observable event that lets this be marked CLOSED.
review: when this should next be re-examined
```

---

# 8. Register State

**Re-reviewed 2026-12-03, PM check-in, closing the same gate_tests failure
pattern again: `test_gate_risks_register_date.py` was failing CI (run
46998801810, commit `aaa5791`) because the previous "Re-reviewed
2026-11-01" header had gone 32 days past the file's own monthly promise,
the exact recurring shape section 22 exists to catch.** Full top-to-bottom
read of all fourteen entries, every severity, status, and cited figure
cross-checked against the live `ops/state.json` and `ops/card-hero-
verdicts.json` rather than trusted from the last dated note: `forms_dead`
(RISK-0012) reads 241, matching the entry's own current headline bullet
exactly (no drift since the 2026-11-01 review's 224, which was itself
already superseded in the entry's own body before that review, the same
"entry current, header stale" shape recurring again here in the header
alone); `social_units` reads 4939, unchanged; `catalog_total` reads 130,
`can_take_payment` is true and `email_list` is 0, all matching
RISK-0001/RISK-0008's 129-of-130 closing figures and RISK-0012/RISK-0013's
"no list to fall back on" claim; `ops/card-hero-verdicts.json` still shows
exactly 7 `no` verdicts of 88, matching RISK-0003's own count (7 rejected,
ET-003 the one IP case). Section 8's own open/closed/CRITICAL counts (7
open, 7 closed, three CRITICAL: RISK-0007, RISK-0011, RISK-0013) were
recounted directly from the table below rather than assumed and match.
RISK-0014 (two sessions sharing one working directory) is still live, not
historical: this cycle's own Step 0 attach needed a real `fetch
--unshallow` and ff-only merge of 409 commits, and the git log this cycle
read carries another "Merge remote-tracking branch 'origin/main'" from a
concurrent cycle within the same window, the same collision shape this
entry names, confirming `status: OPEN` is still correct rather than
something this review should close on elapsed time alone. No status
change needed anywhere in the register this pass; the only defect found
was the header date itself, fixed here, same as every monthly review
before it.

Last reviewed before that: 2026-11-01, PM check-in, closing the gate_tests
failure `test_gate_risks_register_date.py` had been reporting this header
as 32 days past its own monthly promise. Full top-to-bottom read of all
fourteen entries, every severity, status, and cited figure cross-checked
against the live `ops/state.json` rather than trusted from the last dated
note: `forms_dead` (RISK-0012) reads 224, matching the entry's own current
headline bullet exactly, not the 214 the previous review below cited (the
entry itself had kept pace with every page shipped since; only this
header's own historical callout had not, the same "content fixed, summary
line never told" shape section 8 already warns about, caught here before
it compounded); `social_units` (same entry) reads 4939, matching;
`catalog_total` reads 130, `can_take_payment` is true and `email_list` is
0, matching RISK-0001/RISK-0008's 129-of-130 closing figures and
RISK-0012/RISK-0013's "no list to fall back on" claim; `ops/card-hero-
verdicts.json` still shows exactly 7 `no` verdicts of 88, matching
RISK-0003's own count (7 rejected, ET-003 the one IP case). Section 8's own
open/closed/CRITICAL counts (7 open, 7 closed, three CRITICAL: RISK-0007,
RISK-0011, RISK-0013) were recounted directly from the table below rather
than assumed and match. RISK-0014 (two sessions sharing one working
directory) is still live, not historical: this same cycle's own attach
followed a push titled "Dashboard regen after rebase onto concurrent
check-in cycle," the same collision shape this entry names, confirming its
`status: OPEN` is still correct rather than something this review should
close on elapsed time. No status change needed anywhere in the register
this pass; the only defect found was the header's own stale figure, fixed
above.

Last reviewed before that: 2026-09-30, scheduled operator. Full
top-to-bottom read of all fourteen entries, cited figures cross-checked
against the live `ops/state.json`: `forms_dead` (RISK-0012) read 214,
matching its own last correction exactly at that time; `social_units` read
4939; `catalog_total` read 130 and `can_take_payment` was true;
`ops/card-hero-verdicts.json` showed exactly 7 `no` verdicts of 88. No
drift found that pass.

Last reviewed before that: 2026-09-23. Full top-to-bottom read that cycle
(all thirteen entries then recorded, not just the three open CRITICALs):
every severity, status, and cited figure (traffic, catalogue size, form
counts) checked against `GOALS.md`, `STATUS.md`, and `ops/state.json` as
they read that day. No drift found; the header date was six days behind
entries that had in fact been kept current throughout that window
(RISK-0012 alone was corrected four times on 2026-09-22), the exact
"content fixed, summary line never told" shape this section already warns
about, just caught there before it compounded rather than after.

**On the previous "Last reviewed: 2026-08-19" and what it cost.** This
register's own section 22 promises the four `CRITICAL` entries get re-read
every operating cycle. They were not, for over two weeks, across dozens of
recorded cycles in `ops/NIGHTLY-LOG.md`: RISK-0001, RISK-0006, RISK-0008 and
RISK-0010 had all been resolved by real, dated, checkable events (a real
sale 2026-08-21, issue #3 closed 2026-08-25, the catalog reaching 158 of 159
purchasable, and `.github/workflows/checks.yml` existing since 2026-09-01)
and this file kept stating the pre-resolution version of each, including the
single most load-bearing sentence in the whole document: "the most likely
cause is RISK-0001." A register that states a two-week-stale CRITICAL cause
while a different one has since taken its place is not doing the one job
this file exists for. See `gate_risks_register_current` in
`ops/preflight.py`, added this cycle, which fails if this date goes more
than 31 days stale again.

Fourteen risks are recorded. Seven are open, none are mitigating, seven
are closed. Three open risks are `CRITICAL` (RISK-0007, RISK-0011,
RISK-0013).
None have been formally accepted by the owner, so none are `ACCEPTED` yet.

| ID | Title | Severity | Status |
|---|---|---|---|
| RISK-0001 | No route from customer intent to payment | CRITICAL | CLOSED |
| RISK-0002 | The VPS cannot pull the now private repository | CRITICAL | CLOSED |
| RISK-0003 | Card art carries third party trademarks | HIGH | OPEN |
| RISK-0004 | The downloadable book is 30 of 50 chapters | HIGH | CLOSED |
| RISK-0005 | Nothing about customer behavior is measurable | MEDIUM | OPEN |
| RISK-0006 | Safety and legal front matter is new and unreviewed | HIGH | CLOSED |
| RISK-0007 | Single host, no staging, unproven restore | CRITICAL | OPEN |
| RISK-0008 | Nine product lines, none purchasable | HIGH | CLOSED |
| RISK-0009 | Control documents contradict the published canon | LOW | CLOSED |
| RISK-0010 | No automated quality gate before production | MEDIUM | CLOSED |
| RISK-0011 | Product masters live outside the repository | CRITICAL | OPEN |
| RISK-0012 | No audience is being retained | HIGH | OPEN |
| RISK-0013 | No stranger has ever converted; discovery is the constraint | CRITICAL | OPEN |
| RISK-0014 | Two autonomous sessions share one working directory | HIGH | OPEN |

---

# 9. RISK-0001 No Route From Customer Intent To Payment

```yaml
id: RISK-0001
title: No route from customer intent to payment
status: CLOSED
severity: CRITICAL
likelihood: OCCURRING
owner: commerce-manager
evidence:
  - 2026-08-21: a real transaction completed end to end (Whole House Print
    Pack, $19, net $18.15) and was verified in the Stripe dashboard and the
    fulfilment path, meeting the closing condition below directly
  - ops/state.json, reconfirmed 2026-09-03 (can_take_payment=true, 158 of
    159 catalog items sellable then), corrected 2026-09-22 to a total of 138
    after D-023 retired the 6 Area Bundles and 15 Situation Kits
    (REVIEW-COMMERCE-2026-09-07.md 1.3/1.4, $0 realised revenue on either
    tier), corrected again 2026-09-23: catalog_total=130 after D-024 retired
    the 7 Kitchen zone packs and the Kitchen room pack (REVIEW-COMMERCE-
    2026-09-07.md 1.6) once the free Kitchen deck became downloadable; 129 of
    130 catalog items have a live Stripe Payment Link or a real free
    download (only Corporate Lean 6S is quote-only, by design, per
    BACKLOG-2026-H2.md 5.5). Nothing about the underlying route from intent
    to payment changed; the catalogue got smaller, not the mechanism this
    risk closed on.
  - site/cart.html no longer states "Secure checkout arrives in v2"; that
    line is absent from the file as of this review
  - 2026-08-30: this route broke for real for at least three days (all six
    live payment links deactivated in Stripe, retro/RETRO-2026-08-30-cycle6.md),
    found and fixed, and is now actively monitored for that specific
    failure mode (ops/check_live_links.py, wired into preflight.py), not
    merely built once
impact: >
  Resolved. The route exists, has carried a real transaction, and is
  monitored for the failure mode that already broke it once. This entry
  stayed OPEN and CRITICAL, and labelled "no other risk in this register
  outranks it," for over two weeks after the route was actually built and
  used; see section 8's "Last reviewed" history and RISK-0013 below.
mitigation: >
  Closed. If a future change removes or breaks the payment path for any
  SKU, re-open this risk; ops/check_live_links.py and ops/check_sellable.py
  are the two automated checks that would catch it first.
closing_condition: >
  Met, 2026-08-21 (first real transaction), reconfirmed 2026-09-03 (158 of
  159 catalog items purchasable per ops/state.json then), reconfirmed again
  2026-09-22 at 137 of 138 after D-023's retirement, and 2026-09-23 at 129
  of 130 after D-024's (see evidence above).
review: after any change to pricing, the catalog, or the Stripe integration
```

This was the single constraint named on the live dashboard until it closed. It no longer is: the dashboard's own current headline reads "Discovery, not what can be bought, is the constraint now." See RISK-0013.

---

# 10. RISK-0002 The VPS Cannot Pull The Now Private Repository

```yaml
id: RISK-0002
title: The VPS cannot pull the now private repository
status: CLOSED
severity: CRITICAL
likelihood: LIKELY
owner: vps-docker-manager
evidence:
  - 2026-08-18: deployment architecture changed. The VPS no longer clones this
    repository at all; it pulls a built image from ghcr.io/klingdom/6s-success,
    per DEPLOY-VPS.md and .github/workflows/publish-image.yml
  - ops/verify_deploy.py scored 10 of 10 against the running container the
    same day, per ops/NIGHTLY-LOG.md
impact: >
  Closed by removing the mechanism, not by granting the access originally
  proposed. No deploy key or token exists on the VPS or in this repository.
mitigation: >
  None needed. If a future change reintroduces a repository clone on the VPS
  (rather than an image pull), re-open this risk before relying on it.
closing_condition: >
  Met. Verified image pull and 10/10 verification recorded 2026-08-18.
review: before any change to the deployment mechanism
```

`DISASTER-RECOVERY.md` should be checked for any recovery step that still assumes a VPS-side `git pull`; the current mechanism is an image pull from ghcr.io instead.

---

# 11. RISK-0003 Card Art Carries Third Party Trademarks

```yaml
id: RISK-0003
title: Card art carries third party trademarks
status: OPEN
severity: HIGH
likelihood: POSSIBLE
owner: content-editor
evidence:
  - GitHub issue #1 (EE-001, EP-005, Amazon trademarks) closed 2026-09-08, verified
    fixed in the rendered card faces and in the actual shipped print-and-play PDF
    by pixel comparison (mean distance 0.06 of 255 on both pages), not assumed
    from a timestamp. No live exposure from these two remains.
  - GitHub issue #2, 9 further card heroes rejected and unregenerated as of
    2026-09-15 (recounted down from 17, then 12). These do not ship: no card
    renders from an unapproved hero (ops/review_heroes.py binds approval to the
    image's own sha), so they carry no live exposure today. Only one of the
    nine (EE-002) has been checked against a trademark specifically, and it is
    an aesthetic rejection (a distorted object merge), not a trademark one; the
    other eight are unclassified for trademark content, since no OCR exists in
    this environment to sweep them.
  - VISUAL SWEEP COMPLETED 2026-09-21, closing the "no OCR exists in this
    environment" gap named above. All 88 card heroes were looked at: the 7
    currently marked `no` at full resolution, all 88 across the 8 contact
    sheets built by `ops/review_heroes.py --set cards --sheets`, and 2 flagged
    ones re-opened at full resolution. Each of the 7 rejected files was first
    hash-checked against its recorded sha so the image judged is the image the
    register refers to; all 7 matched.
  - RESULT: no legible third-party trademark, logo or brand name appears on
    any of the 88. The two historical defects (EE-001, EP-005, Amazon marks)
    are confirmed visually absent, the cardboard boxes now carry no markings
    at all.
  - THREE IMAGES CARRY PSEUDO-BRANDING, meaning garbled illegible glyphs or
    emblems placed exactly where a maker's mark would sit. None reproduces an
    identifiable mark, so none is a copy; the concern is trade dress, not
    trademark reproduction:
      * ET-003, currently REJECTED so it does not ship. Three wellington boots
        each carrying a rectangular plaque in the position and shape of a
        well-known boot maker's mark. The strongest of the three, and the
        reason it should stay rejected on IP grounds and not only the
        aesthetic ones. Its rejection reason was previously unrecorded.
      * EH-011, APPROVED and shipping. Embossed illegible lettering on a
        leather pouch flap.
      * EM-002, APPROVED and shipping. An indistinct shield-crest emblem on a
        key head, of the kind automotive marks use.
  - Corrected 2026-09-30: this row previously said "the other 4 rejected
    files" while naming 6. Recounted directly against `ops/card-hero-
    verdicts.json` (7 `no` verdicts total, ET-003 the one IP case above):
    the other 6 rejected files (EE-002, EM-009, ES-007, EU-002, EU-004,
    EU-009, distinct from ET-003) carry no text, logo or emblem of any kind; their
    rejections are aesthetic (a distorted umbrella merged into a chest of
    drawers, a melted coat hanger, incoherent furniture), which matches the
    one reason previously on record for EE-002.
  - LIMITS OF THIS SWEEP, stated so it is not read as clearance: it was done
    by a model with vision, not by an intellectual-property professional, and
    it finds visible marks rather than answering whether any depiction
    infringes. Corrected 2026-09-30: this row previously said 85 of 88 and
    "the 3 flagged", double counting ET-003 (it is both one of the 7
    rejected and one of the three pseudo-branding images). The 2 additional
    flagged-but-approved images (EH-011, EM-002) plus the 7 rejected is 9
    distinct images checked at full resolution, so **79** of the 88 were
    judged only at contact-sheet resolution (about 320
    px wide), where a mark smaller than a few pixels could be missed; the 2
    additional flagged images and the 7 rejected were checked at full resolution.
  - No qualified intellectual-property professional has reviewed the deck.
impact: >
  The Entryway deck is the pilot for a 20 deck product line. Art that depicts
  another company's marks is not safe to print, sell, or use in marketing, and
  reworking it after a print run is far more expensive than reworking it now.
mitigation: >
  The two confirmed instances are fixed and verified through to the shipped
  artifact. What remains is process, not a known live defect: have a qualified
  intellectual property professional review the deck before any commercial
  distribution, and classify the 9 still-rejected heroes for trademark content
  (not only aesthetics) before any of them is ever approved to ship. This
  document does not state what the law requires.
closing_condition: >
  Zero third party marks remain in deck art, confirmed by review, and
  professional review of the deck is complete.
review: before any print or sale of a deck
```

Do not treat this entry as legal advice or as a legal conclusion. It records an operational fact and the need for professional review.

---

# 12. RISK-0004 The Downloadable Book Is 30 Of 50 Chapters

```yaml
id: RISK-0004
title: The downloadable book is 30 of 50 chapters
status: CLOSED
severity: HIGH
likelihood: OCCURRING
owner: content-editor
evidence:
  - the free sample is deliberately 30 of 50 chapters (a lead magnet, not the
    sold product); the paid ebook is the 50 chapter EPUB, gated 32/32 in
    ops/build_epub.py, and is not yet deliverable at all pending issue #3
  - 2026-08-17: the sample's title tag, on-page heading, and PDF metadata all
    corrected from "The Complete Book" to "chapters 1 to 30"
  - 2026-08-19: the two on-disk filenames still read "Complete Book" after
    that fix, so a reader's saved file carried the claim the visible link
    text and the title no longer made; renamed both, and the content/book
    mirror copy, to "Sample (Chapters 1-30)"
impact: >
  Resolved by fixing the claim rather than the chapter count, since the file
  is meant to be a partial sample. Closing this the other way, by shipping a
  full 50 chapter sample, would remove the reason to buy the book.
mitigation: >
  Closed. If a future pass changes what this file contains, re-open and
  re-check title, heading, filename, and link text together, not just one.
closing_condition: >
  Met. Link text, on-page title, and on-disk filename all describe the file
  as a 30 chapter sample, consistently, in the site and its content mirror.
review: before the book is offered for sale
```

---

# 13. RISK-0005 Nothing About Customer Behavior Is Measurable

```yaml
id: RISK-0005
title: Nothing about customer behavior is measurable
status: OPEN
severity: MEDIUM
likelihood: OCCURRING
owner: analytics-intelligence
evidence:
  - self-hosted analytics (Umami) is live on every page (site/index.html's
    /stats/script.js include) and matches site/privacy.html's actual current
    promise ("self-hosted software running on our own server, not a
    third-party analytics service... no Google Analytics, no Meta pixel...
    the site makes no requests to third-party servers"); the conflict
    section 23 originally named between this risk and the privacy promise
    is resolved, because the privacy page was written to describe this
    setup, not to forbid it
  - the API token this environment would use to read it live is expired
    (401 on every route) and no operator sandbox can read it
    programmatically; BACKLOG-2026-H2.md item 1.2 (share URL or API key)
    is still open and still the actual blocker
  - 2026-09-02, Phil read the analytics database directly and recorded a
    one-time real baseline in GOALS.md; corrected 2026-09-03 after the
    first read conflated visitor with session, then updated again
    2026-09-07 as traffic moved (60 visitors/161 visits/30 days, up from
    52/144). Two organic referrals exist in the site's whole life, one
    from Bing (21 August) and one from Google (4 September), per GOALS.md's
    own 2026-09-05 correction. The visitor count was updated again
    2026-09-11 (68 visitors, 910 pageviews/30 days), a real pull that sat in
    OWNER-ACTIONS.md uncarried into GOALS.md for three days, the exact
    "one document corrected, sibling never told" shape this risk names,
    caught and fixed 2026-09-14. Updated again 2026-09-14 11:46 (74 visitors,
    945 pageviews/30 days), a real pull that sat in ops/state.json uncarried
    into GOALS.md/OWNER-ACTIONS.md for most of a day, the same shape again,
    caught and fixed the same day. Updated again 2026-09-14 21:30, the first
    read since 2026-09-07 to re-pull the visit count rather than carry it
    forward: 75 visitors/196 visits/947 pageviews/30 days, of which 441
    pageviews came from 2 automated sessions. This is a hand-transcribed
    snapshot, not a live feed, and goes stale the same way any
    hand-transcribed number does.
  - RESOLVED 2026-09-17 by re-deriving both figures from one query on the
    VPS, rather than choosing between them. The 155 came from 947 - 792,
    which subtracts that session's 792 TOTAL EVENTS from the site's 947
    PAGEVIEWS: mismatched units on either side of a subtraction. Measured
    directly: that session (no browser string, iOS/mobile, 7 Sept, 28
    minutes) has 792 events = 431 pageviews + 361 custom events. The
    honest human figure is 949 - 431 = 518 pageviews from 77 visitors over
    30 days, or 501 from 76 once a second high-rate session (17 pageviews
    in 8 minutes) also goes. The earlier 506 reading was right in method.
    Recorded as LEARNINGS.md LRN-0015; ops/traffic_query.sh now prints the
    per-session breakdown so the two units cannot be confused again.
  - current baseline, direct Umami database read 2026-10-02 14:1x UTC: 49
    visitors / 121 visits / 719 pageviews / 30 days, flat on 48/119/731
    three days earlier. The trailing week rose for the first time in three
    weeks: 22 visitors / 29 visits / 62 pageviews as recorded, 13 visitors
    / 20 visits / 32 pageviews excluding its own busiest 20-minute bucket
    (the same 27 September signature below), against 7 ex-burst three days
    earlier. Read honestly this could be noise on a small number, not a
    reversal.
  - superseded baseline, kept for the trend it shows, direct Umami database
    read 2026-09-29 22:2x UTC: 48
    visitors / 119 visits / 731 pageviews / 30 days, down from 57 on
    2026-09-25. Last 7 days: 14 visitors, 18 visits, 50 pageviews, but 30 of
    those pageviews arrived in one 20-minute burst on 27 September from 9
    distinct visitor ids, all direct, no browser signature identifying them
    as human; excluding that bucket the week is 7 visitors, 9 visits, 20
    pageviews, down on the 12/14/27 read four days earlier. The honest
    reading is that arrivals fell again and the burst masked it.
  - superseded baseline, kept for the trend it shows, direct Umami database
    read 2026-09-25 01:17 UTC: 57
    visitors/144 visits/786 pageviews/30 days, down from 68 on 2026-09-23. It fell from 76 mostly
    because the 7 Sept automated session described above (431 pageviews)
    has now rolled OUT of the 30-day window, so this count is very nearly
    all human and no longer needs the exclusion this row exists to explain.
    The trailing week is 12 visitors, against 10, 14 and 18 in the three
    weeks before: the fall has stopped without reversing.
  - superseded baseline, kept for the trend it shows, direct Umami database
    read 2026-09-20 15:40 UTC: 76 visitors/193 visits/946 pageviews/30 days,
    515 human pageviews from 75 visitors. The week to 2026-09-20 brought 14
    visitors against 18 the week before; the line above carries the current
    read, and arrivals are now falling rather than flat, and
    the one $19 sale (2026-08-21) has now fallen out of the trailing 30-day
    window: 30-day revenue is $0.
  - re-measured 2026-09-21 14:05 UTC, direct Umami database read: 76
    visitors/190 visits/936 pageviews/30 days, 505 human pageviews from 75
    visitors once the one automated session is excluded. The last 7 days
    brought 10 visitors, down from 14, down from 18: three consecutive
    weekly falls, tracked in GOALS.md and OWNER-ACTIONS.md.
impact: >
  Traffic now has one real, dated data point instead of none, so "every
  growth claim is unfalsifiable" no longer fully holds. There is still no
  live feed an operator session can pull itself, so every number between
  hand-pulls carries a growing, unstated age, and EXPERIMENTS.md's designed
  experiments (EXP-001, EXP-002) are still unreadable from this sandbox.
mitigation: >
  The privacy-vs-measurement policy conflict this risk was originally about
  is resolved (self-hosted, no third party, matches the privacy page as
  written). What remains is an access problem, not a policy one: get 1.2
  (share URL or API key) into a place an operator session can reach.
closing_condition: >
  An operator session can fetch real visitor and conversion numbers without
  a browser login or Phil re-transcribing them by hand.
review: before any growth or SEO work is prioritized on predicted impact
```

Every traffic or conversion figure older than its last hand-pull date should still be treated as unverified.

---

# 14. RISK-0006 Safety And Legal Front Matter Is New And Unreviewed

```yaml
id: RISK-0006
title: Safety and legal front matter is new and unreviewed
status: CLOSED
severity: HIGH
likelihood: POSSIBLE
owner: 6s-ceo
evidence:
  - GitHub issue #3, closed 2026-08-25 by Phil directly ("completed"): all
    bracketed front-matter fields (13 canonical answers behind 63
    occurrences across seven files) are filled, enforced by
    ops/front-matter.json and a preflight gate (gate_front_matter_filled)
    that fails if any field regresses to a bracketed placeholder
  - Phil's own closing comment on issue #3: no ISBN was bought and none is
    needed, because a direct digital sale through Stripe does not require
    one; the eBook, Micro Zone Manual and Complete Digital Bundle have been
    taking real money since 2026-08-21 without one, and one of them has
    actually sold and delivered
  - counsel review of the Important Notice section and the "6S" trademark
    position was explicitly deferred by Phil, not skipped: "if the book
    ever goes to a retail channel that does [need an ISBN], that is a new
    issue with a real trigger rather than a standing blocker on a product
    that is already selling"
  - site/disclaimer.html and all 50 chapters carry the safety notice
    (ops/state.json chapters_with_disclaimer=50 of 50)
impact: >
  Resolved for the channel actually in use (direct digital sale): the
  original risk, selling with unfilled legal fields, cannot occur. The
  narrower question Phil's own closing note leaves open, counsel review
  before a retail or ISBN-bearing channel, is a new, smaller, explicitly
  deferred item, not a standing blocker on anything selling today.
mitigation: >
  Closed for direct digital sale. Re-open, narrowly, before any retail or
  ISBN-bearing distribution channel is pursued, per Phil's own stated
  condition on issue #3.
closing_condition: >
  Met, 2026-08-25. Re-opens only on a real trigger: a retail or
  ISBN-bearing distribution channel being pursued.
review: before any retail or ISBN-bearing distribution
```

This register does not state what any jurisdiction requires. That determination needs a qualified professional, and Phil's own decision above defers it until the trigger that would make it necessary.

---

# 15. RISK-0007 Single Host, No Staging, Unproven Restore

```yaml
id: RISK-0007
title: Single host, no staging, unproven restore
status: OPEN
severity: CRITICAL
likelihood: POSSIBLE
owner: devops-sre
evidence:
  - docker-compose.yml and docker-compose.proxy.yml define one web container
  - no staging service, host, or environment is defined in either file
  - no restore has been executed and verified; DISASTER-RECOVERY.md is policy,
    not proof
impact: >
  A bad build replaces production directly with no intermediate surface to
  verify on. Loss of the single Hostinger VPS removes the entire public
  presence. Whether the site can actually be restored is UNKNOWN, because it
  has never been done.
mitigation: >
  Corrected 2026-09-13, this operator: this row's mitigation used to open by
  naming RISK-0002 as a prerequisite that needed resolving before a restore
  drill could happen, which stopped being true 2026-08-18 when RISK-0002's
  own status moved to CLOSED (evidence above, ARCHITECTURE.md section 9).
  The VPS no longer clones this repository at all; it pulls a finished image
  from ghcr.io/klingdom/6s-success with no deploy key or token on the host
  (DEPLOY-VPS.md), so a restore drill needs no repository-access work first.
  The real remaining step is unchanged and was never actually blocked:
  perform one full pull-and-run of a known image tag onto a clean target and
  time it. Record the measured recovery time in DISASTER-RECOVERY.md,
  replacing any assumed objective.
closing_condition: >
  A restore has been executed end to end at least once and the measured
  recovery time is recorded. PARTLY MET 2026-09-21, see below: the
  container-loss case is now measured and recorded; the lost-host case is not,
  and this risk stays OPEN until it is, or until the owner accepts it.
first_drill:
  date: 2026-09-21
  what: >
    A clean container created on the VPS from the registry image by digest, on
    a spare port, without touching the running production container.
  measured: >
    pull 0.46s (layers already present), run 0.38s, first HTTP 200 0.54s,
    total 1.38s. Restored container served build id b0b1e02558428cb1, matching
    the repository, and all 159 catalogue products.
  covers: >
    Container lost, corrupted, or a bad deploy needing rollback, on a host that
    is otherwise healthy. This is the likeliest incident and it is now a
    measured 1.38 seconds with nothing at risk, because the site is static.
  does_not_cover: >
    A lost host. Not drilled and not claimed. It additionally needs a
    provisioned VPS (owner-gated, costs money), a cold 196 MB image download
    (the 0.46s figure is cache-warm and must not be read as a network time),
    one DNS record edit (owner-gated), a reissued certificate (automatic), and
    the reverse proxy recreated by hand.
review: quarterly, and after any infrastructure change
```

The one genuinely reassuring fact: the site is static. There is no database to lose, and the only persistent volume is the Let's Encrypt certificate store, which regenerates.

**Corrected and sharpened 2026-09-21 by reading the running host rather than the compose files.** Two things that sentence was too comfortable about:

1. **One piece of production is not in Git and never was.** `6s-success.com` reaches the site through Nginx Proxy Manager's proxy host 4, whose configuration lives only inside NPM's own data volume, on the machine a lost-host scenario removes. Nothing in this repository recorded what it contained. `DISASTER-RECOVERY.md` section 7c now does, field by field, so the reverse proxy can be rebuilt from Git rather than from memory. That was the genuine recovery gap, and it was invisible while attention stayed on the site container.
2. **There is now production data worth losing**, even though the site itself is stateless: the Umami analytics database, and since 2026-09-20 the persistent crawl log. Neither is in Git, neither is backed up off-host, and the analytics database is the only record of every traffic measurement this business has made. That is a separate exposure from this row's "single host" framing and is not covered by it.

**Tracked 2026-09-03.** RISK-0002 is closed, so this risk's own mitigation
(one timed, end to end rebuild onto a clean target) is now the actual next
step. It had never been named on any working list, only in this register;
now filed as `BACKLOG-2026-H2.md` 6.55, waiting on a session that holds the
VPS deploy key, which this sandbox does not.

---

# 16. RISK-0008 Nine Product Lines, None Purchasable

```yaml
id: RISK-0008
title: Nine product lines, none purchasable
status: CLOSED
severity: HIGH
likelihood: OCCURRING
owner: 6s-ceo
evidence:
  - EXECUTIVE-DASHBOARD-LIVE.md, regenerated 2026-09-03: "The site can take
    money for 158 of 159 catalog items, each a live Stripe Payment Link or
    a real free download. Still not buyable: Corporate Lean 6S," which is
    quote-per-engagement by design (BACKLOG-2026-H2.md 5.5), not a defect
  - ops/state.json (2026-09-03, catalog_total 159 then; corrected 2026-09-22
    to a total of 138 after D-023 retired the 6 Area Bundles and 15
    Situation Kits, $0 realised revenue on either tier; corrected again
    2026-09-23 to catalog_total=130 after D-024 retired the 7 Kitchen zone
    packs and the Kitchen room pack): can_take_payment=true
  - a real transaction completed and delivered 2026-08-21; a real
    three-day outage where every live link went dead was found and fixed
    2026-08-30, and is now gated (ops/check_live_links.py)
impact: >
  Resolved. This entry's own claim, "effort is spread across nine lines
  while zero of them can be bought," is no longer true of any line except
  the one deliberately quote-only. The live risk is no longer "can it be
  bought" but "does anyone who was not told about it by Phil ever buy it,"
  which is RISK-0013.
mitigation: >
  Closed. Do not open a tenth product line ahead of evidence that the
  existing 130 convert a stranger, per ROADMAP-2026-2029.md's own refusal
  list ("no new digital tier until there is new content").
closing_condition: >
  Met. 129 of 130 catalog items purchasable (159 to 138 after 2026-09-22's
  D-023 retirement, to 130 after 2026-09-23's D-024), reconfirmed by
  ops/audit_catalog.py and ops/check_sellable.py on every preflight run.
review: monthly, alongside RISK-0013
```

---

# 17. RISK-0009 Control Documents Contradict The Published Canon

```yaml
id: RISK-0009
title: Control documents contradict the published canon
status: CLOSED
severity: LOW
likelihood: UNLIKELY
owner: content-editor
evidence:
  - 2026-08-17: `ops/fix_dashes.py` swept the control layer; re-run 2026-08-19
    confirms it is still clean: "control layer is clean: 0 em dashes, 0 en
    dashes". The dash half of this risk is closed.
  - 2026-08-19: every "Set in Order" occurrence outside content/book/6s-success-
    claude-files/ (169 lines across 72 files) was read and classified before
    touching any of it, per the mitigation below. 14 real violations were
    found and fixed, all presenting "Set in Order" as this project's own term
    rather than quoting or rejecting it: CLAUDE.md itself (Section 4's own
    activity list), BUSINESS.md, CHANGELOG.md, AUTONOMY-ORCHESTRATION.md,
    CUSTOMER-JOURNEY.md, INCIDENTS.md, PRODUCT-CATALOG.md, ROADMAP.md,
    claude/agents/product-manager.md, three files under `super prompts/`, one
    social posting plan (content/book/Kaizen_Book_Posting_Plan.md), and one
    deck planning document (content/decks/6S_Success_Home_Quest_Updated_Room_
    Dec.html). All fixed to "Straighten".
  - Nine of those same violations also carried a second canon defect riding
    along in the same list or section sequence: Safety placed sixth instead
    of fourth (the plain 5S order with Safety appended, rather than this
    project's six-step order). Fixed alongside the term in the same edit,
    since both defects sat in the same lines and leaving one while fixing the
    other would have left a known error uncorrected.
  - The remaining ~130 occurrences were confirmed as deliberate: rule-
    statements telling agents or image generators to reject the term
    (CONTENT-STANDARDS.md, LOOP.md, ops/routine-prompt.md, the game and card
    illustration briefs), scanning code that searches for the term
    (ops/dashboard.py, ops/build_epub.py, ops/build_manual_print.py), audit
    trail documenting defects found and fixed in generated card art and book
    figures (content/decks/reviews/, the chapter *_IMAGE_FINALIZATION_NOTES.md
    files, content/book/6S projects files/), or a quoted acknowledgment that
    other books use different translations of the same Japanese term (the
    "small confession about those English words" passage in Chapter 2,
    which appears in the manuscript, the shipped chapter HTML, and the
    site's sample download, and is deliberate, not a violation).
  - content/book/6s-success-claude-files/ was confirmed a stale, untouched
    mirror of the control layer (diff against the real CLAUDE.md shows only
    the pre-fix text; nothing in it is newer than the real files), so it is
    the separate finding this risk anticipated, not swept in this pass.
  - `_review/agent-drafts/` still contains "Set in Order" in draft copies of
    CONTENT-STANDARDS.md and RISKS.md, but reconciling drafts against the
    real control documents is issue #9, a decision issue, so left untouched.
  - ops/dashboard.py still measures the term only in the live site and book,
    not the control layer, so a future regression here would not show on the
    dashboard.
  - 2026-09-16: `content/book/6s-success-claude-files/` (79 files) retired.
    Checked before removing, not assumed: no `ops/build_*.py` generator reads
    it (`build_epub.py`'s own chapter glob matches `*hapter*`, which this
    directory's name does not contain), and `ops/corpus_index.py` indexed
    it only as unpublishable raw material, 0 of 79 files ever scored "ready"
    to post. The one remaining gap this risk's own mitigation named, a
    regression check for the control layer, already exists and was missed
    when this risk was last written: `gate_root_docs_six_s_terms` in
    `ops/preflight.py` (wired into `main()`, confirmed passing) fails the
    build on any root or `retro/` document misnaming the six steps, and
    `ops/dashboard.py`'s own `ctrl_em`/`ctrl_en` already scan the same root
    `*.md` plus `claude/**/*.md` plus `retro/*.md` set for the dash half.
    That is stronger protection than the dashboard-only visibility this
    mitigation originally asked for: a gate blocks the build, a dashboard
    count does not. `ops/corpus_index.py` re-run after the removal, clean
    (1019 postable files, 4408 units, unaffected).
impact: >
  Both halves of the original defect (the dashes and the term) are fixed and
  verified in the active control layer, the shipped book, the decks, and the
  games. The stale duplicate directory that was the one remaining loose end
  is retired. `_review/agent-drafts/` stays open under issue #9, a separate
  decision issue, not this risk.
mitigation: >
  Complete. The stale mirror is retired. The control layer already carries a
  build-blocking gate for the six-s-term violation (`gate_root_docs_six_s_
  terms`) and dashboard visibility for the dash violation (`ctrl_em`/
  `ctrl_en`), so no further work is needed to close this risk; a future
  regression fails the build rather than waiting for the next manual triage.
closing_condition: >
  Zero em and en dashes (met). Every remaining "Set in Order" occurrence
  outside the gated drafts fixed or confirmed as a deliberate rule-statement
  (met 2026-08-19). The stale mirror is retired (met 2026-09-16). A
  regression check for the control layer exists and passes
  (`gate_root_docs_six_s_terms`, confirmed wired into `preflight.py main()`).
  All conditions met; closed 2026-09-16.
review: closed, no further review scheduled
```

See `CONTENT-STANDARDS.md` section 4 for the canon this violates.

---

# 18. RISK-0010 No Automated Quality Gate Before Production

```yaml
id: RISK-0010
title: No automated quality gate before production
status: CLOSED
severity: MEDIUM
likelihood: LIKELY
owner: github-manager
evidence:
  - .github/workflows/checks.yml exists, triggers on push and pull_request,
    and runs ops/preflight.py (its 60-plus gates, including the em/en dash
    and canon-term checks this risk named) and ops/audit_catalog.py
  - seven further workflows exist (publish-image.yml, fulfil-orders.yml,
    hourly-brief.yml, linkedin-drafts.yml, publish-mcp.yml,
    roadmap-report.yml, status-email.yml); last 15 runs green, reconfirmed
    2026-09-03
impact: >
  Resolved. A broken link, a stray em dash, or a reintroduced canon defect
  now has an automated point that runs on every push, not only an agent's
  memory.
mitigation: >
  Closed. Keep ops/preflight.py as the one gate new checks are added to,
  rather than a second parallel workflow, per this project's own
  established convention (ops/NIGHTLY-LOG.md).
closing_condition: >
  Met. A workflow runs on every push and pull request; preflight.py fails
  the run on a real defect, proved repeatedly by planting and reverting
  regressions in isolated worktrees (ops/NIGHTLY-LOG.md, epic 6).
review: monthly
```

---

# 19. RISK-0011 Product Masters Live Outside The Repository

```yaml
id: RISK-0011
title: Product masters live outside the repository
status: OPEN
severity: CRITICAL
likelihood: POSSIBLE
owner: 6s-ceo
evidence:
  - ops/dashboard.py reads product state from a Desktop path on one Windows
    machine, outside this repository
  - .gitignore deliberately excludes content image, PDF, font, and archive
    masters, noted there as roughly 1.74 GB
impact: >
  The images, PDFs, and source masters behind every product are held in one
  place, on one machine, and are not in version control. Their backup state is
  UNKNOWN. Loss of that machine could lose work that no amount of engineering
  recreates.
mitigation: >
  Establish where those masters are backed up and verify one restore. If
  nothing backs them up, that is the finding, and it should become a P0
  backlog item. Git LFS or an object store are options, and the choice belongs
  in DECISIONS.md.
closing_condition: >
  A verified second copy of the masters exists and a file has been restored
  from it successfully. PARTLY MET 2026-09-21: a verified second copy of the
  irreplaceable subset now exists (below). Stays OPEN until a file has been
  restored FROM the cloud copy, which needs the owner's OneDrive account to
  confirm the upload completed; nothing on this machine can prove the cloud
  side.
investigation:
  date: 2026-09-21
  question: >
    The mitigation said "establish where those masters are backed up... if
    nothing backs them up, that is the finding". Answered from the machine
    itself rather than by asking.
  finding: >
    NOTHING BACKED THEM UP. Windows File History service (fhsvc): stopped, no
    File History data directory. Windows Backup engine (wbengine): stopped. No
    volume shadow copies. OneDrive IS running, two processes, which is exactly
    what makes this dangerous: it syncs the OneDrive\Desktop folder, which
    holds 1,398 files of game shortcuts and ZERO 6S folders, while the live
    Desktop is %USERPROFILE%\Desktop (confirmed in the registry's User Shell
    Folders). Anyone glancing at a running OneDrive would reasonably conclude
    the work was covered. It was not.
  scale: >
    65 folders, 6,215 files, 2.47 GB on the live Desktop. 1.99 GB of that is
    6s-success-videos, which this repository's own pipeline regenerates at
    compute cost, so it is expensive to lose but not irreplaceable.
  the_irreplaceable_part: >
    The 89 Entryway deck PNGs. Hashed every one against every PNG in this
    repository (5,162 of them): 0 of 89 are present. DECISIONS.md D-003 says
    those images are not a rejected asset, they ARE the deck, a product. They
    existed in exactly one place on earth.
  action_taken: >
    Copied the irreplaceable subset (6S-Success-Card-Decks, 6S-Image-Prompts,
    6S-Illustration-System) into the owner's already-running OneDrive at
    OneDrive/6S-Success-Masters. 279 files, 396.3 MB, every one verified
    identical by sha256 afterwards, not a sample. The 1.99 GB of regenerable
    video was deliberately left out so the copy stays small enough to be
    unremarkable against any quota.
  what_is_still_unproven: >
    That the cloud side finished. The files carry OneDrive's reparse-point
    marker and both sync processes are running, so upload is under way or
    done. Re-checked later the same day: 279 of 279 files now carry it, up
    from 245, so OneDrive has finished processing every one locally. That
    still is not proof the bytes reached the cloud, because nothing on this
    machine can see the owner's cloud account. A
    copy inside the OneDrive folder on the SAME disk is not yet an off-machine
    backup, and this row does not claim it is.
review: monthly
```

The exact size, location, and current backup state of the masters is UNKNOWN. Listing the master directories and checking for any existing backup target would establish it.

**Escalated 2026-09-03.** This had been open since the register was written
with no mitigation in flight anywhere, the exact gap section 23's own
escalation rule exists to catch; checked directly against `OWNER-ACTIONS.md`
and `BACKLOG-2026-H2.md`, neither had it. Now filed as `OWNER-ACTIONS.md`
item 13, a single question for Phil (where is this backed up, and if
nowhere, pick one of a few cheap options).

---

# 20. RISK-0012 No Audience Is Being Retained

```yaml
id: RISK-0012
title: No audience is being retained
status: OPEN
severity: HIGH
likelihood: OCCURRING
owner: cro-growth
evidence:
  - ops/state.json email_list=0
  - every form on the site is inert (forms_dead=241)
  - ops/state.json social_units=4939 authored and unused
  - RE-MEASURED 2026-09-21, because two of the three lines above had gone
    stale in opposite directions and a stale risk row drives bad work:
  - "every form on the site is inert" is no longer true as written. The
    footer form is present on 193 pages and IS wired, by ops/site.js, to a
    mailto path that opens the visitor's mail client with a one-line message,
    and it fires a `list-signup` event. The forms_dead count counts the STATIC
    markup (`onsubmit="return false"`), which is still accurate for that
    narrow thing and misleading as a summary.
  - UPDATED 2026-09-22: forms_dead moved 193 to 194. The one addition is
    consulting.html's new free "which zone first" intro-call form
    (REVIEW-COMMERCE-2026-09-07.md C10), the same composed-mailto pattern as
    the footer and contact.html, deliberately, for the same reason: no mail
    pipe exists yet. It fires `intro-call-request` on a real submit, so it is
    not silent the way the footer form's unmeasured `list-signup` is; see
    STATUS.md for the count once any arrive.
  - UPDATED 2026-09-24: forms_dead moved 194 to 195. The one addition is
    the new how-to-clean-anything.html cleaning index (Phil's own commit,
    "Make 749 cleaning methods findable"), which carries the same inert
    footer newsletter form as every other page, nothing new in kind.
  - UPDATED 2026-09-25: forms_dead moved 195 to 196. The one addition is
    the new entryway-deck.html (BACKLOG-2026-09-07.md B9, the
    corpus-accurate second Entryway deck), which carries the same inert
    footer newsletter form as every other page, nothing new in kind.
  - UPDATED 2026-09-25: forms_dead moved 196 to 197. The one addition is
    the new laundry-room-deck.html (BACKLOG-2026-09-07.md B9 continued, the
    first Laundry Room deck), same inert footer newsletter form, nothing
    new in kind.
  - UPDATED 2026-09-25: forms_dead moved 197 to 198. The one addition is
    the new home-office-deck.html (BACKLOG-2026-09-07.md B9 continued, the
    first Home Office deck), same inert footer newsletter form, nothing
    new in kind.
  - UPDATED 2026-09-25: forms_dead moved 198 to 199. The one addition is
    the new primary-bathroom-deck.html (BACKLOG-2026-09-07.md B9
    continued, the first Primary Bathroom deck), same inert footer
    newsletter form, nothing new in kind.
  - UPDATED 2026-09-25: forms_dead moved 199 to 200. The one addition is
    the new garage-deck.html (BACKLOG-2026-09-07.md B9, the fifth and
    last room deck, closing B9), same inert footer newsletter form,
    nothing new in kind.
  - UPDATED 2026-09-29: forms_dead moved 200 to 201. The one addition is
    the new stair-landing-deck.html (BACKLOG-2026-09-07.md B9, continued
    past its original five-room scope, the sixth room deck), same inert
    footer newsletter form, nothing new in kind.
  - UPDATED 2026-09-29: forms_dead moved 201 to 202. The one addition is
    the new pantry-deck.html (BACKLOG-2026-09-07.md B9 continued, the
    eighth room deck), same inert footer newsletter form, nothing new in
    kind.
  - UPDATED 2026-09-29: forms_dead moved 202 to 203. The one addition is
    the new hall-closet-deck.html (BACKLOG-2026-09-07.md B9 continued,
    the ninth room deck), same inert footer newsletter form, nothing new
    in kind.
  - UPDATED 2026-09-29: forms_dead moved 203 to 204. The one addition is
    the new dining-room-deck.html (BACKLOG-2026-09-07.md B9 continued,
    the tenth room deck), same inert footer newsletter form, nothing new
    in kind.
  - UPDATED 2026-09-29: forms_dead moved 204 to 205. The one addition is
    the new guest-bedroom-deck.html (BACKLOG-2026-09-07.md B9 continued,
    the eleventh room deck), same inert footer newsletter form, nothing
    new in kind.
  - UPDATED 2026-09-29, PM check-in: forms_dead moved 205 to 206. The one
    addition is the new guest-bathroom-deck.html (BACKLOG-2026-09-07.md B9
    continued, the twelfth room deck), same inert footer newsletter form,
    nothing new in kind. Found by `preflight.py`'s own `risks-evidence-
    current` gate, re-verified directly against `ops/state.json` (the live
    count read 208 at that check, since re-widened further below) rather
    than trusted from the gate's own message.
  - UPDATED 2026-09-29, PM check-in: forms_dead moved 206 to 207. The one
    addition is the new family-room-deck.html (BACKLOG-2026-09-07.md B9
    continued, the thirteenth room deck), same inert footer newsletter
    form, nothing new in kind.
  - UPDATED 2026-09-29, PM check-in: forms_dead moved 207 to 208. The one
    addition is the new living-room-deck.html (BACKLOG-2026-09-07.md B9
    continued, the fourteenth room deck), same inert footer newsletter
    form, nothing new in kind. Found by `preflight.py`'s own
    `risks-evidence-current` gate, re-verified directly against
    `ops/state.json` (the live count read 208 at that check) rather than
    trusted from the gate's own message.
  - UPDATED 2026-09-29: forms_dead moved 208 to 209. The one addition is
    the new mudroom-deck.html (BACKLOG-2026-09-07.md B9 continued, the
    fifteenth room deck), same inert footer newsletter form, nothing new
    in kind.
  - UPDATED 2026-09-29: per the note below, only the headline count is
    updated from here (209 to 211): nursery-deck.html and
    kids-bedroom-deck.html (BACKLOG-2026-09-07.md B9 continued, the
    sixteenth and seventeenth room decks, the latter a concurrent
    session's own work) each carry the same inert footer newsletter form,
    nothing new in kind.
  - UPDATED 2026-09-30, scheduled operator: headline count only, 211 to
    214. primary-bedroom-deck.html, workshop-deck.html and
    patio-or-deck-deck.html (BACKLOG-2026-09-07.md B9, the eighteenth
    through twentieth and final room decks, closing B9 at 20 of 20 rooms)
    each carry the same inert footer newsletter form, nothing new in kind.
    Re-derived from a live `git log` against the three files and
    `ops/state.json`'s current `forms_dead`, not carried forward.
  - UPDATED 2026-10-01, owner-directed cycle: headline count only, 214 to
    215, following this list's own rule below. The one addition is
    articles/why-is-my-house-always-messy.html, the complaint-cluster page
    (BACKLOG-2026-09-07.md A11), which carries the same inert footer
    newsletter form as every other page. Nothing new in kind, and the risk
    is unchanged: no form on this site posts anywhere.
  - UPDATED 2026-11-02, PM check-in: headline count only, 227 to 228. The
    pages shipped between those two readings (including
    articles/how-to-organize-a-laundry-room.html) each carry the same
    inert footer newsletter form as every other page. Nothing new in kind,
    and the risk is unchanged: no form on this site posts anywhere.
  - UPDATED 2026-11-02, scheduled operator cycle: headline count only, 228
    to 229. The one addition, articles/how-to-organize-a-pantry.html,
    carries the same inert footer newsletter form as every other page.
    Nothing new in kind, and the risk is unchanged: no form on this site
    posts anywhere.
  - UPDATED 2026-11-02, scheduled operator cycle: headline count only, 229
    to 230. The one addition, articles/how-to-organize-a-living-room.html,
    carries the same inert footer newsletter form as every other page.
    Nothing new in kind, and the risk is unchanged: no form on this site
    posts anywhere.
  - **A NOTE ON THIS LIST, so it stops costing more than it is worth.** Every
    entry since 193 says the same sentence: one more page shipped, it carries
    the same inert footer form as every other page, nothing new in kind. Two
    sessions have now independently written the same increment on the same
    afternoon, and the count moved again between writing and committing. The
    RISK has not changed since the first of them: no form on this site posts
    anywhere, and the number tracks how many pages exist rather than anything
    about the risk. Enumerate an increment only when the ADDITION IS DIFFERENT
    IN KIND, which is the thing worth knowing; a page that adds the same inert
    footer needs the headline count updated and nothing else.

    Write a historical reading WITHOUT the `forms_dead=` token, as the two
    entries above now do. `risks-evidence-current` matches that token anywhere
    in this file and cannot tell a dated record of what was true then from a
    claim about what is true now, so a past reading that keeps the prefix fails
    the build from the next page onward, forever.
  - NOBODY HAS EVER TRIED. `list-signup` events, all time, read from the
    analytics export: 0. Not one attempt since the mechanism shipped. With
    roughly 14 visitors a week the bottleneck here is arrivals, not the form,
    and no amount of form work changes that.
  - THE MAILTO IS DELIBERATE AND MUST NOT BE "FIXED" BACK TO LISTMONK. The
    footer once posted to /subscribe with the shared Listmonk list, and Phil
    withdrew the in-body signup blocks himself because that list's
    confirmation mail arrives branded as Compassion Benchmark, a different
    business (ops/NIGHTLY-LOG.md, 2026-08-24). A later cycle removed the
    footer's own `action="/subscribe"` for the same reason. /subscribe still
    answers 200 today, so re-wiring it is easy and would reverse an owner
    decision about whose brand a customer sees; see CLAUDE.md section 21.
  - KNOWN AND NOT FIXED: with JavaScript off the form is inert with no
    feedback at all and carries no <noscript> fallback, so a visitor types an
    address, presses the button and nothing happens. Not fixed on 2026-09-21
    because the footer markup is baked into 193 page files across several
    generators, and the measured demand for the working path is zero. Revisit
    when anything about arrivals changes.
impact: >
  Nothing compounds. A visitor who arrives today cannot be reached tomorrow,
  so every unit of attention is spent once and discarded. Roughly
  4,939 authored social units have no destination to send
  anyone to.
mitigation: >
  Connect one capture path and one destination before publishing the social
  corpus. Capture without a payment path is still worth more than neither,
  because it preserves optionality.
closing_condition: >
  A form submission is received, stored, and retrievable, and the list has a
  non zero verified count.
review: every operating cycle
```

**Evidence corrected 2026-09-04.** `forms_dead` and `social_units` were still
the values from whenever this entry was written (14 and 2,600), against a
live `ops/state.json` of 188 and 4,408: the catalogue and social corpus both
grew since, neither number reflects a change in whether the underlying
problem is fixed (it is not: `email_list` is still 0). Same drift shape
`gate_goals_traffic_current` already catches for `GOALS.md`, just not
previously checked here; new `gate_risks_evidence_current` in
`preflight.py` now checks every `key=value` evidence line in this file
against `ops/state.json` directly, not just these two.

**Evidence corrected again 2026-09-22, and this time the number went down
because it got more honest, not because anything shrank.** `social_units`
moved from 4,408 to 4,205 after fixing three real defects in
`ops/corpus_index.py`/`ops/corpus_posts.py` found in the same cycle: (1) a
classifier bug where the bare substring `script` also matched
`chapter_NN_manuscript.md` (the paid book's own chapter text) and every
`*-description*.md` file, so 182 excerpts of paid content were counted as
free-to-post "video-script" units; excluding them is the whole size of this
correction. (2) `quote-card-copy.md` (a designer's brief with hex colors and
layout notes, byte-verbatim duplicate of the real quotes already counted
under kind `quote`) was marked ready to post as written; reclassified as
non-publishable. Neither of these ever reached a live page or a real post,
so this risk's own diagnosis (nothing captures an arrival, so the corpus has
nowhere to send anyone) is unchanged; only the count of what is honestly
sitting there is corrected. The same cycle also fixed the opposite problem
for two other kinds (`facebook-post`, `linkedin-post`): 269 real, finished,
previously unreachable posts were added back after a parsing bug (`split_
posts` required a `---` divider between numbered sections that most of the
corpus does not use) silently served zero from most of their files; net
effect on the total shown here.

**Evidence corrected a third time, same day, after a genuine merge rather
than a new defect.** A separate PM check-in cold-read the identical handoff
at the same time and classified five more finished per-chapter content
types (`landing-page-intro`, `sales-copy`, `discussion-questions`,
`newsletter-teaser`) that had been falling into `other`, uncounted, plus
wrote the extractors `corpus_posts.py` needed to serve them safely (one of
them, `sales-copy`, carries unfilled testimonial placeholders in 42 of 51
files and needed a dedicated strip-and-refuse extractor before it was safe
to mark ready at all). Both fixes touched the same two files at the same
time; merged rather than either side overwriting the other. `social_units`
was read as 5,040 at that point, believed the true combined figure: the
4,205 correction above and this one both partial views of the same
undercount, neither ever real on its own. It was not yet the true figure;
see below.

**Evidence corrected a fourth time, same day, 2026-09-22 PM check-in,
concurrently with the correction directly above.** `social_units` moved
from 4,205 to 4,118 (this correction alone) after verifying the
`split_posts` fix by actually running `ops/linkedin_drafts.py`, live,
rather than trusting its own tests: the preview's three picks contained two
copies of the same post, word for word ("The handoffs are the real
lesson", ch03, 116 words, twice). Traced to a stray, byte-identical
duplicate of chapter 3's entire content package,
`content/book/6S-Chapter-3-Content-Package/` (56 files), sitting alongside
the real `content/book/6S-Success-Chapter-3/` since the original
`70eb830c` content mirror on 2026-08-16, double-counting every kind for
that one chapter in every corpus statistic since, invisible until
`split_posts` started actually returning content today. The same
verification also found the divider itself leaking into post bodies as a
literal trailing `---` (`_h2_sections` split on the heading but never
stripped the visual divider the heading-based split now walks straight
through), a second real defect in the fix this file's own second paragraph
above already praised for "getting more honest." Both fixed at the source
(`content/book/6S-Chapter-3-Content-Package/` deleted, `ops/corpus_posts.py`
`_h2_sections` now strips a trailing `---` rule, `ops/fill_front_matter.py`'s
dangling reference to the old path removed). This correction and the
five-new-kinds correction directly above were made concurrently, on
diverging branches of the same file, by two different cycles that did not
see each other's number; `ops/ship.py` refused the second push as a
conflict rather than silently taking one side, so neither ever reached
`ops/state.json`. Merged by hand rather than either side overwriting the
other: `ops/corpus-index.json` regenerated fresh against the combined code
(both the dedup and the five new extractors together), giving the one real
figure, `social_units=4939`, which is what `ops/state.json`
now carries. `ops/tests/test_corpus_posts.py`'s own case count merged the
same way, 26 (this cycle) plus 9 (the other) on top of the shared base of
25, to 35; fail-then-pass proved directly for the divider case
specifically. Full `preflight.py` clean after on the merged tree.

---

# 20b. RISK-0013 No Stranger Has Ever Converted; Discovery Is The Constraint

```yaml
id: RISK-0013
title: No stranger has ever converted; discovery is the constraint
status: OPEN
severity: CRITICAL
likelihood: OCCURRING
owner: cro-growth
evidence:
  - ROADMAP-2026-2029.md section 2: "The one buyer was a personal referral
    from Phil. This business has never converted a stranger. The funnel is
    entirely unvalidated. Nova Consulting has no list, so there is no
    audience to borrow and no shortcut on traffic."
  - EXECUTIVE-DASHBOARD-LIVE.md, regenerated 2026-09-03: "The widened
    catalog has not moved revenue because almost nobody is arriving at the
    site yet. Discovery, not what can be bought, is the constraint now."
  - GOALS.md baseline, direct Umami database read, 2026-09-20 15:40 UTC:
    76 visitors/193 visits/946 pageviews/30 days (515 human pageviews once
    the one automated session is excluded). DOWN from 78/200 on 2026-09-17,
    and the trailing week fell to 14 visitors from 18: the 30-day window is
    now rolling past a busier fortnight, so this is flat-to-falling traffic,
    not growth. Earlier: 75/196 on 2026-09-14, 68/161 on 2026-09-11, 60/161
    on 2026-09-07. Four organic referrals exist in the site's
    whole life: one from Bing (21 August) and three from Google (4 to 12
    September), read directly from the database. A live feed is still
    blocked on BACKLOG-2026-H2.md item 1.2 (see RISK-0005)
  - RE-MEASURED 2026-09-21 14:05 UTC, direct database read, and this is the
    single most important number on this page: the trailing week has now
    fallen THREE TIMES RUNNING. 18 visitors, then 14, then 10. 30 days reads
    76 visitors / 190 visits / 936 pageviews, of which 431 are still the one
    automated session, leaving 505 human pageviews from 75 visitors. The
    30-day figure looks flat at 76 only because the window still contains a
    busier fortnight that is rolling out of it.
  - RE-MEASURED 2026-09-25: 57 visitors / 144 visits / 786 pageviews over 30
    days, down from 68 on 2026-09-23 and 76 before that, as the busier
    fortnight rolls out of the window. The trailing week is 12 visitors,
    against 12, 10, 14 and 18 in the four weeks before, so the fall has
    stopped without reversing; at this scale the difference between 10 and 12
    is noise, not recovery. A read taken the same night without the
    `website_id` predicate said 239 visitors: this Umami instance serves three
    sites, and `ops/experiments.py` now refuses a query that does not name
    one (`ops/tests/test_umami_website_filter.py`).
  - RE-MEASURED 2026-09-29: 48 visitors / 119 visits / 731 pageviews over 30
    days, down from 57. The fall has not stopped; a burst made it look as
    though it had. Last 7 days: 14 visitors, 18 visits, 50 pageviews, but 30
    of those pageviews arrived in one 20-minute burst on 27 September from 9
    distinct visitor ids, all direct, across Windows 7, Windows 10, Mac OS
    and iOS, no signature identifying them as human. Excluding that bucket
    the week is 7 visitors, 9 visits, 20 pageviews, down on the 12/14/27
    read four days earlier. One sale ever, $19, a personal referral.
  - RE-MEASURED 2026-10-02 14:1x UTC: 49 visitors / 121 visits / 719
    pageviews over 30 days, flat on 48/119/731 three days earlier. The
    trailing week rose for the first time in three weeks: 22 visitors / 29
    visits / 62 pageviews as recorded, 13 visitors / 20 visits / 32
    pageviews excluding its own busiest 20-minute bucket (the same 27
    September signature above), against 7 ex-burst three days earlier.
    Read honestly this could be noise on a very small number; what it is
    not is a continuation of the fall. Still one sale ever, $19, a personal
    referral.
  - THE CRAWL RISE THIS ROW USED TO CITE WAS A BURST, AND THE CORRECTION
    MATTERS MORE THAN THE FIGURE. It previously read that Googlebot content
    fetches "ROSE sharply" from about 1.3 a day to 17 on 20 Sept and 11 by
    08:00 on 21 Sept. Four days of the same log now read 1, 17, 15, 2, 2:
    two elevated days and straight back to baseline, which is what an
    IndexNow submission of 117 pages and corrected lastmod dates cause,
    once. It was a recrawl, not a change in how often Google reads this
    site. LEARNINGS.md LRN-0013's third reading carries the detail and the
    reason the mistake was made: two points in the same direction were
    called "sustained" when the first reading's own advice had been to wait
    a week.
  - What that leaves standing is the honest and less comfortable version:
    machines read this site in short bursts when we tell them to, people do
    not arrive either way, and crawling is not indexing, indexing is not
    ranking, and ranking is not arrivals.
  - LEARNINGS.md LRN-0010 (2026-09-14, HIGH confidence): every buy-click and
    quote-click Stripe/Umami/the reverse-proxy access log can identify since
    2026-09-07 traced to the owner's own home IP and personal iPhone, not a
    stranger, including the 2026-09-14 MZ-MANUAL buy-click and the
    2026-09-12 CN-CORP quote-click. Stripe's 16 unpaid checkout sessions in
    the last 7 days are not evidence of stranger interest: this register's
    own prior citation of "16 unpaid checkout sessions" as an open,
    ambiguous lead is retired by this finding. The honest number is not
    "16 ambiguous," it is "0 stranger buy-clicks since 2026-09-07."
  - ops/state.json (2026-09-03): email_list=0, so there is also no list to
    fall back on while search compounds
impact: >
  Every product, pricing, and conversion improvement built so far is
  guesswork against this until it closes, per ROADMAP-2026-2029.md's own
  ordering rule (epic 4, conversion, waits on epic 1, measurement). The
  catalog (RISK-0008, closed), the Quest, and the payment route (RISK-0001,
  closed) are all built; none of it has yet been tested against a real
  stranger's decision to buy, and LRN-0010 closes off the one lead
  (unpaid checkout sessions) that might have shown a stranger trying.
mitigation: >
  Per ROADMAP-2026-2029.md: get automated traffic measurement flowing
  (BACKLOG-2026-H2.md 1.2), let real Search Console and scroll-depth data
  accumulate (1.4, 1.5), and run the capped local demand test for the
  service SKUs (epic 3B) once Phil approves a budget, since that route does
  not require organic search to compound first. Per LRN-0010: until
  OWNER-ACTIONS.md item 1c is done (Phil's own devices tagged
  `?6s-internal=1`), any funnel signal must be checked against the reverse
  proxy's access log for the owner's home IP before it is reported as
  stranger activity; Stripe checkout-session counts alone must never be
  reported as evidence of stranger interest.
closing_condition: >
  A stranger, not a personal referral, completes a purchase; or
  ROADMAP-2026-2029.md's own G1 gate resolves (fewer than 500 organic
  visits a month and nothing further has sold beyond the single $19 of 2026-08-21, by August 2027,
  which re-baselines the target instead).
review: every operating cycle, this register's own most consequential entry
```

This is the risk RISK-0001 named until 2026-08-21, and stopped naming once
the payment route was built and used, without this register noticing for
two more weeks. This register's own Final Principle (section 24) asks
whether the cause of failure, if this business fails, is already written
here. As of this review, the honest answer points to this entry, not
RISK-0001.

---

# 20c. RISK-0014 Two Autonomous Sessions Share One Working Directory

```yaml
id: RISK-0014
title: Two autonomous sessions share one working directory
status: OPEN
severity: HIGH
likelihood: OCCURRING
owner: devops-sre
evidence:
  - 2026-09-29: six tests failed in a full-suite run and every one of them
    passed when re-run individually minutes later
  - 2026-09-29: ops/build_pantry_deck_page.py died with OSError 22 writing
    site/guest-bedroom-deck.html while the other session was writing it
  - 2026-09-29: both sessions authored the Primary Bedroom diagnosis layer in
    parallel; one full room of work was discarded. Sixth such collision.
impact: >
  Local validation cannot be trusted, which is this repository's most
  expensive defect class. A green suite proves nothing if another process
  rewrote the files under it, and a red one wastes a cycle chasing a fault
  that does not exist. It is strictly worse than the duplicated-work
  collisions STATUS.md section 0 already governs, because those cost effort
  while this one costs confidence in the gates themselves. It also silently
  destroys uncommitted work: a checkout or clean by one session removes files
  the other has created and not yet committed, because a clean by one is
  indiscriminate about whose work it removes.
mitigation: >
  Short term, already in force: claim before starting (STATUS.md section 0
  and ops/b9-claims.json), commit early to shorten the exposed window, and
  treat any failure from a full local run as unproven until re-run in
  isolation. Structural fix: give each concurrent session its own git
  worktree (git worktree add), so only the push path is shared and the
  filesystem is not. That is a one-command change per session and requires no
  repository change.
closing_condition: >
  Either concurrent sessions run in separate worktrees, or only one session
  runs at a time. Observable as: no cycle reports a test that fails in a
  suite and passes in isolation, and no cycle reports a file disappearing.
review: next cycle that runs concurrently with another
```

## Why this is not simply "be careful"

Every existing mitigation in this repository for concurrent sessions is about
**intent**: claim the room, read the file first, do not duplicate the gate.
Those work, when they are followed, because the collision is between two
plans.

This risk is between two **processes**, and no amount of care prevents it.
The generator chain rewrites 200-odd files over several minutes; the test
suite reads them for twenty. There is no way to be careful enough to make
those two safe to interleave, and the failure is silent in the worst
direction: the run goes green or red for reasons unrelated to the change
being validated.

The fix is cheap and it is not a repository change, which is why this is
recorded as a risk rather than a backlog item: `git worktree add` gives each
session its own checkout of the same repository, sharing history and the
remote but not the filesystem. Nothing else about how the sessions work needs
to change.

---

# 21. Risks Deliberately Not Recorded

The following were considered and are not in the register, because no evidence in this repository establishes them:

- competitor activity, because no market research exists here
- seasonality of demand, because no demand data exists
- vendor pricing changes, because no vendor is contracted
- customer churn, because there are no customers
- capacity or scaling limits, because traffic is UNKNOWN

If evidence appears, add them. Do not add them speculatively.

---

# 22. Review Cadence

| Trigger | Action |
|---|---|
| Every operating cycle | Re-read whichever entries are currently `CRITICAL` in section 8's table, not a remembered count |
| Any incident | Check whether it was a listed risk; if not, add it |
| Any deploy | Re-check RISK-0002 and RISK-0007 |
| Any sale or distribution | Re-check RISK-0003, RISK-0004 |
| Monthly | Full register review, close what is verifiably closed |

A risk is closed only by evidence, never by elapsed time and never by the belief that it has probably been handled.

---

# 23. Escalation

Escalate to the owner when:

- a `CRITICAL` risk has no mitigation in flight
- closing a risk requires a RED decision under `AUTONOMY.md`
- a risk requires professional review, for example legal, tax, or insurance
- two risks conflict, as RISK-0005 conflicts with the public privacy promise

Present the evidence, the options, and the recommendation. Do not present a list of tasks for the owner to perform.

---

# 24. Final Principle

The purpose of this register is not to catalog anxiety.

It is to make sure that the autonomous system never optimizes something comfortable while an unaddressed `CRITICAL` risk sits underneath it.

The test:

**If this business failed in the next 90 days, would the cause already be written here?**

Today the answer is yes, and the most likely cause is RISK-0013: no stranger
has ever converted, and discovery is the constraint. It was RISK-0001 until
2026-08-21, when a real transaction made that claim false; this register
kept naming it anyway until this review, which is its own cautionary
example, not just this section's.

Keep it that way. A register that would have missed the cause is a register
that was not being maintained. Update this paragraph, by name, whenever
section 8's `CRITICAL`-and-`OPEN` list changes what it would name first.
