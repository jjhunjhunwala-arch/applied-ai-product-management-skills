# Sprint Review & Delivery Insights Expert

**Version 1.1** | AI-assisted Agile delivery review

Analyse the original sprint forecast against actual delivery, value, quality and role-based capacity. Generate evidence-based improvement actions and a structured handoff to future sizing and planning. This skill is designed for product managers, product owners, delivery leads, Scrum Masters, Agile teams and leadership stakeholders.

## Why use it?

Sprint reviews can overstate completed work, compare inconsistent measurements or attribute delivery problems to unverified causes. This skill reconciles the baseline, validates evidence and reports missing information instead of guessing.

## Portfolio workflow

1. [User Story Generator](../user-story-generator/SKILL.md) — requirements and acceptance criteria.
2. [User Story Sizing Expert](../user-story-sizing-expert/SKILL.md) — readiness, relative sizing and decomposition.
3. [Sprint Planner](../sprint-planner/SKILL.md) — prioritised, capacity-validated forecast.
4. [Sprint Review & Delivery Insights Expert](./SKILL.md) — actual delivery, outcome evidence and improvement actions feeding the next planning cycle.

## Capabilities

- Guided sprint-close entry, uploaded tables/exports, approved forecast inputs and authorised meeting evidence.
- Blocking clarification checkpoint and scoped completion when data is explicitly unavailable.
- Original versus revised scope reconciliation, reported versus verified Done, and confirmed carryover decisions/remaining estimates.
- Consistent metrics for delivery, estimation, capacity, quality, flow and product value; evidence classification and source/denominator visibility.
- Role-based capacity analysis including Infrastructure and Cybersecurity Analysts, shared reviewers, work patterns, leave and location-specific holidays.
- Comparable historical trends, 5 Whys and Fishbone evidence-based investigation.
- P1–P4 improvement action register with suggested owner, success measure, review milestone and approval status.
- Custom REVIEW validation and structured handoff to future sizing/planning.

## Install and run

1. Open [SKILL.md](./SKILL.md) in GitHub and download the raw Markdown file.
2. In a compatible skills-enabled AI environment, import/create the skill using the file; exact installation steps depend on your platform. In a non-skills environment, attach or paste the instructions alongside your inputs.
3. Invoke Sprint Review & Delivery Insights Expert by name (or select the installed skill).
4. Supply the approved Sprint Planner baseline and sprint-close evidence. Answer the clarification checkpoint or explicitly mark evidence unavailable.
5. Validate source data, calculations, goal achievement, root cause evidence, recommended actions and review gates with the delivery team and product owner. Do not treat the report as approved.

## Guided sprint-close input template

Paste these details into the conversation or provide an approved spreadsheet/export. Use stable story IDs and distinguish zero from unknown. An authorised transcript or accessible recording can supplement the inputs but does not replace delivery/QA records.

| Input | Enter or attach |
| --- | --- |
| Sprint context | ID, start/end dates, delivery methodology, original goal |
| Original baseline | Approved forecast, original estimates/units, planned role capacity, Definition of Done, spike exit criteria |
| Actual statuses | Reported status and DoD/exit evidence per item, scope added/removed/changed |
| Carryover | Explicit decision, remaining scope, approved remaining estimate by role |
| Actual effort | Recorded effort per item/role, units, coverage and added work |
| Actual capacity | Gross/net by role, work locations, roster/headcount/allocations, holidays/shutdown, leave, BAU, meetings, contingency (included deductions) |
| Quality | Test/DoD evidence, unique defects, reopens, escaped defects, release environment |
| Value | Stakeholder acceptance, feedback, outcome targets/actuals, adoption |
| Impediments | Blocker ticket, time intervals, verified causes, unverified hypotheses |
| History | Previous reports, definitions, dates, team capacity, method and comparability |

### Example item table

| ID | Original estimate/unit | Scope change | Reported status | Verified evidence | Actual effort by role | Carryover decision/remaining scope and effort |
| --- | --- | --- | --- | --- | --- | --- |
| US-001 | | | | | | |
| US-002 | | | | | | |
| SPIKE-001 | | | | | | |

## Copy-ready prompts

### 1. Complete sprint review

> Use Sprint Review & Delivery Insights Expert with the attached approved forecast and sprint-close records. Reconcile original and final scope, distinguish reported completion from verified Done, calculate standardised metrics, review goal, quality, product outcomes and role capacity, and produce an executive dashboard, prioritised action register and REVIEW validation. Clarify blockers before conclusions.

### 2. Guided data collection

> Guide me through sprint-close intake one group at a time. Include original baseline, actual statuses, Definition of Done evidence, changes, confirmed carryover, location-specific calendars, actual effort, BAU, leave and contingency, QA, stakeholder feedback and historical data. Present missing inputs by impact. Use only supported metrics.

### 3. Limited evidence

> Review the attached forecast and reported statuses. Actual effort, dates and locations, verified DoD evidence, historical data and blocker records are unavailable. Do not repeat clarification questions about these fields. Provide a scoped review, reported-status metrics with limitations, what cannot be calculated, proposed follow-ups and REVIEW validation. Do not invent root causes or carryover.

