# 6S Success Decision Register

> Durable decision memory for autonomous business, product, growth, commerce, architecture, GitHub, Hostinger VPS, Docker, data, security, and operating decisions.

## 1. Purpose

`DECISIONS.md` prevents Claude Code and specialist agents from repeatedly reopening settled questions, silently reversing strategy, or losing the reasoning behind important choices.

It records:

- what was decided
- why it was decided
- what evidence supported it
- who had authority
- what alternatives were considered
- what constraints apply
- when the decision should be revisited
- what would invalidate it

Read with:

- `CLAUDE.md`
- `AUTONOMY.md`
- `STATUS.md`
- `BUSINESS.md`
- `STRATEGY.md`
- `METRICS.md`
- `DATA-SOURCES.md`
- `DASHBOARD.md`
- `BACKLOG.md`
- `EXPERIMENTS.md`

---

# 2. Core Rule

**Durable decisions must be explicit.**

Do not allow important decisions to exist only in:

- chat history
- agent memory
- commit messages
- Slack/email
- code comments
- dashboard state
- undocumented production configuration

If a future agent needs to know the choice and rationale, record it here.

---

# 3. What Belongs Here

Record decisions that materially affect:

- business model
- strategic sequencing
- product architecture
- customer experience
- pricing policy
- commerce
- content strategy
- SEO/AEO architecture
- data definitions
- source authority
- experimentation policy
- autonomy boundaries
- GitHub/release strategy
- VPS/Docker architecture
- backup/recovery
- security
- privacy
- major vendor selection
- significant recurring cost
- expansion gates

Do not record every routine implementation choice.

---

# 4. Decision ID

Use:

`DEC-0001`

`DEC-0002`

Never recycle IDs.

Reference decision IDs from:

- backlog items
- experiments
- PRs
- architecture docs
- runbooks
- learnings
- status updates

---

# 5. Decision Status

Use:

- `PROPOSED`
- `APPROVED`
- `ACTIVE`
- `SUPERSEDED`
- `REVERSED`
- `EXPIRED`
- `REJECTED`

Most settled decisions should be `ACTIVE`.

---

# 6. Decision Record Template

```yaml
id: DEC-0001
title: Short decision title
status: ACTIVE
date: YYYY-MM-DD
decision_owner: owner
proposed_by: 6s-ceo
authority_class: GREEN|YELLOW|RED
approval_reference: null

context: >
  What problem, uncertainty, or choice required a decision?

decision: >
  What exactly was decided?

rationale:
  - ...

evidence:
  - source: ...
    observation: ...

alternatives:
  - option: ...
    reason_not_selected: ...

consequences:
  positive:
    - ...
  negative:
    - ...

constraints:
  - ...

related:
  backlog: []
  experiments: []
  github: []
  documents: []

review:
  trigger: ...
  date: null

supersedes: null
superseded_by: null
```

Use `UNKNOWN` when facts are not yet verified.

---

# 7. Decision Authority

Every decision must respect `AUTONOMY.md`.

## GREEN

Claude may decide autonomously.

## YELLOW

Claude may decide within defined constraints.

## RED

Explicit owner approval is required.

Do not convert a RED decision into GREEN by calling it an experiment.

---

# 8. Owner Decisions

Owner decisions have highest authority within legal, safety, security, and platform constraints.

When the owner makes a durable choice:

1. record it
2. capture rationale if known
3. identify implications
4. update affected documents
5. prevent agents from silently reversing it

---

# 9. Agent Decisions

Agents may make durable decisions only within their delegated authority.

Examples:

`github-manager`
may choose a safe repository housekeeping method.

It may not independently change the company's business model.

`vps-docker-manager`
may select a safe diagnostic command.

It may not destroy persistent production data.

---

# 10. Decision vs Experiment

Use a decision when choosing a policy, direction, standard, or architecture.

Use an experiment when evidence is needed before choosing.

Preferred sequence:

**Uncertainty**
→ **Experiment**
→ **Evidence**
→ **Decision**
→ **Standard**

Do not prematurely turn hypotheses into permanent decisions.

---

# 11. Decision vs Learning

A decision says:

**We will do X.**

A learning says:

**Evidence indicates Y.**

A decision may rely on one or more learnings.

Keep them separate.

---

# 12. Decision vs Status

`STATUS.md` says what is true now.

`DECISIONS.md` says why important choices were made.

Do not use status as durable decision memory.

---

# 13. Decision vs Backlog

A decision can create work.

Example:

Decision:
Use immutable image digests for production release identity.

Backlog:
Implement digest capture and dashboard reconciliation.

Do not put implementation checklists into the decision record unless needed for context.

---

# 14. Decision vs Code

Code is evidence that a choice was implemented.

Code is not sufficient documentation of why the choice exists.

---

# 15. Reopening a Decision

Do not reopen an ACTIVE decision simply because a new agent prefers another approach.

Reopen only when:

- new evidence materially changes assumptions
- customer behavior contradicts rationale
- economics change
- vendor/tool capability changes
- security/reliability requirements change
- strategic phase changes
- owner requests reconsideration
- review trigger occurs

---

# 16. Reversal

Never silently edit history to make it look like the old decision never existed.

Create a new decision:

`DEC-00XX`

Then mark old decision:

`SUPERSEDED` or `REVERSED`

and link both.

---

# 17. Decision Review

Not every decision needs a calendar review.

Prefer event-based triggers.

Examples:

- Entryway validation achieved
- monthly revenue exceeds threshold
- traffic exceeds architecture capacity
- vendor cost exceeds threshold
- first physical product launches
- security architecture changes
- first 10,000 active users

---

# 18. Decision Quality

A good decision record is:

- concise
- specific
- evidence-aware
- reversible where possible
- explicit about tradeoffs
- clear about authority

Avoid writing essays merely to appear rigorous.

---

# 19. Reversible vs Irreversible

Classify mentally using:

## Two-Way Door

Easy to reverse.

Move quickly within authority.

## One-Way Door

Difficult, expensive, risky, or impossible to reverse.

Require stronger evidence and appropriate approval.

Examples of one-way or high-cost choices:

- destructive data deletion
- domain transfer
- major customer-data migration
- irreversible pricing commitments
- large vendor contract
- public promise with material liability

---

# 20. Default Bias

For uncertain architecture/product choices, prefer:

- reversible
- incremental
- observable
- low recurring cost
- standards-based
- exportable
- minimally coupled

This preserves future options.

---

# 21. Strategic Decision Register

The following decisions capture the current operating direction.

They should be verified against existing project files when installed.

---

## DEC-0001: Entryway Is the Initial Product Proving Ground

**Status:** ACTIVE  
**Decision Owner:** Owner  
**Authority:** RED / strategic owner decision

### Decision

Entryway will serve as the first complete room-level proving ground for the 6S Success system before broad whole-home expansion.

### Rationale

Entryway provides:

- clear micro-zones
- frequent household interaction
- visible friction
- short quests
- organization opportunities
- safety opportunities
- product opportunities
- multiplayer potential
- natural before/after outcomes

### Consequence

Other rooms may be researched, but major expansion should not displace Entryway validation.

### Review Trigger

Entryway phase exit criteria in `STRATEGY.md` are achieved or owner changes strategy.

---

## DEC-0002: Customer Desired Function Precedes Prescriptive Organization

**Status:** ACTIVE  
**Decision Owner:** Owner  
**Authority:** RED / product philosophy

### Decision

6S Success should determine what the person or household wants an area to accomplish before prescribing how it should be organized.

### Model

**Values / Desired Outcome**
→ **Desired Function**
→ **Micro-Zone**
→ **Friction**
→ **Root Cause**
→ **Quest / Improvement**
→ **Standard**
→ **Sustainment**

### Rationale

The same physical space can serve different households differently.

The system should optimize for the user's desired function rather than impose a universal "organized" appearance.

---

## DEC-0003: Root Cause Before Product Recommendation

**Status:** ACTIVE  
**Decision Owner:** Owner  
**Authority:** RED / customer trust

### Decision

Product recommendations should follow an understood need/root cause whenever practical.

### Rationale

6S Success should not become a generic affiliate/product catalog.

Products should remove specific friction or enable a desired function.

### Consequence

Recommendation architecture should connect products to:

- room
- micro-zone
- desired function
- root cause
- quest

---

## DEC-0004: Customer Outcome Outranks Engagement

**Status:** ACTIVE  
**Decision Owner:** Owner

### Decision

The system will prioritize meaningful household improvement over maximizing clicks, time-on-site, card draws, streaks, or other engagement metrics.

### Candidate North Star

**Sustained Micro-Zone Improvements**

when measurement is mature enough.

### Guardrail

Gamification should support useful completion, not addictive usage for its own sake.

---

## DEC-0005: Quests Support 15 to 90 Minute Improvement Events

**Status:** ACTIVE  
**Decision Owner:** Owner

### Decision

The card/quest system should support configurable improvement events approximately 15 to 90 minutes in duration.

### Experience

Cards may be:

- selected
- assigned
- voluntarily claimed
- configured
- randomized

and should support 1-10 players where appropriate.

---

## DEC-0006: Room Decks Include Desired-Function Discovery

**Status:** ACTIVE  
**Decision Owner:** Owner

### Decision

Room decks should include a mechanism for discovering and aligning on the room's desired primary function and micro-zone outcomes.

### Rationale

The deck should not begin with cleaning/organizing tasks before participants understand what the area is supposed to accomplish.

---

## DEC-0007: Entryway Deck Is Both Product and Learning Instrument

**Status:** ACTIVE  
**Decision Owner:** Owner

### Decision

The Entryway deck is not only content to sell.

It is also a structured mechanism for learning:

- desired functions
- common friction
- root causes
- quest preferences
- completion patterns
- multiplayer behavior
- product needs
- sustainment

### Constraint

Customer privacy and consent must be respected.

---

# 22. Business Decisions

---

## DEC-0008: $20K Monthly Revenue Is a Strategic Target, Not a Metric Result

**Status:** ACTIVE  
**Decision Owner:** Owner

### Decision

$20,000+ monthly revenue is a strategic business target.

It must always be displayed as `TARGET`, not `ACTUAL` or `FORECAST`.

### Consequence

Claude should decompose the target into actionable drivers:

**Qualified Traffic**
× **Conversion**
× **AOV**
× **Repeat Contribution**

while preserving margin and customer outcomes.

---

## DEC-0009: Revenue Growth Must Be Sustainable

**Status:** ACTIVE  
**Decision Owner:** Owner

### Decision

Claude should optimize for sustainable economic value, not gross revenue alone.

### Relevant Measures

When available:

- net revenue
- refunds
- COGS
- gross margin
- contribution margin
- repeat purchase
- customer outcome

### Consequence

A revenue increase that materially damages margin, trust, or customer outcomes is not automatically successful.

---

## DEC-0010: Free Content Should Lead Naturally to Useful Paid Value

**Status:** ACTIVE  
**Decision Owner:** Owner

### Decision

Free content should create genuine standalone value while exposing situations where a paid product, deck, kit, service, or tool provides meaningful additional value.

### Constraint

Do not intentionally make free guidance incomplete or frustrating solely to force purchase.

---

# 23. Autonomous Operating Decisions

---

## DEC-0011: Maximum Three Major Active Workstreams

**Status:** ACTIVE  
**Decision Owner:** Autonomous Operating System

### Decision

Default WIP limit is three major active workstreams.

### Current Initial Workstreams

1. Autonomous operating/data foundation
2. GitHub-to-production control plane
3. Entryway customer/monetization loop

### Review Trigger

Evidence shows WIP limit materially constrains or fails to constrain effective delivery.

---

## DEC-0012: Unknown Data Must Remain UNKNOWN

**Status:** ACTIVE  
**Decision Owner:** Autonomous Operating System

### Decision

If a current value lacks a verified source, report:

`UNKNOWN`

Do not substitute:

- zero
- estimate
- stale value
- assumed value

without explicit labeling.

### Rationale

Autonomous operation requires trustworthy reality.

---

## DEC-0013: Live Authoritative Systems Override Stale Markdown

**Status:** ACTIVE  
**Decision Owner:** Autonomous Operating System

### Decision

When live verified system state conflicts with stale operational documentation, the authoritative live source wins.

Then update the documentation.

### Constraint

Do not treat every live system as authoritative for every question.

Follow `DATA-SOURCES.md`.

---

## DEC-0014: Dashboard Is a Decision Interface

**Status:** ACTIVE  
**Decision Owner:** Autonomous Operating System

### Decision

The executive dashboard will prioritize:

- customer outcomes
- business performance
- current constraint
- autonomous actions
- experiment outcomes
- production health
- owner decisions

over vanity charts.

---

## DEC-0015: Claude Must Measure Material Changes

**Status:** ACTIVE  
**Decision Owner:** Autonomous Operating System

### Decision

For material changes, Claude should record:

**Why**
→ **Expected Outcome**
→ **Implementation**
→ **Verification**
→ **Measured Result**
→ **Keep / Iterate / Revert**

### Rationale

Autonomous coding must become autonomous continuous improvement.

---

# 24. Experimentation Decisions

---

## DEC-0016: Changes Are Not Automatically Improvements

**Status:** ACTIVE  
**Decision Owner:** Autonomous Operating System

### Decision

Claude may say a change was implemented after deployment.

Claude may call it an improvement only when evidence supports improved outcomes.

---

## DEC-0017: One Primary Metric Per Experiment by Default

**Status:** ACTIVE  
**Decision Owner:** Autonomous Operating System

### Decision

Each material experiment should preselect one primary metric unless design requirements clearly justify otherwise.

### Rationale

Prevents metric shopping.

---

## DEC-0018: Failed and Inconclusive Experiments Are Preserved

**Status:** ACTIVE  
**Decision Owner:** Autonomous Operating System

### Decision

Experiment history will retain:

- supported
- unsupported
- mixed
- inconclusive
- invalid

results.

### Rationale

Negative knowledge prevents repeated waste.

---

# 25. GitHub Decisions

These decisions define desired operating principles. Actual repository implementation must first be verified.

---

## DEC-0019: GitHub Is Source-Control Truth, Not Automatic Production Truth

**Status:** ACTIVE  
**Decision Owner:** github-manager / devops-sre

### Decision

GitHub is authoritative for repository history and CI definitions.

It does not automatically prove what code is running on Hostinger.

### Requirement

Production lineage should verify:

**Commit**
→ **Build**
→ **Image**
→ **Deployment**
→ **Running Container**

---

