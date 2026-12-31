# Sprint Retrospective & Continuous Improvement Expert

**Version 1.1 | Skill 9 of the Applied AI Product Management Skills portfolio**

A reusable, evidence-led, psychologically safe AI skill for Agile retrospectives, impediment investigation, improvement prioritisation and measurable continuous improvement. Designed for product managers, Scrum Masters, Agile coaches, delivery leads, business analysts and cross-functional teams. It supports Scrum, Kanban, hybrid teams, release and project retrospectives and can run standalone or with the other eight portfolio skills.

## What this skill produces

An advanced retrospective with executive summary, strengths and findings, evidence register and scoped clarification results; delivery/process metrics and historical comparability; impediment, cause and conflict registers; ranked discretionary improvement backlog and separate mandatory remediation; PDCA experiment and action registers, escalation and decision/change tracking; IMPROVE validation and traceable handovers. Results remain draft until validated by the appropriate people. It never rates individuals, infers emotions, invents causes, votes or metrics, or commits resources.

## Installation and first run

1. Download this entire folder (GitHub: open the repository, use **Code → Download ZIP**, then extract this skill folder). Keep `SKILL.md`, `references/` and `scripts/` together. The Markdown contains the instructions; the reference supplies intake and checking detail; the optional standard-library Python calculator provides exact, reproducible arithmetic.
2. In a skill-enabled AI platform, import the folder or ZIP according to the platform's skill-installation workflow. If only a single SKILL.md is supported, attach the reference separately and use the formulas manually if script execution is unavailable. In a non-skill platform, attach the Markdown and reference and explicitly ask it to follow them. Installation interfaces vary by platform.
3. Invoke by name and specify the scope (facilitation, analysis, experiment design, effectiveness review or historical comparison). Provide authorised sources; redact employee-identifying details. For sensitive records use an approved environment only.
4. Answer the blocking questions. Say “not available” for genuinely unavailable inputs: the skill will report a clearly scoped result instead of substituting assumptions.
5. Verify original forecast and units, evidence classification, methods/scales, eligibility gates, privacy, actions and approval status. Have team/governance owners approve changes; retain versioned outputs for review.
6. To run the calculator locally: install Python 3, enter the skill directory and run `python scripts/score_improvements.py --input inputs.json`. Run `python -m unittest discover -s scripts -v` for regression tests. No third-party packages required.

## Guided intake — what to provide

| Topic | Example information (replace with approved data) |
| --- | --- |
| Scope | Retrospective ID, dates, team, Scrum/Kanban, objective, audience, format, facilitator |
| Baseline | Original sprint goal, item IDs, estimates/units, role capacity, DoD, dependencies |
| Actual delivery | Reported vs verified status, actual effort/capacity, carryover, scope revisions, quality/outcomes |
| Team evidence | Authorised notes, surveys, accessible recordings or transcripts, feedback, source IDs/date/permission |
| Privacy | Audience, access permission, minimum group size policy, aggregation and re-identification constraints, confidential route |
| Earlier improvements | Action and experiment IDs, statuses, actual measures, appropriate approvals, review dates |
| Prioritisation | Approved framework, scales, anchors, effort basis, votes (aggregates only), gates/dependencies, provenance |
| Experiments | Baseline, outcome target, adherence and guardrail measures, authority, capacity, trial/review window |
| History | Comparable periods, same definitions/units/cohorts, actual evidence and changes |

Use the full [guided intake and validation reference](references/validation-and-intake.md). When dates and resource locations are known, supply calendars/holidays through the Sprint Planner or Sprint Review skills; never infer actual capacity from the planned forecast.

## Copy-ready example prompts

### 1. First retrospective with guided intake
> Use Sprint Retrospective & Continuous Improvement Expert v1.1. Guide me through evidence intake for our two-week Scrum sprint. Recommend a retrospective format and ask blocking questions first. Separate reported status from verified completion, and respect team privacy. Produce advanced outputs and IMPROVE once evidence is sufficient.

