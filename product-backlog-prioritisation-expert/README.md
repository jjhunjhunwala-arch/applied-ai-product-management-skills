# Product Backlog Prioritisation Expert

**Version 1.1 | Skill 6 in Applied AI Product Management Skills**

An evidence-led reusable AI skill for product managers, product owners, business analysts and delivery teams. Prioritise work without confusing customer value, mandatory obligations, dependencies, delivery readiness or sprint capacity.

[Skill instructions](./SKILL.md) · [Portfolio home](../README.md)

## What it does

- Adapts to your organisation's methodology, time horizon, evidence and scoring scales.
- Supports RICE, WSJF, MoSCoW, Kano, Cost of Delay, Value versus Effort and custom weighted scoring.
- Maintains separate mandatory work, assumptions, conflicts, decisions, risks and dependency registers.
- Asks blocking questions before calculating affected scores; offers clearly scoped partial analysis when evidence is unavailable.
- Compares baseline, conservative and optimistic scenarios without changing the approved baseline.
- Produces a dependency-aware sequence distinct from value ranking, and a structured Sprint Planner handover.
- Validates results using the portfolio's custom VALUE framework and retains human decision ownership.

This is a repeatable instruction file, not a backlog management system, automatic scheduling engine or compliance certification. It does not connect to enterprise tools by itself. English only.

## 1. Install and run

1. Open [SKILL.md](./SKILL.md) on GitHub. Select **Download raw file** (or Raw and save as) and keep the name `SKILL.md`.
2. In a skill-enabled AI environment, import the downloaded skill using that environment's skill-management interface. If a folder or ZIP is required, place SKILL.md in a folder named `product-backlog-prioritisation-expert` and follow the platform instructions. For a local Codex setup, add that directory to your supported skills location; restart/reload if the environment requires it. Installation capabilities and menus vary.
3. If native skills are unavailable, attach SKILL.md to a conversation and ask the AI to follow the instructions. This does not install a persistent skill.
4. Attach authorised backlog and stakeholder evidence, or enter it using the intake template below.
5. Invoke the skill by name. Answer its blocking questions, or state that data is unavailable. Confirm scoring configuration before calculations.
6. Review results and VALUE findings. Approve or amend priorities, then send the handover to Sprint Planner. Save the reviewed decision baseline for subsequent reprioritisation.

## 2. Guided input template

Start with the decision context. Use Unknown or Not available rather than invented information.

| Field | Input |
| --- | --- |
| Product / objective / measurable outcome | |
| Planning horizon (MVP, release, roadmap, product) and date/window | |
| Scope and comparison cohort | |
| Decision owner and authority / baseline ID or version | |
| Preferred method(s), scales, weights and tie rules | |
| Evidence sources and dates | |
| Mandatory constraints, source and deadlines | |
| Conservative / optimistic assumptions and approval status | |

For each backlog item:

| ID/revision | Outcome / requirement | Status/readiness | Original size + unit | Prerequisites + status | Mandatory? source | Evidence/owner |
| --- | --- | --- | --- | --- | --- | --- |
| | | Unknown | | | | |

Add the relevant method-specific scoring columns (include source, date, owner and approval for each factor). Keep original estimates, role-based effort, and independently approved proxies separate.

| Method | Required fields |
| --- | --- |
| RICE | Reach population and period, impact scale, confidence %, effort in comparable units |
| WSJF | Business/user value, time criticality, risk reduction/opportunity enablement, approved job size |
| MoSCoW | Release horizon, necessity, alternatives/deferral consequence, owner |
| Kano | Customer research, segment, paired responses and agreed evaluation method, or clearly labelled qualitative hypotheses |
| Cost of Delay | Loss rate or time profile, units/currency, delay duration, evidence; duration/size if comparing a ratio |
| Value versus Effort | Value and effort scales, agreed high/low thresholds and boundary convention |
| Custom / weighted | Scale anchors, direction, normalisation, weights, aggregation and tie rule |

For scenario changes, provide baseline ID, item or factor, original value, changed value, reason, source and approval. For changes to actual decisions, also supply decision authority, date/effective scope and impacted items. Missing media transcripts should be supplied as accessible, authorised text; an unavailable recording is not evidence.

## 3. Copy-ready example prompts

**Start with guided intake**

```text
Use Product Backlog Prioritisation Expert v1.1 in Advanced mode. My objective is [objective] and the horizon is [MVP/release/roadmap]. Guide me through entering my backlog, sources, original sizes, mandatory work, dependencies and readiness. Recommend a suitable framework and ask blocking questions before calculating scores. Do not assume missing inputs.
```