## DEC-0020: Production Releases Should Be Traceable to Immutable Identity

**Status:** ACTIVE  
**Decision Owner:** devops-sre

### Decision

Production should be traceable to an immutable release identity such as commit SHA and image digest.

### Constraint

Do not rely solely on mutable tags such as `latest`.

### Implementation

Must be adapted to the actual verified deployment architecture.

---

## DEC-0021: Repository Changes Should Preserve Rollback

**Status:** ACTIVE  
**Decision Owner:** github-manager

### Decision

Material production changes should be structured so prior known-good state can be restored where practical.

---

# 26. Hostinger VPS / Docker Decisions

---

## DEC-0022: Initial VPS Discovery Is Read-Only

**Status:** ACTIVE  
**Decision Owner:** vps-docker-manager

### Decision

Initial Hostinger VPS/Docker discovery should not modify unknown production resources.

### Rationale

The first objective is to establish reality safely.

---

## DEC-0023: Unknown Persistent Volumes Are Preserved

**Status:** ACTIVE  
**Decision Owner:** vps-docker-manager

### Decision

Unknown Docker volumes or persistent assets must not be deleted until ownership, necessity, backup, and recovery implications are understood.

---

## DEC-0024: Runtime Must Be Reconciled With Declared Configuration

**Status:** ACTIVE  
**Decision Owner:** vps-docker-manager

### Decision

Compare:

- Git configuration
- Compose/deployment declaration
- Docker runtime
- production behavior

Surface unexplained drift.

---

## DEC-0025: Backup Success Requires More Than a Scheduled Job

**Status:** ACTIVE  
**Decision Owner:** devops-sre

### Decision

Backup confidence progresses through evidence levels:

0. assumed
1. job exists
2. job reports success
3. artifact verified
4. restore validated

Critical persistent data should target Level 4.

---

# 27. Data Decisions

---

## DEC-0026: Transaction Systems Outrank Client Analytics for Financial Truth

**Status:** ACTIVE  
**Decision Owner:** analytics-intelligence / commerce-manager

### Decision

Client analytics purchase events are not the authoritative financial source.

Use reconciled commerce/payment data according to `DATA-SOURCES.md`.

---

## DEC-0027: Database and Analytics Serve Different Truths

**Status:** ACTIVE  
**Decision Owner:** analytics-intelligence

### Decision

Transactional databases describe persisted state.

Analytics describes observed behavior.

Disagreement should trigger investigation rather than silent replacement.

---

## DEC-0028: Test Data Must Be Distinguishable

**Status:** ACTIVE  
**Decision Owner:** analytics-intelligence

### Decision

Internal/test traffic, transactions, and events must be identifiable and excluded from executive business metrics where appropriate.

---

# 28. SEO / AEO Decisions

---

## DEC-0029: SEO Prioritization Must Connect to Customer Intent

**Status:** ACTIVE  
**Decision Owner:** seo-aeo

### Decision

SEO work should prioritize opportunities using:

- search evidence
- customer intent
- room/micro-zone relevance
- useful next action
- downstream activation/value

not keyword volume alone.

---

## DEC-0030: No Fabricated AEO Score

**Status:** ACTIVE  
**Decision Owner:** seo-aeo

### Decision

Do not create a universal proprietary "AEO score" and present it as objective truth.

Use observable evidence and clearly labeled heuristics.

---

## DEC-0031: Content Volume Is Not the Goal

**Status:** ACTIVE  
**Decision Owner:** content-strategy

### Decision

Claude should not mass-publish pages simply to increase indexed page count.

Prefer:

- useful
- differentiated
- intent-aligned
- internally coherent
- outcome-oriented

content.

---

# 29. Commerce Decisions

---

## DEC-0032: Recommendations Must Be Useful, Not Merely Profitable

**Status:** ACTIVE  
**Decision Owner:** commerce-manager

### Decision

Product recommendation ranking should consider expected customer usefulness and diagnosed need, not only margin or commission.

---

## DEC-0033: Bundles Must Solve Coherent Problems

**Status:** ACTIVE  
**Decision Owner:** commerce-manager

### Decision

Bundles should combine products that jointly solve a customer problem.

Do not bundle unrelated items solely to inflate AOV.

---

## DEC-0034: Avoid Dark Patterns

**Status:** ACTIVE  
**Decision Owner:** Owner / commerce-manager

### Decision

6S Success will not use deceptive conversion tactics such as:

- fake scarcity
- hidden charges
- misleading countdowns
- confusing cancellation
- false testimonials
- disguised recurring billing

Customer trust is a business asset.

---

# 30. Product Architecture Decisions

---

## DEC-0035: Stable IDs for Core Business Entities

**Status:** ACTIVE  
**Decision Owner:** product/data architecture

### Decision

Use stable IDs for reusable entities such as:

- room
- micro-zone
- desired function
- root cause
- quest
- card
- product
- experiment

Display names should not serve as primary identity.

---

## DEC-0036: Room and Micro-Zone Taxonomy Is Foundational

**Status:** ACTIVE  
**Decision Owner:** product-manager

### Decision

The system should use a reusable whole-home room/micro-zone taxonomy so:

- cards
- quests
- content
- products
- inventory
- analytics
- services

can connect to the same conceptual model.

---

## DEC-0037: Physical and Digital Decks Share a Common Content Model

**Status:** ACTIVE  
**Decision Owner:** product-manager

### Decision

Where practical, physical cards and digital cards should derive from a shared canonical card/quest model rather than becoming independent products with conflicting content.

---

# 31. Decision Proposal Process

When an agent identifies a durable choice:

1. search existing decisions
2. determine whether a decision already exists
3. gather evidence
4. classify authority
5. document alternatives
6. recommend an option
7. obtain approval if required
8. record decision
9. update affected systems/docs
10. create implementation backlog items

---

# 32. Owner Approval Request Format

For RED decisions:

## Decision Needed

One sentence.

## Recommendation

One option.

## Why

Evidence and rationale.

## Alternatives

Maximum useful alternatives.

## Risk

What could go wrong.

## Cost

If applicable.

## Reversibility

Easy / Moderate / Difficult.

## Impact of Delay

What happens if no decision is made.

Avoid long approval essays unless complexity requires them.

---

# 33. Architectural Decision Format

For technical architecture:

Include:

- problem
- constraints
- selected architecture
- alternatives
- operational impact
- security impact
- cost
- migration
- rollback
- review trigger

Avoid choosing technology because it is fashionable.

---

# 34. Vendor Decision Format

Before adding a significant vendor:

Record:

- problem being solved
- existing alternatives
- monthly/annual cost
- lock-in
- exportability
- security/privacy
- operational dependency
- exit plan

Follow spending authority.

---

# 35. Pricing Decision Format

For durable pricing choices:

Record:

- product
- customer value
- price
- evidence
- cost/margin
- competitive context if used
- experiment evidence
- review trigger

Pricing tests belong in `EXPERIMENTS.md`.

The adopted pricing policy belongs here.

---

# 36. Decision Conflict

If two ACTIVE decisions conflict:

1. stop affected autonomous work if material
2. identify conflict
3. determine newer/more specific authority
4. request owner resolution if necessary
5. supersede one explicitly

Do not silently choose whichever decision an agent prefers.

---

# 37. Decision Precedence

General precedence:

1. law/safety/security requirements
2. explicit current owner decision
3. `AUTONOMY.md`
4. active strategic decision
5. active architectural/operating decision
6. specialist-agent preference
7. implementation convenience

---

# 38. Decision Freshness

A decision does not become invalid merely because it is old.

Age is a reason to inspect assumptions, not automatically reverse it.

Use review triggers.

---

# 39. Decision Evidence Updates

New evidence may be appended to an ACTIVE decision without changing its meaning.

If the decision itself changes, create a new decision record.

---

# 40. Decision Metrics

Do not optimize for number of decisions made.

A healthy autonomous system should make many routine decisions without permanent documentation and preserve only those that matter.

---

# 41. Decision Dashboard

Dashboard should surface only:

- pending owner decisions
- recently changed major decisions
- decisions affecting current work

Do not make the executive dashboard a decision archive.

---

# 42. Initial Pending Decisions

At creation of this file, do not invent pending owner decisions.

Agents should populate this section only when a real unresolved RED decision exists.

Current:

`NONE VERIFIED`

---

# 43. Decision Index

Maintain a compact index as the file grows.

| ID | Decision | Status | Domain |
|---|---|---|---|
| DEC-0001 | Entryway is initial proving ground | ACTIVE | Strategy |
| DEC-0002 | Desired function precedes prescription | ACTIVE | Product |
| DEC-0003 | Root cause before product recommendation | ACTIVE | Product |
| DEC-0004 | Customer outcome outranks engagement | ACTIVE | Strategy |
| DEC-0005 | Quests support 15-90 minute events | ACTIVE | Product |
| DEC-0006 | Room decks include desired-function discovery | ACTIVE | Product |
| DEC-0007 | Entryway deck is product and learning instrument | ACTIVE | Product |
| DEC-0008 | $20K/month is a target | ACTIVE | Business |
| DEC-0009 | Revenue growth must be sustainable | ACTIVE | Business |
| DEC-0010 | Free content leads to useful paid value | ACTIVE | Business |
| DEC-0011 | Maximum three major workstreams | ACTIVE | Operations |
| DEC-0012 | Unknown data remains UNKNOWN | ACTIVE | Data |
| DEC-0013 | Authoritative live systems override stale docs | ACTIVE | Data |
| DEC-0014 | Dashboard is a decision interface | ACTIVE | Operations |
| DEC-0015 | Material changes must be measured | ACTIVE | Operations |
| DEC-0016 | Changes are not automatically improvements | ACTIVE | Experiments |
| DEC-0017 | One primary metric by default | ACTIVE | Experiments |
| DEC-0018 | Preserve negative/inconclusive experiments | ACTIVE | Experiments |
| DEC-0019 | GitHub is not automatic production truth | ACTIVE | GitHub |
| DEC-0020 | Releases use immutable identity | ACTIVE | DevOps |
| DEC-0021 | Preserve rollback | ACTIVE | GitHub |
| DEC-0022 | Initial VPS discovery is read-only | ACTIVE | VPS |
| DEC-0023 | Preserve unknown persistent volumes | ACTIVE | Docker |
| DEC-0024 | Reconcile runtime with declared config | ACTIVE | Docker |
| DEC-0025 | Backups require verification | ACTIVE | Reliability |
| DEC-0026 | Transaction systems outrank analytics for finance | ACTIVE | Data |
| DEC-0027 | Database and analytics serve different truths | ACTIVE | Data |
| DEC-0028 | Test data must be distinguishable | ACTIVE | Data |
| DEC-0029 | SEO connects to customer intent | ACTIVE | SEO |
| DEC-0030 | No fabricated AEO score | ACTIVE | AEO |
| DEC-0031 | Content volume is not the goal | ACTIVE | Content |
| DEC-0032 | Recommendations prioritize usefulness | ACTIVE | Commerce |
| DEC-0033 | Bundles solve coherent problems | ACTIVE | Commerce |
| DEC-0034 | Avoid dark patterns | ACTIVE | Commerce |
| DEC-0035 | Stable IDs for core entities | ACTIVE | Architecture |
| DEC-0036 | Room/micro-zone taxonomy is foundational | ACTIVE | Product |
| DEC-0037 | Physical/digital decks share content model | ACTIVE | Product |
| D-001 | Standards Pack ships free, not at $12 | ACTIVE | Commerce |
| D-002 | EXECUTIVE-DASHBOARD.md at root is canonical, ALT discarded | ACTIVE | Operations |
| D-003 | The 90 Entryway deck images are the deck, not a rejected asset | ACTIVE | Product |
| D-014 | Safety is the fourth S, not the sixth | ACTIVE | Content |
| D-015 | Checkout recovery is possible; building it waits on 2.1 | DEFERRED | Commerce |
| D-016 | The $9 room pack is the entry offer, sold on the room page | ACTIVE | Commerce |
| D-017 | The service is the product; the free quest is the funnel top | ACTIVE | Strategy |
| D-018 | Corporate Lean 6S gets a page and an enquiry route, no price | ACTIVE | Commerce |
| D-019 | No new indexable page until the first Search Console read | ACTIVE | SEO |
| D-020 | Zone in-degree floor of 8 is the real D9 bar; median above 15 is aspirational | ACTIVE | SEO |
| D-021 | M6's 21-day read cannot be answered; the gate stays shut on a different reason | SUPERSEDED by D-026 | PRODUCT |
| D-026 | Complete diagnosis, capacity and variants room by room; lifts D-021's gate on owner direction | ACTIVE | PRODUCT |
| D-022 | Paid card-deck tiers stay held until a stranger buys something; BK-EB stays at $9.99 | ACTIVE | Commerce |
| D-023 | The 6 Area Bundles and 15 Situation Kits are retired; a kit returns behind a proven page | ACTIVE | Commerce |
| D-024 | The 7 Kitchen Micro Zone Packs and Kitchen Room Pack are retired, now the free Kitchen deck is downloadable | ACTIVE | Commerce |
| D-027 | Room-deck card counts stay corpus-honest; print-tier alignment waits for a real print order; B8 closed | ACTIVE | Product |
| D-028 | The MCP server has never run; corpus stays in sync and the image keeps building, but deploying and exposing it is the owner's call | ACTIVE | Infrastructure |
| D-029 | S1-S4 (the structured `sustain_detail` schema) are dropped, not deferred; the prose Sustain pass already covers the content gap and no distribution exists to protect with a stricter gate | ACTIVE | Product |
| D-030 | The two "dollar tree" keyword-gap queries stay uncovered; writing the brand name into page copy to chase them is declined | ACTIVE | Content |
| D-031 | Basement and attic demand is answered as two method guides, not two new corpus rooms | ACTIVE | Content |
| D-032 | Photos API built private-by-default and method-grounded; deploying it and choosing a vision provider are the owner's call | ACTIVE | Product |
| D-033 | Room maps are drawn by the site and numbered in the page's order, not the book's | ACTIVE | UX |
| D-034 | Issue #42 closed: cadence cannot be reduced by an autonomous session, so the one-step fix is handed to Phil instead of re-escalated again | ACTIVE | Operations |

D-004 to D-013 and D-025 were never assigned; no record exists under those
IDs anywhere in this repository. Not a gap to fill, just a numbering fact
worth stating so a future session does not go looking for missing decisions.

---

# 44. Maintenance Rule

Whenever a major decision is made:

- add decision record
- update index
- update related docs
- commit with decision ID where practical

Whenever superseded:

- preserve old record
- update status
- link replacement

---

# 45. Anti-Patterns

Never allow:

## Decision Amnesia

Reopening settled questions because a new agent lacks context.

## Silent Reversal

Changing strategy without recording it.

## Documentation Theater

Recording trivial decisions nobody needs.

## Evidence Theater

Listing weak evidence to make a preference appear objective.

## Authority Bypass

Making a RED decision through implementation first.

## Historical Rewriting

Deleting old decisions after strategy changes.

## Architecture Fashion

Changing stacks because a newer technology exists.

---

# 46. Decision Quality Test

Before recording a decision, ask:

**Will a competent future agent benefit from knowing that this choice was intentional and why?**

If yes, record it.

If no, it probably belongs in code, a task, or nowhere.

---

# 47. Final Principle

Autonomy requires memory.

Without durable decision memory, autonomous agents repeatedly reconsider the same questions, drift from strategy, reverse one another's work, and force the owner to explain the business again.

`DECISIONS.md` is the organization's institutional memory for intentional choices.

The system should be able to answer:

**What did we decide?**

**Why?**

**Based on what evidence?**

**Who had authority?**

**What would cause us to reconsider?**

Then Claude can move forward without repeatedly asking the owner to resolve the same questions.

## D-001 | 2026-08-22 | The Standards Pack ships free, not at $12

**Decision.** Build the Standards Pack and give it away, reversing a plan to
sell it at $12.

**Rationale.** It was scoped on the claim that `leave_behind` carried content in
no paid product. Measured before shipping, that is false: median overlap with
the passes already sold in the $19 Print Pack is 0.27 for the standards and 0.58
for the triggers, with 49 of 114 triggers near verbatim. Charging for it would
be selling a buyer their own purchase back in a smaller typeface.

**Evidence.** `ops/build_standards.py` prints the overlap on every build.
Measurement tier: verified product data, which is tier 2.

**Alternatives.** Sell at a lower price, which is the same problem smaller.
Bundle it into the Print Pack silently, which hides the best free artifact the
business has behind a paywall while traffic is the binding constraint. Kill it,
which throws away a genuinely different artifact: this one stays on the door
after the work ends, and everything else in the catalogue is carried in and put
down.

**Consequences.** No new revenue line. One more real reason to arrive, one more
indexable page, and a second free tier that demonstrates whole house scope
rather than one room. The Print Pack is the named next step on the page.

**Revisit when.** 200 downloads with under 1% onward conversion to the Print
Pack. Then change the offer block, not the price.

## D-002 | 2026-08-25 | EXECUTIVE-DASHBOARD.md at project root is canonical; the ALT version is discarded

**Decision.** Keep `EXECUTIVE-DASHBOARD.md` (project root) as the canonical
dashboard specification. Discard `_review/EXECUTIVE-DASHBOARD-ALT.md`. Closes
issue #8.

**Rationale.** Both files are aspirational design specs installed together on
2026-08-16 under the same name, neither a version of the other. The root file
is already the one every other control doc references by name
(`SYSTEM-REGISTRY.md`, `MISSION-CONTROL.md`, `AUTONOMOUS-OPERATING-LOOP.md`),
so keeping it avoids rewriting those references. ALT's content that looked
unique at install time (Revenue Mix, Revenue Definition, Customer Outcome
Definition, Qualified Visitor Definition, Conversion Definition, Experiment
Guardrails) is now redundant: `METRICS.md` already carries Funnel Conversion
Definitions and Experiment Guardrail Breach, and `CUSTOMER-JOURNEY.md`
already defines Qualified Visitor. Those canonical docs did not exist at
install time; they do now, and they are more current than ALT's copies.

**Evidence.** Direct read of both files' section headers (139 sections in
ALT, 109 in root, neither a subset of the other) and a grep for ALT's
signature terms against `METRICS.md`, `DATA-SOURCES.md`, `CUSTOMER-JOURNEY.md`,
confirming the overlap. Tier: direct inspection of repository content.

**Alternatives.** Merge both into one document: rejected, both are
aspirational templates far larger than the actual implemented dashboard
(`EXECUTIVE-DASHBOARD-LIVE.md`, generated by `ops/dashboard.py`), so merging
two unimplemented specs would produce a bigger unimplemented spec, not more
value. Keep both under distinct names: rejected, nothing in the live system
would ever read the second one, so it would just be a second thing to keep
in sync with nothing.

**Consequences.** One canonical dashboard spec at the root. `_review/`
keeps a note of the resolution in `INSTALL-NOTES.md` rather than the dead
file itself.

**Revisit when.** Never, unless a future session finds ALT contained
something genuinely load-bearing that this review missed; the file's
content remains readable in git history at any point before this commit.

## D-003 | 2026-08-27 | The 90 Entryway deck images are not a rejected asset; they are the deck

**Decision.** Reverse the 2026-08-26 finding in `BACKLOG-2026-H2.md` (3.3b)
that called the 90 Entryway card images "the wrong artefact... two panel
trading card mockups with game chrome baked in." The chrome is not a defect,
it is the product: the images are the front and back faces of a 90 card game
deck. They now ship at `deck-gallery.html`, split into individual faces by
`ops/split_deck_cards.py` and rendered by `ops/build_deck_gallery.py`.

**Rationale.** The earlier review read the sheets as failed editorial
photography (the same lens correctly applied to the 94 shop photos and the
864 book plates) and rejected them on that basis without asking what a card
deck's own source art is supposed to look like. Phil corrected it directly by
building and shipping the gallery himself. This is recorded so a future
cycle does not read the superseded language in an old log entry and either
repeat the same misreading or waste a cycle re-verifying a call Phil already
made and shipped.

**Evidence.** `75aa115` (Phil Kling, 2026-08-27), which builds and deploys
the working gallery from the same source files the prior review opened and
rejected. Tier: direct inspection of the shipped commit and its output.

**Alternatives.** Leave the old finding standing and let the shipped gallery
contradict it silently: rejected, that is exactly the stale-documentation
failure mode `STATUS.md` was rewritten to fix on 2026-08-24.

**Consequences.** `BACKLOG-2026-H2.md` 3.3b now carries a strikethrough and
correction pointing here instead of the original claim. 5.1 (how card decks
get sold) has new context: the full deck is now publicly viewable for free,
worth weighing when that decision is made, not blocking it.

**Revisit when.** Not expected to. If a future session finds a reason the
gallery itself should not have shipped (a licensing problem in the source
art, for instance), open a new decision rather than editing this one.

## D-014  Safety is the fourth S, not the sixth
**Date** 2026-08-28

**Decision.** Sort, Straighten, Shine, **Safety**, Standardize, Sustain. Safety
sits fourth and the order does not change.

**Evidence.** Phil's own original numbered curriculum, written in 2009 and on
disk at `Desktop/Process Kaizen/Process Kaizen/Work Folder/6S/`, numbers the
steps unambiguously: 1.xx Sort, 2.xx Straighten, 3.xx Shine, **4.01 Assess the
Target Area for Hazards, 4.02 Eliminate all Hazards, 4.03 Improve Overall
Safety**, 5.xx Standardize, 6.xx Sustain. This is the strongest possible source:
the author of the brand, teaching it, seventeen years ago.

**The conflict, named so it is not rediscovered.** `Documents/6S-Success-
Trainer.txt` presents Safety as an appended sixth S, via the 5S to 5S+1 to 6S
history. That framing is correct about where the sixth S came from historically
and wrong about where this brand puts it. Both can be true: the industry added
safety as an extra S; Phil's curriculum places it fourth, before Standardize,
because you cannot standardize a hazard.

**Consequence.** The site, the book, the manual, the decks and CLAUDE.md are
all already correct. No change was needed. The Trainer document is the outlier
and should be corrected if it is ever published.

**Revisit if.** Phil says the sequence was different in a later engagement.

## D-015 | 2026-08-29 | Abandoned checkouts are recoverable in principle; building the recovery send is deliberately deferred, not blocked

