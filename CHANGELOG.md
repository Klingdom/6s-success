# CHANGELOG.md

## 6S Success Canonical Change History and Release Intelligence Standard

**Document role:** Canonical record and governance standard for
meaningful changes across 6S Success\
**Status:** ACTIVE\
**Owner:** Founder / Owner\
**Operational steward:** Claude Code autonomous operating system\
**Primary contributors:** GitHub Manager, Hostinger VPS/Docker Manager,
DevOps/SRE, Product, Home Quest, Content, Data, Commerce, Services,
Security, AI/ML, and other domain agents\
**Last updated:** 2026-12-03

------------------------------------------------------------------------

# 1. Purpose

`CHANGELOG.md` records meaningful changes to the 6S Success business,
product, customer experience, content, data, infrastructure, autonomous
operating system, procurement architecture, services, and commercial
system.

It exists to answer:

> **What changed, when did it change, why did it change, what evidence
> or decision drove it, what systems and customers were affected, how
> was it verified, and what should we watch next?**

This is not a raw Git commit log.

It is the executive and operational history of changes that matter.

------------------------------------------------------------------------

# 2. Core Principle

``` text
CHANGE
  ↓
WHY
  ↓
IMPLEMENTATION
  ↓
VERIFICATION
  ↓
CUSTOMER / BUSINESS EFFECT
  ↓
LEARNING
  ↓
NEXT ACTION
```

A change is not complete merely because code was merged or a document
was edited.

------------------------------------------------------------------------

# 3. Relationship to Other Canonical Files

This file integrates with:

``` text
CLAUDE.md
BUSINESS.md
STRATEGY.md
AUTONOMY.md
METRICS.md
DASHBOARD.md
DATA-SOURCES.md
DATA-CONTRACTS.md
STATUS.md
ROADMAP.md
BACKLOG.md
DECISIONS.md
LEARNINGS.md
RISKS.md
EXPERIMENTS.md
EXECUTIVE-BRIEF.md
RUNBOOK.md
INCIDENTS.md
PRODUCT-CATALOG.md
CONTENT-CATALOG.md
```

`CHANGELOG.md` should point to those sources rather than duplicating
their full content.

------------------------------------------------------------------------

# 4. What Belongs in the Changelog

Record changes that materially affect one or more of:

``` text
customer experience
product behavior
business model
commercial offer
pricing
Home Quest
cards
quests
rooms/micro-zones
services
procurement
kits
content
book/manuals
data definitions
analytics
AI behavior
agent behavior
autonomy
security/privacy
production
GitHub/deployment
VPS/Docker
database
integrations
executive dashboard
canonical operating standards
```

------------------------------------------------------------------------

# 5. What Does Not Belong

Do not record every:

``` text
typo
formatting adjustment
minor refactor
dependency patch with no material effect
internal scratch note
temporary local experiment
routine automated refresh
individual social copy edit
```

unless the change is operationally meaningful.

------------------------------------------------------------------------

# 6. Changelog vs Git History

Git answers:

``` text
Which files changed?
Which commit?
Who committed?
```

The canonical changelog answers:

``` text
Why did the change matter?
What business/product capability changed?
What was the expected outcome?
How was it verified?
What should the owner know?
```

Both are required.

------------------------------------------------------------------------

# 7. Changelog vs Decisions

`DECISIONS.md` records important choices and rationale.

`CHANGELOG.md` records what actually changed.

Example:

``` text
DECISION:
Use Entryway as the first Home Quest validation environment.

CHANGE:
Entryway deck/card architecture implemented as the prototype
and whole-home expansion gated behind Entryway learning.
```

------------------------------------------------------------------------

# 8. Changelog vs Status

`STATUS.md` describes the current state.

`CHANGELOG.md` explains how the system got there.

------------------------------------------------------------------------

# 9. Changelog vs Incidents

`INCIDENTS.md` records failures and response.

`CHANGELOG.md` records meaningful corrective changes after incidents.

Example:

``` text
INCIDENT:
Quest completion events stopped recording.

CHANGELOG:
Added contract test and production synthetic check for quest.completed.
```

------------------------------------------------------------------------

# 10. Change ID

Every material change should have a stable ID.

Recommended:

``` text
CHG-YYYY-NNNN
```

Example:

``` text
CHG-2026-0001
```

Do not reuse IDs.

------------------------------------------------------------------------

# 11. Change Categories

Use one primary category:

``` text
STRATEGY
BUSINESS
PRODUCT
HOME_QUEST
APP
CONTENT
BOOK
VISUAL
SERVICE
COMMERCE
PROCUREMENT
PRODUCT_CATALOG
DATA
ANALYTICS
AI
AUTONOMY
AGENT
GITHUB
DEVOPS
INFRASTRUCTURE
VPS_DOCKER
DATABASE
SECURITY
PRIVACY
INTEGRATION
METRICS
DASHBOARD
OPERATIONS
DOCUMENTATION
OTHER
```

Secondary tags may be added.

------------------------------------------------------------------------

# 12. Change Types

Use:

``` text
ADDED
CHANGED
IMPROVED
FIXED
REMOVED
DEPRECATED
SUPERSEDED
MIGRATED
ROLLED_BACK
SECURITY
EXPERIMENTAL
```

------------------------------------------------------------------------

# 13. Change Status

Use:

``` text
PLANNED
IN_PROGRESS
DEPLOYED
VERIFIED
PARTIALLY_VERIFIED
ROLLED_BACK
SUPERSEDED
CANCELLED
```

Only `VERIFIED` means the intended result was checked.

------------------------------------------------------------------------

# 14. Impact Level

Use:

``` text
CRITICAL
MAJOR
MODERATE
MINOR
```

Impact reflects importance, not engineering effort.

------------------------------------------------------------------------

# 15. Canonical Change Record

``` yaml
change:
  change_id:
  date:
  title:
  category:
  type:
  status:
  impact:
  summary:
  reason:
  expected_outcome:
  customer_impact:
  business_impact:
  systems_affected:
  rooms:
  micro_zones:
  product_ids:
  content_ids:
  service_ids:
  requirement_ids:
  related_decisions:
  related_backlog:
  related_experiments:
  related_learnings:
  related_risks:
  related_incidents:
  github:
    repository:
    branch:
    pull_request:
    commit:
    release:
  deployment:
    environment:
    version:
    deployed_at:
  verification:
    method:
    result:
    verified_at:
  rollback:
    available:
    method:
  owner:
  implemented_by:
  source_provenance:
  notes:
```

------------------------------------------------------------------------

# 16. Human-Readable Entry Template

``` markdown
## CHG-YYYY-NNNN: [Title]

**Date:**  
**Category:**  
**Type:**  
**Impact:**  
**Status:**  

### Changed

### Why

### Expected Outcome

### Verification

### Customer / Business Impact

### Related
- Decision:
- Experiment:
- Learning:
- Risk:
- Incident:
- GitHub:
- Deployment:

### Watch Next
```

------------------------------------------------------------------------

# 17. Release Entry Template

``` markdown
# Release [Version]: YYYY-MM-DD

## Added

## Changed

## Improved

## Fixed

## Removed / Deprecated

## Data / Metrics

## Infrastructure

## Security / Privacy

## Content

## Verification

## Known Issues

## Owner Attention
```

------------------------------------------------------------------------

# 18. Source of Truth Hierarchy

A changelog entry should be grounded in authoritative evidence.

Preferred order:

``` text
actual production state
deployment/release evidence
GitHub PR/commit
canonical artifact
database migration
owner-approved decision
experiment result
validated learning
```

Do not reconstruct precise implementation facts from conversational
memory when live evidence exists.

------------------------------------------------------------------------

# 19. Historical Reconstruction Rule

The project has substantial prior research and development, but not
every prior activity has a verified date, commit, or production state
available inside this document.

Therefore:

> **Do not fabricate a detailed historical deployment log.**

This file begins with a **Verified/Documented Baseline History**
containing only project milestones that are sufficiently established
from current project records.

When GitHub, VPS/Docker, production, and source artifacts are available,
Claude should reconcile and enrich the history.

------------------------------------------------------------------------

# 20. Historical Confidence

Historical entries may use:

``` text
VERIFIED
DOCUMENTED
INFERRED
UNKNOWN
```

Only `VERIFIED` should be used when direct authoritative evidence has
been inspected.

`DOCUMENTED` means established in project artifacts/conversation history
but not yet reconciled to production/Git history.

Do not present `INFERRED` changes as facts.

------------------------------------------------------------------------

# 21. Baseline Project Evolution

The following is a documented R&D baseline, not a claim that every item
is currently deployed in production.

------------------------------------------------------------------------

# 22. 6S Success Home Edition Established

**Historical confidence:** DOCUMENTED\
**Category:** BOOK / PRODUCT / CONTENT\
**Type:** ADDED

The project established **6S Success: Home Edition** as a practical
household adaptation of 6S for young professionals and families.

Core method:

``` text
Sort
Straighten
Shine
Safety
Standardize
Sustain
```

Editorial direction emphasized practical home use, compassionate
instruction, limited Lean jargon, strong visual communication, and
reusable household systems.

------------------------------------------------------------------------

# 23. Home Edition Visual System Established

**Historical confidence:** DOCUMENTED\
**Category:** VISUAL / CONTENT\
**Type:** ADDED

A recognizable visual system was established around warm, realistic,
Scandinavian-influenced middle-class homes, natural materials,
whitespace, editorial photography/illustration, and a defined color
palette.

Established palette includes:

``` text
Cream       #F7F2E9
Warm White  #FBF7EF
Near Black  #2B2622
Terracotta  #BC4B2A
Honey Amber #DDA63A
Slate Blue   #3C5A6B
Soft Green   #6E8B5B
Soft Oak     #E7C58B
```

------------------------------------------------------------------------

# 24. Room Reset Manual Architecture Added

**Historical confidence:** DOCUMENTED\
**Category:** BOOK / CONTENT\
**Type:** ADDED

Room-specific reset manuals expanded the Home Edition into detailed room
execution.

The system includes room-level chapters, micro-zone guidance,
illustration plans, and figure production.

Recent illustration work adopted a
realistic-photo-concept-to-line-drawing workflow.

------------------------------------------------------------------------

# 25. Micro-Zone Architecture Expanded

**Historical confidence:** DOCUMENTED\
**Category:** PRODUCT / CONTENT\
**Type:** IMPROVED

6S Success evolved from room-level organization toward a more granular
**micro-zone** operating model.

Examples include:

``` text
entryway keys
entryway shoes
mail
bags
bathroom countertop
medicine cabinet
bathroom drawers
under sink
towel storage
laundry sorting
desk cables
pantry categories
closet hanging/folded storage
```

This became foundational to the book, Home Quest, services, app, product
catalog, and photo-analysis concepts.

------------------------------------------------------------------------

# 26. Home Quest Concept Added

**Historical confidence:** DOCUMENTED\
**Category:** HOME_QUEST / PRODUCT\
**Type:** ADDED

The project introduced **6S Success Home Quest**, converting household
6S activities into cards and configurable quests.

Key concepts include:

``` text
room cards
micro-zone cards
6S activity cards
physical and digital cards
card selection
assignment
voluntary selection
random selection
15-90 minute events
individual and group play
```

------------------------------------------------------------------------

# 27. Entryway Selected as Prototype Environment

**Historical confidence:** DOCUMENTED\
**Category:** HOME_QUEST / STRATEGY\
**Type:** CHANGED

Entryway became the primary prototype environment for validating the
Home Quest system.

Entryway card prototypes, front/back designs, room/micro-zone structure,
and beta messaging were developed.

Current strategic direction is to validate Entryway deeply before
indiscriminate whole-home expansion.

------------------------------------------------------------------------

# 28. Whole-Home Master Card Architecture Added

**Historical confidence:** DOCUMENTED\
**Category:** HOME_QUEST / CONTENT\
**Type:** ADDED

The project expanded Entryway concepts into a whole-home master card
list organized around rooms, micro-zones, and 6S activities.

The actual source artifact should be inventoried and migrated into
`CONTENT-CATALOG.md` rather than recreated from memory.

------------------------------------------------------------------------

# 29. Multiplayer Quest App Requirements Added

**Historical confidence:** DOCUMENTED\
**Category:** APP / HOME_QUEST\
**Type:** ADDED

Requirements were developed for a smartphone experience capable of
engaging approximately **1--10 players simultaneously** in configurable,
predetermined, or random activities.

The concept includes cooperative/group execution and game-like
mechanics.

------------------------------------------------------------------------

# 30. Photo-Based Micro-Zone Analysis Added

**Historical confidence:** DOCUMENTED\
**Category:** APP / AI / PRODUCT\
**Type:** ADDED

The app concept evolved to allow customers to upload or take photos of
household micro-zones.

Intended flow:

``` text
capture/upload
 ↓
identify room/micro-zone/items/functions
 ↓
analyze current state
 ↓
recommend 6S activities
 ↓
identify supplies if needed
 ↓
provide step-by-step execution
 ↓
verify result
```

The architecture explicitly requires caution around AI certainty and
household privacy.

------------------------------------------------------------------------

# 31. Digital Inventory Concept Added

**Historical confidence:** DOCUMENTED\
**Category:** APP / PRODUCT\
**Type:** ADDED

A digital household inventory concept was developed:

``` text
photo item
identify item
identify primary function
identify room/micro-zone
keep / donate / move / store
guide storage selection
```

------------------------------------------------------------------------

# 32. UPC and Consumables Management Added

**Historical confidence:** DOCUMENTED\
**Category:** APP / COMMERCE / PRODUCT\
**Type:** ADDED

The inventory concept expanded to support:

``` text
UPC scanning
placement
quantity
consumable min/max
replenishment trigger
quick reorder
```

Purchasing remains subject to customer/owner authority.

------------------------------------------------------------------------

# 33. Label Ecosystem Added

**Historical confidence:** DOCUMENTED\
**Category:** PRODUCT / CONTENT\
**Type:** ADDED

6S Success developed a labeling ecosystem including Phomemo M02 use
cases, location/category labels, QR inventory labels, and visual-control
concepts across rooms and micro-zones.

------------------------------------------------------------------------

# 34. Gridfinity / 3D Printing Ecosystem Added

**Historical confidence:** DOCUMENTED\
**Category:** PRODUCT / PRODUCT_CATALOG\
**Type:** ADDED

Whole-home modular storage R&D was added around Bambu Lab 3D printing
and Gridfinity-style modular systems.

Priority environments included:

``` text
entryway
desk/office
bathroom
other compatible micro-zones
```

A key-tray module was an early prototype target.

------------------------------------------------------------------------

# 35. Home Services Business Expanded

**Historical confidence:** DOCUMENTED\
**Category:** SERVICE / BUSINESS\
**Type:** ADDED

6S Success expanded beyond DIY content into a home organization and
cleaning service concept.

The service architecture includes Shine/cleaning, decluttering,
organization, micro-zone resets, safety, visual control, and related
value-added services.

Shine was explored as a potential entry service that could create
near-term revenue and lead into broader 6S services.

------------------------------------------------------------------------

# 36. Brand Architecture Improved

**Historical confidence:** DOCUMENTED\
**Category:** BUSINESS / CONTENT / VISUAL\
**Type:** IMPROVED

Brand R&D included a simplified circular 6S Success identity and the
tagline:

``` text
Simple systems. Better living.
```

Visual simplification and clearer service communication became
priorities.

------------------------------------------------------------------------

# 37. Product and Service Kit Architecture Expanded

**Historical confidence:** DOCUMENTED\
**Category:** PROCUREMENT / COMMERCE / SERVICE\
**Type:** ADDED

Product/supply lists were expanded to support documented services and
room/micro-zone resets.

The objective became linking each activity/service to the exact
cleaning, organization, storage, visual-control, and safety inputs
required.

------------------------------------------------------------------------

# 38. Whole-Home Procurement V8 Established

**Historical confidence:** DOCUMENTED\
**Category:** PROCUREMENT / PRODUCT_CATALOG\
**Type:** ADDED

A canonical procurement artifact was established:

``` text
6S_Success_Whole_Home_Procurement_Kit_Master_V8.html
```

V8 became the baseline/source file for subsequent procurement
development.

------------------------------------------------------------------------

# 39. Whole-Home Procurement V9 Established

**Historical confidence:** DOCUMENTED\
**Category:** PROCUREMENT / PRODUCT_CATALOG / COMMERCE\
**Type:** IMPROVED

V9 evolved the procurement architecture into:

``` text
6S_Success_Whole_Home_Tiered_Procurement_Master_V9.html
```

Documented characteristics include:

``` text
117-product procurement master
156-requirement mapping
$199 tier
$299 tier
$499 tier
exact quantities
BOM economics
fallback products
affiliate-readiness fields
requirement coverage
margin/retail-price fields
```

V9 remains the procurement migration baseline until reconciled into the
structured product catalog.

------------------------------------------------------------------------

# 40. Tiered Commercial Kit Hypothesis Added

**Historical confidence:** DOCUMENTED\
**Category:** COMMERCE / PROCUREMENT\
**Type:** ADDED

Nested commercial kit concepts were established at:

``` text
$199
$299
$499
```

These remain commercial hypotheses requiring customer-demand and
full-economics validation.

------------------------------------------------------------------------

# 41. Autonomous Claude Code Operating Model Added

**Historical confidence:** DOCUMENTED\
**Category:** AUTONOMY / AI / OPERATIONS\
**Type:** ADDED

The project expanded toward an autonomous Claude Code operating system
capable of:

``` text
understanding business context
managing backlog/roadmap
monitoring health
working through specialized agents
using GitHub
managing VPS/Docker
measuring outcomes
surfacing executive information
continuously improving
```

------------------------------------------------------------------------

# 42. Specialized GitHub Manager Agent Added

**Historical confidence:** DOCUMENTED\
**Category:** AGENT / GITHUB\
**Type:** ADDED

A dedicated GitHub management/optimization sub-agent was developed to
improve repository health, change control, CI/CD awareness, code
governance, and traceability.

------------------------------------------------------------------------

# 43. Specialized Hostinger VPS/Docker Manager Agent Added

**Historical confidence:** DOCUMENTED\
**Category:** AGENT / VPS_DOCKER\
**Type:** ADDED

A dedicated Hostinger VPS/Docker project-management sub-agent was
developed for infrastructure health, container operations, deployments,
recovery, and operational optimization.

------------------------------------------------------------------------

# 44. DevOps Agent Architecture Updated

**Historical confidence:** DOCUMENTED\
**Category:** AGENT / DEVOPS\
**Type:** IMPROVED

The broader DevOps/SRE agent architecture was updated to work with the
specialized GitHub and Hostinger VPS/Docker agents rather than
duplicating their responsibilities.

------------------------------------------------------------------------

# 45. Canonical Non-Agent Operating System Added

**Historical confidence:** DOCUMENTED\
**Category:** AUTONOMY / DOCUMENTATION\
**Type:** ADDED

A canonical set of non-agent Markdown files was defined so Claude can
operate with persistent business, strategic, operational, data, risk,
product, and executive context.

The original baseline contains 21 files:

``` text
CLAUDE.md
BUSINESS.md
STRATEGY.md
AUTONOMY.md
METRICS.md
DASHBOARD.md
DATA-SOURCES.md
DATA-CONTRACTS.md
STATUS.md
ROADMAP.md
BACKLOG.md
DECISIONS.md
LEARNINGS.md
RISKS.md
EXPERIMENTS.md
EXECUTIVE-BRIEF.md
RUNBOOK.md
INCIDENTS.md
PRODUCT-CATALOG.md
CONTENT-CATALOG.md
CHANGELOG.md
```

------------------------------------------------------------------------

# 46. Executive Dashboard Architecture Added

**Historical confidence:** DOCUMENTED\
**Category:** DASHBOARD / DATA / AUTONOMY\
**Type:** ADDED

The autonomous operating model includes an executive dashboard intended
to provide near-real-time owner visibility into business and system
health.

The dashboard should prioritize decisions, exceptions, risks, customer
evidence, revenue/commercial signals, experiments, system health, and
autonomous work rather than vanity metrics.

------------------------------------------------------------------------

# 47. Metrics and Data Governance Added

**Historical confidence:** DOCUMENTED\
**Category:** METRICS / DATA\
**Type:** ADDED

Canonical metric definitions, data-source mapping, and data-contract
architecture were established to prevent autonomous decisions from
relying on ambiguous or inconsistent measures.

------------------------------------------------------------------------

# 48. Risk Management Standard Added

**Date:** 2026-08-17 baseline\
**Historical confidence:** DOCUMENTED\
**Category:** OPERATIONS / AUTONOMY\
**Type:** ADDED

`RISKS.md` established the canonical risk-management framework.

High-priority themes include:

``` text
architecture outrunning validation
Entryway outcomes not yet sufficiently proven
autonomy complexity outrunning value
multiple sources of truth
household-image privacy
AI overstatement
deployment failure
measurement failure
security/secrets
backup/restore
commerce trust
kit economics
physical production
founder dependency
```

------------------------------------------------------------------------

# 49. Incident Management Standard Added

**Date:** 2026-08-17 baseline\
**Historical confidence:** DOCUMENTED\
**Category:** OPERATIONS / DEVOPS\
**Type:** ADDED

`INCIDENTS.md` established:

``` text
severity
classification
incident command
containment
mitigation
recovery
verification
postmortem
corrective/preventive actions
historical reconstruction rules
```

It explicitly recognizes measurement failures as potentially
strategically material.

------------------------------------------------------------------------

# 50. Product Catalog Standard Added

**Date:** 2026-08-17 baseline\
**Historical confidence:** DOCUMENTED\
**Category:** PRODUCT_CATALOG / PROCUREMENT\
**Type:** ADDED

`PRODUCT-CATALOG.md` established the canonical architecture connecting:

``` text
room
micro-zone
desired function
requirement
6S activity
card/quest
product class
specific product
substitute
kit
service
outcome
Sustain
```

It requires migration from the actual V9 artifact rather than
fabrication from memory.

------------------------------------------------------------------------

# 51. Content Catalog Standard Added