**RICE**

```text
Use RICE for the attached comparable backlog. Reach is unique eligible users per quarter; impact is 0.25/0.5/1/2/3 (minimal/low/medium/high/massive); confidence is a percentage supported by evidence; effort is approved person-days. Keep mandatory work separate, preserve ties and show the formula, coverage, evidence and VALUE.
```

**WSJF**

```text
Use WSJF for our release backlog. Use our confirmed relative component scale 1,2,3,5,8,13; calculate relative Cost of Delay as business value + time criticality + risk reduction/opportunity enablement. Use the attached approved job-size proxy, preserve original estimates and flag any dependency or readiness gaps.
```

**Compare frameworks without combining scores**

```text
Present RICE and WSJF equally, with independent score tables, scales and rankings. Do not choose a primary framework or average rankings. Show mandatory obligations, essential prerequisites, differences, baseline/conservative/optimistic scenarios, ranking stability and a separate proposed dependency sequence. Ask before scoring any unconfirmed factor.
```

**MoSCoW**

```text
Use MoSCoW for our next MVP, preserving confirmed obligations and the product owner's decisions. Challenge unnecessary Must labels, identify workable deferral options, separate Won't this time from permanent rejection and show category counts with exclusions. Do not create a numerical rank within categories.
```

**Kano**

```text
Analyse this customer research using Kano. Identify customer segments, survey method and response limitations. Distinguish Must-be, performance, attractive, indifferent, reverse and questionable responses. If evidence is qualitative only, label hypotheses and recommend survey validation rather than claiming observed categories.
```

**Cost of Delay**

```text
Compare the incremental cost of postponing these items by 2, 4 and 8 weeks. Use our supplied currency, dated loss rates and deadline/step profiles. Don't extrapolate beyond supported time ranges. If our data supports it, calculate the agreed cost-of-delay/duration ratio separately. Flag unquantified risk.
```

**Value versus Effort**

```text
Classify items on our approved 1–10 value and effort scales, high meaning >=6. Show quick wins, strategic initiatives, fill-ins and items to question. Keep unknowns unclassified; distinguish mandatory work, blocked dependencies and sequencing from quadrants.
```

**Custom weighted model**

```text
Use our approved weighted scoring model: value 50%, strategic alignment 30%, low effort 20%. Each raw factor ranges 1–10, normalise benefit by dividing by 10 and low-effort benefit as (10-effort)/10. Confirm inputs, validate weights and show sensitivity if we supply alternative weights. Never score unknowns as zero.
```

**Incomplete evidence, changes and sprint handover**

```text
Continue with the available evidence only; label the analysis partial and list unscored items and why. Compare new stakeholder decisions with baseline [ID/version]; do not overwrite baseline or assume approval. Produce an updated conflict/decision register, VALUE validation and Sprint Planner handover preserving original estimates, readiness, deadlines, dependencies, spike exit gates and approval status.
```

## 4. Understanding the advanced output

The skill supplies an executive summary, guided intake/source ledger, clarification status, method configuration, separate discretionary and mandatory registers, unscored/deferred items, value scores and evidence, dependency-aware sequence, sensitivity analysis, decision and change records and handover. Numeric scores are recommendations unless the decision owner confirms them. Ties remain ties unless a rule has been approved. A high score does not imply readiness or capacity.

### VALUE validation

| Dimension | What to verify |
| --- | --- |
| V — Value | Outcome evidence, distinct benefits and meaningful comparison |
| A — Alignment | Objectives, scope, mandatory obligations and decision authority |
| L — Logical sequencing | Verified dependencies, blockers, prerequisites and gates |
| U — Uncertainty | Confidence, evidence gaps, scenario assumptions and stability |
| E — Effort and evidence | Original sizes/units, accurate calculations, sources and scoring coverage |

Pass, Conditional Pass, Fail and Not Assessable are qualitative statuses, not a numerical score. Review or resolve material defects before using results.

## 5. Customise your skill

For one analysis, give the preference in your prompt. For a persistent change, edit a copy of SKILL.md, test it and re-import it. The installed version and GitHub copy do not automatically synchronise.