**Decision.** Backlog item 4.4 asked whether checkout sessions can be
recovered at all. Answer: yes, architecturally, without a webhook or a cart
of our own, using the same poll pattern `ops/stripe_fulfil.py` already uses
for fulfilment. Building the actual poller and recovery send is deferred
until 2.1 (Listmonk sending identity, issue #15) resolves, not attempted now.

**Rationale.** Verified in this repo: every buyable item here is sold
through a Stripe Payment Link (`ops/stripe_catalog.py`, `ops/stripe_links.py`
both call the `payment_links` endpoint exclusively; nothing in this codebase
creates a Checkout Session directly). Verified: fulfilment itself
(`ops/stripe_fulfil.py`) deliberately has no webhook, polling Stripe for
completed PaymentIntents instead, on the documented grounds that a webhook
needs a standing service this business's volume does not justify yet.

A Payment Link is not a dead end for this question: Stripe's Payment Links
product creates an ordinary Checkout Session behind every link, and the
Checkout Sessions List API accepts a `payment_link` filter, returning each
session's `status` (open, complete, expired) and, once a visitor has typed
it, `customer_details.email`, whether or not they finished paying. That
means the same poll-based approach already used for fulfilment could be
pointed at Checkout Sessions instead of only PaymentIntents to find
"typed an email, did not pay," with no new service, port or secret. This
last paragraph is informed technical knowledge about how Stripe's product
works, not a verified live finding: `docs.stripe.com` is rejected by this
sandbox's egress proxy and no Stripe secret key is present here
(`.env.secrets` does not exist in this container), so the actual current
behaviour of this account's Payment Links has not been checked against a
live session and cannot be from this environment.

Even if verified, this is deliberately not built yet. A recovery message is
a more sensitive send than the newsletter confirmation issue #15 already
found broken: it addresses one visitor about one specific unpaid amount, not
a generic welcome. Sending it under the wrong brand identity, the exact
defect 2.1 is about, would be worse than sending nothing. Building the code
now and leaving it unused until 2.1 lands would also violate CLAUDE.md
section 42 (no unused code for a hypothetical future state) more than it
would save time later, since the poller is a small addition once a working
mailer exists.

**Evidence.** Direct reading of `ops/stripe_catalog.py`, `ops/stripe_links.py`
and `ops/stripe_fulfil.py` in this repo (tier: direct inspection of the code
that runs today). The Checkout Sessions / Payment Links relationship is
general Stripe product knowledge, tier: informed hypothesis, explicitly not
verified against live docs or a live account from this sandbox.

**Alternatives.** Build the poller now, ready to switch on the moment 2.1
resolves: rejected, because untested unused code sitting next to a payments
integration is itself a risk (Stripe's API surface can shift the exact
session fields this would rely on before it is ever run), and confirming the
Checkout Sessions behaviour needs a live account check first regardless.
Leave 4.4 marked undecided: rejected, since the actual question the backlog
row asks ("can it be recovered at all") has a real, evidenced answer now.

**Consequences.** `BACKLOG-2026-H2.md` 4.4 marked decided, pointing here.
4.3 (post-purchase sequence) and any future recovery poller both wait on
2.1 for the same reason. The next session picking this up should verify the
Checkout Sessions / Payment Links claim above against a live account before
writing any code against it, not take this decision's technical description
on faith.

**Revisit when.** 2.1 (Listmonk sending identity) is decided and a
brand-correct mailer exists, or a session with a live Stripe key confirms or
corrects the Checkout Sessions behaviour described above.

## D-016 | 2026-09-03 | The entry offer is the $9 room pack, and the room page is where it is offered

**Decision.** Name one entry offer and merchandise the catalogue behind it: the
**$9 room pack for the room the visitor is already reading about**. Implement it
where the visitor actually is, which is the room page, not the shop page. Do not
change any price to do it.

**The problem being solved.** 159 products, 52 lifetime visitors, zero
purchases. A first-time visitor with a messy entryway had no obvious single
thing to buy: the shop's first screen was seven near-identical $4 tiles, and the
20 room pages offered only the $19 Whole House Print Pack, which is 684 cards
for twenty rooms to a person who came about one.

**Rationale, from the customer's job rather than from margin.**

1. **A room is the unit people name.** Nobody says "my shoe zone is a mess".
   They say "my kitchen is a mess". The micro zone is our unit of diagnosis; the
   room is their unit of complaint. Diagnose in micro zones, sell in rooms.
2. **A room pack is a finishable job.** 18 to 42 cards, four to five sheets of
   paper, one weekend, one visible outcome. The $19 pack is 76 sheets. Nobody
   prints 76 sheets on the strength of a first visit, and an unused purchase
   produces no trust, no repeat and a fair refund request.
3. **$9 is under the threshold where a digital purchase needs deliberation**,
   and the first sale to a stranger is a trust transaction before it is a
   revenue one.
4. **It is the offer that matches the sentence they arrived with.** A person on
   `/rooms/kitchen.html` has already told us, by being there, the one thing they
   care about.

**Why not the alternatives.**

- **The $4 zone pack.** Smaller than any job anybody names out loud, and its
  value against the 1,300 free words directly above it on the same page is
  genuinely thin. It should stay, offered from the zone page where it fits, but
  it cannot carry the catalogue.
- **The $19 Whole House Print Pack.** Better arithmetic and the only thing ever
  sold, but it answers a job the visitor does not have yet. It is the right
  **expansion**, not the right entry, and it remains the primary offer on the
  114 zone pages where the alternative is a single micro zone.
- **The $9.99 eBook.** The measured buy-clicks did land on `/book.html`, which
  is real evidence and the reason this decision should be revisited early. But
  the book is a thing to read, and the job is a room that does not work. It
  stays as the parallel offer on its own page.

**What was implemented, 2026-09-03.**

- All 19 room pages that have a room pack now lead with it, with the whole house
  comparison stated in the same breath and both real prices shown, so nobody can
  buy the room pack without having been shown the cheaper-per-card option
  (`ops/build_zone_pages.py`, `room_offer`). The Entryway has no room pack (its
  zones are free) and correctly falls back to the previous whole house offer.
- Shop order now leads with room packs (`site/assets/js/data.js` and
  `shop.js`'s `CAT_ORDER`, kept identical so they cannot disagree).
- Every pack tile states its superset in words read from the catalogue.

**Evidence tier.** Tier 8, informed hypothesis, and it must be labelled that
way. There is one transaction in the history of this business and it was a
personal referral. Nothing here is validated. What makes it defensible is that
it is cheap, reversible, changes no price, and is measurable: every one of the
19 new room-pack links resolves to a SKU through `measure.js`'s payment-link id
and the generated catalogue in `shop.html`.

**Consequences.** Contribution per entry order falls from $18.15 to $8.44 if a
buyer who would have taken the whole house takes a room instead. That is
accepted deliberately: at zero customers, the scarce thing is a first stranger
who buys and then succeeds, not the size of a transaction that is not happening.
The whole house is one click away on the same block and is named as the better
value in plain words.

**Revisit when.** Any of:

- Ten room-pack orders exist. Then compare their refund and repeat behaviour
  against whole-house orders and let the measurement, not this argument, decide.
- A room-pack buyer upgrades to the whole house or the bundle. That would make
  the ladder evidence rather than a theory.
- `/book.html` continues to out-convert the room pages once both are measurable,
  in which case the entry offer is the $9.99 eBook and this decision is wrong.
- The $9 room pack and the $9.99 eBook are separated in price (see `PRICING.md`
  section 0.3), which would change the comparison a buyer makes.

---

## D-017 | 2026-09-04 | The service is the product; the free quest is the top of the funnel, and it keeps the hero

**Decision.** Treat the $250 Virtual Home Consult and the $1,200 In-Home Reset
Day as the product this business sells, and the free Home Quest, the zone guides
and the printable packs as what brings people to it. Rebuild `/consulting.html`
as a page that sells a considered service, give the homepage a full section for
the services in the position where a reader can first judge them, and connect
every free surface to the paid one. Do not move the consult back into the hero.

**The evidence.** `REVENUE-REVIEW-2026-09-04.md`, measured against Stripe and
the analytics database: $19 gross revenue all time from one charge, 52 visitors
in 30 days, 97% of 159 products priced $4 to $19. At a 2% conversion the $19
pack needs 52,632 visitors a month to reach $20,000, which is 1,012 times
today's traffic; the $4 packs need 4,808 times. Eight in-home days plus forty
two virtual consults is $20,100 from fifty transactions and needs 48 times
today's traffic, and 1.9 in-home days a week is deliverable by one person. The
low-priced catalogue cannot reach the goal by arithmetic, not by opinion.

**Why the free thing still comes first.** D-016's sequencing logic applies here
too, and yesterday's decision to take "Book a consult" out of the homepage hero
was right: the most expensive thing on the site should not be the second thing a
stranger is offered. `/quest.html` has had 53 views against 61 for the home page,
so the free app is what people already reach for. The hero keeps "Start free: one
zone, 15 minutes" as its only button, and gains one subordinate line naming the
$250 entry price for the visitor who arrived already wanting a person.

**The sequence chosen for the homepage.** What is this, how it works, do it
yourself free, then *or have someone run it with you*, then the paper products,
the book and the rooms. The service section replaced "Three ways in", a grid of
three equal pillars that repeated the nav and gave a $1,200 service the same
visual weight as a $19 printable. It sits immediately after the free section
because a reader who has just been shown exactly what doing it yourself involves
is the first reader on the page equipped to decide whether they want to. It
carries no pay button: a homepage card cannot answer what happens on the day,
what you keep, or what the refund is, so both cards lead to the part of
`/consulting.html` that does.

**What was wrong with the consulting page.** Its offer was three catalogue tiles
rendered at runtime from `window.CATALOG`. Verified against production with curl
on 2026-09-04: the live page serves **zero** Stripe links in plain HTML, so a
client that does not run JavaScript cannot pay for a consult at all. That is the
same defect `gate_shop_prerendered()` exists for on `shop.html`, on the page with
the most revenue riding on it. Both offers are now static HTML.

**Alternatives rejected.**

- *Put a $1,200 button in the hero.* Rejected: it reverses a decision taken for
  a good reason one day earlier and asks for the largest commitment on the site
  before any value has been shown.
- *A/B test the sequence.* Impossible, not merely unwise: the experiment
  registry computes 1,427 days to significance at 1.7 visitors a day. The
  changes are made because they are correct on their merits and this says so.
- *Leave the runtime grid and add copy around it.* Rejected: it keeps the
  no-JavaScript payment failure and keeps a $1,200 service in a shop tile.

**Consequences.** Two prices are now typed into prose on two pages instead of
read from the catalogue at runtime, which is exactly how the book came to show
$9.99 beside a link that charged $18. `ops/tests/test_service_offer_page.py`
guards it: both SKUs must have a buy button in plain HTML, at the catalogue
price, pointing at the catalogue's payment link, with the Treasure Valley towns
named. It was proved to fail on a planted fault before being trusted.

**Revisit when.** Any of:

- A consult is booked by somebody who is not us. That turns this from arithmetic
  into evidence and the next question becomes capacity, not conversion.
- Traffic reaches a level where the sequence can be measured rather than argued.
- `/consulting.html` pageviews rise but `CN-VIRTUAL` and `CN-INHOME` quote and
  buy clicks do not, which would say the routing works and the page does not.
- Delivery capacity changes, since fifty service events a month is the ceiling
  this decision accepts.

---

## D-026 | 2026-09-24 | Complete the diagnosis, capacity and variants layer room by room; this supersedes D-021's gate

**Decision.** Author `diagnosis`, `capacity` and `variants` for the remaining
102 micro zones, a whole room at a time, starting with Primary Bathroom.
D-021's gate (no M6 until genuine human readers or a Search Console read) is
lifted.

**Why, and why the gate was not simply wrong.** D-021 asked "will more pages
bring traffic", and on that question it was right: they would not, and the
evidence for it still stands. Phil has directed this on a different question,
which is the one that matters more. Measured 2026-09-24: the three fields that
make this product diagnostic rather than prescriptive exist for **12 of 114
zones**. Everything else is complete across all 114 and is already sold. So
for 89.5% of the house the shipped product does not do what `CLAUDE.md`
sections 5 and 6 say it does: understand the function, find the root cause,
then prescribe. Closing that is not content volume, it is the product matching
its own claim.

**Why a room is the unit.** A half-personalised room cannot ship as a Room
Plan and the app cannot offer diagnosis where only some zones branch. Entryway
and Kitchen were both done whole, and are whole.

**The constraint that keeps it honest.** Nothing in these fields may be
invented. Each is authored from that zone's own purpose, done_looks_like and
passes, and any capacity number must come from objects the zone already names.
A guessed capacity rule is worse than none, because a household can measure it
and find it wrong.

**Revisit when.** If four rooms in, the completed zones show no difference in
app diagnosis use or in what answer engines quote, stop and say so rather than
finishing all twenty on momentum.

**Which four, said plainly.** Written loosely above, "four rooms in" could mean
four rooms complete in total, which was reached the same day this was written
and would make the checkpoint meaningless. It means four rooms *authored under
this decision*: Primary Bathroom, Home Office, Laundry Room, Garage. The
checkpoint is therefore after Garage, and the reason for naming it now is that
the ambiguity favoured continuing, which is exactly the bias a revisit clause
exists to catch.

**Progress, measured from the corpus rather than remembered.**
`ops/build_microzone_coverage.py` regenerates the table in
`STRATEGY-MICROZONES.md` on every preflight, so this line is the only place
that can go stale and the table is not.

| Date | Room authored | Zones with all three fields |
|---|---|---|
| 2026-09-24 | Primary Bathroom (7) | 19 of 114 |
| 2026-09-24 | Home Office (6) | 25 of 114, 21.9% |
| 2026-09-24 | Laundry Room (6) | 31 of 114, 27.2% |
| 2026-09-24 | Garage (7) | 38 of 114, 33.3% |

**CHECKPOINT ANSWERED, 2026-09-24. The honest answer is no, and this decision
therefore stops here.**

It asked whether the completed zones show any difference in app diagnosis use
or in what answer engines quote.

*Diagnosis use: the question could not be asked at all.* The three blocks were
static HTML and emitted nothing. The only signal on a zone page was a
whole-page scroll bucket, which cannot separate "read the diagnosis" from
"scrolled past it to the FAQ". A decision carrying a revisit clause it has no
way to satisfy gets revisited by whoever feels most strongly, so the clause was
worthless as written. That is now fixed rather than excused: `zone-block-seen`
fires once per page view per block, proved in a real browser and in node
(`ops/tests/test_zone_block_seen.py`). There is no data yet, because it shipped
today.

*Answer engines: measured, and the answer is a clean no.* Read across the full
206,518-line proxy log, GPTBot fetched **every one of the 114 zone pages
exactly four times**: 48 fetches over the 12 long-authored pilot zones, 104
over the 26 authored today, 304 over the 76 plain ones, which is 4.00 per page
in all three cohorts. Crawlers walk the sitemap; they do not reward depth, and
nothing about authoring changed what they took. Whether any of it is *quoted*
is not observable from a server log at all, and no tool here can observe it.

*Traffic: too small and too confounded to carry weight.* 270 zone pageviews in
30 days. Broken out per page: the 12 long-authored pilot zones 4.50, the 26
authored today 2.08, the 76 never authored 2.13.

Read carefully, that table argues against personalisation rather than for it.
The 26 rooms authored today were byte-identical to the plain ones for the whole
window, and they score 2.08 against 2.13, which is the same number. So the
pilot's 4.50 is not what authoring does to a zone page. It is what being
Entryway or Kitchen does: those two were chosen as the pilot **because** they
are the flagship rooms, and they are linked from the homepage, the deck and the
quest. A selection effect, and 54 views cannot separate it from anything else.

**These three figures were wrong in the first version of this entry (536, 6.92,
4.26), by roughly a factor of two.** The query omitted `website_id`, and this
Umami instance serves several sites, so it counted other businesses' traffic as
ours. The same omission had already made the top-line look like 239 visitors in
30 days, a 3.5x overnight jump, when the true figure is 57 and slightly down.
Twice in one session, from one missing predicate. `ops/traffic_query.sh` has
always carried the filter; the mistake was writing a fresh query beside it
instead of using it.

**REOPENED IN PART, 2026-09-25, on owner direction and a new consumer.**
Phil then asked for the cleaning content and the micro zones to be part of the
card system. That changes what the diagnosis layer is FOR, and therefore
changes this decision's reasoning rather than merely overriding it.

The stop above was correct on its own terms: more zone-page depth is not
downstream of the arrivals constraint. But a deck is not page depth. Measured
by `ops/cardtext/derive_room_deck.py`, a seven-zone room needs **88 authored
fields** to become a deck if it has a diagnosis layer and **133 if it does
not**, because the layer supplies every friction's symptom and branches. So
diagnosis now has a downstream consumer that is a product, and authoring it
for a room is a third off the cost of that room's deck.

What that does NOT do is reinstate "author all twenty rooms". It makes
diagnosis a dependency to be authored **immediately ahead of the deck that
consumes it**, room by room, rather than a stockpile built in advance against
no consumer. The five rooms already done cover the five decks B7 names. The
remaining fourteen stay stopped until a deck for that room is actually being
built.

**So: no fifth room on momentum.** Six of twenty rooms are personalised, 38 of
114 zones. The remaining fourteen rooms are not forbidden, but they are no
longer downstream of the constraint, and `GOALS.md`'s second question says so.
Resume authoring when either (a) `zone-block-seen` shows readers actually
reaching these blocks, which is now measurable and was not, or (b) the zone
pages acquire readers at all. Until then the constraint is demand for the pages
that exist, not the number of pages.

**One thing the first two rooms taught, at cost.** The cause IDs on every
branch were assigned from memory of what the IDs meant, and 13 were wrong
across the two rooms (LRN-0017). Because the renderer turns a cause into a
confirmation test and an entry pass, a wrong ID ships the reader a test that
does not match the answer they picked. `gate_diagnosis_branch_shape` now
catches the structural half. The semantic half is a rule for the author: read
`ops/root_causes.py` in the same pass as the writing. Laundry Room was
authored that way and passed the gate on the first run, with three further
corrections found by reading each branch against its cause's stated meaning
afterwards, which the gate cannot do and should not be expected to.

**Room count corrected 2026-09-30, PM check-in.** The "six of twenty rooms,
38 of 114 zones" line above is now stale by one room: `STRATEGY-MICROZONES.md`'s
own live-generated coverage table (rebuilt by `ops/build_microzone_coverage.py`
on every preflight) reads **7 rooms, 44 of 114 zones**, Primary Bedroom having
been authored since this entry was last edited. This is not a breach of "no
fifth room on momentum": Primary Bedroom's deck is among the room decks B9
has since built (`BACKLOG-2026-09-07.md` section 2), so its diagnosis layer
was authored under this same decision's own carve-out, immediately ahead of
the deck that consumes it, not as a stockpile. The stop itself is unaffected;
only this entry's room/zone count needed re-deriving from the live table.

---

## D-021 | 2026-09-21 | M6's "21-day read" gate cannot be answered and must stop being re-litigated; it stays shut on a different, honest reason

**Decision.** `PLAN-MICROZONES-DECKS-APP.md` M6 (author `diagnosis` for the
remaining 102 zones, 4.0 days) stays closed, but NOT "until the 21-day read",
because that read cannot be produced. Replace the gate's condition with: **M6
opens when zone pages have genuine human readers to serve, evidenced by
entrances from more than a handful of sessions, or when Search Console
produces a real impressions read.** Neither exists today.

**Why the original gate is unanswerable, measured 2026-09-21 rather than
assumed.** M6 was gated on `analytics-intelligence` reporting "whether the 12
pilot pages moved on impressions or entrances against the other 102". Both
halves are unavailable:

- **Impressions** need Google Search Console, which is verified to nothing
  (`OWNER-ACTIONS.md` 1a, and `preflight.py`'s standing `site-verification`
  warning). Owner-gated since August.
- **Entrances do not exist to compare.** Read directly from the Umami
  database: since M4 shipped on 2026-09-07, all 114 zone pages together have
  **247 pageviews from 5 distinct visitors across 115 distinct paths**. Five
  sessions touching 115 different zone pages is a sweep, not reading, and
  `LEARNINGS.md` LRN-0010 already attributes traffic of that shape to the
  household's own devices. All-time it is 307 pageviews from 19 visitors.
- The crawl side is no better: verified search engines fetched the 12 pilot
  pages **9 times** in the whole period since M4, against 98 for the other
  102. Per page that is 0.8 versus 1.0. Nothing can be concluded from nine
  events.

**Why this matters more than it looks.** The gate as written is circular: it
waits for traffic to justify work whose stated purpose is partly to attract
traffic. Left as-is, every future session re-reads it, re-checks it, finds it
"still open", and either burns the cycle or, worse, eventually declares the
pilot a success on five sessions of household sweeping. That second outcome is
the one this decision exists to prevent.

**And the SEO half of the rationale is now positively ruled out.** Measured
the same day and recorded in `LEARNINGS.md` LRN-0013: the 114 zone pages
average 3,170 words, only 27% of a page's words appear in sentences shared
with half the others, no page carries shared text before its first unique
sentence, and all 114 titles and descriptions are distinct. On-page depth,
uniqueness, structure and metadata are all ruled out as causes of weak search
performance. So M6 should not be justified by an expected search gain. Its
real case is product coherence: `CLAUDE.md` section 6 says diagnose before
prescribing, and 102 of 114 zones still prescribe without diagnosing.

**Consequences.** M6 stays unstarted, and the four days stay available for
work downstream of the actual constraint, which is arrivals. The 12 pilot
zones keep their diagnosis, capacity and variants blocks; nothing is removed.
When M6 does open, it opens on product-coherence grounds with no traffic
promise attached to it.

**Revisit when.** Search Console produces its first impressions read, or zone
entrances come from more than a handful of sessions in a 30-day window, or the
product decides diagnosis coherence alone justifies the four days regardless
of traffic.

---

## D-019 | 2026-09-21 | No new indexable page (no new article, no new zone) until the first Search Console read

**Decision.** Hold the sitemap at its current 187 URLs. Do not publish
`REVIEW-DISCOVERY-2026-09-07.md`'s proposed article 31 or a 115th zone, and do
not add any other new indexable page, until Google Search Console has
produced at least one real impressions/query read for this site.

**Rationale.** `REVIEW-DISCOVERY-2026-09-07.md` section 5 (D13) already made
this case and explicitly flagged itself as "a decision, not a task. It should
go in `DECISIONS.md`," but no session had actually recorded it there; this
closes that specific gap rather than leaving the review as the only place the
call was made. The traffic figure the review cites still holds: 78 visitors
and 200 visits in the last 30 days (`BACKLOG-2026-09-07.md` section 0, read
directly from the analytics database 2026-09-17), one sale ever. (**Corrected
2026-09-23: that 78/200 read was already one cycle stale the day this
decision was written; by 2026-09-21 the real figure was 76 visitors/193
visits, and the latest direct read, 2026-09-21 14:05 UTC, is 76 visitors/190
visits, a third consecutive weekly fall. The number this decision cites was
never current; the decision itself is unaffected, since a lower figure argues
for the same hold, not against it.**) Adding pages in that state is activity,
not evidence-driven growth, and it dilutes the crawl budget Googlebot is
currently spending generously on the existing 187 (178 fetches in 72 hours
per the same review, 171 of them 200s). Site verification itself is still
open (`OWNER-ACTIONS.md` 1a, `preflight.py`'s own standing `site-verification`
warning), so there is literally no query data yet to tell a new page apart
from noise.

**Evidence.** Direct read of `REVIEW-DISCOVERY-2026-09-07.md` D13/D14 and
`BACKLOG-2026-09-07.md` section 0 (tier: direct inspection of this repo's own
prior analysis, itself sourced from a live analytics read). Current sitemap
count not re-measured in this session; `check_urls.py`'s last several logged
runs in `ops/NIGHTLY-LOG.md` report 187/187, consistent with the review's own
count at the time it was written.

**Sitemap count corrected 2026-09-30, PM check-in: this decision's own "187 URLs" is now stale by 23 pages, and reconciled here with D-026 rather than left to look like a silent breach.** Counted directly from `site/sitemap.xml`: 210 URLs today. All 23 new ones are the room hub and room-deck pages (`*-deck.html`, `/rooms/*`) that D-026 (2026-09-24, reopened 2026-09-25) explicitly authorised Phil to build room by room, landing 2026-09-25 through 2026-09-29 (`git log`, `B9:` commits). They are not the "article 31" or "a 115th zone" this decision names: the zone count is still exactly 114 real zone pages (115 URLs under `/zones/` counts the `/zones/` index itself, confirmed by listing every URL directly), unchanged since this decision was written. D-026 reasoned through its own gate (D-021's traffic argument) but never named this one; recorded now so a future cold read does not have to re-derive it. This decision's actual hold, on new SEO-content pages (a new article, a 115th zone), is unbroken and stays in force: Search Console (`OWNER-ACTIONS.md` 1a) is still unverified.

**Alternatives.** Publish article 31 or zone 115 now, on the reasoning that
more indexable content can only help: rejected, this is exactly the
"activity, not growth" framing `GOALS.md` and this decision's own rationale
reject, and it is reversible only at the cost of crawl budget and editorial
attention already spent. Leave D13 undecided and let each cycle re-litigate
it from the review: rejected, this is the repeated-decision-reopening
`CLAUDE.md` section 21 warns against, and D13 itself already asked for a
recorded decision.

**Consequences.** `BACKLOG-2026-09-07.md` and `REVIEW-DISCOVERY-2026-09-07.md`
can now point here instead of re-deriving the same call. Any future session
proposing a new page should check this decision's revisit condition first,
not treat "the content is ready" as sufficient. D14 (the specific content-gap
candidates: kitchen under-sink, spice storage, food-storage containers, the
junk drawer as its own zone, basement/attic rooms, "master bathroom/bedroom"
vocabulary) stays noted, not built, for the same reason; it is not a separate
decision, it is D13's own list of what this cap currently defers.

**Revisit when.** Google Search Console (`OWNER-ACTIONS.md` 1a) is verified
and has produced at least 28 days of real impressions/query data, per D13's
own acceptance line, or Phil directs otherwise.

## D-020 | 2026-09-21 | Zone in-degree floor of 8 is the real D9 bar; median above 15 is aspirational, not a gate

**Decision.** `REVIEW-DISCOVERY-2026-09-07.md` D9's acceptance line ("zone page
median in-degree above 15, no zone page below 8") is met only on its floor.
Treat the floor (no zone below 8; live measurement: min 9, max 21, avg 12.4,
`ops/link_graph_report.py` run 2026-09-21) as D9's real, satisfied bar. The
median-above-15 clause is downgraded to aspirational: worth taking if a
future, genuinely new mechanism supports it honestly, but not something a
cycle should keep re-deriving by re-reading all 114 zones' text for one more
same-job pair.

**Rationale.** D9 was independently reopened four times on 2026-09-21 alone
(each cycle re-confirming, not moving, the same shape), and its own fourth
status block already reasoned through this exact call and recommended it as
"a product-content judgement call within existing GREEN-tier authority
... not a RED gate," but no session had written the decision anywhere a
future cold read would find it before re-attempting the search. That is the
"source corrected, artifact never re-derived" defect class this repository's
own gates exist to close, applied to a decision instead of a build artifact.
The underlying constraint is structural, not a gap in effort: `zone_page()`'s
own room-sibling table of contents already links every zone to every other
zone in its own room (2 to 6 links depending on room size) before
`ZONE_RELATIONS` adds anything, so a 3-to-5-zone room (Stair Landing, both
bathrooms, Pantry, Dining Room, Hall Closet, Entryway) cannot reach a median
of 15 from siblings alone regardless of how many genuine cross-room same-job
pairs exist. Two independent exhaustive reads of all 114 zones' real
`purpose`/`done_looks_like` text found 29 genuine same-job groups total;
extending further without a shared job actually stated in the zone's own
text would fabricate a connection, which `CLAUDE.md` section 6 forbids.
17 of 114 zones clear 15 today; the other 97 are capped by room size or by
having no genuine same-job counterpart in this content set, not by
unfinished work.

**Evidence.** `ops/link_graph_report.py`, run live 2026-09-21: zone pages
min 9, max 21, avg 12.4, 0 orphans, 0 thin pages. `REVIEW-DISCOVERY-2026-09-07.md`
D9's four 2026-09-21 status blocks (`ZONE_RELATIONS` grown from the original
22 hand-curated groups to 29, `gate_zone_relations_rendered` passing against
the real committed site each time). Direct inspection tier: this repository's
own prior measurement, itself sourced from the live generated site.