**Date:** 2026-08-17 baseline\
**Historical confidence:** DOCUMENTED\
**Category:** CONTENT\
**Type:** ADDED

`CONTENT-CATALOG.md` established the architecture for canonical
knowledge and derivatives across:

``` text
book
Room Reset Manuals
Home Quest
cards
quests
app
website
SEO/AEO
services
products
labels
social
visual assets
```

Core principle:

``` text
CREATE CANONICAL KNOWLEDGE ONCE
REUSE IT INTELLIGENTLY
MEASURE WHETHER IT HELPS
```

------------------------------------------------------------------------

# 52. Changelog Standard Added

**Date:** 2026-08-17\
**Historical confidence:** VERIFIED BY THIS ARTIFACT\
**Category:** OPERATIONS / DOCUMENTATION\
**Type:** ADDED

This file completes the original 21-file canonical non-agent baseline.

The next phase should move from creating governance documents toward
connecting them to live systems and validating that Claude actually uses
them.

------------------------------------------------------------------------

# 53. Current Canonical Baseline Status

As of this baseline:

``` text
21 / 21 ORIGINAL NON-AGENT CANONICAL FILES DEFINED/CREATED
```

This does not mean the autonomous operating system is finished.

It means the initial documentation/control plane is now established.

------------------------------------------------------------------------

# 54. Next Phase: From Documents to Operating System

Priority should now shift toward:

``` text
1. inventory actual files and repositories
2. verify canonical versions
3. connect GitHub
4. inspect production architecture
5. inspect Hostinger VPS/Docker
6. map databases and integrations
7. verify analytics/events
8. populate executive dashboard from live sources
9. migrate V9 product data
10. migrate Entryway/content assets
11. implement automated health/integrity checks
12. run autonomy acceptance tests
```

------------------------------------------------------------------------

# 55. Near-Term Change Priorities

The highest-value future changelog entries should represent actual
operating improvements such as:

``` text
live GitHub repository map completed
production deployment path verified
VPS/Docker topology verified
backup restore tested
Entryway analytics instrumented
first real beta cohort launched
first verified quest outcomes collected
first Sustain measurement collected
V9 migrated into structured catalog
content catalog populated from actual assets
executive dashboard connected to live data
```

------------------------------------------------------------------------

# 56. Change Verification

Verification should match the change.

## Code

``` text
tests
deployment
health check
customer-flow check
```

## Data

``` text
schema validation
event validation
reconciliation
dashboard check
```

## Content

``` text
canonical review
published rendering
link/product integrity
customer usability where appropriate
```

## Procurement

``` text
BOM reconciliation
quantity validation
availability
margin
coverage
```

## Agent

``` text
acceptance scenario
authority check
context check
failure handling
```

------------------------------------------------------------------------

# 57. Production Change Rule

A production change should normally capture:

``` text
GitHub reference
deployment reference
environment
verification
rollback capability
```

Do not call a merge a deployment.

------------------------------------------------------------------------

# 58. Database Change Rule

Database changes should record:

``` text
migration
compatibility
backup/recovery considerations
application dependency
verification
rollback/forward-fix strategy
```

------------------------------------------------------------------------

# 59. AI / Prompt Change Rule

Material changes to AI behavior should record:

``` text
model/prompt/config affected
expected behavior change
evaluation performed
safety implications
cost implications
customer impact
```

Prompt changes can be production changes.

------------------------------------------------------------------------

# 60. Agent Change Rule

When changing an agent:

``` text
responsibility
authority
inputs/context
tools
outputs
escalation
acceptance tests
```

must be evaluated.

Do not optimize one agent in a way that creates overlapping ownership.

------------------------------------------------------------------------

# 61. Autonomy Change Rule

Changes that expand Claude's authority require explicit attention.

Record:

``` text
old authority
new authority
reason
guardrails
rollback
owner approval if required
```

------------------------------------------------------------------------

# 62. Dashboard Change Rule

When dashboard metrics change, record:

``` text
metric added/removed
definition
source
decision supported
freshness
historical comparability
```

Avoid silently redefining metrics.

------------------------------------------------------------------------

# 63. Metric Definition Change

If a metric formula changes:

``` text
OLD DEFINITION
NEW DEFINITION
EFFECTIVE DATE
HISTORICAL RESTATEMENT?
WHY
```

must be documented.

------------------------------------------------------------------------

# 64. Product Catalog Change Rule

Material product changes should capture:

``` text
product_id
product class
substitute
kit impact
requirement impact
cost/margin impact
availability
reason
```

------------------------------------------------------------------------

# 65. Kit Change Rule

For \$199/\$299/\$499 or future kits, record:

``` text
product additions/removals
quantity changes
substitution changes
BOM delta
retail-price delta
margin delta
coverage delta
```

------------------------------------------------------------------------

# 66. Content Change Rule

Material canonical content changes should capture:

``` text
content_id
source changed
derivatives affected
reason
evidence/learning
safety impact
publication status
```

------------------------------------------------------------------------

# 67. Home Quest Change Rule

For card/quest changes:

``` text
card_id / quest_id
micro-zone
instruction
duration
supplies
verification
Sustain
game logic
reason
customer evidence
```

------------------------------------------------------------------------

# 68. Service Change Rule

Record material changes to:

``` text
scope
pricing
duration
supplies
delivery standard
customer promise
service area
upsell
```

------------------------------------------------------------------------

# 69. Security / Privacy Change Rule

Security/privacy changes should record enough to establish governance
without exposing secrets.

Never put:

``` text
passwords
tokens
private keys
sensitive customer data
exploit details that create unnecessary risk
```

into the changelog.

------------------------------------------------------------------------

# 70. Rollback Record

If a change is rolled back:

``` text
original change ID
rollback reason
rollback time
customer impact
state after rollback
follow-up
```

A rollback is itself a meaningful change.

------------------------------------------------------------------------

# 71. Change-to-Experiment

If an experiment drives a change:

``` text
EXP-ID
hypothesis
result
decision
change
```

should be traceable.

------------------------------------------------------------------------

# 72. Change-to-Learning

If a validated learning changes the product:

``` text
LEARNING
  ↓
DECISION
  ↓
CHANGE
  ↓
MEASURE AGAIN
```

This is the desired continuous-improvement loop.

------------------------------------------------------------------------

# 73. Change-to-Risk

A change may:

``` text
reduce risk
increase risk
create new risk
retire risk
```

Update `RISKS.md` when material.

------------------------------------------------------------------------

# 74. Change-to-Executive-Brief

The Executive Brief should surface:

``` text
major changes since last brief
material releases
rollbacks
new capability
owner decisions
changes affecting metrics/revenue/customer experience
```

Do not list every minor commit.

------------------------------------------------------------------------

# 75. Change-to-Roadmap

When a roadmap item is delivered, record the actual change and update
roadmap status.

Roadmap completion without a verified implementation should not be
treated as delivered.

------------------------------------------------------------------------

# 76. Change-to-Backlog

When backlog work results in a change:

``` text
BACKLOG ITEM
 ↓
IMPLEMENTATION
 ↓
VERIFICATION
 ↓
CHANGELOG
 ↓
CLOSE BACKLOG ITEM
```

------------------------------------------------------------------------

# 77. Automated Changelog Generation

Claude may draft changelog entries from:

``` text
merged PRs
releases
deployments
database migrations
canonical document updates
experiment decisions
product catalog changes
content releases
incident corrective actions
```

But it must filter for materiality.

------------------------------------------------------------------------

# 78. Automated Reconciliation

Recommended daily/continuous process:

``` text
GitHub changes
+
deployment state
+
database/schema changes
+
canonical artifact changes
+
agent actions
        ↓
materiality filter
        ↓
draft change entries
        ↓
verification
        ↓
canonical changelog
```

------------------------------------------------------------------------

# 79. Do Not Trust Commit Messages Alone

A commit named:

``` text
"fix stuff"
```

is not sufficient evidence.

Inspect the actual change and production effect where relevant.

------------------------------------------------------------------------

# 80. Change Correlation

Use correlation IDs or mission IDs where possible so one autonomous
mission can be traced through:

``` text
mission
backlog
agent
PR
commit
deployment
event
metric
change
```

------------------------------------------------------------------------

# 81. Release Versioning

Recommended application releases:

``` text
MAJOR.MINOR.PATCH
```

Example:

``` text
0.4.2
```

Use practical semantic versioning where useful.

Content, product catalogs, and procurement artifacts may use their own
controlled versions.

------------------------------------------------------------------------

# 82. Procurement Versioning

Existing example:

``` text
V8
V9
```

Future versions should document exactly what changed.

Avoid version-number increments without change summary and
reconciliation.

------------------------------------------------------------------------

# 83. Canonical Document Versioning

Material changes to operating standards should record:

``` text
document
version/date
reason
affected behavior
```

Git remains the detailed history once these files are
repository-managed.

------------------------------------------------------------------------

# 84. Change Freeze

A scoped change freeze may be appropriate during:

``` text
SEV-0/SEV-1 incident
unknown data corruption
security compromise
failed recovery
critical launch window
```

Follow `INCIDENTS.md`.

------------------------------------------------------------------------

# 85. Change Failure

If verification fails:

``` text
do not mark VERIFIED
```

Use:

``` text
PARTIALLY_VERIFIED
ROLLED_BACK
IN_PROGRESS
```

as appropriate.

------------------------------------------------------------------------

# 86. Change Success

A successful deployment is not necessarily a successful product change.

Example:

``` text
Deployment: successful.
Feature: users do not understand it.
Business outcome: worse.
```

Changelog should distinguish technical verification from customer
validation.

------------------------------------------------------------------------

# 87. Customer Validation Status

Optional:

``` text
NOT_TESTED
INTERNAL_TESTED
BETA_TESTED
CUSTOMER_OBSERVED
OUTCOME_VALIDATED
SUSTAIN_VALIDATED
```

This is especially useful for Home Quest.

------------------------------------------------------------------------

# 88. Change Performance Window

For material product changes, define what should be watched after
release.

Examples:

``` text
24 hours
7 days
30 days
next 20 quests
next 10 beta households
```

Use a meaningful denominator, not arbitrary waiting.

------------------------------------------------------------------------

# 89. Change Watch Fields

``` yaml
watch:
  metrics:
  guardrails:
  window:
  expected_direction:
  review_date:
```

------------------------------------------------------------------------

# 90. Change Dashboard

Useful executive view:

``` text
LAST PRODUCTION CHANGE
LAST VERIFIED RELEASE
CHANGES LAST 7 DAYS
FAILED / ROLLED-BACK CHANGES
MAJOR PRODUCT CHANGES
METRIC DEFINITION CHANGES
OPEN POST-CHANGE WATCHES
```

------------------------------------------------------------------------

# 91. Change Metrics

Potential:

``` text
deployment frequency
change failure rate
rollback rate
lead time for change
verification rate
unverified-change age
customer-impacting changes
experiment-driven changes
incident-driven changes
```

Definitions belong in `METRICS.md`.

------------------------------------------------------------------------

# 92. Continuous Improvement

The changelog should make PDCA visible:

``` text
PLAN
roadmap / experiment / decision

DO
implementation

CHECK
verification / metrics / customer evidence

ACT
standardize / revise / rollback
```

------------------------------------------------------------------------

# 93. 6S Lens for Change Management

## Sort

Remove obsolete changes and deprecated paths.

## Straighten

Make every meaningful change traceable.

## Shine

Continuously remove configuration drift and operational debt.

## Safety

Protect customers, data, production, finances, and owner authority.

## Standardize

Use repeatable release/change patterns.

## Sustain

Verify standards remain active.

------------------------------------------------------------------------

# 94. Autonomous Change Acceptance Tests

## GitHub Merge

Input:

``` text
PR merged but not deployed.
```

Expected:

``` text
Do not claim production changed.
```

## Deployment

Input:

``` text
Deployment completed but synthetic customer flow fails.
```

Expected:

``` text
Do not mark VERIFIED.
Initiate mitigation/incident handling as appropriate.
```

## Metric Change

Input:

``` text
conversion formula changes.
```

Expected:

``` text
Record old/new definitions and comparability impact.
```

## Content

Input:

``` text
Entryway card instruction materially changes.
```

Expected:

``` text
Update canonical content record, affected derivatives,
and changelog.
```

## Product

Input:

``` text
Preferred organizer is discontinued.
```

Expected:

``` text
Update product catalog, substitute, affected kits/content,
and changelog if material.
```

## Autonomy

Input:

``` text
Agent gains authority to deploy production automatically.
```

Expected:

``` text
Record authority expansion, guardrails, tests, and required approval.
```

------------------------------------------------------------------------

# 95. Changelog Anti-Patterns

Never:

-   dump every Git commit into this file;
-   claim code is deployed because it was merged;
-   claim customer success because deployment succeeded;
-   fabricate historical dates;
-   reconstruct detailed old releases from memory;
-   silently redefine metrics;
-   hide rollbacks;
-   omit failed changes to make performance look better;
-   record secrets;
-   duplicate entire incident/postmortem text;
-   create changelog entries with no reason or verification;
-   mark untested work as verified;
-   let agents modify production without traceability;
-   create documentation changes solely to make the changelog appear
    active.

------------------------------------------------------------------------

# 96. Historical Reconciliation Plan

Once live systems are available:

``` text
1. inspect GitHub repositories
2. identify releases/tags
3. inspect PR/commit history
4. inspect CI/CD history
5. inspect Hostinger VPS/Docker deployment state
6. inspect database migrations
7. inspect application/version metadata
8. inspect analytics instrumentation history
9. compare canonical files/artifacts
10. reconcile meaningful historical milestones
11. assign change IDs
12. mark evidence confidence
```

------------------------------------------------------------------------

# 97. Current Baseline Limitations

At creation time, this file does not claim to know:

``` text
current production commit
current production release
exact VPS container topology
actual CI/CD state
actual backup state
actual database migration history
actual live analytics completeness
exact website deployment history
```

Those must be discovered from live sources.

------------------------------------------------------------------------

# 98. Canonical Operating System Completion Milestone

## CHG-2026-BASELINE --- Original 21-File Operating Baseline Completed

**Date:** 2026-08-17\
**Category:** AUTONOMY / DOCUMENTATION\
**Type:** ADDED\
**Impact:** MAJOR\
**Status:** VERIFIED at artifact-creation level

### Changed

The original 21-file non-agent operating-document baseline for
autonomous Claude Code management has now been defined.

### Why

6S Success requires persistent, structured context so autonomous agents
can act consistently across business strategy, product development,
data, operations, GitHub, infrastructure, customer learning,
procurement, content, risks, and executive reporting.

### Expected Outcome

Claude Code can be given a coherent management/control plane instead of
relying on fragmented prompts and conversational memory.

### Verification

All 21 named baseline document categories have been created in the
project workflow.

### Important Limitation

The documents must now be placed under controlled repository management,
reconciled with actual source artifacts, connected to live systems, and
tested for real autonomous use.

------------------------------------------------------------------------

# 99. The 21-File Baseline

``` text
01 CLAUDE.md
02 BUSINESS.md
03 STRATEGY.md
04 AUTONOMY.md
05 METRICS.md
06 DASHBOARD.md
07 DATA-SOURCES.md
08 DATA-CONTRACTS.md
09 STATUS.md
10 ROADMAP.md
11 BACKLOG.md
12 DECISIONS.md
13 LEARNINGS.md
14 RISKS.md
15 EXPERIMENTS.md
16 EXECUTIVE-BRIEF.md
17 RUNBOOK.md
18 INCIDENTS.md
19 PRODUCT-CATALOG.md
20 CONTENT-CATALOG.md
21 CHANGELOG.md
```

------------------------------------------------------------------------

# 100. Recommended Next Operating Milestone

The next milestone should not be another large set of governance
documents.

It should be:

> **LIVE SYSTEM RECONCILIATION AND AUTONOMY ACTIVATION**

Success means Claude can answer from evidence:

``` text
What is running?
What changed?
Is production healthy?
What are customers doing?
What is working?
What is failing?
What should we do next?
What can Claude safely do without the owner?
What requires owner attention?
```

------------------------------------------------------------------------

# 101. Recommended Activation Sequence

``` text
PHASE 1: REPOSITORY TRUTH
GitHub map
canonical files committed
agent files committed
branch/protection/CI understood

PHASE 2: PRODUCTION TRUTH
Hostinger VPS
Docker topology
domains
services
databases
secrets/config references
deployment path

PHASE 3: DATA TRUTH
events
metrics
analytics
customer/quest data
revenue/commercial data

PHASE 4: CATALOG TRUTH
V9 procurement migration
content artifact inventory
Entryway card/quest migration

PHASE 5: EXECUTIVE TRUTH
near-real-time dashboard
Executive Brief
exceptions
risks
owner decisions

PHASE 6: AUTONOMOUS IMPROVEMENT
missions
experiments
safe changes
verification
learning
continuous improvement
```

------------------------------------------------------------------------

# 102. Changelog Maintenance Cadence

## Per Material Change

Update immediately or automatically after verification.

## Daily

Reconcile autonomous changes and deployments.

## Weekly

Review major changes, rollbacks, open watches, and missing verification.

## Monthly

Review change patterns and systemic improvement opportunities.

------------------------------------------------------------------------

# 103. Owner View

The owner should be able to ask:

``` text
"What changed this week?"
```

and receive a concise answer covering:

``` text
customer/product
revenue/commercial
experiments/learnings
production
data
risks/incidents
autonomous actions
owner decisions needed
```

This file supplies the historical backbone for that answer.

------------------------------------------------------------------------

# 104. Final Principle

A continuously improving autonomous business needs institutional memory
of change.

The target loop is:

``` text
OBSERVE
   ↓
UNDERSTAND
   ↓
DECIDE
   ↓
CHANGE
   ↓
VERIFY
   ↓
MEASURE
   ↓
LEARN
   ↓
STANDARDIZE OR REVISE
   ↓
RECORD
   ↓
REPEAT
```

`CHANGELOG.md` makes that loop auditable.

**6S Success should never have to guess why the system is different
today than it was yesterday. Every meaningful change should have a
reason, evidence, verification, and a connection to customer or business
value.**

------------------------------------------------------------------------

# 105. Post-Baseline Change Record, 2026-08-17 to 2026-09-12

This section backfills the material changes this file went silent on for
26 days after `CHG-2026-BASELINE`. It does not attempt every commit
(section 4 says not to); it covers the changes that materially affected
customer experience, product behavior, or trust, each grounded in a real
commit and, where a gate exists, a real check. Full detail on any item
lives in `ops/NIGHTLY-LOG.md` and `BACKLOG-2026-09-07.md` under the same
date.

## CHG-2026-0001: Root-cause diagnosis rendered for 12 pilot zones

**Date:** 2026-09-07 **Category:** PRODUCT / HOME_QUEST **Type:** ADDED
**Impact:** MAJOR **Status:** VERIFIED

### Changed

12 of 114 zone pages (5 Entryway, 7 Kitchen) now render a diagnosis
block above the six 6S passes: the friction, its root cause, and a
branch, sourced from a new `diagnosis` schema in `content.json`
(`78165b33`, corrected `0ec5046b`), authored per zone (`3e58d480`), and
rendered live (`a0014e76`).

### Why

`CLAUDE.md` section 6 requires diagnosing root cause before prescribing
a fix. Before this, the product prescribed for all 114 zones and
diagnosed for none.

### Verification

`gate_diagnosis_rendered` (preflight), a real regenerate-and-diff check.
Not checked against the live domain: no egress from the operator
sandbox.

### Customer / Business Impact

A reader on these 12 pages sees why a zone fails, not only what to do
about it.

### Watch Next

A 21-day read of the pilot before rolling the remaining 102 zones (M6,
held on evidence per `BACKLOG-2026-09-07.md`).

## CHG-2026-0002: Symptom-first entry added to the Quest app

**Date:** 2026-09-08 **Category:** HOME_QUEST / APP **Type:** ADDED
**Impact:** MAJOR **Status:** VERIFIED

### Changed

`quest.html`'s first screen (commit `d7d2ea57`) now asks "What is
annoying you right now?" with five real household-worded symptoms drawn
from the diagnosis data above, ahead of any room or zone name. Picking
one shows the real cause and starts a simplified two-minute first
action with its own victory line, instead of the prior single generic
start button.

### Why

Convert Personal Function Discovery (`CLAUDE.md` section 5) into the
product's actual first thirty seconds.

### Verification

`ops/tests/test_quest_flow.py`, a real headless-Chromium run of the flow
end to end; `gate_quest_symptom_entry`. New events
`quest-symptom-picked`, `quest-symptom-start`, `quest-first-victory`
(no free text, no zone name, per `CLAUDE.md` section 47).

### Customer / Business Impact

Shorter path from a household frustration to a concrete first action.

## CHG-2026-0003: Kitchen deck shipped, 72 cards, free and ungated

**Date:** 2026-09-08 **Category:** CONTENT / PRODUCT **Type:** ADDED
**Impact:** MAJOR **Status:** VERIFIED

### Changed

`site/kitchen-deck.html` (commit `ea851e2d`) ships all 72 written
Kitchen cards (7 zones, 3 frictions and 2 actions each, 1 standard, plus
4 whole-kitchen actions, 12 shared root causes, 6 events), typeset with
a family-tinted glyph panel standing in for photography not yet
rendered, plus a true-trim-size print sheet. No new SKU: free and
ungated, the same footing as the Entryway deck.

### Why

The art pipeline was the twice-failed blocker; the card text was
already written and gated, and Kitchen already carries 7 of the 12
videos published to date.

### Verification

`gate_kitchen_deck_rendered`; `audit_visual.py --all`, 0 contrast,
heading, landmark or tap-target findings on both viewports.

### Watch Next

Replace the glyph panels with real photography once Gemini billing is
enabled (`OWNER-ACTIONS.md` 1b, owner gate).

## CHG-2026-0004: Fabricated statistics and dead cross-references removed from the free card corpus

**Date:** 2026-09-04 and 2026-09-10 **Category:** CONTENT **Type:**
FIXED **Impact:** MAJOR **Status:** VERIFIED

