# Stakeholder & Requirements Analysis Expert

**Version 1.1 | Product discovery, business analysis and requirements management**

An AI-assisted, evidence-led workflow for converting interviews, workshop notes, transcripts, recordings, feedback and enterprise documents into traceable requirements. It reconciles conflicting evidence, preserves decisions, creates prioritisation recommendations and prepares a structured handover to the [User Story Generator](../user-story-generator/README.md).

This is a reusable Markdown skill, not a standalone application, transcription engine, approval mechanism or live backlog integration. It works in English and defaults to advanced analysis. It adapts to Agile, traditional and hybrid methods.

## What it produces

- Executive summary, business objectives and scope/exclusions.
- Source and stakeholder registers; suggested RACI where useful.
- Atomic requirement catalogue with stable IDs, evidence classification, revision, source locator, objective and approval status.
- Functional/non-functional requirements, constraints, assumptions, conflicts, changes, decisions, dependencies, risks and questions.
- MoSCoW or organisation-specific prioritisation with rationale and status.
- TRACE quality assessment and scoped handover; source-to-requirement-to-story reconciliation when downstream outputs are supplied.

The skill never equates a transcript, an analyst assumption or suggested prioritisation with approval. Security/privacy blockers remain blocked even when a user requests partial analysis.

## Get started

1. Open [SKILL.md](./SKILL.md), select GitHub's Raw/download option and save it under the exact filename `SKILL.md`.
2. In a compatible skill-enabled AI environment, create/import a skill from that file using its skill-management interface. If native skills are not supported, attach the file or paste its instructions into the conversation.
3. Invoke the skill by its display name, or by its identifier `stakeholder-requirements-analysis-expert` where the platform supports named invocation (e.g. `@stakeholder-requirements-analysis-expert` or `$stakeholder-requirements-analysis-expert`).
4. Provide authorised source material, known baseline requirements and the decision scope. English transcript excerpts are sufficient if recordings are not accessible. Avoid unnecessary confidential or personal data.
5. Answer blocking questions. If data is unavailable, explicitly request scoped partial analysis. Review evidence, status and TRACE outcomes before approving any change or handover.
6. Pass only confirmed and sufficiently clarified requirements to the [User Story Generator](../user-story-generator/SKILL.md); it runs its own checkpoint. Return generated stories for coverage reconciliation.

If importing manually, preserve the YAML name and description. The downloadable SKILL.md is self-contained; no additional scripts or external model are required. Media analysis depends on the host's available tools and authorisation, not the Markdown file. A public copy does not update a separately installed skill automatically.

## Guided evidence entry template

Copy the template, fill what you know, and leave unknown fields as Unknown or Not available. Do not invent information simply to complete the form.

| Field | Your entry |
| --- | --- |
| Project / product | |
| Business problem and desired outcome | |
| Intended users and excluded users | |
| Current baseline version, existing R-IDs | |
| Delivery / requirements methodology | Agile / traditional / hybrid / existing method |
| Analysis scope and release horizon | |
| Prioritisation method, scale, units, confidence | MoSCoW by default |
| Decision authority by domain (scope, technical, security/privacy, policy) | |
| Known business rules, constraints, dependencies | |
| Requested output | Advanced / scoped partial / specific analysis |
| Confidentiality and media access limitations | |

Add one row per source:

| Source ID | Title/type | Date/version | Speaker/author role | Location or accessible material | Approval authority/scope | Access and evidence limits |
| --- | --- | --- | --- | --- | --- | --- |
| S-001 | | | | | | |
| S-002 | | | | | | |

Add sources as needed. Supply actual transcript timestamps, page numbers, section references or line references where available. Do not fabricate timestamps or assign speakers.

### Change-control entry

| Field | Example (fictional) |
| --- | --- |
| Change ID | CHG-001 |
| Baseline ID / revision | R-008 v1: permanent employees only |
| Requested change | Explore contractor access |
| Source / locator | S-002 L03 |
| Business rationale | Reduce routine enquiries |
| Affected objective / scope / downstream IDs | BO-001 / MVP scope / TBD |
| Domain approval authority | Product Owner, with relevant security/policy validation |
| Decision | Deferred to future discovery |
| DEC-ID / effective scope | DEC-001 / MVP retains permanent employees |

## Copy-ready example prompts

### 1. Initial discovery from multiple stakeholder sources

