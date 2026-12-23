# Sprint Planner

**Version 1.2** | AI-assisted Agile delivery planning

A reusable AI skill for creating realistic, goal-oriented, capacity-validated sprint or iteration forecasts from estimated user stories and prioritised backlogs.

## Business problem

Sprint planning often overestimates delivery capacity, overlooks role-specific constraints and dependencies, or treats uncertain technical implementation as ready work. This skill helps product managers and delivery teams identify these issues before forecasting a sprint.

## Capabilities

- Adapt to the team's Agile methodology and capacity planning approach.
- Apply a blocking clarification checkpoint and INVEST readiness assessment.
- Rank backlog items using RICE or WSJF with consistent inputs and scales.
- Preserve approved estimates; never silently convert T-shirt sizes or points to time.
- Guide users through capacity entry: sprint dates, location-specific public holidays, work patterns, allocation, leave, BAU, meetings and contingency.
- Account for role-specific availability, including Infrastructure Analyst and Cybersecurity Analyst, and remaining carryover effort.
- Separate technical discovery spikes from implementation.
- Produce conservative, balanced and feasible stretch alternatives.
- Recommend role-based allocation, sequencing, delivery risks and mitigations.
- Reforecast after capacity changes and validate using the custom SPRINT checklist.

## Place in the portfolio

1. [User Story Generator](../user-story-generator/SKILL.md): transform requirements into testable draft user stories.
2. [User Story Sizing Expert](../user-story-sizing-expert/SKILL.md): assess readiness, estimate size and propose story splits.
3. [Sprint Planner](./SKILL.md): prioritise and forecast a feasible sprint.

## How to install and use

Download [SKILL.md](./SKILL.md) (open the file on GitHub and use its raw/download option). In a compatible skills-enabled AI platform, import or create a skill named sprint-planner using that file. The exact installation journey depends on the platform. Where skills are not supported, supply the Markdown instructions as context with your planning request.

### Copy-ready example prompts

**1. Guided capacity planning**

```text
Use Sprint Planner Version 1.2. Guide me through entering the sprint calendar, working days, locations, applicable public holidays and shutdowns, team roles, headcount, work patterns, allocation percentages, leave, BAU, meetings and contingency. Include Infrastructure Analyst and Cybersecurity Analyst roles. Ask only for missing material information, calculate net capacity by role and obtain my confirmation before creating a sprint forecast.
```

**2. Upload a backlog and capacity spreadsheet**

```text
Use Sprint Planner to plan our next two-week sprint using the attached backlog and capacity table. Use WSJF, preserve the approved T-shirt estimates and independent person-day estimates, identify dependencies and ask blocking questions before forecasting. Confirm that the capacity deductions are not counted twice. Recommend conservative, balanced and feasible stretch options and complete SPRINT validation.
```

**3. RICE-based planning**

```text
Use Sprint Planner with RICE prioritisation. Use the supplied reach window, impact scale, confidence and comparable effort units. Respect mandatory work and dependency readiness ahead of score-based selection. Identify candidate work for each forecast, explain deferrals, and validate the result with SPRINT.
```

**4. Reforecast after capacity or scope changes**

```text
Use Sprint Planner to reforecast our previously approved sprint. Two additional QA leave days were approved and an urgent security remediation item has been raised. Ask for the remaining effort, approved priority and any missing specialist capacity. Calculate the revised net capacity without double-counting leave or contingency, ask for approval, then identify what must move out of the sprint. Do not waive the Definition of Done.
```

**5. Tailor resources, holidays and percentages**

```text
Use Sprint Planner with our team-specific capacity model. Add a Solution Architect, UX Designer and Data Engineer. For each resource group capture location, roster, headcount, part-time work pattern, team allocation percentage and review windows. Consider national, state/territory, local and substitute public holidays, plus approved organisation shutdowns. Keep employee leave separate. Show capacity and selected workload in person-days and report role utilisation and remaining capacity as percentages of net capacity. Confirm the percentage bases and capacity table before forecasting.
```

### Input template