### 2. Analyse approved workshop notes or media
> Analyse these authorised retrospective notes, transcript and recording using Start, Stop, Continue. Identify strengths, conflicting perspectives, impediments and hypotheses. Cite available source IDs and timestamps only. If a recording is inaccessible, ask for an approved transcript; do not infer content. Withhold identifying small-group or sensitive feedback.

### 3. Prioritise improvement opportunities with ICE
> Use ICE product with an approved 1–5 scale (impact, confidence, ease; higher ease = easier). Ask me for evidence and all missing scores. Keep mandatory remediation, dependency sequencing and readiness separate. Do not rank incomplete items as zero. Preserve ties and validate calculations using the helper.

### 4. Compare other prioritisation methods
> Recommend Impact vs Effort, WSJF or team voting for our improvement backlog. Confirm scales and thresholds, cost-of-delay components/job size units or authorised aggregate votes and token budget, respectively. For voting use our approved privacy threshold and no personal records. Show coverage, uncertainty, ties and mandatory work separately.

### 5. Investigate a blocker without blame
> Investigate this verified delivery symptom using 5 Whys and Fishbone. Distinguish immediate blocker, supported causal mechanism pending reviewer, verified cause and systemic hypothesis. Maintain a conflict register, identify competing explanations and specify evidence/tests needed; do not blame individuals.

### 6. Design and review experiments
> Propose PDCA experiments for our selected improvements. For each, distinguish process adherence, outcome and guardrail measures; specify baseline, target, denominator, owner role, capacity and authorisation, review trigger and stop criteria. Label missing baselines Not Assessable. When I provide actual results, compare like-for-like and recommend adopt/adapt/stop or investigate without treating compliance alone as success.

### 7. Compare sprint history
> Compare these three sprint reviews. Validate metric definitions, windows, Done criteria, cohort, scope, units and source coverage. Report comparable changes only; exclude incomparable periods and avoid causal claims. Reconcile previous actions and duplicates; retain unresolved effectiveness.

### 8. Fictional HR policy chatbot practice
> Use the synthetic HR chatbot sprint: US-001 4/2/1 Dev/QA/BA partial reported; US-002 2/1/0.5 reported complete, DoD evidence unavailable; SPIKE-001 2/1/1 not started. Original planned net capacity 14/7/6 person-days; no actual capacity/effort or dates, no scope changes. US-003 blocked pending US-001 and the spike. Do not infer causes or verified completion. Ask blocking questions, then produce a scoped retrospective. Keep proposed dependency review, spike exit criteria, DoD evidence and action tracking separate from approved work; route handovers to all eight skills.

### 9. Prepare next-sprint and portfolio handovers
> Reconcile the approved improvement action register and confirmed carryover. Prepare traceable handovers to Sprint Planner, Sizing, Requirements, Story Generator, Prioritisation, Roadmap, Review and Business Case. Show mapped/eligible and disposition coverage, reasons for blocked/deferred items, original units and gates. Run recipient checkpoints if available; do not assume new capacity, scope or funding.

## Methodologies and customisation

Edit a **copy** of SKILL.md and reference, increment version and retest; do not silently rewrite historical baselines or outcomes. Keep the core safety and evidence requirements intact.