**2026-09-30, PM check-in.** Re-run live: `ops/link_graph_report.py` now
reads zone pages min 10, max 22, avg 13.3, still 0 orphans, 0 thin pages
(114 zones, same as the day of the decision). The floor this decision
actually rests on, no zone below 8, holds more comfortably than when it
was written, not less. The 17-of-114-clear-15 count was not re-derived
this pass; nothing above depends on it, since the median-15 clause was
already downgraded to aspirational.

**Alternatives.** Keep chasing median-15 by fabricating weaker cross-room
links (a hallway closet linked to a coat closet on shelf-material alone,
say): rejected, this is exactly the fabrication `CLAUDE.md` section 6
forbids and would not survive a narrative read. Leave D9 open indefinitely
so a future cycle can try yet again: rejected, this is the repeated-
decision-reopening `CLAUDE.md` section 21 warns against, and four same-day
reopenings without a recorded decision is the evidence that reopening this
without new input produces the same answer, not new progress. Escalate to
Phil as a RED gate: rejected, this is reversible, no price/product/customer
surface is touched, and `CLAUDE.md` 0.5 reserves owner escalation for
genuine gates (money, contracts, credentials, irreversible action), none of
which apply here.

**Consequences.** `BACKLOG-2026-09-07.md` section 2 and
`REVIEW-DISCOVERY-2026-09-07.md` D9 both now point here instead of a future
cycle re-deriving the same ceiling from scratch. A session that finds a
genuinely new, honestly-grounded same-job pair while doing other zone-page
work may still add it (this does not freeze `ZONE_RELATIONS`), but closing
D9 as "not yet at median 15" should no longer, by itself, trigger a fresh
exhaustive search of all 114 zones for more pairs.

**Revisit when.** The zone corpus grows meaningfully (new rooms or zones
authored, changing which same-job pairs actually exist), or a future
mechanism (real user behavior data on zone-to-zone navigation, once traffic
supports it) gives an evidence-based reason to invest further, or Phil
directs otherwise.

## D-018 | 2026-09-03 | Corporate Lean 6S gets a real page and a qualified enquiry route, and still gets no price

**Decision.** Build `site/corporate.html` from `ops/build_corporate.py`, point
the CN-CORP catalogue record at it, and publish **no price and no range** for
Corporate Lean 6S. Publish the nine things that determine the scope instead.

**Why now.** `REVENUE-REVIEW-2026-09-04.md`, measured against Stripe, Umami and
the live site: $19 of revenue in the business's life, one charge, 52 visitors in
thirty days, zero from Google. 97% of the 159 SKUs are priced $4 to $19, and at
a 2% conversion the $4 packs would need 250,000 visitors a month. CN-CORP is the
only line in the catalogue that needs **no consumer traffic at all**, and its
entire presence on the live site was one sentence on consulting.html, a
`price: null` record, and a "Request a quote" badge leading to a generic contact
form. The highest value item we sell had nowhere to send a buyer who was ready.

**Why no price.** The same review names $5,000 to $15,000 for this kind of
work and says plainly, in its own limits section, that this is a market range
and not a quote we have given or received. Printing it makes somebody else's
benchmark our price. It is also commercially wrong: two engagements with the
same headcount differ by a factor of several on sites, travel, shifts and
train-the-trainer, so one number is wrong in both directions at once. Full
reasoning in `PRICING.md`.

**Why no proof.** No logos, testimonials, case studies or count of engagements,
because none exist, and the corporate buyer is the reader most likely to check.
The page says so in a box of its own rather than leaving the absence to be
noticed. What it does carry is Phil's own record, already published on
about.html, framed as a career record rather than as a client reference.

**The enquiry mechanism.** A mailto to support@6s-success.com, with the
mechanism stated before the ask and the composed message shown in a copyable
box, matching the pattern cro-growth established on contact.html. Listmonk
returns HTTP 500, so nothing else on this site can be trusted with a lead.
`ops/service_orders.py` already watches that inbox, forwards service mail to
the owner and attaches a real .ics invite when a time is named, so the subject
line, the body labels and the date example on the form are all shaped to what
that tool can actually parse, and asserted at build time.

**Alternatives rejected.**

- *Publish "from $5,000".* Rejected: a figure we have never charged, taken from
  an industry benchmark, presented as ours. CLAUDE.md section 8.
- *Create a Stripe price and a payment link.* Rejected: nobody buys a scoped
  engagement from a checkout button, and it would invent the number above.
- *Leave it on consulting.html with more copy.* Rejected: a corporate buyer and
  a homeowner want different pages, and one page cannot answer "what do we have
  to supply" and "will you tidy my entryway" at once.
- *A landing page with a form that posts nowhere.* Rejected: that is the failure
  the contact form already documents. A mailto delivers or visibly does not.

**Consequences.** A quote-only product can now name its own page through a
`quote` field in `data.js`, which `site.js` renders as a primary button;
anything without one keeps the old contact-form route. Click-through is counted
as `quote-click` in `measure.js` and composing an enquiry fires
`corporate-enquiry`, so the page is measurable at 1.7 visitors a day where
nothing can be A/B tested. `ops/tests/test_corporate_page.py` fails the build if
a dollar figure appears on the page, if a price appears in its structured data,
if the subject stops routing to Corporate Lean 6S, or if CN-CORP acquires a
price or a payment link. It was proved to fail on a planted `$5,000` before
being trusted.

**A defect fixed on the way.** `service_orders.which_service()` matched service
phrases in list order rather than by position in the text, so an enquiry whose
free text mentioned "reset day" or "home consult" was routed to a household
booking regardless of its subject line. Corporate is last in that list, so it
was the most exposed. It now matches the earliest phrase in the text, which
means the subject decides. Verified: the old code routed a realistic corporate
enquiry mentioning a decayed 5S "reset day" to In-Home Reset Day.

**Revisit when.** Any of:

- A first quote is actually issued. Record the figure and the scope in
  `PRICING.md` that day; two or three real quotes beat any market range.
- An engagement is delivered. Then, and only then, the page can carry an
  outcome, with the client's permission.
- Enquiries arrive but none convert, which would make the page a routing
  problem rather than a demand problem.
- Enquiries do not arrive at all after the page has been indexed, which would
  say the constraint for this line is discovery and not the offer.

## D-022 | 2026-09-21 | Paid card-deck tiers stay held until a stranger buys something; BK-EB stays at $9.99

**Decision.** Two things, recorded together because `REVIEW-COMMERCE-2026-09-07.md`
C15 and C18 asked for both and no record existed for either.