| Input | What to provide |
| --- | --- |
| Objective and horizon | Product goal, outcome, sprint duration or dates |
| Backlog | Story IDs, scope, acceptance criteria/readiness, estimates and units |
| Priorities | RICE or WSJF inputs, scales, mandatory work/deadlines |
| Dependencies | Technical blockers, prerequisites, specialist availability |
| Capacity | Team methodology, sprint calendar, public holidays by location, work patterns and allocations, availability by role, leave, BAU, meetings, contingency, historical basis if relevant |
| Carryover | Validated remaining scope and effort |
| Quality | Definition of Done, Definition of Ready if used, test/release constraints |

### Guided capacity entry (Version 1.2)

Choose one: answer guided questions, paste/upload a completed spreadsheet or table, or provide previously approved net capacity and its included deductions.

1. Enter sprint start/end dates, working days/rosters and capacity units.
2. Confirm public holidays and shutdown dates for each work location.
3. Enter team members by role and anonymous group, headcount, work pattern and allocation to the team. Include infrastructure and cybersecurity specialists when applicable; mark them core, shared, external reviewers or not required.
4. Enter holidays/shutdowns, leave, BAU/on-call, meetings/other work and contingency. Specify any deductions already included. Use zero for confirmed none; blank means unknown. Do not enter personal leave reasons.
5. Review the calculated gross-to-net capacity table and confirm or correct it before the skill creates the sprint forecast.

Copy this table into the conversation or a spreadsheet (add rows for different locations, allocations or rosters):

| Role / anonymous group | Headcount | Location | Work pattern / allocation % | Holiday / shutdown dates or days | Leave dates or days | BAU / on-call | Meetings / other | Contingency |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Developer | | | | | | | | |
| QA Specialist | | | | | | | | |
| Business Analyst | | | | | | | | |
| Infrastructure Analyst | | | | | | | | |
| Cybersecurity Analyst | | | | | | | | |

Use consistent hours/person-days, identify whether numeric entries are per-person or totals for the role, and confirm the denominator for percentage contingency. The skill adjusts scheduled work for location and allocation, avoids overlapping deductions, and flags required specialist capacity or review availability before scheduling dependent work.

Infrastructure Analyst responsibilities may include environments, connectivity, configuration, deployment and operational readiness; Cybersecurity Analyst responsibilities may include access-control review, security testing and required security approval. Adapt these responsibilities to the team's actual arrangements.

### Customise resources, holidays and allocation

The suggested five roles are editable defaults, not a fixed limit. Add rows for any role or resource group that has different availability or responsibilities. A role can be core, shared, an external reviewer or not required for the current sprint.

| Customisation | What to enter or request |
| --- | --- |
| Resource types | Developer, QA, BA, Infrastructure Analyst, Cybersecurity Analyst, UX Designer, Solution Architect, Data Engineer, Product Owner, vendor specialist or another role |
| Public holiday types | National, state/territory/provincial, regional/local, observed/substitute public holidays; confirm which apply to the relevant work location and roster |
| Other non-working time | Organisation shutdown, approved company holiday, collective closure; distinguish these from statutory public holidays |
| Leave types | Annual, approved personal, long-service or other authorised absence; enter only dates/duration, not private reasons |
| Work pattern | Standard week, part-time hours, compressed week, rostered days or shifts |
| Allocation to team | Percentage of actual scheduled work for each resource/group, with review windows for shared specialists |
| BAU and overhead | Hours/person-days or a percentage with an explicitly agreed denominator and no overlapping deductions |
| Reporting | Hours/person-days, allocation percentage, utilisation percentage, residual capacity and role-specific bottlenecks |

If looking up actual holiday dates, request official local calendar sources for the sprint dates and jurisdiction, and confirm workplace applicability. A holiday that falls outside the resource's scheduled work does not reduce capacity; overlapping holiday, leave and shutdown time must be deducted only once.

#### Percentage capacity and allocation example

Distinguish three percentages:

- **Team allocation %:** The share of a resource's scheduled work assigned to the team.
- **Utilisation %:** Selected work effort divided by confirmed net role capacity × 100.
- **Remaining capacity %:** Remaining capacity divided by confirmed net role capacity × 100.

Example (fictional): a cybersecurity analyst is scheduled 10 working days, allocated 50% to this team, with one holiday and one separate leave day. BAU is 0.5 allocation-adjusted days and contingency is 0.5 allocation-adjusted days.