| Change | Where/how to customise |
| --- | --- |
| Retrospective formats | Section 4: add e.g. a company facilitation format, prompts, timeboxes and appropriate use cases |
| Agile metrics | Section 5: add metric definitions, denominators, measurement window, units and comparability rules |
| Resource roles | Intake and capacity sections: add Infrastructure Analyst, Cybersecurity Analyst, Architect, supplier/shared specialist or other role. Use role-level aggregate only; if role identifies a person, suppress that breakdown. Use confirmed allocation/availability, not inferred individual performance. |
| Calendar, leave, allocations | Record approved role capacity model, location, applicable holiday types, leave, BAU, contingency and allocation percentage if used. Distinguish planned vs actual, avoid double subtraction, hand off for recalculation. |
| Root cause | Section 6: choose 5 Whys, Fishbone, Pareto, Value Stream Mapping, Theory of Constraints, A3 or organisational method. Keep mechanism, corroboration, alternatives, scope and review gates. |
| Prioritisation | Section 7: change approved scales, anchors, impact/effort thresholds, ICE product vs mean, WSJF job-size units or voting tokens. For a new formula add a new helper method and regression fixtures; never silently convert historic scores. |
| Changes to privacy | Establish approved minimum safe aggregate size and audiences with relevant governance. Threshold alone does not confer anonymity; retain suppression and consent rules. |
| Improvement framework | Section 8: adapt PDCA to PDSA or established method, add maturity criteria, guardrails and explicit success/failure thresholds. |
| Registers and reports | Sections 9–11: extend stable ID fields, escalation roles, change control, output format and recipient coverage. Preserve version, status and traceability. |

### Calculator example

Save the following as `inputs.json` in this folder. All values are illustrative and require approval in a real retrospective.

```json
{
  "approved": true,
  "method": "ice",
  "formula": "product",
  "scale": [1, 5],
  "items": [
    {"id": "IOP-001", "mandatory": false, "readiness": "ready", "impact": 5, "confidence": 3, "ease": 4},
    {"id": "IOP-002", "mandatory": false, "readiness": "blocked", "impact": 4, "confidence": 3, "ease": 4},
    {"id": "SPIKE-001", "mandatory": true, "readiness": "unknown"}
  ]
}
```

IOP-001 = 60, IOP-002 = 48 (value ranking does not make it ready). SPIKE-001 is separate. Full schema is in the reference. For WSJF use positive job sizes; votes use approved aggregate counts; Impact vs Effort yields quadrants, not a forced score. Output integers/fractions preserve exact rank/ties; independently review any displayed rounding. Missing factor means unscored; invalid config/input raises an error; incomplete voting withholds ranking. The calculator does not validate causal claims, dependencies, privacy beyond supplied gates or make decisions.

## IMPROVE validation

| Check | Purpose |
| --- | --- |
| I | Inclusivity and safety |
| M | Measurement and evidence |
| P | Problem definition and prioritisation |
| R | Root cause integrity |
| O | Ownership and accountability |
| V | Validation and experiments |
| E | Effectiveness and evolution |

Pass, Conditional Pass, Fail and Not Assessable apply to material scopes; don't average away safety or mandatory gates.

## Integration with the portfolio

- [Sprint Review & Delivery Insights Expert](../sprint-review-delivery-insights-expert/README.md): verified actuals/metrics → retrospective; measured experiments → review.
- [Sprint Planner](../sprint-planner/README.md): authorised improvement candidates, dependencies, capacity and approved carryover.
- [User Story Sizing Expert](../user-story-sizing-expert/README.md): original units, uncertainty and evidenced learning; re-estimation checkpoint.
- [User Story Generator](../user-story-generator/README.md): approved requirements only; unapproved change and readiness gaps kept separate.
- [Stakeholder & Requirements Analysis Expert](../stakeholder-requirements-analysis-expert/README.md): evidence, conflicts and traceability.
- [Product Backlog Prioritisation Expert](../product-backlog-prioritisation-expert/README.md): score inputs, mandatory remediation, independent value and sequence.
- [Product Roadmap & Strategy Expert](../product-roadmap-strategy-expert/README.md): strategic constraints, outcome evidence and gates.
- [Business Case & Benefits Realisation Expert](../business-case-benefits-realisation-expert/README.md): attributable outcomes, cost and benefits evidence; no invented cash saving.

See [TEST-REPORT.md](TEST-REPORT.md) for the synthetic test matrix, actual results and limitations. No real employee data, production validation, external communications or approved organisational change is implied.

## Licence

See the [portfolio licence](../LICENSE).