| Need | Where to edit in SKILL.md | Example |
| --- | --- | --- |
| New decision context or input field | Section 1 | Add market segment, ESG objective or service level |
| Mandatory classifications | Section 2 | Add approved audit obligation, safety gate or contractual commitment with authority |
| Clarification rules | Section 3 | Require finance validation of monetary loss estimates |
| Scales or weights | Section 4 | RICE impact 0.25–3, organisation-specific weighted strategy criteria |
| Ties / rounding | Section 5 | Use confirmed tie-break criterion, never rounded values |
| Dependency types and gates | Section 6 | Vendor lead time, cloud environment, cyber review or infrastructure approval |
| Sensitivity bounds | Section 7 | Approved +/-10 percentage points confidence; test a new effort scenario |
| Reporting and VALUE | Sections 8–9 | Add reporting fields for portfolio steering committees |
| Handover | Section 10 | Add approved capacity fields, team estimate units, Infrastructure Analyst or Cybersecurity Analyst role effort. Keep role capacity planning in Sprint Planner. |

To preserve quality: keep the YAML name/description, maintain stable item IDs, non-fabrication, comparability, critical clarification, approved-vs-proposed status, original estimates, mandatory gates and human review. Do not remove safety controls for convenience. Increment the version for behavioural changes; update the README and test normal cases, missing evidence, invalid factors, tie or threshold boundaries, dependency cycles and changed approvals. Commit your own copy to a GitHub branch, review the diff, then merge and reinstall if approved.

Example change request:

```text
Refine my SKILL.md to include a weighted enterprise value model with [criteria, weights, scales and directions]. Keep mandatory constraints, separate sequencing, evidence, blocking questions, scenario baseline preservation and human approval. Update README examples and run independent regression tests including missing scores and a weight-sum error. Show the version and changed sections; do not publish until I approve.
```

## 6. Integration with the skills portfolio

| Skill | Connection |
| --- | --- |
| [Stakeholder & Requirements Analysis Expert](../stakeholder-requirements-analysis-expert/README.md) | Confirmed requirements, TRACE, objectives, evidence and decision changes |
| [User Story Generator](../user-story-generator/README.md) | Stable US IDs, criteria, traceability and draft/blocked status |
| [User Story Sizing Expert](../user-story-sizing-expert/README.md) | Original estimates, INVEST/CREDIT, uncertainty and splitting |
| [Sprint Planner](../sprint-planner/README.md) | Priorities, mandatory work, readiness, role estimates, dependencies and spike gate; planner independently checks capacity |
| [Sprint Review & Delivery Insights Expert](../sprint-review-delivery-insights-expert/README.md) | Actual outcome, estimate and blocker evidence for versioned reprioritisation |

## 7. Release notes and fictional testing

### 1.1 improvements

Guided score entry with evidence provenance; versioned baseline and change control; explicit plural-framework comparison; necessary mandatory scope and enabling-prerequisite distinction; score ledger, tie handling and coverage; typed dependency gates and cycle isolation; scenario ledger with percentage-point handling; effort reconciliation and explicit Sprint Planner eligibility/approval status.

### HR policy chatbot regression baseline

The fictional MVP serves permanent employees in English via the intranet, using approved SharePoint policies and employee-profile permissions. Permission uncertainty fails closed. SPIKE-001 investigates permission enforcement; US-003 remains blocked. Citations, clarification, routing (Payroll where payroll-related, otherwise P&C), and employee-reviewed email are downstream features. Contractor access remains future discovery, not a delivery commitment.

| ID | Dev / QA / BA (person-days) | Total | Baseline RICE | Baseline WSJF |
| --- | --- | ---: | ---: | ---: |
| US-001 Profile | 4 / 2 / 1 | 7 | 205.71 | 4.14 |
| US-002 English | 2 / 1 / 0.5 | 3.5 | 514.29 | 4.57 |
| US-003 Secure retrieval | 8 / 4 / 2 | 14 | 120.00 | 2.79 |
| US-004 Cited answers | 4 / 2 / 1 | 7 | 274.29 | 4.14 |
| US-005 Follow-up | 3 / 2 / 1 | 6 | 46.67 | 2.17 |
| US-006 Routing | 2 / 1 / 1 | 4 | 50.00 | 4.50 |
| US-007 Confirmed email | 4 / 2 / 1 | 7 | 50.00 | 3.43 |
| SPIKE-001 | 2 / 1 / 1 | 4 | Not scored | Not scored |

These are approved fictional test inputs and arithmetic outputs, not production estimates or approved priority order. The full estimate totals 52.5 person-days (29 Dev, 15 QA, 8.5 BA); essential US-001, mandatory US-003 and the unscored mandatory spike are separated from discretionary ordering. The original estimates are not altered. Earlier Wave 1 summary label of 12.5 days is corrected to 14.5 days for US-001 + US-002 + SPIKE-001; 12.5 days is the remaining aggregate net capacity, not selected effort. See the test results below.

