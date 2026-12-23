# Sprint Planner

**Version 1.1** | AI-assisted Agile delivery planning

A reusable AI skill for creating realistic, goal-oriented, capacity-validated sprint or iteration forecasts from estimated user stories and prioritised backlogs.

## Business problem

Sprint planning often overestimates delivery capacity, overlooks role-specific constraints and dependencies, or treats uncertain technical implementation as ready work. This skill helps product managers and delivery teams identify these issues before forecasting a sprint.

## Capabilities

- Adapt to the team's Agile methodology and capacity planning approach.
- Apply a blocking clarification checkpoint and INVEST readiness assessment.
- Rank backlog items using RICE or WSJF with consistent inputs and scales.
- Preserve approved estimates; never silently convert T-shirt sizes or points to time.
- Account for role-specific availability, BAU, contingency and remaining carryover effort.
- Separate technical discovery spikes from implementation.
- Produce conservative, balanced and feasible stretch alternatives.
- Recommend role-based allocation, sequencing, delivery risks and mitigations.
- Reforecast after capacity changes and validate using the custom SPRINT checklist.

## Place in the portfolio

1. [User Story Generator](../SKILL.md): transform requirements into testable draft user stories.
2. [User Story Sizing Expert](../user-story-sizing-expert/SKILL.md): assess readiness, estimate size and propose story splits.
3. [Sprint Planner](./SKILL.md): prioritise and forecast a feasible sprint.

## How to install and use

Download [SKILL.md](./SKILL.md) (open the file on GitHub and use its raw/download option). In a compatible skills-enabled AI platform, import or create a skill named sprint-planner using that file. The exact installation journey depends on the platform. Where skills are not supported, supply the Markdown instructions as context with your planning request.

Example invocation:

> Use Sprint Planner to plan our next two-week sprint. Analyse the attached backlog and team capacity. Use WSJF, preserve the approved T-shirt estimates and independent effort estimates, ask blocking questions before forecasting, and recommend conservative, balanced and stretch plans. Complete SPRINT validation.

### Input template

| Input | What to provide |
| --- | --- |
| Objective and horizon | Product goal, outcome, sprint duration or dates |
| Backlog | Story IDs, scope, acceptance criteria/readiness, estimates and units |
| Priorities | RICE or WSJF inputs, scales, mandatory work/deadlines |
| Dependencies | Technical blockers, prerequisites, specialist availability |
| Capacity | Team methodology, availability by role, leave, BAU, contingency, historical basis if relevant |
| Carryover | Validated remaining scope and effort |
| Quality | Definition of Done, Definition of Ready if used, test/release constraints |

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

## Human oversight

Review estimate validity, readiness evidence, real team calendars, external approvals, priority scores, quality criteria and secure delivery constraints before accepting any forecast. Never treat the suggested sprint scope as a commitment. The skill does not automatically write to a delivery tool or assign people to work.

## Method references

- [The Scrum Guide](https://scrumguides.org/scrum-guide.html)
- [RICE prioritisation — Intercom](https://www.intercom.com/blog/rice-simple-prioritization-for-product-managers)
- [Weighted Shortest Job First — Scaled Agile](https://framework.scaledagile.com/wsjf/)

## Changelog

- **1.1:** Compact intake, explicit dependency gates, validated capacity units and role bottlenecks, carryover/reforecasting, spike exit criteria, conditional stretch scope, and additional scenario testing.
- **1.0:** Initial planning workflow, adaptive capacity, RICE/WSJF, role allocation and SPRINT validation.

Developed using AI-assisted product discovery, iterative scenario testing and human review. Distributed under the repository's existing licence.