1. No paid card-deck tier (illustrated PDF, printed and boxed, bundle) ships
   until at least one real order exists for something in the catalogue today,
   from somebody who is not Phil. This is not a new call: `PRICING.md` 0.6 and
   `BACKLOG-2026-09-07.md` section 5 ("Physical decks, paid decks: waiting on a
   stranger buying anything at all") already made it. What was missing was a
   `DECISIONS.md` entry a future cycle could find instead of re-deriving the
   same answer, the exact gap D-020 closed for D9 six hours earlier the same
   day.
2. `BK-EB` (the eBook) stays priced at $9.99, not reopened, not reverted to the
   stale $18 this file's own section 0.1 already flags. This is a ratification
   of the live price, not a reconstruction of its history: **who set $9.99,
   when, and why is unknown and, as far as this repository's own record goes,
   unrecoverable.** `PRICING.md` line 37 has said so since 2026-09-03 and
   nothing since has found an answer. Saying so plainly is the decision, not a
   gap in it; `CLAUDE.md` section 15 asks for evidence before certainty, not
   certainty invented to fill a silence.

**Rationale.** Three gates from `CLAUDE.md` 0.5 apply and none is met: paid
decks are a Stripe write with no price test possible at 2.6 visitors a day
(`BACKLOG-2026-09-07.md` section 0), and every number PRICING.md 0.6 computed
for the old $12/$29/$34 ladder leaned on a 46-card premise the live 88-card
deck no longer matches, so reopening the ladder now would mean re-deriving it
from nothing, not confirming old work. For BK-EB: $9.99 clears the fee-load
comparison cleanly (`PRICING.md` 0.4, measured against the one real Stripe
transaction's actual 2.9%+$0.30 rate: 5.9% fee load, the second-lowest of any
single SKU after the $684-card Whole House Print Pack) and the bundle math
built on top of it is internally consistent today ($9.99+$29+$19=$57.99,
bundle $49, saves $8.99/15.5%, PRICING.md 0.1, no longer stale). Reverting to
$18 would restore the exact defect that made this file's own opening rule
necessary in the first place: a price nobody has to defend gets re-argued by
whoever feels strongest that day.

**Evidence.** `PRICING.md` 0.1 (the stale-statement table, live-verified
2026-09-03), 0.3 (the room-pack/eBook proximity concern, still open, see
Consequences), 0.4 (unit economics, computed from the one real transaction),
0.6 (the deck-ladder staleness, live-verified 2026-09-15, gated by
`gate_pricing_deck_ladder_current`). `BACKLOG-2026-09-07.md` section 5's Hold
table. Direct inspection tier for all of it: PRICING.md's own numbers,
re-checked against `site/assets/js/data.js` today, unchanged.

**Alternatives.** Ship one paid deck tier now, on the theory that a product
cannot sell zero copies if it is never offered: rejected, `CLAUDE.md` 0.5
classifies a Stripe write as YELLOW needing stronger validation, and there is
no evidence tier above "informed hypothesis" to validate it with at this
traffic. Revert BK-EB to $18 on the theory that a higher price with no
recorded reason is safer than a lower one with no recorded reason: rejected,
both are equally unrecorded, and $18 fails the fee-load and bundle-math
evidence the current price does not. Leave both questions open rather than
decide: rejected, per `CLAUDE.md` section 21, and per D-020's own precedent
the same day for the same reason.

**Consequences.** `PRICING.md` 0.6's stale ladder body stays in place rather
than being struck outright: it remains the load-bearing record of why $12/
$29/$34 do not apply to the current 88-card deck, and deleting it would cost a
future revisit the exact reasoning it would otherwise have to redo (the same
choice already made and gated 2026-09-15). The still-open recommendation in
0.3, separating the $9 room pack from the $9.99 eBook because they read as
one ladder a dollar apart, is not resolved by this decision and stays a live,
unexecuted item, not a closed one. `REVIEW-COMMERCE-2026-09-07.md` C15 and
C18 (the DECISIONS.md half; C18's PRICING.md-strike half was already done
2026-09-15) point here.

**Revisit when.** A second sale, to anybody, of anything; that is this
business's own next-most-wanted event per `ROADMAP-2026-2029.md` and the
natural trigger to re-open both the deck ladder and the eBook price with real
data instead of comparables. Or Phil directs otherwise.

## D-023 | 2026-09-22 | The 6 Area Bundles and 15 Situation Kits are retired from the catalogue; a kit returns only behind a page that has proven organic demand

**Decision.** Both tiers are removed from `site/assets/js/data.js` (via a new
`RETIRED` exclusion in `ops/generated_products.py`, so a rebuild cannot
silently reintroduce them) and from `site/assets/js/shop.js`'s `CAT_ORDER`.
Full definitions, prices and Stripe buy links are preserved in
`ops/retired-skus.json`, each dated and reasoned, so nothing is destroyed and
any one of them can be restored. This is the repository-side half of
`REVIEW-COMMERCE-2026-09-07.md` 1.3/1.4 (backlog C6/C7): the acceptance
criteria there also require the live shop to be verified clear of these SKUs
before the matching Stripe payment links are archived, and no sandbox this
operator has ever run in holds a Stripe credential, so that half stays open,
recorded honestly rather than claimed done.

**CLOSED 2026-09-22, later the same day, by a session that held both.** All
three tail items are now done and each was verified rather than assumed:

- **Deployed.** Production moved to build `3da8341e30a4d1da` and the live
  catalogue reads 138 products, matching the repository exactly.
- **Live-verified.** Every URL in the live sitemap plus `data.js` and
  `shop.js`, 192 in total, were fetched and searched for all 21 SKUs and all
  21 payment-link ids: **0 references, 0 pages unreadable**. An unreadable
  page would have counted as unchecked, not clean.
- **Archived.** `ops/retire_stripe_skus.py` deactivated the 21 payment links
  and archived the 21 products, 42 objects, after confirming none carried
  `metadata.ledgerium_plan`. `ops/check_live_links.py` afterwards: "every
  payment link the live site serves is active in Stripe."

The order in the original acceptance criteria was the right one and was
followed exactly. It exists because retiring a link the live site still served
is the one mistake this business has actually paid for: eight days at $0 in
August. The new tool refuses to write anything unless that live scan comes
back clean, and the refusal was proved to work before it was trusted, by
feeding it a SKU and a link that ARE live and watching it refuse.

**Rationale.** Both tiers charge most of the $19 whole-house pack's price for
a fraction of its content (Area Bundles 74-84% of the price for 12-20% of the
684 cards; Situation Kits for 7-20%), neither has a page or an internal link
anywhere on the site, and both have sold zero copies since launch. `CLAUDE.md`
49's product-catalog-integrity rule and 12's "diagnose, recommend, explain,
offer" sequence both argue against a tier nobody can discover and nobody has
bought. Removing them also removes 63 live Stripe objects (21 products, 21
prices, 21 payment links) that `ops/check_sellable.py`, `ops/stripe_dedupe.py`
and every other price-integrity gate otherwise has to keep re-verifying for no
return. **Archived, same day, per the CLOSED addendum above:**
`ops/retire_stripe_skus.py` deactivated the 21 payment links and archived the
21 products (42 of the 63 objects, the ones the acceptance criteria and
`REVIEW-COMMERCE-2026-09-07.md` 1.3 named). The 21 price objects were not
separately touched; nothing in this repository or the reachable live site
ever exposed a bare price id (only the now-deactivated payment links did), so
this is not a live-sale risk, only an uncounted line in a future Stripe
cleanup.

**Evidence.** `REVIEW-COMMERCE-2026-09-07.md` sections 1.3 and 1.4, evidence
tier 2 for the structure and prices (read directly from `data.js` and the
built files), tier 8 for the judgement that the curation is not worth the
price. Re-verified today before acting: all 21 SKUs' card counts, prices and
category confirmed against the live `data.js` entries removed in this same
commit; the 108-684-card percentages recomputed directly rather than trusted
from the review's own rounded figures (one, `AB-WET-ROOMS`, was corrected
from an earlier miscalculation of 12% to the real 16% while writing
`ops/generated_products.py`'s `RETIRED` reasons). No demand measurement
exists in either direction for these SKUs; the call rests on reachability and
price ratio, not "nobody wanted it" (nine buy-clicks ever, site-wide, seven
unattributable to any SKU).

**Alternatives.** Reprice instead of retire: rejected, `REVIEW-COMMERCE-
2026-09-07.md` 1.3 already found the price ceiling assertion in
`ops/build_catalog.py` only guards against a subset costing *more* than the
$19 superset, not against a subset being a bad deal, so no price short of the
superset's own would fix the value ratio. Leave them listed but demoted:
rejected, that is the status quo `shop.js`'s own comment already describes
("demoted rather than hidden... until somebody decides") and it has produced
$0 across their entire time in the catalogue; a floor of absurdity is not a
value test. Retire the 109 micro zone packs too, on the same value-ratio
logic: rejected, `REVIEW-COMMERCE-2026-09-07.md` 1.5, they are the only paid
offer on the 114 zone pages, which are the only surface currently being
crawled at any volume; deleting the one asset that is working would trade it
for a tidier catalogue table.

**Consequences.** Catalogue drops from 159 SKUs to 138 (`REVIEW-COMMERCE-
2026-09-07.md` and `BACKLOG-2026-09-07.md` corrected the same day, per the
18:2x PM check-in; `GOALS.md`, `STRIPE.md`, `RISKS.md` and
`EXPERIMENT-PLAN.md` had not been, found and corrected separately,
2026-09-22 (commit `06c67a29`), which also added a new preflight gate so
this class cannot drift silently again). The
Stripe archival named here as a future step is done, per the CLOSED addendum
above: 42 of the 63 live Stripe objects (21 payment links, 21 products)
archived same day by a session holding a Stripe credential, live-verified
clean first. `ops/etsy_economics.py`'s hardcoded `DIRECT_PRICE` table still prices two
retired SKUs (`KIT-MOVING-IN`, `KIT-HOLIDAY-HOST`) against a site checkout
that no longer sells them; not fixed in this pass since Etsy is not yet a
live channel (`BACKLOG-2026-09-07.md` section 6 item 4), flagged here so it
is not forgotten if Etsy goes live before the underlying kit content is
either restored or re-priced independently of the site.

**Fixed 2026-09-22 citation, closed 2026-09-27, this operator, cold-reading
this exact flag.** The file is `build/listings/etsy_economics.py`, not
`ops/etsy_economics.py` (a second, smaller citation drift alongside the one
this note exists to close). Removed the false comparison rather than
inventing a new site price: `DIRECT_PRICE` no longer carries an entry for
either SKU, `etsy_economics.py`'s print loop shows "no site price" for a
listing with none, and `MARKETPLACE-LISTINGS.md`'s own listing table and
pricing rationale were corrected to match. The retired content stays listed
on Etsy (it is not a free duplicate of anything, and the value-ratio reason
that retired it from the site does not apply to a standalone Etsy listing
with no $19 pack sitting next to it); only the false "the site is cheaper"
claim is gone. **A second, live instance of the identical class was found in
the same file while fixing this one:** `LISTINGS` still priced "L2 Kitchen
Pack" four days after L2 was withdrawn from `etsy-listings.json` (D-024,
2026-09-23), never corrected in that pass either. Removed. New
`check_etsy.stale_economics_entries()`, wired into `gate_etsy_listing_valid`
via `check_etsy.main()`, re-derives both facts (which listings are actually
current, and which source SKUs are actually still live) from
`etsy-listings.json` and `generated_products.py` on every run, so neither
shape can drift silently again; fail-then-pass proved directly against both
real defect shapes, `ops/tests/test_check_etsy_stale_economics.py` (5/5
cases). This closes the open flag; nothing here is still deferred.

**Re-entry condition.** A kit returns when a page for it exists and has
produced a measured organic entry (`REVIEW-COMMERCE-2026-09-07.md` 1.4). The
three life-event kits with the clearest query shape (`KIT-MOVING-IN`,
`KIT-NEW-BABY`, `KIT-BACK-TO-SCHO`) are the best near-term candidates to
become article briefs rather than shop tiles; that is `seo-aeo`/content work,
not a catalogue change, and moves arrivals rather than waiting on them.
Bringing a kit back after its page ranks costs one catalogue row, not a
re-derivation of this decision.

**Revisit when.** A page for one of these life events ships and ranks, per
the re-entry condition above; or Phil directs otherwise.

## D-024 | 2026-09-23 | The 7 Kitchen Micro Zone Packs and the Kitchen Room Pack are retired, now that the free Kitchen deck is genuinely downloadable

**Decision.** `ZP-KITCHE-PRIMARY--696C`, `ZP-KITCHE-COOKING--5F8B`,
`ZP-KITCHE-SINK-AND-D3F3`, `ZP-KITCHE-UPPER-CA-53FF`, `ZP-KITCHE-LOWER-CA-3334`,
`ZP-KITCHE-UTENSIL--8CAF`, `ZP-KITCHE-REFRIGER-964E` ($4 each, 6 cards) and
`RP-KITCHEN` ($9, 42 cards) are removed from `site/assets/js/data.js` (added
to `ops/generated_products.py`'s existing `RETIRED` exclusion, the same
mechanism D-023 used) and every generator that reads it: `data.js` itself,
the 7 Kitchen zone pages' and the Kitchen room page's "Just this zone"/"Get
the Kitchen Pack" buy buttons (`ops/build_zone_pages.py`, both buttons are
sourced from a live catalogue lookup that now correctly returns nothing),
`site/shop.html`'s prerendered cards and Product JSON-LD (`ops/prerender_shop.py`,
`ops/build_product_schema.py`). Full definitions and Stripe buy links
preserved in `ops/retired-skus.json`, dated and reasoned, same as every prior
retirement. This is the repository-side half only, per the same staged
procedure as D-023: the live shop still needs verifying clear of these 8
SKUs before the matching Stripe payment links are archived, and no sandbox
this operator has run in holds a Stripe credential.