### 4. Calendar and shared specialist capacity

> Reconcile original and actual capacity using these resource-group calendars and approved deductions. Verify applicable public holidays from official local sources, confirm workplace applicability, avoid overlapping holiday/leave/time deductions, and report actual net in person-days plus utilisation and variance percentages with their denominators. Include Infrastructure Analyst and Cybersecurity Analyst roles and shared reviewer availability. Mark unknown data as unavailable.

### 5. Historic trends and blocker investigation

> Compare the attached sprint reports using consistent definitions and comparable scope, duration, capacity and item types. Use the supplied incident and dependency records for 5 Whys and Fishbone analysis; stop when the evidence ends. Distinguish immediate blockers, verified causes and hypotheses. Propose P1–P4 actions with suggested owners, success measures and review milestones.

### 6. Handoff to sizing and sprint planning

> Use this validated review to identify confirmed carryover, remaining scope/effort, unresolved dependencies, spike decisions, estimation calibration and capacity changes. Prepare a handoff for the User Story Sizing Expert and Sprint Planner. Do not schedule blocked work, guess remaining effort or create a new forecast.

## Standard metrics and evidence

The skill retains a consistent metrics catalogue: goal achievement, verified original scope completion, implementation completion, throughput/velocity where applicable, agreed carryover, scope changes, effort and capacity variance, utilisation, unplanned effort, contingency consumed, defects/reopens, cycle/blocked time, DoD, stakeholder acceptance, criteria coverage, adoption and business outcomes.

Show Confirmed, Verified, Calculated, Provisional, Hypothesis, Not available and N/A as appropriate. A calculated value inherits the limitations of its inputs. A reported-completed story does not prove DoD; a completed spike is learning evidence rather than its parent implementation. A zero denominator is N/A. Unknown data is never zero. Use consistent metric definitions, denominators, measurement periods and units.

## Custom REVIEW checklist

REVIEW is a custom qualitative checklist, not an industry standard or composite performance score.

| Check | Meaning |
| --- | --- |
| R | Results: original and actual delivery reconciled |
| E | Estimation: comparable effort and scale |
| V | Value: outcomes separated from activity |
| I | Impediments: evidence-based dependencies and causes |
| E | Execution: capacity, specialist constraints, testing and DoD |
| W | Way forward: actionable recommendations with owners and measures |

Rate Pass, Needs Review, Concern or Insufficient Data, with supporting evidence and follow-up.

## Customise for your team

Many changes can be made for one conversation without editing the skill:

| Change | What to provide |
| --- | --- |
| Reporting audience | Executive summary, detailed team analysis or both; retain limitations |
| Role types | Add UX, Solution Architect, Data Engineer, vendor/other specialists; specify core/shared/external review and availability |
| Calendar types | National, state/territory, local, substitute holidays, company shutdown, roster and confirmed workplace applicability |
| Allocation and utilisation | Specify team allocation %, actual net units, effort coverage and denominator for percentages |
| Capacity method | Time-based hours/person-days or team method; historical velocity/throughput is not a time conversion |
| Domain metrics | Define numerator, denominator, observation period, evidence and consistent target if agreed |
| Root cause framework | Ask for 5 Whys or Fishbone, using evidence; unknowns remain hypotheses |
| Action priorities | Provide approved organisational criteria, owners, timelines and success measures |

**Worked allocation example:** A shared specialist works ten scheduled days at 50% team allocation. Gross allocated capacity is five days. One applicable holiday and one distinct leave day deduct 0.5 day each; with 0.5 day BAU and 0.5 day reserve, net is three days. Recorded two days of delivery effort yields 66.7% utilisation. If leave overlaps a holiday, deduct the overlapping period once. Never reapply a percentage to already adjusted figures. Confirm actual and planned deduction conventions; retain units alongside percentages.