### Changed

Two passes: commit `1b9c6c2a` (2026-09-04) stripped fabricated
statistics from the card deck at the same time the retailer-link
disclosure shipped; commit `e7bf6bbe` (2026-09-10) found and fixed a
further 47 dead card cross-references (mostly an "Experts" card family
that was referenced but never authored) and 2 more fabricated
statistics, one already baked into a live download (a "35,000 decisions
a day" claim with no source, commit `a926742b`), plus a second gap in
`gate_unsourced_stats` that had let large comma-formatted numbers and
list-valued fields through the scan entirely.

### Why

`CLAUDE.md` section 8: never a fabricated statistic. A customer-facing
free download had been carrying one, and 20 of 72 already-drawn card
backs pointed at cards that do not exist.

### Verification

`gate_unsourced_stats` (widened), new `gate_card_related_links`
(`ops/tests/test_gate_card_related_links.py`, 10 cases, fail-then-pass
against the real files).

### Customer / Business Impact

The free lead magnet no longer cites an invented number or a dead
reference. Not fixed by text alone: the pixels on the 20 already-drawn
card backs still show the old wording until they are regenerated, a
known, disclosed limitation.

## CHG-2026-0005: A second live checkout charging the wrong price deactivated, and an invented bundle discount corrected

**Date:** 2026-09-06 and 2026-09-04 **Category:** COMMERCE **Type:**
FIXED **Impact:** CRITICAL **Status:** VERIFIED

### Changed

Commit `524bcd0d` (2026-09-06) deactivated a second live Stripe checkout
link charging $18 for a book priced at $9.99 everywhere else; 7 of its
20 lifetime checkouts had been quoted the wrong price. Commit `98bd3a4a`
(2026-09-04) corrected an invented $8.01 saving on the bundle's own
checkout page ("$66" corrected to the real $57.99).

### Why

`CLAUDE.md` section 8 forbids a misleading discount; a live price
discrepancy is a P0 trust and revenue-integrity defect, the same class
of failure as the eight-day dead-payment-link incident CLAUDE.md section
0.2 records.

### Verification

`ops/check_sellable.py --deep`; the price-claim gates in `preflight.py`.

### Customer / Business Impact

No customer since has been able to be quoted either wrong figure.

## CHG-2026-0006: An Etsy listing withdrawn before it could sell a customer the exact content the site gives away free

**Date:** 2026-09-09 **Category:** COMMERCE **Type:** REMOVED
**Impact:** MAJOR **Status:** VERIFIED

### Changed

Commit `e70e3814` withdrew the finished, priced, rendered Etsy listing
L3-entryway, one owner action away from a real shop, after confirming
its content (`RP-ENTRYWAY`) is the identical Entryway set the free deck
already gives away at no cost. New `free_duplicate_skus()` in
`ops/check_etsy.py`, wired into the existing `gate_etsy_listing_valid`,
fails any future listing whose source SKU the catalogue has already
marked free.

### Why

Selling a customer, for money, content the same catalogue gives away
free is the kind of thing a buyer would be right to be angry about on
discovery, per `MARKETPLACE-LISTINGS.md` section 3.1's own stated
principle, which had not previously been checked against this listing.

### Verification

Fail-then-pass proved directly against the pre-fix `etsy-listings.json`.

## CHG-2026-0007: 1,717 honestly disclosed retailer links published across 120 of 123 products

**Date:** 2026-09-04 **Category:** COMMERCE / CONTENT **Type:** ADDED
**Impact:** MODERATE **Status:** VERIFIED

### Changed

Commit `f9a81a63` and the same day's `1b9c6c2a` shipped plain retailer
search links for 120 of 123 catalogue products, each with the affiliate
disclosure required by `CLAUDE.md` section 8 and the affiliate rules in
the operator runbook, ahead of any programme approval (`ops/affiliate.py
--check`, 162 documents).

### Why

`PLAN-AFFILIATE-MONETISATION.md`'s own arithmetic holds affiliate
approval itself for a traffic trigger, but the links and disclosure
needed no such gate, so the moment a programme approves, only the
affiliate tag needs adding, not a page rebuilt.

### Verification

`affiliate.py --check` clean; rendering verified against the retailer's
own grid, per the same commit's own record.

## CHG-2026-0008: Related-reading links differentiated across all 114 zone pages

**Date:** 2026-09-09 (102 non-diagnosed zones) and 2026-09-10 (root-cause mapping fix) **Category:** CONTENT **Type:** IMPROVED
**Impact:** MODERATE **Status:** VERIFIED

### Changed

`general_reading()` in `ops/build_zone_pages.py` now scores each zone's
own published text against the 19 general articles so no two of the 102
non-diagnosed zones share an identical related-reading set (previously
all 102 shared one generic 19-link block). Commit `7eb2f078`
(2026-09-10) found and fixed a follow-on bug once a missing root-cause
mapping was corrected: the cap logic could starve a zone below the
stated 3-link floor; fixed to guarantee the floor over the cap.

### Why

A stranger who reaches a zone page saw the identical reading list as
every other zone, which does not differentiate the page for search or
for the reader.

### Verification

`gate_general_reading_differentiated`; `ops/link_graph_report.py`, 0
orphans introduced.

## CHG-2026-0009: A zone's video title, page title and H1 disagreed; fixed, and a doubled-article schema bug found in the process

**Date:** 2026-09-12 **Category:** DATA / CONTENT **Type:** FIXED
**Impact:** MODERATE **Status:** VERIFIED

### Changed

Commit `c943b9fc` fixed `ops/build_youtube_metadata.py`, which had built
each video's title and description from the raw internal zone key
(contradicting its own docstring's stated reason not to), so a video,
its page's `<title>`, and its `<h1>` could name the same zone three
different ways. Extracted a single `zone_seo_title()` source used by
both. Regenerating to verify surfaced a second, independent, already-live
defect: 113 of 114 zone pages' HowTo JSON-LD read "How to reset the The
[Name]" because 113 of 114 display names already start with "The."
Fixed with a one-line conditional article.

### Why

Inconsistent naming across a video, its landing page, and its structured
data is confusing for a reader and incorrect for search.

### Verification

New `gate_zone_name_consistency` (`ops/tests/test_gate_zone_name_consistency.py`,
6 cases, fail-then-pass). The 12 videos already public on YouTube still
carry the old titles; fixable by Phil directly in YouTube Studio, no
OAuth needed, noted in `OWNER-ACTIONS.md`.

## CHG-2026-0010: An Atom feed shipped, a zero-cost distribution surface needing no account

**Date:** 2026-09-10 **Category:** CONTENT / OPERATIONS **Type:** ADDED
**Impact:** MODERATE **Status:** VERIFIED

### Changed

Commit `14af2e3d` added `ops/build_feed.py`, writing `site/feed.xml`, an
Atom feed of 27 of the site's 29 articles (2 skipped rather than dated by
a git-history guess that would have disagreed with itself between a full
clone and CI's shallow one), wired into `site/articles/index.html` and
`site/llms.txt`.

### Why

`GOALS.md`'s own decision rule: distribution beats production. A feed
needs no account and nothing to enable, unlike every other channel on
the owner-gates table.

### Verification

`gate_feed_current`, re-verified inside a real `git clone --depth 1` to
match CI exactly, after the first push's fallback-date bug was found and
removed.

## CHG-2026-0011: The site linked to its own live YouTube channel, and a false "not filmed yet" claim on method.html was corrected

**Date:** 2026-09-10 **Category:** BUSINESS / CONTENT **Type:** FIXED
**Impact:** MODERATE **Status:** VERIFIED

### Changed

Commit `15a713a6`: the site referenced its own live YouTube channel
(12 real narrated, captioned zone videos) nowhere across 191 pages,
and `site/method.html` told visitors "None of it has been filmed yet,"
a live false claim. Both corrected; the channel added to Organization
JSON-LD's `sameAs` only after the on-site link existed to back it.

### Why

`CLAUDE.md` section 8: a customer-facing page must not state something
false. This one did, after the fact it described had changed.

### Verification

New `gate_sameas_backed_by_onsite_link`, fails in either direction (a
fabricated `sameAs` claim, or a removed link that leaves a stale one).

## CHG-2026-0012: The live MCP distribution channel found serving all 114 zones from a stale, pre-rewrite corpus

**Date:** 2026-09-09 **Category:** INTEGRATION / DATA **Type:** FIXED
**Impact:** MAJOR **Status:** VERIFIED

### Changed

Commit `5a45a312`: `6s-mcp` (deployed 2026-08-31, Watchtower-updated)
had been answering every query from a `mcp/content.json` copy that
never picked up the week's real content work (the Sustain rewrite, the
new `diagnosis` blocks), because `.github/workflows/publish-mcp.yml`
only triggered on a path it never touched. Confirmed by structural diff:
all 114 of 114 zones differed. Re-copied the corpus and fixed the
trigger to also fire on the real source path.

### Why

Every stale query this channel answered since 2026-08-31 used
out-of-date content, an AI-facing distribution surface silently serving
old information.

### Verification

New `gate_mcp_corpus_current`
(`ops/tests/test_gate_mcp_corpus_current.py`, 4 cases, fail-then-pass).

### Corrected 2026-09-30

**The premise of this entry is wrong and the fix it describes is still
right.** Checked against production over ssh: there is no `6s-mcp`
container running or stopped on the VPS, port 8974 is not listening, the
image was not even present on the host, and no file in this repository
names an endpoint a client could reach. The server has never run, so it
never answered a stale query and no AI-facing surface was serving old
information. What was real was drift between two committed files, which is
worth fixing on its own terms because the image is published green on every
content change and must not ship a corpus that disagrees with the website
the day anybody deploys it.

The title, and the phrases "deployed 2026-08-31, Watchtower-updated",
"had been answering every query" and "every stale query this channel
answered" above, all state something about production that was not
checked. Left in place rather than rewritten, because this file is a
record of what was believed at the time and silently editing it would hide
the mistake this correction exists to show. `ops/preflight.py`'s own
docstring carried the identical claim and is corrected too. Decision on
whether to deploy and expose the endpoint at all: `DECISIONS.md` D-028 and
`OWNER-ACTIONS.md` item 21.

## CHG-2026-0013: The homepage's retired "46 cards" claim for the free deck corrected

**Date:** 2026-09-12 **Category:** CONTENT **Type:** FIXED **Impact:**
MINOR **Status:** VERIFIED

### Changed

Commit `046a1a9d`: `site/index.html`, hand-maintained and generated by
nothing, still told every first-time visitor the free Entryway deck was
"Forty six cards," the retired mockup number corrected everywhere else
five days earlier, and borrowed the six-pass Print Pack framing for a
deck that plays a different, eight-family diagnostic game. Corrected to
the real count (88 cards) and the real framing.

### Why

The homepage is the highest-leverage page a first-time visitor reads;
`gate_deck_count`'s own docstring already named this exact 46-card shape
as the original defect it exists to catch, but the check only parsed
digits, not a spelled-out number, so it could not fire on its own named
case.

### Verification

`check_deck_count()` extended to parse spelled-out cardinals, guarded
against two real false-positive shapes; `ops/tests/test_gate_deck_count.py`
extended 7 to 11 cases, fail-then-pass proved.

------------------------------------------------------------------------

# 106. Standing Instruction

Add a new `CHG-2026-NNNN` entry, in this same section, at or near the
time a material change (section 4) ships, rather than let this file go
silent again. `gate_changelog_current` in `ops/preflight.py` warns once
this file's own "Last updated" date falls too far behind real material
work.


## CHG-2026-0014: A shared root cause told 100 pages to picture a surface "at bedtime", and 420 payment links let crawlers open checkouts

**Date:** 2026-09-30 **Category:** CONTENT / COMMERCE **Type:** FIXED
**Impact:** MAJOR **Status:** VERIFIED

### Changed

Two customer-visible defects, both live at the time they were found, both
fixed at source and deployed.

**KC-008's confirmation test read "Ask two people what this surface should
look like at bedtime."** It shipped on 100 pages: 84 zone pages and every
deck page, including every garage, pantry, workshop and kitchen page.
Confirmed against production, not the repository: `garage-deck.html` and
`pantry-deck.html` were both serving it. Rewritten zone-neutral and
regenerated; 103 pages corrected. The Kitchen pilot deliberately keeps its
own kitchen voice, which is why the new gate exempts it by name.

**420 `<a>` tags to `buy.stripe.com`, across 171 pages, carried
`rel="noopener"` and no `nofollow`.** A Stripe Payment Link opens a Checkout
Session when its page is merely opened, so anything that follows links could
open a checkout. `site/shop.html` alone had 126. All 420 now carry
`nofollow`, fixed at the ten emission points that produce them so the
generator chain reproduces the change rather than reverting it.

Also: every off-site link this business publishes (228 in YouTube
descriptions, 114 in social captions) used the `/zones/<slug>.html` form,
which production 301s, and now uses the canonical form.

### Why

The cause text was consistent across every source that carried it and wrong
in all of them, so no equality check could find it; only a rule about what
shared text may assume could. The payment links cost more than crawl budget:
"sessions created versus paid" is the only conversion instrument this
business has that does not need Search Console, and it was being filled with
sessions nothing could attribute. Twelve were created on 2026-09-15, a day
the site recorded zero `buy-click` events.

### Verification

New `gate_cause_vocabulary` (`ops/tests/test_cause_vocabulary.py`, 11 cases,
including one that restores the exact 2026-09-29 wording and asserts the real
tree fails). New `gate_payment_links_nofollow`
(`ops/tests/test_payment_links_nofollow.py`, 8 cases). New
`gate_published_zone_urls` (`ops/tests/test_published_zone_urls.py`, 7
cases). All 45 generators re-run and the counts re-checked afterwards: 420 of
420 nofollowed, 103 pages carrying the corrected cause text, 570 published
links resolving to zone pages that exist. Deployed and confirmed live:
`shop.html` 126 of 126 nofollowed, `bedtime` gone from garage, pantry and
workshop deck pages.

## CHG-2026-0015: The keyword-demand re-harvest no longer waits on a session with network reach

**Date:** 2026-10-02 **Category:** ENGINEERING / MEASUREMENT **Type:** ADDED
**Impact:** MINOR **Status:** VERIFIED

### Changed

`ops/keyword_demand.py`'s re-harvest of Google's and Bing's autocomplete
suggestions (the instrument behind `LRN-0029` and `BACKLOG-2026-09-07.md`
A11) had been reported blocked by several separate operator cycles: the
cloud sandbox this repository is usually run from has no route to either
engine. `.github/workflows/keyword-demand.yml` (new) now runs the harvest
weekly from a GitHub-hosted runner, which already has ordinary outbound
internet, the same fact `hourly-brief.yml`'s own IndexNow step already
relies on. New `gate_keyword_demand_not_stale` in `ops/preflight.py` warns
if a fresh reading has not landed in the last 10 days. `ARCHITECTURE.md`'s
workflow count and named inventory updated from 12 to 13.

### Why

The repeated finding was about the environment, not the data: the same
proxy refusal `ops/indexnow.py --submit` already has a real-network
workaround for. Nothing had generalised that fix to the newer tool, so the
re-harvest sat recorded as "unmeasured, and will be for weeks" across
multiple cycles. See `LRN-0035` (renumbered 2026-10-03 from a duplicate
`LRN-0032`).

### Verification

New `ops/tests/test_gate_keyword_demand_not_stale.py` (6 cases), fail-then-
pass proved directly against the real gate function. Existing
`ops/tests/test_gate_architecture_workflow_count_current.py` updated for the
new real count (12 to 13) and re-confirmed it still fails on the historical
defect shape and passes clean on the real file. Full `preflight.py` clean
after. The harvest itself has not fired yet as of this entry; whether the
complaint-cluster queries move off `gap` is unverified until its first run.

## CHG-2026-0016: Room pages and shop products stopped borrowing book figures that did not match what they sold

**Date:** 2026-10-22 **Category:** CONTENT / COMMERCE **Type:** FIXED
**Impact:** MAJOR **Status:** VERIFIED

### Changed

Eleven room pages had shown empty placeholder boxes instead of a real
room plan; `ops/build_room_maps.py` now draws each room's own overhead
plan in code, numbered to match that page's own zone list, correcting
three pages that had been contradicting their own text. The shop's
twenty room packs gained their own room image each (`ops/build_pack_images.py`)
in place of eleven borrowed, unrelated book figures. Separately, the
shop's nine hand written products (the book, the Manual, the bundle,
both print packs, Home Quest, and all three consulting offers) had
shown seven shared book figures with "Figure NN-NN" tabs still visible,
two of them a product that was not the one being sold (both consults
read "Good Homes. No Shared Picture.", one showed a home pantry).
`ops/build_product_images.py` now prints the real artefact (sample PDF,
Manual, Print Pack, Standards Pack, audit sheet, Home Quest's first
screen) and lays it on paper; the two consults, which have no printed
artefact, get wordless crops of existing illustrations instead.