> Use Stakeholder & Requirements Analysis Expert. Analyse my attached stakeholder interviews, workshop notes, policy documents and feedback. Consolidate duplicate needs without losing evidence, classify requirements, ask blocking questions before finalising, and return the advanced catalogue, traceability, conflicts, MoSCoW and TRACE validation. Do not treat statements as approvals.

### 2. Meeting transcript, recording or video

> Use Stakeholder & Requirements Analysis Expert to extract requirements, decisions, conflicting stakeholder views and open questions from my approved meeting recording and transcript. Record which material is accessible; cite exact timestamps or transcript lines where available, identify roles only when evidenced and report unclear passages. If you cannot access the recording, request an English transcript. Do not claim to have reviewed inaccessible media.

### 3. Missing evidence and partial analysis

> Analyse the attached HR chatbot requirements. The access policy recording is unavailable and I cannot obtain it this week. Produce scoped partial analysis of what is supported; quarantine access-dependent requirements, distinguish unknowns and list the decision or evidence required. Do not assume permission rules.

### 4. Change to a confirmed requirement

> My current baseline is attached. An authorised decision changes R-008 from permanent employees only to verified permanent and fixed-term employees; contractor access remains excluded. Record the existing and revised requirement, evidence, decision authority, scope, impacted stories and readiness. Keep conflicting suggestions separate and preserve change history.

### 5. Alternative prioritisation

> Our team uses RICE rather than MoSCoW. Use our supplied quarterly reach, impact scale, confidence percentages and person-month effort. Show calculations, original scores, ties, missing inputs and exclusions. Do not invent effort or convert between methodologies. Priorities are provisional until we approve them.

### 6. Handover and reconciliation

> Prepare a structured handover for User Story Generator from the confirmed catalogue. Separate business objectives, actionable requirements, candidates and blocked items, preserve R-IDs and revision references, and show proposed handover coverage. Once I provide the generated user stories, reconcile actual R-ID → US-ID → AC-ID → QA-ID links, flag orphaned or stale requirements and any unapproved candidate that entered scope.

### 7. Role-specific analysis

> We are analysing an employee self-service product. Include the Product Owner, P&C, Payroll, Infrastructure Analyst, Cybersecurity Analyst, Solution Architect, QA and Accessibility Specialist as relevant. Distinguish evidenced authority from suggested responsibilities in the RACI and ask who can approve material decisions.

### 8. Review a requirements baseline without generating stories

> Review my existing requirements register using TRACE. Assess each dimension with evidence, identify critical and high conflicts, distinguish requirement readiness from implementation and release readiness, and provide improvement actions. Do not create stories or update external tools.

## Validation and evidence conventions

| TRACE | What is checked |
| --- | --- |
| T — Traceability | Valid source and objective links, IDs and revisions |
| R — Relevance | Genuine user or business need within the evidenced scope |
| A — Ambiguity | Atomic, clear, observable requirements |
| C — Completeness and consistency | Critical rules, limits, dependencies and conflicts |
| E — Evidence | Confirmed, stated, inferred, proposed, conflicted, unknown and superseded information separated |

Use Pass, Conditional Pass, Fail or Not Assessable. A critical failure or critical unassessable result blocks affected handover; no average score overrides this. Track lifecycle and readiness separately from evidence and priority approval. A candidate can be explicitly deferred without becoming a confirmed delivery obligation.

## Customise your copy

For one run, express changes in your prompt. For recurring changes, edit your own SKILL.md (not the public original unless you own it). Keep the two YAML keys and preserve blocking, evidence, approval, privacy and human-review guardrails.

| What to customise | Where / how |
| --- | --- |
| Stakeholder roles and authority | Sections 1 and 3; add your role titles, authority domains and genuine approvals. Suggested RACI is not confirmed authority. |
| Evidence statuses and required fields | Section 2; map local labels to the existing meanings and retain candidate/confirmed separation. Add source type, version or location fields. |
| Conflict severity | Section 3; map organisation labels to critical/high/medium/low without weakening blocking semantics. |
| Change workflow | Section 3; add change owner, review board, approval states, lifecycle or version scheme; preserve stable IDs and history. |
| Priority method | Section 5; add agreed scales, formulas, units, time horizon and approval process. Supply actual thresholds if used. Keep unassigned items visible. |
| Must-have warnings | Section 5; set a warning threshold only if agreed. Exclude objective and deferred records from the denominator; never downgrade essential controls automatically. |
| Output formats / categories | Section 6; add custom requirements types, role names, columns, export schema or concise mode. Retain required evidence and blocked status. |
| Media policy | Section 2; specify permitted sources, retention, transcription methods and review process. Never claim inaccessible recordings were analysed. |
| Handover | Section 8; add your backlog tool fields or ID scheme; do not invent downstream links or bypass story-generator checks. |
| TRACE | Section 7; add checks and evidence standards; no invented scores or averaging away safety/approval blockers. |