**Rationale.** `DECK-SYSTEM.md` 9's rule (a new deck may only ship if it
retires at least as many SKUs as it adds) already named these 8 as
superseded by the free 72-card Kitchen deck, endorsed by
`REVIEW-COMMERCE-2026-09-07.md` 1.6, conditional on the deck actually being
downloadable on the live site. GitHub issue #34 (2026-09-22, filed by a prior
PM cycle) correctly held this open: at the time, `site/kitchen-deck.html`'s
only "get it" action was `window.print()`, a browser dialog with nothing a
customer could save, which does not meet "downloadable" the way every
sibling use of that word on this site does. That gap is now closed:
`ops/build_kitchen_deck_pdf.py` (built since the issue was filed, exact date
not established here) renders the deck's own print sheet to a real PDF via
headless Chromium, verified content (both end-marker cards present, page
count sane) before it is trusted, kept current against the live page by a
content hash (`gate_kitchen_deck_pdf_current` in `preflight.py`) rather than
a one-time build that could go stale silently. `site/kitchen-deck.html`
links it directly: `<a ... href="downloads/6S-Kitchen-Deck-PrintAndPlay.pdf">Download
the deck, free (PDF)</a>`. Checked directly before acting, not assumed: the
gate passed (PDF matches the live print sheet) and the link was read from
the live file. With a literal, saved file now available, 1.6's own
acceptance condition is met exactly as it was written, so this fires it
rather than re-opening the question. `ZP-*` card counts (6) and `RP-KITCHEN`
(42) reconfirmed against the live `data.js` entries removed in this same
commit before writing the `RETIRED` reasons.

**Alternatives.** Leave the 8 SKUs listed until Phil closes issue #34
himself: rejected. The issue's own recommendation was option 2 (ship the PDF,
then retire), phrased as one resolution, not two separate approvals; its
ambiguity was specifically whether the *print-only* page satisfied
"downloadable", a question the PDF's existence answers on the facts, not on
a judgment call left open for Phil. Re-flag the gap a further time instead of
closing it: rejected per `CLAUDE.md` 0.2, "do not report a problem twice that
you could have fixed once" applies equally to a problem whose fix already
shipped and only needed the last mechanical step taken.