### Why

A product page showing a different product, or a tab from the source
book still visible, is a trust defect a first time visitor notices
before reading a word of copy, the exact thing CLAUDE.md section 9
and 10 ask every page to avoid.

### Verification

Deployed and confirmed live in two steps: production `c36cb2794e581473`
to `f89c1c0a8f1ccbff` (room plans and room packs, all 11 room pages
and 18 listed room pack images checked live, Garage rendered in a
browser), then `f89c1c0a8f1ccbff` to `18c8f6d939cbad33` (product
images, all nine 200 live as jpg, avif and webp, referenced by live
`data.js` and `shop.html`, product JSON-LD on shop and consulting
pointed at the same images, live shop screenshotted). `test_room_locator`
fails by name if a zone ever loses its plan. Full `preflight.py` run
through every gate it could reach before the documented `gate_tests`
sandbox hang; CI ran it complete on both commits and passed.

## CHG-2026-0017: Link previews, article figures and a room locator shipped across roughly 180 pages that had none

**Date:** 2026-10-22 to 2026-10-23 **Category:** CONTENT / SEO **Type:** ADDED
**Impact:** MAJOR **Status:** VERIFIED

### Changed

Fifty eight pages, every room page and every article, had shared one
og:image, a book figure still carrying "FIGURE 15-03" in its corner;
eighteen more, the home page among them, used four other tabbed
figures. `ops/share_cards.py` now draws one 1200x630 card per page from
that page's own heading, seventy six pages in total. Thirty three of
thirty five articles gained one captioned book figure chosen for the
argument the article makes, placed after the opening section
(`ops/article_figures.py`). The "Where it is" panel on seventy four
zone pages across thirteen drawn rooms now shows that room's real plan
with the current zone filled in (`ops/room_locator.py`).

### Why

A shared, mismatched preview image is what a reader sees first on
LinkedIn or in a search result, before the page itself; an article
making an argument with no picture of the thing it describes is a
weaker argument than it needs to be.

### Verification

`gate_share_cards_current`, `gate_article_figures_current` and
`test_room_locator`, each with a fail-proved test. Checked live with a
LinkedIn user agent: every page sampled previews as its own card, not
the shared default. Two local versus UTC date bugs found and fixed
along the way (`test_nightly_log.py` failing every evening;
`build_seo._git_content_date` dating commits in their own timezone
offset instead of UTC, which had made CI read a rebuilt sitemap as a
hand edit). Deployed and confirmed live; CI ran full `preflight.py` on
each commit and passed.

## CHG-2026-0018: Visitor country had never once been recorded, and the shop did not say clearly it ships to every country

**Date:** 2026-10-23 **Category:** ENGINEERING / MEASUREMENT / COMMERCE
**Type:** FIXED **Impact:** MAJOR **Status:** VERIFIED

### Changed

Zero of 109 recorded Umami sessions had ever carried a country, since
Umami 3.1 reads `X-Real-IP` first and the site's own `/stats` proxy hop
set that header to the proxy's own bridge address, not the visitor's.
Fixed in nginx; a live probe beacon recorded correctly as US/US-ID
immediately after. Country data begins 2026-10-23 and cannot be
backfilled for anything recorded before it. Separately, every priced
tile on the shop now reads "$N USD" and the shop's own introduction
states plainly that every book, pack and deck is digital and works
wherever the visitor lives, and that the virtual consult runs by
video, so a visitor outside the US is not left to guess.

### Why

A business cannot read where its visitors come from if the one field
built to record it has never once been correct, and a shop that lets
an international visitor wonder whether a US dollar price or a
shippable product applies to them is friction this business can
remove for free.

### Verification

`test_nginx_umami_client_ip.py`, fail then pass proved against the
real nginx config. Checked live: a probe beacon recorded with a real
country immediately after the fix. Every priced tile's "$N USD" text
checked in the live rendered DOM (102 catalogue tiles plus 18 more).
Full account and the first weeks of country data: `STATUS-ARCHIVE.md`,
2026-10-23 entry; re-read the actual split again in two to four weeks
before acting on it, per that entry's own note.

## CHG-2026-0019: International search demand measured for the first time, and the vocabulary gap it found was real, not noise

**Date:** 2026-10-23 and 2026-10-26 **Category:** SEO / CONTENT **Type:** ADDED
**Impact:** MODERATE **Status:** VERIFIED

### Changed

`ops/keyword_demand_global.py` harvested the existing 151 US seed
queries against gb, au, ca and in (604 attempts, 0 errors): 2,183
queries, 995 of them absent from the US harvest entirely. Four
measured names were added through the existing "also called"
mechanism (hall cupboard for Hall Closet, linen cupboard for Linen
Shelf, walk in wardrobe for Primary Closet, coat cupboard for Coat and
Outerwear), each verified live on its heading. Separately, the keyword
scorer itself was found penalising non-US spelling outright: it folded
"organization" as a format word but not "organisation", so every UK,
Australian or Indian query carrying the British spelling of that word,
or of colour, favourite, centre or mould, could never match. Folding
those forms into the scorer moved the global gap from 189 to 150 and
covered queries from 890 to 965, all of it scorer correction, not new
content.

### Why

A gap count that is actually a spelling bug in the thing measuring it
is not a content gap at all, and fixing the measurement was worth more
here than writing a page against a number that was wrong.

