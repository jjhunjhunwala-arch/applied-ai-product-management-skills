# User Story Sizing Expert

**Version 1.1** | AI-assisted Agile backlog refinement and relative estimation

A reusable AI skill for product managers, business analysts, Scrum Masters, delivery leads, developers and QA teams. It assesses estimation readiness, surfaces hidden delivery effort and prepares defensible, provisional relative sizing recommendations for team discussion.

## Business problem

Well-written user stories are not always ready for estimation. Missing technical context, unclear dependencies, integration complexity and overlooked quality obligations can lead to unreliable estimates. This skill makes those uncertainties visible before sprint planning.

## What it does

- Checks user-story readiness using INVEST.
- Identifies blocking questions and defers estimates for stories that lack essential information.
- Adapts to a team's chosen relative estimation method (Fibonacci, T-shirt or an explicitly defined team scale).
- Calibrates against relevant historical team stories when available; otherwise marks estimates as generic and uncalibrated.
- Assesses existing capability maturity: reuse, configuration, enhancement, new development or unknown.
- Uses the custom CREDIT checklist to evaluate sizing drivers and explain uncertainty.
- Separates the consequences of business/security risks from delivery uncertainty.
- Compares backlog items consistently without forcing rankings or double-counting shared work.
- Recommends vertical story slices or technical investigations, preserving mandatory controls and original requirements.
- Generates provisional estimates, confidence rationale, re-estimation triggers and discussion questions for delivery teams.

## The CREDIT framework

CREDIT is an original qualitative checklist used by this skill, **not an established industry estimation standard or mathematical scoring formula**.

| Factor | What it assesses |
| --- | --- |
| **C** — Complexity | Difficult logic, rules and interactions |
| **R** — Risk and uncertainty | Delivery unknowns and possible rework; business/security impact is reported separately |
| **E** — Effort | End-to-end activities within the agreed Definition of Done |
| **D** — Dependencies | Related work, teams, vendors and approvals |
| **I** — Integration | Reuse, configuration or development of system interfaces |
| **T** — Testing | Functional, regression, integration, security and other applicable verification |

Each factor is assessed as Low, Medium, High or Unknown, with supporting evidence. Ratings inform professional judgement; they are not added together or converted into story points.

## Workflow

1. Review the user story and acceptance criteria.
2. Validate the team's sizing methodology and reference scale.
3. Assess INVEST readiness and clarify blockers.
4. Review capability maturity and CREDIT factors.
5. Recommend a provisional size, range and confidence.
6. Compare stories and identify candidates for investigation or decomposition.
7. Present rationale and open questions for team review.

## Installation and use

1. Download [SKILL.md](./SKILL.md).
2. Install/import it using the supported skill functionality of your chosen AI platform, or provide it as instructions in a compatible environment.
3. Invoke the skill with a user story, acceptance criteria, technical context, estimation method and historical reference stories if available.

Example:

> Use the User Story Sizing Expert to assess these user stories using our T-shirt scale. Check INVEST readiness, clarify blocking gaps, assess CREDIT factors, recommend provisional sizes with confidence and compare the stories. Propose smaller stories where appropriate and identify what our delivery team must validate.

The skill can also accept the output of a User Story Generator. It does not require a specific backlog system or external integration.

## Example output

A sizing assessment includes story ID, readiness, CREDIT evidence, capability maturity, provisional relative size/range, confidence, assumptions, dependencies, hidden work, recommendations for splitting, and questions for team estimation.

For example, in a fictional HR chatbot backlog, configuring existing English-language input is likely less extensive than implementing secure policy retrieval with new permission enforcement work. The relative recommendation depends on the team's actual implementation scope and references.

## Testing and validation

Version 1.1 passed structural validation and two fresh AI-assisted scenario tests.

| Fictional HR chatbot story | Generic T-shirt size | Plausible range | Confidence |
| --- | --- | --- | --- |
| US-002 — Plain-English questions | S | XS–S | Medium |
| US-007 — Employee-confirmed email escalation | M | M–L | Medium |
| US-003 — Secure approved-policy retrieval | L | L–XL | Low |

The comparative test used fictional assumptions: the existing English input and email integration can be reused with configuration, consent and failure handling are in scope for email, and secure retrieval requires metadata and permission enhancements. No historical team sizing references were supplied. The earlier single-story analysis recommended XL for US-003, within the same L–XL range; the fresh comparative pass recommended L. This difference demonstrates the limits of uncalibrated relative sizing.

The test identified the incompatibility of a T-shirt scale and an eight-story-point maximum, without inventing a mapping. It also flagged the secure retrieval story for refinement, with full permission enforcement required in any usable slice. A separate underspecified salary-information story was correctly marked Not Estimated and returned blocking clarification questions instead.

These are fictional conversational tests, not independent software implementation, security or real-team estimation validation. A final minor instruction to explicitly explain changes from earlier estimates was added after the tests and structurally revalidated.

## Human oversight and limitations

- All recommendations are **provisional estimates pending delivery team validation**.
- Generic anchors are not universal sizing thresholds and cannot establish sprint capacity or delivery dates.
- Story points and T-shirt sizes should not be mechanically converted or compared across teams.
- Platform integration capabilities must be verified by technical specialists; the skill does not independently establish implementation feasibility.
- Mandatory security, privacy, accessibility and other quality controls must not be deferred to reduce estimated size.
- Use approved or fictional examples; do not publish confidential employee or enterprise information.

## Framework references

- [Agile Alliance — INVEST](https://agilealliance.org/glossary/invest/)
- [Agile Alliance — Planning Poker](https://agilealliance.org/glossary/planning-poker/)

## Version history

| Version | Changes |
| --- | --- |
| 1.1 | Capability maturity, scale consistency, separate risk impact and delivery uncertainty, confidence calibration, comparative sizing, safer decomposition, clarification ownership and spike exit criteria |
| 1.0 | Initial INVEST readiness, CREDIT sizing, provisional estimation and splitting workflow |

Developed through iterative AI-assisted product design, fictional enterprise scenario testing and human review. Final licensing and public publication are the repository owner's decisions.