Beginner GitHub workflow: fork or copy the portfolio, create a branch, edit the skill and guide, increment the version for behaviour changes, test a normal/incomplete/conflict case, review changes, merge, then re-import the updated skill on your own platform. See the [portfolio maintenance guide](../README.md#customise-and-improve-your-own-copy-of-any-skill).

Reusable improvement prompt:

> Review my SKILL.md and README.md. Make a minimal versioned revision to support [change]. Preserve evidence, traceability, critical clarification, privacy and human approval. Update examples and test normal, incomplete and changed-decision cases. Show changes and limitations before publishing.

## Fictional HR policy chatbot case study

The initial conversation-based Version 1.0 test extracted 26 records: 18 initially confirmed, 4 conflicted, 3 stated and 1 inferred. After five fictional stakeholder decisions, the register contained 22 confirmed records (including a business objective), 1 deferred candidate, 2 stated candidates and 1 inferred candidate. Four material conflicts were resolved; no new approval was invented. TRACE was conditional, not production-ready. The seven proposed story groupings mapped 21 actionable confirmed records; these were not actual downstream story links. The initial test was a self-evaluation, not independently validated.

Version 1.1 specifically separates priority, evidence, lifecycle and readiness; adds an intake template, media limits, formal change history and domain approval, conflict severity, explicit priority denominators and warning, and actual downstream coverage checks.

Testing scope: fictional examples only, including incomplete inputs, unavailable media, change requests, missing scoring values and story handover. No live HR systems, production policies, actual recordings or external backlog records are used. See the test summary below for observed checks.

### Version 1.1 forward-test summary

Three independent simulated agent runs exercised the actual instructions, with synthetic requests and no expected answers included in the prompts. The tests are behavioural checks, not software certification.

| Test condition | Observed result | Assessment |
| --- | --- | --- |
| Missing essential access rules | Scoped partial mode; confirmed intranet entry-point scope could progress; two unresolved policy records quarantined | Pass |
| Inaccessible recording | Marked unavailable, no invented transcript/timestamps, requested authorised transcript or decision when available | Pass |
| Changed stakeholder decision | Preserved R-001 rev1 as history, approved rev2 from the stated Product Owner, retained the unchanged cybersecurity restriction; unapproved contractor request quarantined | Pass |
| Alternative RICE prioritisation | Calculated 200 × 2 × 0.8 / 2 = 160; left missing-effort R-002 unscored and did not claim complete ranking | Pass |
| High Must concentration | Reported 3/3 eligible actionable requirements as proposed Must, excluded an unapproved mobile candidate and warned without downgrading security | Pass |
| Actual User Story Generator handover | Ran User Story Generator v1.2 on a synthetic 3-requirement confirmed scope; one draft story, five Given/When/Then criteria and five QA scenarios; R-004 candidate excluded | Pass |
| Actual coverage reconciliation | 3/3 requirements linked to story, AC and QA; 5/5 criteria linked to QA; no stale revision or candidate leakage | Pass |

The story generator output is draft behaviour and test design, not executed QA, implementation or approval. No real media transcription, external system integrations, performance or production validation was attempted. Different input combinations and organisations require further review.

## Version history

| Version | Changes |
| --- | --- |
| 1.0 | Evidence classification, adaptive methodology, MoSCoW, source reconciliation, clarification checkpoint, TRACE, structured handover. |
| 1.1 | Guided intake, media limitations, change-control and authority registers, conflict severity, independent eligibility status, priority checks and alternative scoring, readiness boundaries, downstream coverage reconciliation. |

## Licence

See the portfolio's [GPL-3.0 licence](../LICENSE). TRACE is a custom qualitative checklist, not an industry certification. Review all outputs with responsible human stakeholders.