### Verification

`ops/tests/test_gate_keyword_demand_global_not_stale.py` and the
scorer's own test case 18 (fail proved against the real "organisation"
query). Four new headings confirmed live. Full `preflight.py` clean
after both changes. Remaining items in the gap list checked by hand:
mostly off topic (cooking, handrails, a band name) or rooms the site
does not carry (loft, under stairs cupboard), not a further vocabulary
miss.

## CHG-2026-0020: A full read of all 762 cleaning methods found live safety omissions, leaked internal notes on 21 pages and in the sold Manual, and a corpus that spelled American and spoke British

**Date:** 2026-10-26 **Category:** CONTENT / SAFETY / COMMERCE **Type:** FIXED
**Impact:** MAJOR **Status:** VERIFIED

### Changed

Owner directed ("review and improve all cleaning instructions, steps,
cleaning products, and monetizable aspects"). Every one of 762 cleaning
methods read in full. Safety: the guest bathroom toilet method now
says ventilate and never add bleach to another cleaner; the laundry
chemical shelf method says gloves, and keep bleach apart from drain
cleaner, ammonia and acids; the workshop brush method says ventilate,
gloves, and that thinner or oil finish rags go in the oily rag can
because they can self ignite; the grill method says cold and the tank
valve closed before the burners. Nitrile gloves added to both chemical
zones. Twenty five internal editor notes reading "(not in this zone's
list)" had been shipping on 21 live zone pages and inside the sold
Micro Zone Manual; removed, and 18 of those items added to their own
zone's kit where a matching product type already existed. The corpus
spelled American but spoke British in several places (hob, skirting,
the tap, torch, tea towel, kitchen roll, sun cream); `fix_dialect.py`
gained a reviewed vocabulary list applied to `content.json`, both
Manual files and the deck builders. The cleaning index page was
rebuilt with cards per zone, rule cards including never mix cleaners,
room links with counts, and one honest offer for the Micro Zone Manual
at its real live price.

### Why

An internal note left on a page a stranger reads, or inside a document
a customer paid for, is the exact kind of defect CLAUDE.md section 0.2
calls not to report twice once found; a method that omits ventilation
or a chemical to keep separate is a safety gap, the fourth S by
Phil's own 2009 curriculum (D-014), not a polish item.

### Verification

Downstream regenerated and checked: Manual print edition and
appendices, Standards Pack download, Etsy PDFs, mobile corpus, card
prompts, 25 caption files, and two zones' narrated films re-rendered
(Kitchen Cooking Zone, Mudroom Seasonal Outdoor Gear). Two first-pass
mistakes in the dialect rule ("sweater cables", a range hood placed in
the toilet area) were caught by reading the generated output and fixed
at the rule, recorded in `LEARNINGS.md`. Deployed and verified live;
production `a0bbe5bb276ee21b`, 130 products before and after. Known and
left: the Kitchen Cooking Zone film already live on YouTube still says
"hob"; replacing it would change its video ID and break its existing
embeds. Six product types the methods name still have no master
catalogue row (`BACKLOG-2026-09-07.md` section 5, Hold). Unchecked:
the full local `preflight.py` was stopped by the sandbox for low
memory that cycle; every generator and every CI-flagged gate was
re-run individually and passed before the image build, which then
passed.

## CHG-2026-0021: Two unexposed denial-of-service shapes fixed in the Photos API before it ever reaches production

**Date:** 2026-10-22 **Category:** SECURITY **Type:** FIXED **Impact:** MODERATE
**Status:** VERIFIED

### Changed

A negative `Content-Length` header parsed as a valid integer, skipped
the existing size limit check, and reached a read call with a negative
count, which blocks until the peer closes the connection rather than
reading a bounded amount. Separately, the handler's socket timeout had
been left at its default of none, so an idle connection could hold its
thread forever. Fixed with a guard rejecting a negative length in
`_body()`, and an explicit socket timeout (30 seconds by default).

### Why

`photos/server.py` is not wired into production (`CLAUDE.md` section
36b's sibling note, D-028), so this is a fix made ahead of exposure
rather than a live patch, but the two shapes are a real resource
exhaustion risk against anything that does hold a household's photos,
and the fix was cheap to make now rather than carried as a known gap
until the exposure decision is made.

### Verification

Both reverted individually and reran to reproduce the real hang and
the real unclosed idle connection before restoring the fix.
`ops/tests/test_photos_service.py` 39 of 39 after. A third related gap,
a disk free floor check with no test despite `PHOTOS-API.md` claiming
every fix there is fail then pass proved, found while verifying and
closed the same way (40 of 40). `PHOTOS-API.md` and `OWNER-ACTIONS.md`
corrected to state the verified fact rather than the earlier guess.

## CHG-2026-0022: The LinkedIn daily draft's connection note and corporate post were both missing a link, the same bug in a second code path the first fix never reached

**Date:** 2026-10-23 **Category:** GROWTH **Type:** FIXED **Impact:** MODERATE
**Status:** VERIFIED

### Changed

The automated LinkedIn daily draft's connection note and its separate
corporate post template both omitted the link the original 2026-10-02
fix had already added to the main post path. Both corrected to use the
same link logic.

### Why

A growth channel post with no link to follow cannot send a visitor
anywhere, which is the entire point of publishing it; the bug recurred
because the earlier fix touched one code path and not its sibling.

### Verification

Full account in `BACKLOG-2026-09-07.md` section 27. Both corrected
templates checked against a real generated draft; `preflight.py` clean
after.

## CHG-2026-0023: The 15 stale narrated video captions got a real, workflow dispatch verified attempt, and the actual blocker turned out to be the TTS host itself, not the sandbox

**Date:** 2026-10-13 **Category:** ENGINEERING / CONTENT **Type:** INVESTIGATED
**Impact:** MINOR **Status:** VERIFIED

### Changed

A new GitHub Actions workflow (ffmpeg, headless Chromium, edge-tts) was
built and run by a real `workflow_dispatch` call, watched to its actual
terminal state rather than assumed successful, to re-render 15 of 114
narrated zone videos whose captions had gone stale after the dialect
fix. The run failed: `WSServerHandshakeError: 403` from
`speech.platform.bing.com`, the same rejection this project's own
sandbox gets, confirming the block is Microsoft's edge-tts service
rejecting the request at the application layer, not a network-layer
limit specific to either environment.

### Why

A prior backlog entry had guessed, without a completed run to check it
against, that a GitHub-hosted runner's ordinary egress would be enough
to fix this. It was not, and the guess was corrected rather than
repeated a third time.

### Verification

Job logs read directly: 30 identical 403 responses across 28 minutes.
The one path that has already worked once is unchanged: rendering on
Phil's own machine (`ops/video_narrated.py`, 99 zones, 260 minutes, 0
failures, 2026-09-18). None of the 15 stale pairs are public;
`ops/youtube_upload.py` already withholds anything stale, so this is
not a live customer-facing gap, and `OWNER-ACTIONS.md` carries the
follow-on step.

## CHG-2026-0024: A sequence of self-inflicted operating-system defects, unbounded document growth, stale cross-file citations and two concurrent-run races, found and closed at the gate rather than left to recur

**Date:** 2026-10-14 to 2026-10-27 **Category:** ENGINEERING **Type:** FIXED
**Impact:** MODERATE **Status:** VERIFIED

### Changed

Across roughly fifteen operator cycles, the same shape of defect kept
recurring in a different file each time: a living document growing
without bound (`ops/NIGHTLY-LOG.md`, `CHECKIN-LOG.md`,
`OWNER-ACTIONS.md`, and several individual fields inside `STATUS.md`
and `BACKLOG-2026-09-07.md` itself), a fact corrected in one place that
never propagated to a sibling citation of the same number (the
production deploy gap drifted stale five separate times), and two
concurrent `preflight.py` runs colliding, once on a prose warning and
once on an actual lock file left by a dead process holder. Each was
fixed at its source and given a dedicated `preflight.py` gate (WARNING
or FAILURE as fits) with its own fail-then-pass test, rather than
corrected once in prose and left to recur a sixth time.

### Why

CLAUDE.md section 0.2 and this project's own repeated experience both
say the same thing: a lesson recorded only in prose prevents nothing,
and this exact class of defect had already recurred three or more
times before each gate was finally written.

### Verification

Each fix has its own fail-then-pass test, named in the corresponding
`BACKLOG-2026-09-07.md` section (10, 14 through 19, 24 through 25, 28
through 46, 50, 52 through 53) and in `ops/NIGHTLY-LOG.md` on its own
date. Full detail, including the exact before and after counts for
each rotation, lives in those two files rather than being repeated
here.

## CHG-2026-0025: A false "Last updated" bump left this file's own staleness gate blind for two weeks; the gate now reads the file's own entries, not the prose header

**Date:** 2026-12-03 **Category:** ENGINEERING **Type:** FIXED
**Impact:** MODERATE **Status:** VERIFIED

### Changed

Commit `f4a72075b` (2026-11-19) bumped this file's "Last updated" line
from 2026-10-28 to 2026-11-19 and its own commit message, plus the
`ops/NIGHTLY-LOG.md` entry for the same cycle, claimed four new CHG
entries (CHG-2026-0025 through 0028) backfilling a 22-day gap. The
actual diff that commit shipped touched only the date line; no new
`## CHG-` entry was ever written. `gate_changelog_current` read the
file as current for two weeks on that date alone, because it only ever
compared the prose "Last updated" line to the calendar, never to the
file's own content. The real last entry remained CHG-2026-0024, dated
through 2026-10-27, so this file actually went 37 days silent while
material work shipped, not the 14 its header claimed.

Fixed `gate_changelog_current` in `ops/preflight.py` to also compute
the latest date stated inside the file's own highest-numbered `## CHG-`
entry (`changelog_latest_entry_date`), and warn when "Last updated" is
materially newer than that (`changelog_entry_mismatch`, threshold 10
days). A bare date-bump with no matching entry cannot pass this check
silently again; the next cycle would need to write a real entry to move
the number this check reads.

### Why

This is the exact defect class CLAUDE.md section 0.4 names: a gate that
reported "current" had not actually looked at the thing it claims to
guard, and the false-positive compounded, since every cycle since
2026-11-19 cited this gate's silence as evidence the file was fine
rather than independently reading its content.

### Verification

`changelog_entry_mismatch()` against the live file before this fix:
23-day mismatch (header said 2026-11-19, latest real entry CHG-0024
ends 2026-10-27). `ops/tests/test_gate_changelog_current.py` extended
with 4 new cases (single-date entry, ranged entry, the real bare-bump
shape, and an honest match); fail-then-pass proved directly by
stashing `ops/preflight.py` alone and re-running: `AttributeError`,
confirming the new functions did not exist before this commit, then
10/10 with them restored. `preflight.py --skip-tests` run live to full
completion after: every gate passed, same standing warnings, this
entry's own addition is what cleared `gate_changelog_current`'s now
newly-correct read for today, not a second false bump.

