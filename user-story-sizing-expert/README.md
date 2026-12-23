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

### Input checklist

| Input | What to provide |
| --- | --- |
| Story and acceptance criteria | Existing IDs, persona, capability, benefit, testable criteria |
| Method and scale | T-shirt, Fibonacci, modified Fibonacci or team-defined scale |
| Reference stories | Same team's relevant historical estimates and scope, if available |
| Team threshold | Maximum preferred size in the same estimation unit |
| Implementation context | Existing capabilities, integrations, dependencies, constraints, security and QA obligations |
| Definition of Done | Agreed delivery, review, testing and deployment scope |

### Copy-ready example prompts

**1. Size a backlog using T-shirt sizing**

```text
Use the User Story Sizing Expert to assess these user stories using our T-shirt scale XS, S, M, L, XL. Check INVEST readiness, ask blocking questions before sizing affected stories, and assess CREDIT factors. Recommend provisional sizes, ranges and confidence. Compare the stories, propose smaller slices where appropriate and identify what the delivery team must validate.
```

**2. Use a Fibonacci scale with calibration**

```text
Use User Story Sizing Expert to estimate my backlog using our Fibonacci scale 1, 2, 3, 5, 8, 13. Our preferred maximum is 8 points. Compare each story with the attached approved reference stories from our team and preserve their IDs. Explain any significant differences and flag stories that should be split. Do not convert story points into time.
```

**3. Assess an unclear or oversized story**

```text
Use User Story Sizing Expert to evaluate US-003. Start with INVEST and the blocking clarification checkpoint. Determine whether existing functionality can be reused or requires enhancement. If scope or feasibility is too uncertain, mark it Not Estimated and propose a timeboxed investigation with exit criteria for team approval. Preserve mandatory security and testing in every suggested usable slice.
```

**4. Re-estimate after a technical spike**

```text
Reassess the previous estimate for US-003 using these approved spike findings. Keep the same estimation scale and reference anchors. Explain what changed in complexity, uncertainty, dependencies, integration and testing, and recommend a revised provisional size, range and confidence. Identify changes to story splits and any remaining blockers.
```

### How to tailor this skill

| Need | How to customise during a run |
| --- | --- |
| Another scale | Provide the ordered scale, its anchors and same-unit preferred maximum |
| Team calibration | Provide completed/estimated reference stories from the same team; explain relevant DoD differences |
| Specialist effort | Specify infrastructure, security, data or architecture involvement and whether it is hands-on work or a review dependency |
| Additional quality factors | Ask the skill to consider domain-specific compliance, privacy, accessibility or operational readiness within relevant CREDIT factors |
| Shorter output | Ask for a comparative table, retaining blocking gaps, rationale, risk and provisional status |

Do not turn CREDIT ratings into a numeric points formula, compare point counts across teams, or convert incompatible units without an agreed basis. A maximum of 8 points cannot be used as a T-shirt threshold without an approved mapping. Missing team reference stories produce generic, uncalibrated estimates.

For permanent changes, edit sections 1 (method/scale), 3 (CREDIT), 4–5 (sizing/decomposition), or 6 (output), as appropriate. Preserve the blocking readiness checkpoint and quality gate. Follow the [shared skill maintenance and testing guide](../README.md#customise-and-improve-your-own-copy-of-any-skill). Test with an adequately specified story, an underspecified story and a scale mismatch or oversized story before using the revision.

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