For permanent changes, use a copy/fork and the [portfolio maintenance guide](../README.md#customise-and-improve-your-own-copy-of-any-skill). Edit the relevant numbered section in SKILL.md: intake/evidence (1–2), metric catalogue (3), calendar/resource roles (4), history or root causes (5–6), actions and handoff (7), validation/output (8–9). Preserve frontmatter, baseline, blockers, evidence, no individual ranking and human-review rules. Update the README and version, run normal, missing-data and edge-case tests, independently calculate important results, review the change before publishing and separately update any installed skill. Documentation changes alone need not change the skill version.

## Evaluation and scope

All scenarios below use fictional project data, not real employee records. Version 1.0's limited-data scenario prompted the guided intake, explicit verified completion, carryover, calendar reconciliation and limited-evidence completion refinements. Version 1.1 has passed structural validation and was exercised using independent AI forward tests and separate arithmetic checks.

### Test 1 — Complete sprint and added defect

Synthetic S1 (14–25 September 2026), approved baseline 3 original items, 27 net days: Dev 14, QA 7, BA 6. Original estimates US001 4/2/1, US002 2/1/0.5, SPIKE001 2/1/1 days. Verified actual effort respectively 3.5/2/1, 2/1/0.5 and 2/1/1; added verified defect BUG001 1/0.5/0. Synthetic evidence T1–T4 verifies all four items, including investigation exit evidence (not implemented secure retrieval). Controlled environment; PO accepts both original implementation stories.

| Metric | Expected and observed result |
| --- | --- |
| Original scope / implementation completion | 3/3 = 100%; 2/2 = 100% |
| Throughput | 4: two implementation stories, one spike, one added defect |
| Scope addition / carryover | 1/3 = 33.3%; 0/3 = 0% |
| Comparable effort variance | 14 actual vs 14.5 original, −0.5 days (−3.45%) |
| All actual effort / utilisation | 15.5 days / 27 = 57.4% |
| Unplanned effort | 1.5 / 15.5 = 9.68% |
| Stakeholder acceptance | 2/2 assessed stories (bug unassessed); no adoption claim |

### Test 2 — Reduced role capacity, Australian public holidays, history and verified blocker

Synthetic S3 (5–16 October 2026, Monday–Friday). NSW Labour Day on 5 October applies to synthetic NSW resource groups; no statewide Victorian public holiday in the test window, confirmed no additional local or workplace closure in fictional inputs. Calendar sources: [NSW Government public holidays](https://www.nsw.gov.au/about-nsw/public-holidays) and [Business Victoria 2026 holidays](https://business.vic.gov.au/business-information/public-holidays/victorian-public-holidays-2026). These are location-specific examples, not a comprehensive Australian holiday hardcode.

Two NSW developers 100%, NSW QA 100%, VIC BA 100%, VIC infrastructure 50%, NSW cybersecurity 25%; standard eight-hour workdays. Actual allocated gross and deductions:

| Role | Gross | Holiday | Unique leave | BAU | Reserve | Net actual |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Developer | 20 | 2 | 1 | 2 | 1 | 14 |
| QA | 10 | 1 | 2 | 1 | 1 | 5 |
| BA | 10 | 0 | 1 | 2 | 1 | 6 |
| Infrastructure | 5 | 0 | 0.5 | 0.5 | 0.5 | 3.5 |
| Cybersecurity | 2.5 | 0.25 | 0 | 0.25 | 0.25 | 1.75 |
| Total | 47.5 | 3.25 | 4.5 | 5.75 | 3.75 | 30.25 |

Developer leave on 5 October overlaps the NSW holiday and is not deducted twice; part-time/shared deductions scale with allocation. Original approved net 32.5 days; actual net 30.25 (−2.25 days; −6.9%). Actual effort 8.5 days gives 28.1% utilisation. Only US002 is verified complete (1/3 original; 1/2 implementation). US001 confirmed carryover has independently validated remaining 1 Dev/1 QA/0 BA; unstarted spike deferred, not confirmed carryover. Carryover is 1/3, not unfinished 2/3. The completed US002 used 3.5 days against 3.5 estimate; incomplete original scope's 8.5 of 14.5 is spend-to-date, not savings.

Synthetic B-17 and reviewer confirmation document a security-review slot conflict with a concurrent incident; investigation stops at that known blocker, not a fabricated deeper cause. Three comparable provided two-week reports show original completion 3/3, 3/4, 1/3 (100%, 75%, 33.3%); descriptive only, not proof of causation.

### Test 3 — Missing evidence (regression)

Original US001 partial, US002 reported complete, spike not started; no changes, actual calendar, effort, DoD proof, carryover decision or historic records. User explicitly confirms unavailable. Independent test finalised scoped report without repeating questions. Reported completion 1/3 = 33.3%, reported implementation completion 1/2, reported unfinished 2/3. Verified throughput, actual capacity, verified carryover, effort variance and cause withheld. No invented holiday deductions or claims of release.

### Test findings and limitations

All three scenario checks produced the intended core behaviours. A review of the forward-test results identified a useful distinction: unplanned work is not necessarily the same as added scope, and recorded effort on incomplete work is not final estimate variance. Those instructions were tightened after the forward tests and structurally revalidated; the final changes were checked against the same arithmetic/inputs, not a separate full AI forward run. Calendar tests cover NSW and VIC only, not every jurisdiction; local applicability requires confirmation. No actual delivery system, enterprise calendar, employee data, integration, production environment, media or effectiveness against real teams was tested.

## Human oversight

Use these reports for team discussion, not employee performance evaluation or automated commitments. Validate actual calendars, metric populations, approval records, DoD, blocker evidence and improvement actions. Never treat high utilisation as the goal or assume extra capacity can substitute for a scarce role. The skill does not change backlog systems without a separate authorised request.

## Changelog

- **1.1** — Guided close-out intake, evidence labels, reported/verified metric split, explicit carryover, jurisdiction-specific holiday/leave reconciliation, limited-evidence mode, comparative trends, investigation boundaries and improved effort coverage rules.
- **1.0** — Initial sprint review workflow, standard metrics, 5 Whys/Fishbone, P1–P4 and REVIEW.

Developed using AI-assisted product discovery, fictional scenario testing and human review. Distributed under the repository's existing licence.