### Independent instructional tests (v1.1)

Three independent AI test runs read and executed the actual instructions against synthetic inputs; the planner test also read its installed v1.2 instructions. The following are behavioural test outcomes, not independent human assurance or production integration. Example scoring fixtures provide agreed numerical inputs for calculation; if definitions, scale anchors or evidence are absent in a real run, the scoring checkpoint must still block affected recommendations.

| Test | Observed result |
| --- | --- |
| RICE | Four-item fixture B 514.29, D 274.29, A 205.71, C 120.00; applicable discretionary B then D remained stable across confidence/effort scenarios. |
| WSJF | A and D tied at 29/7; conservative A 3.766 vs D 3.314 breaks tie; baseline and optimistic tie retained. Separate rankings, no composite. |
| MoSCoW | A/C Must, B Should, D Could; contractor population explicitly outside MVP. Denominator clarified: include deferred actionable candidates, exclude out-of-scope populations; no within-category score. |
| Kano | Speed performance, citations attractive and access protection must-be treated as qualitative hypotheses; no fabricated surveys or compliance status. |
| Cost of Delay | Constant $2,000/week × 3 = $6,000; $10,000 deadline step loss remains $10,000; unknown rate unscored. Optional normalisation would reverse order, requires approval. |
| Value vs Effort | High >=6, four quadrants correctly classified including boundary; unknown value unclassified; 4/5 coverage. |
| Custom weighted model | Two items tied at 0.72 with 50/30/20 weights; unknown alignment unscored; 2/3 coverage. |
| Blocking checkpoints | Missing impact and T-shirt-only effort result in no RICE scores and no guessed conversions. |
| Dependency cycle | A→B→A, B→C quarantined; independent D remains conditional; mandatory C is not promoted. |
| Change control | Unauthorised revised scores recorded as proposed; original baseline preserved. |
| Sprint Planner | Seven valid WSJF story calculations; five discretionary ranks; SPIKE-001 separate. Planner accepted an explicitly approved, fictional aggregate capacity model and selected US-001, US-002 and SPIKE-001. |

Independent runner noted MoSCoW denominator ambiguity for deferred non-candidates versus real actionable backlog items; clarified in final v1.1. Scenario analysis for the four-item test changed only supplied confidence/effort factors, not the baseline or gate constraints. Evidence/scale limitations and missing ranges are marked Not Assessable rather than converted to fake confidence. These tests exercised supported methods and known edge cases, not every possible framework variant. Kano included a subsequent independent paired-response simulation using an explicitly agreed mapping and modal classification: X (n=4) O=2, A=1, M=1, other=0; observed performance mode. Y (n=4) I=2, R=1, Q=1, other=0; observed indifferent mode. Reverse/questionable responses were retained and flagged; no population-level inference, priority score or obligation was asserted. No real survey data was used.

### Sprint Planner integration details

| Role | Approved gross | Leave | BAU | Contingency | Net | Balanced load | Remaining |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Developer | 20 | 2 | 2 | 2 | 14 | 8 | 6 |
| QA | 10 | 1 | 1 | 1 | 7 | 4 | 3 |
| BA | 10 | 1 | 2 | 1 | 6 | 2.5 | 3.5 |
| Total | 40 | 4 | 5 | 4 | 27 | 14.5 | 12.5 |

Balanced forecast load = 53.7% of net aggregate capacity. The conservative option (US-001 + spike) uses 11 days and does not meet the complete balanced goal; no distinct safe stretch scope was found. US-003 cannot fit the balanced residual role capacity even if its permission gate clears (needs Dev 8, QA 4; residual Dev 6, QA 3). US-004–007 remain conditional/unknown and downstream. Proposed spike exit criteria require documented permission model, synthetic authorisation tests, risks, review and an explicit decision. The planner did not invent actual dates, calendars or specialist review windows. This exercise validates structured handover and conditional forecast behaviour; no live Copilot Studio, SharePoint, Jira, calendar or delivery integration was attempted.

VALUE and SPRINT results are scoped: arithmetic/accepted model verified; evidence, uncertainty, calendar, spike exit and testing limitations remain conditional or not assessable. No real release or sprint was approved by this test.

## Licence and contributions

See the portfolio's [GPL-3.0 licence](../LICENSE). Submit suggested improvements via a fork or branch with a documented version change, example prompts, test outcomes and known limitations. Do not upload confidential backlog info, recordings or employee data to a public repository.