**Consequences.** Catalogue drops from 138 to 130 SKUs (102 zone packs, 18
room packs, following D-023's same-shaped drop). `build/listings/etsy-listings.json`'s
`L2-kitchen` listing still sources its content from `build/products/RP-KITCHEN.html`,
which this decision does not remove; that Etsy listing is a separate channel
outside `REVIEW-COMMERCE-2026-09-07.md` 1.6's scope (the review addresses the
site's own direct-sale catalogue) and is left untouched on purpose. Issue #34
commented and closed with this decision's reasoning, so a future cycle does
not re-read the same resolved question.

**Evidence.** `REVIEW-COMMERCE-2026-09-07.md` 1.6 (evidence tier 2 for the
downloadable-or-not fact, checked directly against the live file both when
the issue was filed and again here; tier 8 for D-023's original
value-ratio judgement, which this decision inherits by reference rather than
re-arguing, since 1.6 explicitly deferred to D-023's own rule and did not
re-litigate it). GitHub issue #34.

**Revisit when.** Never, absent new information: this is mechanical
execution of an already-decided, conditional rule whose condition has now
been met, not a fresh judgement call. If a future session finds the PDF
gate lying (claiming current when the shipped file is stale or blank), that
is a defect in `gate_kitchen_deck_pdf_current`, not a reason to reopen this
decision.

## D-027 | 2026-09-25 | Room-deck card counts stay corpus-honest; print-tier alignment is deferred until a room actually goes to print, and BACKLOG-2026-09-07.md B8 is closed on that basis

**Decision.** None of the five room decks built after Kitchen (Entryway 57,
Home Office 66, Laundry Room 67, Primary Bathroom 76, Garage 80 cards) will
be trimmed or padded to land on the 18-card print-on-demand step
(`DECK-GAME-DESIGN.md` 4.1) while they ship only as free typeset web pages.
Each deck's card count stays exactly what its own room's real corpus,
diagnosis layer and proportionate authorship produce. `gate_deck_print_tiers`
keeps warning (correctly: those five counts are still not multiples of 18),
but the warning is now a standing, understood fact about a future print
decision, not an open question. BACKLOG-2026-09-07.md's B8 row is closed:
its acceptance line, "every built deck's card count is a multiple of 18, or
the warning names why it is deliberately not", is met by this decision plus
the gate-message change below.

**This is not a new call.** Every one of the five generators already says so
in its own source, written the same day each deck shipped and never
reopened: `ops/cardtext/build_entryway_deck.py` (lines 68-77): "This room
ships as a free typeset page, the same stage Kitchen shipped at before any
print-on-demand decision was made, so the budget here is instead the honest
count of what this room's own corpus... produce[s]... If this room becomes a
paid printed product later, the print-tier question is real and unresolved,
and belongs to that decision, not this one." `build_garage_deck.py`,
`build_home_office_deck.py`, `build_laundry_room_deck.py` and
`build_primary_bathroom_deck.py` each carry the equivalent sentence.
**BACKLOG-2026-09-07.md's own B8 row directly contradicts its siblings'
source code**: it reads "Two directions, not one: trim Primary Bathroom and
Garage back under 72... and FILL Entryway's 15 unbought slots, which cost
nothing extra to print", the exact padding-for-print-economics move every
generator's own comment says explicitly belongs to a later, unmade decision.
Five PM check-ins and scheduled cycles between 2026-09-25 15:0x and 18:2x
each correctly deferred acting on B8 as written, calling it "real editorial
judgement" too large for a triage slot; the actual defect was that B8 was
asking for the wrong thing, not that nobody had gotten to it.

**Rationale.** Trimming Garage or Primary Bathroom to 72 today would mean
deleting real, corpus-diagnosed root-cause and friction content (both rooms'
overage is concentrated in root causes: 16 each, against the 12-13 the
smaller rooms use, because a garage and a primary bathroom genuinely surface
more of the shared 17-cause vocabulary than an entryway does) for a print
cost that does not exist yet: nothing here has ever been printed, and
printing itself is already HOLD-gated behind a first sale by prior decisions
in this file and in `BACKLOG-2026-09-07.md`. Filling Entryway, Home Office or
Laundry Room to 72 would require genuinely authoring 15, 6 and 5 new cards
respectively, each with the same real, Manual-grounded prose every existing
action/event card carries (verified directly: no unused derivable content
remains in any of the three rooms' `content.json`, every zone already
supplies exactly 3 frictions and one `first_15` action, the same ceiling
Kitchen's own zones hit before its 4 whole-room actions and extra causes were
hand-authored). Manufacturing that content only to round a page count to a
print-economics multiple, with no buyer and no print order in sight, is
exactly the "content volume is not the goal" and "no thin content" pressure
`CLAUDE.md` sections 9 and 51 warn against, and it would take real authoring
time (Kitchen's own equivalent build was costed at 5.75 days) away from
higher-ranked, traffic-and-conversion work currently unblocked nowhere else
in this backlog.

**Alternatives.** Trim Garage/Primary Bathroom now and fill the other three
now, per B8's literal text: rejected for the reasons above, and because it
would reverse a decision each generator's own author already made and
recorded, without new evidence to justify reversing it. Leave B8 exactly as
written for a future cycle to eventually attempt: rejected per `CLAUDE.md`
0.2, "do not report a problem twice that you could have fixed once"; five
cycles had already re-read and re-deferred it. Silence the print-tier warning
entirely: rejected, because the underlying fact (these five counts are not
print-ready) stays true and worth surfacing the day someone opens a
print-on-demand quote.

**Consequences.** `ops/preflight.py`'s `gate_deck_print_tiers` warning message
now names this decision directly, so a future reader sees the deliberateness
inline rather than having to find this file first. No deck content changes;
no price, product or site page touched. `BACKLOG-2026-09-07.md` B8 marked
closed-by-decision rather than left in the "Now" section to be re-picked up
a sixth time.

**Evidence.** Direct read of all five `ops/cardtext/build_*_deck.py` budget
comments (tier 2, the generators' own source). `ops/cardtext/derive_room_deck.py`
run directly against Entryway, Home Office and Laundry Room confirming no
unused derivable corpus content remains (tier 2, live tool output). Card-type
breakdowns for all six decks recomputed directly from the committed
`ops/cardtext/*-deck.json` files rather than trusted from any prior summary
(tier 2). `ops/NIGHTLY-LOG.md`'s five 2026-09-25 PM check-ins between 15:0x
and 18:2x, each independently naming B8 as the standing unblocked item and
declining to act on it in a short slot (tier 7, corroborating evidence for
the repeated-deferral claim only).

**Revisit when.** A specific room's deck gets a real print order or a
concrete print-on-demand listing is about to be built. At that point the
print-tier question is real for that one room, and should be sized and
scoped like Kitchen's own original build, not squeezed into the slot that
raises it. Nothing here blocks that future work; it only stops the current,
contentless version of the question from being re-asked in the meantime.

## D-028 | 2026-09-30 | The MCP server has never run; the corpus stays in sync and the build stays green, but deploying and exposing it is an owner decision, not an autonomous one

**Decision.** Keep `mcp/content.json` byte-identical to the manual corpus and
keep `publish-mcp.yml` publishing the image, and do NOT start the container
autonomously. The question of whether 6S Success runs a public MCP endpoint is
escalated to the owner as `OWNER-ACTIONS.md` item 21.

**Corrected 2026-09-30, this operator, same day.** This decision cited the
wrong number, 20, for that file's real MCP item: 20 is a different,
unrelated task there ("Add one link to each of the 12 published video
descriptions"). The real MCP item in
that file is numbered 21. Checked directly against the live file rather than
assumed correct because it was written the same day.

**What was found, against production rather than inferred from this
repository.** Read over ssh on 2026-09-30:

- `docker ps -a` on the VPS lists exactly one 6S container, the website.
  There is no `6s-mcp` container, running or stopped.
- Port 8974, which `mcp/docker-compose.yml` binds, is not listening.
- The image was not even present on the host.
- No file in this repository names an endpoint a client could connect to. No
  hostname routes to 8974 in the proxy.

Meanwhile `publish-mcp.yml` has been building and publishing
`ghcr.io/klingdom/6s-success-mcp:latest` successfully on every content change
(three green runs on 2026-09-29 alone), `gate_mcp_corpus_current` enforces a
byte-identical 1.1 MB copy of the corpus, and `gate_mcp_corpus_current`'s own
docstring asserted that "the live server (deployed 2026-08-31,
watchtower-updated on push) was answering real MCP queries". That sentence was
false and appears always to have been. It is corrected in place, because a
claim about production inside the file that runs every other gate is worse
than no claim.

**Why not simply deploy it.** Two reasons, and the second is the one that
settles it.

1. It would achieve nothing measurable. An MCP server with no proxy route, no
   DNS name, no registry listing and no configured client has no users. Running
   it would convert "not deployed" into "deployed and still unused", which
   looks like progress and is not.
2. The only reason to run it is to expose it, and exposing it puts a new
   unauthenticated service on a VPS shared with Ledgerium AI and Compassion
   Benchmark. `AUTONOMY.md` puts infrastructure at YELLOW and new public
   surface closer to the owner than to an operator. The content it would serve
   is already public, so the risk is not disclosure; it is an additional
   listening process on somebody else's production box.

**Evidence that the option is real when he wants it.** Capacity checked the
same session: 4.4 GB of 7.9 GB available, 56 GB of disk free, 15 containers
running, port 8974 free, and `docker pull ghcr.io/klingdom/6s-success-mcp:latest`
succeeded on the host, so the image is public and present now. Starting it is
one `docker compose up -d` from `mcp/docker-compose.yml`. Exposing it is a
proxy host in Nginx Proxy Manager, which is his UI.

**Alternatives considered.**

- *Deploy and expose it now.* Rejected: see reason 2. Not an operator call.
- *Retire the pipeline* (delete `mcp/`, drop the gate and the workflow).
  Rejected: the corpus copy is cheap, the gate is cheap, the image builds in
  under a minute, and an MCP endpoint is a genuine answer-engine distribution
  channel for a corpus of 114 zones. Retiring it would destroy a real option to
  save a trivial cost, and the access log shows retrieval crawlers for three
  different AI products already fetching this site.
- *Keep it and say nothing.* Rejected: that is the state that produced a false
  claim about production in the first place.

**Consequences.** CI keeps building an image nobody runs, which is honest and
nearly free. The gate keeps two files identical, which is the only thing that
makes a future deployment safe rather than a surprise. The owner gets one
decision with the facts and the capacity check already done.

**Revisit condition.** Any of: the owner approves item 20; a client (a
Claude Desktop config, an MCP registry listing, an integration) genuinely
wants the endpoint; or the corpus-sync gate starts costing more than it saves.
If the answer is no, retire `mcp/` and `publish-mcp.yml` together rather than
leaving a published image with no purpose.

## D-029 | 2026-10-03 | S1-S4 (the structured `sustain_detail` schema) are dropped, not deferred; the prose Sustain pass already covers the content gap and no distribution exists to protect with a stricter gate

**Decision.** Drop S1, S2, S3 and S4 from `PLAN-MICROZONES-DECKS-APP.md` as
originally scoped. Do not add a `sustain_detail` object (six typed fields, a
closed cadence list, a `drift_signal` noun check, a 10-minute recovery
ceiling) to the corpus schema, and do not re-author any zone's Sustain pass
into that structured form.

**Why this was open instead of already closed.** A 2026-09-09 cycle measured
S1-S4 against the real corpus and found the content half of the problem
already solved by a concurrent prose rewrite (all 114 `passes.sustain`
strings 87 to 106 words, recovery language in 102 of 114) while the
structured, machine-checkable schema S1 itself asks for did not exist (0 of
114). It recommended re-scoping S1 or dropping it in favour of Epic 3
(traffic) work, and left the question open rather than deciding. Nobody
revisited it for 24 days; it sat in `STATUS.md` as a dangling "recommend"
with no owner and no gate, the exact shape `CLAUDE.md` 0.8 ("do not add ideas
faster than you close them") warns about, just for a decision instead of a
defect.

**What changed, and what did not.** The alternative the 2026-09-09 note
pointed to, Epic 3 traffic work, is itself done now: `BACKLOG-2026-09-07.md`
rows A11, A13, A14, A15 and A18 all shipped between 2026-09-20 and
2026-10-02, closing the keyword-cluster gaps the harvest named. What has not
changed is the reason S1 would be worth 0.5 to 3.5 days: distribution. A
Umami read on 2026-09-29/30 showed 7 to 14 visitors a week across the whole
site (one 20-minute unidentified burst excluded); Search Console is still
unverified (`OWNER-ACTIONS.md`, item 2), so no impressions read exists either.
`BACKLOG-2026-09-07.md` section 1b states the test this repository already
applies to new work: "does this help somebody arrive, or does it improve
something nobody is looking at yet." A stricter build-time gate on a page
structure that already reads correctly, with no measured reader behind it
and no search-visibility story for it, is the second kind. It is also the
same conclusion `GOALS.md` rule 1 (distribution beats production) and
`BACKLOG-2026-09-07.md` section 5 ("Hold: correct, but ahead of the
constraint") already apply to everything else at this stage.

**Alternatives considered.**

- *Re-scope S1 narrower* (e.g. just a `cadence` enum, dropping the other five
  fields). Rejected for now: even a narrow version re-authors 114 zones' worth
  of already-adequate prose a second time for a readership that does not yet
  exist to benefit from the stricter check. The honest narrow version of this
  work is "wait for readers," not "do less of it."
- *Leave it open as a recommendation.* Rejected: that is the state that
  produced a 24-day-old dangling question with no owner and no gate. A
  decision that is never made is still a decision, just an unrecorded one.
- *Do it anyway, since the product philosophy (`CLAUDE.md` section 6)
  supports Sustain depth.* Rejected: the philosophy argument was already
  weighed and did not change between 2026-09-09 and today; what would change
  it is readers, not time passing.

**Consequences.** The Sustain pass stays prose-only on all 114 zones, same as
today; nothing customer-facing changes. `PLAN-MICROZONES-DECKS-APP.md`'s S1-S4
rows are marked DROPPED rather than left as unscoped backlog. Workstream 3 in
`STATUS.md` closes, freeing a WIP slot under `CLAUDE.md` section 18.

**Revisit condition.** Either: Search Console is verified and produces a real
impressions read, or zone pages show genuine human entrances (more than a
handful of sessions in a 30-day window) in the Umami database. This is the
same condition `DECISIONS.md` D-021/D-026 already use to gate M6 (the
remaining 102 zones' diagnosis layer), since both ask the same underlying
question: is anyone reading the pages this would protect.

---

## D-030 | 2026-10-02 | The two "dollar tree" keyword-gap queries stay uncovered; writing the brand name into page copy to chase them is declined

**Decision.** `pantry organization ideas dollar tree` and `kitchen
organization ideas dollar tree`, both in `ops/keyword-demand.json`'s `gap`
tier, stay uncovered. Do not add the words "Dollar Tree" to
`site/pantry-deck.html` or `site/kitchen-deck.html`, their also-called
tables, or any FAQ entry, to chase these two autosuggest phrases.

**Why.** Both queries name a specific retail brand this site has no
relationship with. `CLAUDE.md` section 9 calls for concrete, specific
content, not keyword-stuffing, and section 11 rules out manipulating search
engines; writing a competitor's trademark into page copy purely because an
autosuggest API predicted it is exactly that trade, for two queries out of
2,827 measured. The honest generic equivalent, "dollar store," does not
share the literal word "tree" with the brand phrase, so the project's own
bag-of-words scorer correctly cannot and should not count these as covered
by generic wording either; that is the scorer working as intended, not a
gap in it.

**First made:** a 2026-10-02 operator cycle, closing the rest of the same
Kitchen/Pantry keyword cluster (`kitchen organization ideas for pots and
pans`, `pantry organization ideas for wire shelving`) while declining these
two, recorded only in `ops/NIGHTLY-LOG.md`. **Promoted here 2026-10-04**
after a later PM check-in re-surfaced the same two queries as an open,
unscoped item ("the 'dollar tree' retailer gap, which needs a scope call")
without finding the earlier decision, because nothing outside a 49,000-line
log named it. That is the defect this entry exists to prevent: a settled
decision with real reasoning behind it, invisible to the next cold read.

**Alternatives considered.**

- *Use the generic "dollar store" wording to pick up adjacent, non-branded
  search intent.* Still open as a legitimate, separate idea (budget-retailer
  organizing content in general), but it covers a different, broader query
  and should be evaluated on its own evidence, not justified as a stand-in
  for these two branded phrases.
- *Write the brand name in once, in a single FAQ answer, as a factual
  reference rather than a heading.* Rejected: the query volume (2 of 2,827
  measured queries) does not clear the bar for spending the trademark/SEO
  trade-off either way, and `CLAUDE.md` section 11 does not carve out an
  exception for FAQ placement.

**Consequences.** `kitchen-deck.html` and `pantry-deck.html` keep their
current titles and also-called entries; `ops/keyword_demand.py`'s scorer
continues to report these two rows as `gap`, correctly, and that is not a
defect to fix on sight.

**Revisit condition.** New evidence that the "dollar tree"-specific phrasing
(not the generic "dollar store" variant) represents materially more than 2
of ~2,800 measured queries, or a product/partnership reason to reference the
brand by name exists. Until then, a future cold read should treat these two
rows as closed, not as an unscoped opportunity.

## D-031 | 2026-10-14 | Basement and attic demand is answered as two method guides, not two new corpus rooms

**Decision.** `BACKLOG-2026-09-07.md` 1b parked basement (21 queries, 0
covered) and attic (16, 0 covered) as an owner decision, because adding a
room to `content/manual/source/content.json` changes the product's own
definition: zone pages, a deck, the book, the Manual and the app corpus.
On 2026-10-14 Phil directed "improve and expand the site". That settles the
question of whether to expand, but not the scope. The scope chosen was the
cheap one 1b itself described: two hand-maintained articles,
`/articles/how-to-organize-a-basement` and `/articles/how-to-organize-an-attic`,
that apply the six-S method to each space's own zones and link into the
existing laundry, workshop, family room, stair, backstock and garage
overhead-storage zone pages that a basement or attic actually borrows.

**Rationale.** 37 of about 2,800 measured queries do not justify two new
rooms across six products. They do justify two genuinely useful pages,
especially because both spaces carry safety content no page on the site
covered: utility clearances, water checks and radon in the basement, and
structural load, trusses, heat damage and ventilation in the attic. That is
the Safety pass, which is this method's point of difference.

**Evidence.** `ops/keyword-demand.json`, harvested 2026-10-13: every
basement and attic row was `gap` or `partial`, none `covered`. Live
analytics read 2026-10-14: 7 visitors in 7 days, 2 Google referrals in 30
days, so this is a bet on discovery, not a response to existing traffic.

**Honesty constraints applied.** Neither page claims the Print Pack covers
a basement or attic; both say in so many words that it does not. No
clearance or load figure is invented. The pages defer to the equipment
label, the installer, or a structural professional, and cite the EPA only
where its recommendation is real (indoor humidity below 60 percent, ideally
30 to 50; test every home for radon).

**Alternatives.** Two full corpus rooms (rejected on cost against 1.3% of
demand). One combined "basement and attic" page (rejected: the two spaces
fail for opposite reasons, water against heat and weight, and searchers ask
about them separately).

**Measure.** A re-harvest (weekly `keyword-demand.yml`) should move the 37
rows off `gap`. The real test is any Umami pageview on either URL with a
search referrer within about 8 weeks.

**Revisit condition.** If either page draws organic arrivals that convert
into quest starts or purchases, author basement and attic as real corpus
rooms. If neither page has a single organic arrival by 2026-12-15, stop
adding pages for adjacent spaces.

## D-032 | 2026-10-14 | Photos API built private-by-default and method-grounded; deploying it and choosing a vision provider are the owner's call

**Decision.** Phil asked for "a place that users or AI agents or smartphone
apps can store before and after pictures" and "a mechanism to analyze images
and comment on steps to take based on micro zone and item methodology." Built
as `photos/` (see `PHOTOS-API.md`): capability-token sessions with no accounts,
re-encoding that removes EXIF and GPS, immediate delete, 90-day purge, and an
analysis whose output is filtered to the zone's own passes, surfaces, root
causes and done-looks-like standard.

**Why it stops short of production.** `AUTONOMY.md` puts file uploads and a
new AI processing provider in YELLOW (Product, Security and QA review), and
section 27 makes household photos private by default. D-028 already
declined to put a new unauthenticated service on a VPS that also carries
Ledgerium and Compassion Benchmark without the owner choosing to. And the
vision provider needs an API key and a spend decision this repository cannot
make. So the build stops where a single owner step turns it on.

**Alternatives.** On-device only, photos kept in the browser (more private,
but useless to agents and apps and impossible to analyze without sending the
image somewhere anyway). Accounts with login (heavier, more data held, no
customer yet to justify it). Letting the model write the instructions freely
(rejected: it would contradict the published method and could give unsafe
cleaning chemistry).

**Measure.** Once live: sessions created, photos stored, analyses run,
`dropped_as_outside_method` per analysis (a rising number means the prompt or
the model is drifting), and quest progress from people who used it.

**Revisit.** If the security review finds the capability model insufficient,
or if anybody asks for photos to persist across devices, revisit accounts.

**Updated 2026-10-15: the independent security review happened, and the
capability model itself held up.** A different session (not the one that
built this) read every file in `photos/` adversarially. Session/token auth,
path handling, and the vision call were all confirmed sound (constant-time
compare, 144/256-bit capability entropy, pid resolved only through a
server-held dict so no path string from a request ever reaches the
filesystem unchecked, SSRF not applicable since the vision endpoint is a
hardcoded constant). Four real gaps were found and fixed the same day, none
in the capability model itself: a decompression-bomb memory DoS (found by
the building session's own first pass, fixed before the independent review
started), an unbounded vision-API spend path via session/address rotation,
a disk-exhaustion DoS whose blast radius was the whole shared VPS
(Ledgerium and Compassion Benchmark included, D-028), and rate limits that
lived only in process memory and silently rearmed on every restart. All
four fixed, proved fail-then-pass, detailed in `PHOTOS-API.md`. Two items
were left as documented risk rather than code (model-output text must be
rendered, never `innerHTML`, once a frontend exists; NPM's own access log
may still record session ids in paths). Net effect: the YELLOW gate
`AUTONOMY.md` sets for this kind of change has now been through independent
review once, which is what "Deploy it?" in `OWNER-ACTIONS.md` item 22 was
waiting on; the decision to actually deploy is still the owner's.

## D-033 | 2026-10-22 | Room maps are drawn by the site and numbered in the page's order, not the book's

**Decision.** The eleven room pages with no book photograph led on the
chapter's zone map: a grid of identical empty boxes, each holding only a
number and a zone name, which the list under it already gives. They now lead
on overhead plans drawn by `ops/build_room_maps.py` (walls, doors, the
furniture each zone is, dashed zone outlines, labelled leaders), written to
`ops/room-maps.json` and preferred by `build_zone_pages.py`. Zones are
numbered in `content.json` order, which is the order every room page lists
them, and the zone the page says to start with carries a "start here" tag.

**Why not keep the book's numbering.** The book numbers zones in recommended
working order. On Patio, Workshop and Stair Landing that differs from the
page's list, so the "1" on the map and the "1" in the list directly beneath
it named different zones. The tag keeps the book's advice without breaking
the page. The Patio caption, which leaned on the book's numbering ("the
first one holds you"), is reworded in `CAPTIONS`; the other ten captions are
carried over verbatim and were checked against their tags.

**Alternatives.** Renumber the page lists to the book's order (rejected: 114
zone pages, the quest, the decks and the shop all key on corpus order).
Generate pictures of the rooms (rejected for now: the local model routinely
draws the wrong subject, `PLAN-VISUAL-STRATEGY.md` section 1, and a plan can
be exactly right where a render cannot). Keep the box grid (rejected: it
shows nothing).

**Consequence.** The website's maps now differ from the book's figures for
those eleven chapters. The book is untouched; `ops/room-diagrams.json` and
its importer still hold the book's drawings, and removing a room from
`ROOMS` falls back to them. The same plans also supply the shop pictures for
those room packs (`ops/build_pack_images.py`).

**Measure.** Nothing measurable at current traffic (7 human visitors a week).
Judged against the written standard in `PLAN-VISUAL-STRATEGY.md` section 2.2.
Re-read once room pages have enough views to compare scroll depth past the
lead figure.

**Revisit.** If the book is revised, carry these plans into chapters 40 to 50
rather than keeping two drawings of the same room.

---

## D-034 | 2026-12-03 | Issue #42 closed: cadence cannot be reduced by an autonomous session, so the one-step fix is handed to Phil instead of re-escalated again

**Decision.** Issue #42 (2026-11-20) asked Phil to choose between reducing the
three-times-an-hour PM/operator cadence or accepting its cost while the
backlog stays fully owner-gated. Thirteen days of silence later, with
`ops/NIGHTLY-LOG.md` recording the cost at roughly 1400 commits in 7 days of
"nothing new," this cycle tried to implement the issue's own recommendation
(a) directly rather than escalate an eleventh time. `update_trigger` refused
live: a routine created via the HTTP API (both PM twins, `trig_...VGumL` at
`:40` and `trig_...xPCG` at `:10`) cannot be disabled by any agent session,
only by itself. So this was never really a strategic tradeoff needing Phil's
judgement; it is a tool boundary. Issue #42 is closed, with a comment stating
exactly that, and `OWNER-ACTIONS.md` now carries the two direct links to
disable the twins, leaving the hourly operator (`:43`) untouched.

**Why now, not another re-verification cycle.** CLAUDE.md 0.5 reserves owner
stops for money, contracts, legal commitments, account creation, credentials
not held, irreversible destruction, and unauthorized publishing. Cadence
tuning is none of those; it was escalated anyway because the tool boundary
was not yet known. Finding that boundary is new evidence, not a reopening of
a settled question (CLAUDE.md 21), so closing the issue and converting it to
a plain owner-action does not conflict with that rule.

**Alternatives considered.** Disabling the hourly operator's own routine
instead, since a routine can disable itself: rejected, because that stops
the only remaining autonomous cadence entirely rather than just the
redundant twin, a much larger move than anything the issue asked for.
Leaving the issue open for an eleventh cycle to re-confirm: rejected under
CLAUDE.md 0.2, "a correctly reported problem that nobody acts on costs
exactly as much as an undetected one"; the finding does not change by being
re-measured again.

**Consequence.** Until Phil clicks either link, the cadence is unchanged and
the cost keeps accruing; this decision does not reduce it, it only removes
the false appearance that an autonomous session could.

**Measure.** `ops/NIGHTLY-LOG.md`'s commit-rate framing, once either twin is
disabled, should show roughly a two-thirds drop in same-state "nothing new"
entries per day.

**Revisit.** If a future session gains the ability to update routines it did
not create, or Phil replies on the GitHub issue (now closed, so watch for a
reopen or a new comment instead), re-check whether the fix can be finished
without him.