| Calculation | Person-days |
| --- | ---: |
| Gross scheduled days × 50% | 5 |
| Holiday deduction × 50% | −0.5 |
| Separate leave deduction × 50% | −0.5 |
| BAU | −0.5 |
| Contingency | −0.5 |
| **Net delivery capacity** | **3** |
| Selected effort | 2 |
| **Remaining capacity** | **1** |

Utilisation = 2 ÷ 3 × 100 = 66.7%; remaining capacity = 1 ÷ 3 × 100 = 33.3%. For zero net capacity, show utilisation as N/A and do not schedule positive effort. If work patterns vary by day or group, calculate using actual scheduled/allocated hours instead of a flat multiplier. Do not apply allocation to already-adjusted inputs twice or combine incompatible units.

If using a percentage for contingency, explicitly confirm its base (for example, capacity remaining after leave, holiday and BAU deductions). Keep the underlying effort units visible alongside percentages. Percentages do not establish calendar feasibility or substitute for capacity in scarce roles.

#### Permanently customise the skill

1. Copy/fork SKILL.md and follow the [shared skill maintenance and testing guide](../README.md#customise-and-improve-your-own-copy-of-any-skill).
2. To add a default resource type, edit **Section 1 — Guided capacity intake**, add a row and relevant responsibilities in **Section 2 — Readiness and dependencies**. Update role-specific demand/capacity and specialist gates where necessary.
3. To add local holiday or non-working-time categories, edit the calendar intake and table in Section 1. Preserve the rules that only applicable scheduled time is deducted, overlaps are removed, and location/roster applicability is confirmed.
4. To change allocation or contingency input/reporting defaults, edit the capacity intake in Section 1 and **Section 4 — Calculate usable capacity**. Specify the percentage denominator, preserve actual time units, show utilisation/residual percentages, handle zero capacity and retain the confirmation checkpoint.
5. Update Section 6 (SPRINT) and the output template in Section 7 if your new resource or reporting requirement needs an explicit validation check.
6. Add or revise the README prompts and test examples; record the change in the changelog. Test a normal sprint, an overlap of leave and holidays, a part-time or shared specialist and a specialist bottleneck. Verify capacity manually before accepting or sharing the new version.

### Expected output

A draft sprint forecast with goal, confirmed inputs/clarification, readiness assessment, prioritisation calculations, capacity, selected and deferred work, role-based allocation, dependency sequence, risks, alternatives and validation. All forecasts require delivery team and product owner review.

## Custom SPRINT validation

SPRINT is a project-specific mnemonic, not an established industry standard.

| Check | Meaning |
| --- | --- |
| S | Sprint goal |
| P | Priority |
| R | Readiness |
| I | Interdependencies |
| N | Net capacity |
| T | Testing and delivery |

Each check is rated Pass, Review or Fail, with evidence and next actions.

## Evaluation: fictional HR policy chatbot

All data below are fictional. No actual employee data, deployment or backlog changes were used. The scenario involves secure employee-specific policy retrieval, English input, cited responses, clarification, routing and employee-confirmed escalation.

### Baseline (WSJF, Version 1.0)

Two-week sprint; role capacities after leave, BAU and contingency: developers 14, QA 7 and BA 6 person-days. Seven implementation stories total 27/14/7.5 person-days by role. Secure retrieval (US-003) is blocked on permission enforcement. An approved separate spike requires 2/1/1 days; US-001 profile and US-002 input are ready in a controlled environment. Balanced forecast selects the two ready stories plus spike (8/4/2.5 days), leaving 6/3/3.5. No production release is claimed.

### Version 1.1 additional forward tests

RICE inputs use reach per quarter, comparable impact values, fractional confidence and independently estimated additive person-days. High-scoring but blocked work is deferred.

| Item | Dev/QA/BA days (original) | Reach | Impact | Confidence | RICE |
| --- | --- | ---: | ---: | ---: | ---: |
| US-002 English input | 2/1/0.5 | 1000 | 2 | 0.90 | 514.29 |
| US-004 cited answers | 4/2/1 | 800 | 3 | 0.80 | 274.29 |
| US-001 employee profile | 4/2/1 | 800 | 2 | 0.90 | 205.71 |
| US-003 secure retrieval | 8/4/2 | 800 | 3 | 0.70 | 120.00 |
| US-006 routing | 2/1/1 | 250 | 1 | 0.80 | 50.00 |
| US-007 confirmation email | 4/2/1 | 250 | 2 | 0.70 | 50.00 |
| US-005 clarification | 3/2/1 | 350 | 1 | 0.80 | 46.67 |

| Scenario | Result |
| --- | --- |
| RICE prioritisation | Mandatory spike + US-002 + US-001 selected; higher-ranked US-004 excluded because US-003 is blocked. RICE ties preserved. Net 14/7/6; load 8/4/2.5. Conservative: spike + US-002 (4/2/1.5); no safe ready stretch. |
| Carryover | US-001 original 4/2/1 replaced for planning by validated remaining 1/2/0.5, not a guessed completion percentage. Mandatory spike 2/1/1. |
| Reduced capacity | Additional QA leave of 4 days reduces net to 14/3/6. Mandatory carryover + spike use 3/3/1.5, leaving 11/0/4.5. US-002 deferred despite aggregate spare capacity. Conservative and balanced coincide; no safe stretch. |
| Dependency gate | Spike produces documented evidence for permission and fail-closed retrieval, not implemented retrieval. Reassess/split/re-estimate US-003 after spike and check actual remaining calendar and capacity. |
| Validation | S/P/R/N supported for bounded draft; I/T require calendar, handoff, review and DoD confirmation. |

The Markdown frontmatter passed structural validation. Independent AI forward tests exercised RICE and a combined carryover/reduced-capacity scenario; arithmetic was checked separately. These simulations are not proof of live integration, production readiness, planning accuracy against historical team delivery, or exhaustive support for all Agile methods.

### Version 1.2 capacity and specialist forward test

Fictional two-week working calendar, two developers, one QA, one BA, one infrastructure specialist at 50% allocation and one cybersecurity specialist at 25%. Location A has one simulated holiday, location B has none. One developer's leave overlaps the holiday; infrastructure has two leave days, adjusted to 50% allocation. Approved BAU and contingency are included. The calculated team capacity table is presented before the forecast and requires confirmation.

| Role | Gross | Holiday | Non-overlapping leave | BAU | Contingency | Net person-days |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Development | 20 | 2 | 1 | 2 | 1 | 14 |
| QA | 10 | 1 | 1 | 1 | 1 | 6 |
| BA | 10 | 1 | 0 | 1 | 1 | 7 |
| Infrastructure | 5 | 0 | 1 | 0.5 | 0.5 | 3 |
| Cybersecurity | 2.5 | 0.25 | 0 | 0.25 | 0.25 | 1.75 |
| Total | 47.5 | 4.25 | 3 | 4.75 | 3.75 | 31.75 |

Independent AI forward test and separate arithmetic check passed: no duplicate holiday/leave deduction; specialist allocations correctly applied; secure retrieval requiring 2 cybersecurity days deferred because net cybersecurity capacity is 1.75, despite overall spare capacity. Only the ready profile story is proposed after simulated confirmation. Exact specialist calendar and DoD remain human review gates. This is a simulated test, not a verified workplace holiday calendar or live resource plan.

## Human oversight

Review estimate validity, readiness evidence, real team calendars, external approvals, priority scores, quality criteria and secure delivery constraints before accepting any forecast. Never treat the suggested sprint scope as a commitment. The skill does not automatically write to a delivery tool or assign people to work.

## Method references

- [The Scrum Guide](https://scrumguides.org/scrum-guide.html)
- [RICE prioritisation — Intercom](https://www.intercom.com/blog/rice-simple-prioritization-for-product-managers)
- [Weighted Shortest Job First — Scaled Agile](https://framework.scaledagile.com/wsjf/)

## Changelog

- **1.2:** Guided calendar-based capacity intake, public holiday and leave overlap handling, part-time/shared resource allocation, Infrastructure Analyst and Cybersecurity Analyst gates, and capacity confirmation before forecasting.
- **1.1:** Compact intake, explicit dependency gates, validated capacity units and role bottlenecks, carryover/reforecasting, spike exit criteria, conditional stretch scope, and additional scenario testing.
- **1.0:** Initial planning workflow, adaptive capacity, RICE/WSJF, role allocation and SPRINT validation.

Developed using AI-assisted product discovery, iterative scenario testing and human review. Distributed under the repository's existing licence.
