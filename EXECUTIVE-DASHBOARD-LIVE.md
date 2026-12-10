# 6S Success: Live Executive Dashboard

> Generated 2026-12-10 15:47 by `ops/dashboard.py`. Every figure is measured, not typed.
> Do not hand-edit. Re-run the script instead.

## The 60-second read

| | |
|---|---|
| **Overall** | **YELLOW** Could not reach GitHub, so issue counts are UNKNOWN, not zero. |
| **Revenue this month** | **$0 of $20,000 target (0.0%), carried forward from 2026-12-10 15:23 because this run could not reach Stripe** |
| | `............................` |
| **Paying customers** | 0 |
| **Email list** | 0 |
| **Can the site take money?** | repository says yes (129 of 130 catalog items), **unconfirmed on the live site**: no Stripe credential in this environment to check the links a visitor actually hits |

### The one constraint

The site can take money for 129 of 130 catalog items, each a live Stripe Payment Link or a real free download. Still not buyable: Corporate Lean 6S. All 241 forms still hand off to email by hand instead of capturing a list. Whether 6s-success.com reaches the site could not be checked from this run's network, so treat public reachability as unverified, not confirmed. The widened catalog has not moved revenue because almost nobody is arriving at the site yet. Discovery, not what can be bought, is the constraint now.

---

## Where the work stands

| Stream | State |
|---|---|
| Traffic | 1048 pageviews from 97 visitors across 247 visits, 2026-08-20 to 2026-10-03. **441 of those pageviews came from 2 automated session(s)**, leaving 607 from 95 visitors. The remainder is not the same as strangers: it still includes Phil and any check run from a real browser. (carried forward from 2026-10-03 21:13; this run could not measure it fresh: **not measured** (no ssh key at /root/.ssh/6s_deploy, so the database was not reached). No number here means nobody looked, not that nobody came.) |
| Affiliate | T2 not fired: 1 of 60 outbound retailer click(s) in the last 90 days, from 1 visitor(s), internal and automated excluded. No application is authorised. (carried forward from 2026-10-03 21:13; this run could not measure it fresh: T2 NOT EVALUATED: analytics unreadable (no ssh key at /root/.ssh/6s_deploy, so the database was not reached). This is not a reading of zero.) |
| Open issues | **UNKNOWN** (GitHub unreachable at generation time) |
| Closed to date | UNKNOWN |
| Commits (7 days) | 1323 of 18144 total |
| Working tree | uncommitted or unpushed work |
| Last commit | `fb9af780b` Hourly check-in record |

## Product readiness

| Product | Measured state |
|---|---|
| Website | 245 pages, 0 dead links, 4/4 legal pages, 241 disconnected forms |
| Book | 50/50 chapters, 50/50 carry the safety notice, 13 have no photographs, front matter drafted |
| Book, sellable? | YES EPUB built 0.81 MB, cover yes, 0 unfilled front-matter fields |
| Micro zones | 20 rooms, 114 zones (the spine every product shares) |
| Card decks | 0/20 rooms, 114/114 zones covered (card art lives outside the repo) |
| Entryway deck | print PDF already built and shipped (72 cards); local render cache empty here, so 0 is not a regression |
| Zone imagery | 114/114 zone pages carry a reviewed picture (live) |
| Canon defects | 0 live uses of the rejected term "Set in Order" |
| Social corpus | ~4,939 ready-to-publish units, unused |
| Video | 0/114 episodes shot |
| Zone reset videos | 114/114 short zone-reset videos, rendered, not posted anywhere yet (carried forward from 2026-10-03 21:13: build/video/*.mp4 is no longer tracked in git, so this could not be measured here) |
| Zone reset videos, photo-led | 2/114 eligible photo-led zone-reset videos, rendered, not posted anywhere yet (carried forward from 2026-10-03 21:13: build/video/*.mp4 is no longer tracked in git, so this could not be measured here) |
| Zone reset videos, 16:9 for YouTube | 114/114 horizontal zone-reset videos for YouTube, rendered, not posted anywhere yet (carried forward from 2026-10-03 21:13: build/video/*.mp4 is no longer tracked in git, so this could not be measured here) |
| Zone reset videos, narrated | 114/114 narrated zone-reset videos with real voice, rendered, not posted anywhere yet (carried forward from 2026-10-03 21:13: build/video/*.mp4 is no longer tracked in git, so this could not be measured here) |
| Social cards, Pinterest and Instagram | 114/114 zones, Pinterest and Instagram cards ready, not posted anywhere yet |
| YouTube upload text | 114/114 zones, title/description/tags written, not posted anywhere yet |
| YouTube thumbnails | 114/114 zones, YouTube thumbnail designed and ready |

## What needs you

- **Check your Claude Code usage limit or plan status** (2 min). **Resolved as a live incident 2026-10-09; unrecurred since, re-checked directly 2026-11-03 (`list_triggers`: all three Routines' last_run is SUCCEEDED or PENDING, none FAILED).** The autonomous PM and operator Routines went dark 2026-10-04 to 2026-10-09 on `USAGE_LIMIT_REACHED`; full investigation archived to `OWNER-ACTIONS-ARCHIVE.md`, account also in `STATUS.md` INCIDENT-002 and GitHub issue #40.
- **~~Add `VPS_DEPLOY_KEY` as a GitHub Actions secret~~ **DONE 2026-11-01 15:14Z, and the automatic deploy itself is now verified, repeatedly** (set from the owner-invoked CEO session on Phil's instruction, `gh secret list` confirms it; nothing left open on this item)** (2 min). Closed for good: `.github/workflows/deploy.yml` now fires automatically on every push that changes `site/**`, confirmed by at least five separate automatic deploys since.
- **Run the traffic read yourself and paste the output back** (2 min). **Added 2026-11-02, scheduled operator cycle.** Filed as GitHub issue #64, 2026-11-08: this row had sat here for six days without ever being tracked as an issue, the same gap the 2026-10-31 KDP/Etsy/accounts-layer sweep closed for the rows that live in `BACKLOG-2026-09-07.md` section 6's numbered table, because this one lives only here under a lettered sub-item that sweep never scanned.
- **~~Verify the site in Google Search Console~~, send the Pages/Performance reports** (2 min). **Corrected 2026-10-20, PM check-in: this row still described the original verification task as open, 6 days after the full `### 1a` section below it (line ~872) recorded Phil had done it.** Verification itself is done: Phil set up the Domain property via DNS TXT, confirmed live by `nslookup`, token recorded in `ops/site-verification.json`, `gate_site_verification_declared` now finds it.
- **Authorise YouTube uploads** (5 min). **Still open: authorisation itself has not happened.** CLEARED 2026-09-26 was the desync that once cast doubt on this row, fixed and re-verified, not the authorisation itself.
- **Paste the business description into Stripe** (2 min). The live account still has no product description; it is the first thing a buyer reads about us at checkout, and the account-level gap is visible today.
- **Add one line to the cloud environment's setup script** (2 min). **Two standing costs, same single fix, same refusal every time an unattended cycle tries it ("needs a person's live approval").** (1) Cold containers spend 20+ minutes installing `pymupdf` each time (confirmed 2026-10-15, 2026-10-20, 2026-11-09: a real, slow-but-working download, not a broken proxy).
- **UNKNOWN.** GitHub could not be reached when this was generated, so the
  decision queue could not be read. That is not the same as nothing being
  blocked. Re-run `python ops/dashboard.py` once GitHub responds.

## Open issues

| # | Title | Labels |
|---|---|---|