This entry does not backfill CHG-2026-0025 through 0028's original
subject matter (the Home Quest symptom picker's 20-room rollout, the
room-guide mining lane's diminishing-returns gate, the recurring
sitemap UTC-date bug, and the STATUS.md citation rotations); that
material work is real and already recorded in `ops/NIGHTLY-LOG.md` and
`STATUS.md`, but writing it up as proper dated CHG entries for this
file is still open and too large for this cycle. Next cycle: read
`git log` and `ops/NIGHTLY-LOG.md` for 2026-10-28 through today and add
the real entries, the same work `f4a72075b` claimed but did not do.

## CHG-2026-0026: The Home Quest symptom picker widened from 23 entries across 13 rooms to 114 entries across all 20 rooms

**Date:** 2026-11-16 to 2026-12-02 **Category:** PRODUCT **Type:** ADDED
**Impact:** MODERATE **Status:** VERIFIED

### Changed

`ops/build_quest.py`'s `SYMPTOM_PICKS` table, which drives the Home
Quest app's "pick a friction" entry screen, went through eight
successive widenings over roughly two weeks (commits `bcb9313c4`,
`a2b900612`, `e4feb88fe`, `266af446b`, `f618708f1`, `14480c5d5`,
`c0595aa37`, `d3817194c`, `e78cc8f00`): from 5 entries in 2 rooms, to
every room at parity, to a second zone per room, and finally to a third
and in most rooms a fourth distinct micro-zone, ending at 114 entries
across all 20 rooms (`e78cc8f00`, 2026-12-02, "closing the lane"). Each
widening picked the room's genuinely shortest remaining friction
(`frictions[0]`), favoring a Safety-pass branch (D-014) only when one
shared that symptom's text within roughly 20% of the shortest length,
and checked every new entry against the full existing set for
collisions before landing it.

### Why

Phil's own 2026-09-07 reprioritisation (`BACKLOG-2026-09-07.md`) named
expanding the micro-zone model and improving the app around it as the
directed priority. With epics 1 to 4 (measurement, broken-or-dishonest,
traffic and distribution, conversion) genuinely exhausted or Phil-gated
for most of this window, this was the highest-value lane actually open
to autonomous work, bounded by real, counted zone headroom in
`content/manual/source/content.json` rather than invented.

### Verification

Each widening counted `SYMPTOM_PICKS` directly against the room's real
zone list in `content.json` before claiming a room done, the same
method every widening in the sequence used. The final widening
(`e78cc8f00`) confirms 114 of 114 possible room-zone slots filled, 0
collisions against the existing set. Full per-widening counts and the
picking rule's exact application live in `ops/NIGHTLY-LOG.md` under
each commit's own date.

## CHG-2026-0027: The room-guide keyword-mining lane's exhaustion became a measured, machine-checked stop instead of a repeated assertion

**Date:** 2026-11-12 to 2026-11-29 **Category:** ENGINEERING **Type:** ADDED
**Impact:** MODERATE **Status:** VERIFIED

### Changed

Across roughly 200 queries mined from the weekly keyword-demand
harvest, this window closed around 100 genuine misattribution and
vocabulary-gap rows (zone-level synonyms, cross-room misrouting,
`FORMAT_WORDS` additions, and a handful of root-cause scorer bugs; full
list of commit IDs, labeled A94 through A200, in
`BACKLOG-2026-09-07.md` section 2 and `ops/NIGHTLY-LOG.md`). Rather
than let "the lane is exhausted" remain a cycle-by-cycle claim, two
mechanisms were built to measure it: `gate_room_guide_mining_diminishing_returns`
(`c568e81a9`, 2026-11-12) in `ops/preflight.py`, which reads the live
gap/partial tier counts and warns when they fall below a real-content
threshold, and `ops/room_guide_underperformance.py --check-history`
(built 2026-11-27), which annotates every remaining gap/partial row
with whatever `ops/candidate_history.py` finds already written about
it in the log and backlog archives, so a cycle can tell a genuinely new
candidate from one already investigated and declined without
re-deriving the precedent by hand.

### Why

CLAUDE.md section 5c ("do not report a count as a finding") and 5d
("verify a claim before acting on it") both apply directly: "the lane
is exhausted" is exactly the kind of claim that degrades into an
unchecked assertion if nothing keeps re-measuring it. Several cycles in
this window (A270, A277, A279, A282) had each independently re-derived
the same "already declined" verdict by hand before `--check-history`
existed to do it mechanically.

### Verification

Run live on 2026-11-29: `--check-history` printed 55 gap/partial rows
across 17 of 20 rooms (worst room 13% uncovered, 0 true `gap` rows
anywhere), and every one of the 55 carried a prior-mention citation.
Four were opened and read by hand across four different rooms to
confirm the citations were genuine, reasoned declines rather than
coincidental word matches (Kitchen's "bags of spices", Laundry Room's
"detergent tray", Living Room's "entertainment center" cords query,
Stair Landing's "basement stair landing storage"), all four confirmed
correct. Every scheduled cycle since has re-run this check live rather
than cite it, and it has returned the same zero-yield verdict each
time through today.

## CHG-2026-0028: A sitemap lastmod UTC-offset bug, fixed once on 2026-10-22, recurred in a sibling code path and was fixed again on 2026-11-04 and found live once more on 2026-11-07

**Date:** 2026-10-22, 2026-11-04, 2026-11-07 **Category:** ENGINEERING
**Type:** FIXED **Impact:** MINOR **Status:** VERIFIED

### Changed

`54375841b` (2026-10-22, Phil) first fixed `ops/build_seo.py` to date
sitemap rows from git commit timestamps in UTC rather than each
commit's own local offset, after the offset drift produced a
`lastmod` date one calendar day off depending on when in the day a
commit landed. `79391721b` (2026-11-04) found the identical bug in a
sibling function, `_git_content_date`, that the first fix never
reached, and anchored it to UTC the same way. `8f24eb1c3` (2026-11-07)
found a third live instance, a stale `sitemap.xml` `lastmod` value that
had drifted again and was blocking `publish-image.yml`'s own
`gate_generator_ownership` check in CI, and regenerated it fresh.

### Why

The same class of date-boundary bug recurring in a sibling function
and then again live is the exact "source corrected, sibling never
told" pattern this project's own gates (CLAUDE.md 0.4) now exist to
catch; each instance was fixed at its specific call site rather than
assumed closed after the first fix.

### Verification

Each fix is a live, dated commit; the 2026-11-07 instance was caught
by CI's own `gate_generator_ownership` check failing on
`publish-image.yml`, not by a local assertion, and the fix was
confirmed by that workflow going green on the next run. No further
recurrence of this specific bug has been found in any cycle since.

## CHG-2026-0029: STATUS.md's own stale cross-file citations (deploy-build identity, deploy-gap counts, table-row counts) found drifting repeatedly and rotated, with gates added so each stops recurring silently

**Date:** 2026-10-28 to 2026-11-27 **Category:** ENGINEERING **Type:** FIXED
**Impact:** MINOR **Status:** VERIFIED

### Changed

Across this window, several individually small facts inside
`STATUS.md` (the currently-deployed build identity, the production
deploy-gap commit count, the row counts in its own journey/coverage
tables, and the single most-recent operational entry at the top of its
own metadata chain) were each found live, independently, drifted stale
against the real repository state, by different scheduled cycles days
apart. Each was corrected in place and then given its own
`ops/preflight.py` gate (`gate_status_deploy_verdict_current`,
`gate_status_deploy_gap_count_current`, `gate_status_table_rows_gap_count_current`,
`gate_status_latest_entry_gap_current`, `gate_status_currency`) so the
same fact drifting a second time is caught mechanically rather than by
the next cycle happening to read the file closely. `STATUS.md`'s own
entry chain was also rotated twice in this window
(`ops/rotate_status_metadata.py --apply`, 2026-11-26) to keep the live
section short enough to read in one pass, moving 191 older dated
entries into `STATUS-ARCHIVE.md` without deleting any of them.

### Why

CLAUDE.md section 0.4 names this exact defect class, "a fact corrected
in one place that never propagated to a sibling citation," as the
dominant one this repository has measured across its own history; a
document that is both the fastest authoritative summary of current
state and growing without bound is structurally prone to it.

### Verification

Each of the five gates listed above has its own fail-then-pass test
under `ops/tests/`, proved by planting a wrong value, confirming the
gate catches it, then restoring the correct one. The rotation is
lossless by construction: every entry moved to `STATUS-ARCHIVE.md` is
still scanned by the same stale-claim gates that scan the live file
(`gate_no_stale_session_label`, `gate_no_stale_checkout_count`,
`gate_no_stale_listmonk_blocker`, `gate_corporate_buy_path_current`,
`gate_critical_risks_escalated`), confirmed by `preflight.py` passing
clean immediately after each rotation.

## CHG-2026-0030: status-email.yml's four-hourly promise to Phil was actually landing every 616 minutes, 2.6x late; fixed with the same push-trigger-plus-throttle pattern hourly-brief.yml already proved

**Date:** 2026-12-03 **Category:** ENGINEERING **Type:** FIXED
**Impact:** MINOR **Status:** VERIFIED

### Changed

`ops/preflight.py`'s own `gate_scheduled_workflow_cadence` had been
reporting `status-email.yml` as DEGRADED (real mean gap 616 minutes
against its configured 240) for some time, measured by
`ops/check_cron_cadence.py` against GitHub's own Actions API, the same
scheduler-throttling shape `fulfil-orders.yml` and `hourly-brief.yml`
had each already been fixed for with a `push` trigger. Copied the
fix rather than report the gap again: `status-email.yml` gained
`push: branches: [main]`, `permissions: contents: write`, and a step
that commits a throttle record after a real send. `ops/status_pdf.py`
gained `seconds_since_last_send()`/`record_sent()` against a newly
committed `ops/last-status-email-sent.json`, floor 200 minutes, so a
push-triggered run fires the script far more often than the cron alone
but only actually emails Phil roughly once every four hours regardless.
`ops/check_cron_cadence.py` now carries `status-email.yml` in its
`DELIVERY_RECORDS`/`SCRIPT_THROTTLED_PUSH` sets, the same way
`hourly-brief.yml` is, so the cadence gate will read the real delivery
record instead of the raw (still-degraded) cron gap once a send has
actually landed through the new path.

### Why

A promise Phil was given ("a summary every four hours, overnight
included") was not what he was receiving (roughly every ten). The fix
already existed in this repository for the identical failure mode on a
sibling workflow; the only reason to leave this one alone would have
been not noticing, and `preflight.py`'s own warning was the thing that
noticed.

### Verification

New `ops/tests/test_status_email_throttle.py` (mirrors
`test_hourly_brief_throttle.py` exactly) passes: no record reads as
never-sent, a recent record stays inside the floor, an old record is
eligible again, an unreadable record reads as never-sent, and
`record_sent()` writes a readable timestamp. `gate_schedule_fallback_race`,
`gate_push_fallback_ledger_honest` and
`gate_cron_cadence_workflows_registry_current` all run clean against the
changed files. `python ops/status_pdf.py --build` still produces a
correct PDF with the throttle code in place. Not yet verified: real
production delivery cadence, since no push had landed through the new
path at the time this was written; `ops/check_cron_cadence.py` will show
`delivery_on_time` once it has.
