# Product Discovery & Customer Insights Expert

**Version 1.1 | Skill 10 in the Applied AI Product Management Skills portfolio**

An evidence-led, reusable discovery workflow for product managers, product owners, business analysts, UX researchers, service designers, employee-experience and AI product teams. Use it to understand customers' actual needs, identify opportunities, compare credible solutions and decide what to learn next. It does not assume that a chatbot, AI, or any other preferred solution is the answer.

## What is included

- [SKILL.md](SKILL.md): reusable instructions, 12 functional modules, 6 decision gates and DISCOVER validation.
- [Evidence intake and validation](references/validation-and-intake.md): reusable intake fields, evidence classification, privacy, AI gates and experiment maturity.
- [Discovery methods](references/discovery-methods.md): adaptive research and prioritisation guidance.
- [Artefact and handover contracts](references/artefact-contracts.md): 23 deliverables and all nine recipient contracts.
- [Calculator reference](references/calculator.md) and [Python helper](scripts/score_discovery.py): five deterministic prioritisation approaches; [regression tests](scripts/test_score_discovery.py).
- [TEST-REPORT.md](TEST-REPORT.md): actual fictional scenario test results, independent checks, refinements and limitations.

## Install and use

1. Download the **entire** skill folder, keeping its directory structure, including `SKILL.md`, `references/` and `scripts/`. In GitHub you can use Code → Download ZIP for the repository, extract it and locate this folder. To download just the Markdown, open a file and use its raw/download action, but the companion files are important.
2. In your skill-enabled AI environment, use the supported custom-skill installation/import workflow. Select the folder or package as required by that environment; keep the skill name in the YAML frontmatter unchanged. See your platform's installation instructions, since interfaces differ. In another AI chat without native skills, supply the SKILL.md and relevant references as context; ask it to apply the instructions (scripts require an execution environment).
3. Start a fresh conversation with a short, specific prompt from the examples below. Supply authorised, de-identified input; the skill will ask blocking questions.
4. Confirm or correct the scope, evidence, methodology, criteria, authority and material assumptions. For unavailable data, say “not available; provide scoped analysis.” Do not confirm guesses as real observations.
5. Review evidence IDs, privacy, denominators, competing interpretations, mandatory gates and DISCOVER statuses. Treat outputs as drafts. Provide them to another skill only for its intended purpose, with versions and restrictions preserved.
6. For Python tests, from the skill folder run `python -m unittest discover -s scripts -v` (Python 3, standard library only). Check the relevant calculation independently. The calculator never validates real evidence, authority, consent, platform permissions or implementation readiness.

## Guided intake

Fill what you know; leave unavailable fields explicitly unknown. You do not need to complete every row for a narrow request.

| Group | What to provide |
|---|---|
| Scope | Product/initiative, decision question, desired outcome, horizon, lifecycle stage, baseline revision, audience and decision owner |
| Existing context | Objectives, KPIs, scope, requirements, constraints, backlog, estimates, budget/capacity evidence, prior research/decisions |
| Source register | Source ID, version, type, date/window, custodian, permitted access/use, locator (page/row/time), evidence purpose, limitations |
| Research coverage | Eligibility, recruitment, invited/responded/completed and question-level counts, unique participants vs tickets or task attempts, possible overlap, missing groups and accessibility |
| Inputs | Approved interviews, transcripts, accessible audio/video, surveys, task observations, anonymised analytics and support events, feedback, existing personas/journeys |
| Privacy | Consent, intended audience, disclosure threshold, retention rules, sensitive cases to omit, complementary-cell or re-identification risks |
| Prioritisation | Method(s), comparable cohort/horizon, evidence, scales/weights/units, mandatory gates, readiness, sensitivity assumptions |
| Solutions | Current state, do-minimum, credible alternatives (including non-AI), constraints, evidence, research vs implementation eligibility |
| Experiment | Hypothesis, protocol revision, baseline/comparator, cohort, metrics/denominator, outcome/process/guardrails, criteria, owner, authority, environment, results and review trigger |
| Governance | Decision/change IDs, owner and authority, approvals vs proposals, excluded evidence, unresolved risks, affected downstream records |

**Media:** Only provide recordings you are authorised to share. Use an approved transcript with timestamps when available. If a file is inaccessible or unintelligible, the skill must mark it unavailable and exclude its content from claims. Never guess what a person said or felt.

## Copy-ready example prompts

### 1. Start solution-neutral product discovery (full engagement)

> Use Product Discovery & Customer Insights Expert v1.1 for our HR policy experience. Our objective is to reduce HR support enquiries and help permanent employees find applicable guidance. Preserve confirmed requirements, SharePoint policy and permission constraints, employee confirmation and existing project baseline. Do not assume a chatbot is the preferred solution. Guide me through the intake and ask blocking questions before analysis. Produce the full discovery artefacts, evidence register, opportunity tree, alternatives, experiments, gates, DISCOVER and appropriate handovers.

### 2. Analyse multi-source interviews, surveys and recordings

> Analyse my approved interview notes, survey responses, intranet analytics and meeting transcripts/recordings. Register evidence by ID and actual locator. Reconcile duplicates, distinguish independent methods from distinct participants, retain conflicting observations, check missing denominators, sample coverage, privacy, accessibility and bias. Do not infer unavailable media. Ask blocking questions, then report supported insights separately from hypotheses.

### 3. Develop personas, JTBD and journeys

> Use the approved research to create behaviour-based segments, evidence-supported personas or explicitly labelled proto-personas, Jobs to Be Done, current-state journey maps and a service blueprint. Trace each finding to evidence and flag unobserved steps, conflicting needs, missing groups and accessibility barriers. Do not fabricate demographics, biographies or feelings.

### 4. Prioritise opportunities with a chosen method

> Recommend Opportunity Scoring, Impact vs Evidence, RICE, ICE or Kano for this discovery decision. Explain the trade-offs. Ask me to confirm the method, cohort, values, definitions, scales, horizon and missing-input rules before calculation. Keep mandatory items separate, preserve readiness, show exact ties and evidence, and run an independent calculation check. No inferred Kano categories from ordinary feedback.

### 5. Compare sensitivity and ranking stability

> Using the approved paired importance/satisfaction data, perform Opportunity Scoring and independently verify the baseline. Change each eligible opportunity's satisfaction by -1 and +1 separately, retaining all other inputs. Show exact ties, reversals, unscored rows and scale-boundary cases. Request separate approval for any joint scenario. Do not interpret the scenarios as probabilities or change the baseline.

### 6. Compare solution alternatives and AI suitability

> Compare current state, content-only improvement, enhanced search, FAQ/human routing and a chatbot for the same employee outcome. Keep research eligibility separate from implementation eligibility. Assess accessibility, adoption/trust, feasibility, cost and evidence; unknown costs are unknown, not zero. Assess AI permission allow/deny/unknown cases, approved policy version, citation/accuracy, refusal, privacy, escalation confirmation, oversight and rollback. Block affected progression for failed or unverified mandatory controls.

### 7. Design and evaluate experiments

> Create hypothesis and experiment registers using the approved opportunity. Separate outcome, process adherence and guardrail measures. Ask for baseline, comparator, cohort, denominator, criteria, authorisation, environment and reviewer. Design an accessible test with stop conditions, then evaluate only the supplied actual results. Distinguish successful, failed, inconclusive and Not Assessable results, cumulative maturity and validated learning. No real experiment execution or production approval.

### 8. Work with incomplete or sensitive evidence

> We do not have a verified population denominator, actual approval or access to a workshop recording. Some feedback is from a protected small group. Do not invent a transcript, show identifying detail, pool counts or score incomplete opportunities. Ask only blocking questions; if unavailable, complete a limited-evidence review with withheld outputs, privacy exclusions, evidence-bound findings and next research steps.

### 9. Reconcile changed stakeholder decisions

> A sponsor now proposes automatic escalation instead of employee review and confirmation. Keep the previously approved baseline unchanged. Create a formal change proposal with rationale, affected evidence/requirements/solution gates/experiments and downstream records, conflicting authority, decision owner, revalidation and stale-output impacts. Do not implement, approve or change scope without authorised decision.

### 10. Prepare and validate downstream handovers

> Using my discovery outputs, prepare applicable structured handovers for all nine existing portfolio skills. Keep proposed vs confirmed records distinct, preserve original sprint forecast/estimates/targets, redact restricted feedback and list mapped, blocked, deferred, omitted and N/A IDs. When I explicitly request receiving execution, apply each receiving skill's native checkpoint and report actual returned IDs, coverage and gaps without claiming acceptance.

### 11. Adapt the research approach

> Our organisation uses continuous discovery with fortnightly interviews, an accessibility specialist, a research operations lead and a customised evidence scale. Propose a configuration for this engagement, preserving decision gates, source/claim provenance, minimum-disclosure controls and outcome metrics. Do not rewrite the installed skill unless I request a versioned revision.

## Methods and calculation

| Method | Best used for | Calculation / output |
|---|---|---|
| Opportunity Scoring | Compare unmet needs with matched importance/satisfaction measures | I + max(I − S, 0); matched eligible cohort |
| Impact vs Evidence | Decide where learning is needed | Approved high/low thresholds and quadrants, not a forced rank |
| RICE | Comparable opportunities or initiatives | Reach × Impact × Confidence / Effort |
| ICE | Rapid learning prioritisation | Approved Impact × Confidence × Ease or mean |
| Kano | Understand satisfaction drivers | Approved paired functional/dysfunctional answer matrix and category counts; no forced class or rank |

Approve definitions and data first. RICE/ICE are not automatically delivery estimates; the backlog prioritisation skill assesses delivery prioritisation separately. Do not combine incomparable scores. High rank cannot override a gate, dependency or unknown readiness. For custom formulations use separate verified arithmetic. This helper supports opportunity one-way and joint satisfaction scenarios, not arbitrary sensitivity for every method.

Example **fictional** aggregate input, save locally as `inputs.json` (the flag represents actual user confirmation in a real session):

```json
{
  "approved": true,
  "method": "opportunity",
  "cohort": "Fictional matched permanent employee cohort",
  "horizon": "MVP discovery",
  "scale": [0, 10],
  "cohort_size": 40,
  "items": [
    {"id":"OPP-01","mandatory":false,"readiness":"blocked","importance_sum":350,"satisfaction_sum":160,"paired_count":40},
    {"id":"OPP-02","mandatory":false,"readiness":"unknown","importance_sum":340,"satisfaction_sum":180,"paired_count":40},
    {"id":"OPP-03","mandatory":true,"readiness":"blocked"}
  ],
  "sensitivity":{"approved":true,"mode":"one_way","shifts":[-1,1]}
}
```

Run:

```bash
python scripts/score_discovery.py --input inputs.json
python -m unittest discover -s scripts -v
```

Expected scores: OPP-01 = 13.5, OPP-02 = 12.5; OPP-03 is separate mandatory work. OPP-01 remains blocked. A +1 satisfaction shift for OPP-01 or a -1 shift for OPP-02 ties the baseline comparison. See [calculator reference](references/calculator.md) for other methods, exact fraction output, validation and joint scenarios.

## Outputs and quality checks

The skill scales to the request, with twelve modules, twenty-three deliverable contracts (including evidence, personas, JTBD, journeys, blueprint, opportunity tree, options, hypotheses, experiments, learning and registers), and six conditional decision gates. It can produce scoped findings instead of unsupported full analysis.

DISCOVER is a custom portfolio framework, not a certification:

| Check | Meaning |
|---|---|
| D | Desirability |
| I | Insight Integrity |
| S | Strategic Alignment |
| C | Customer Representation |
| O | Opportunity Validation |
| V | Viability and Feasibility |
| E | Experimentation |
| R | Readiness and Recommendations |

Each result is Pass, Conditional Pass, Fail, Not Assessable or justified Not Applicable. Do not average or hide mandatory failures. Gates distinguish research readiness, validated problem/opportunity, solution hypothesis, experiment evaluation and delivery referral. A mock pass only applies to that authorised mock scope; it is not release approval.

## Integration with the portfolio

| Related skill | Handover purpose |
|---|---|
| [Stakeholder & Requirements Analysis](../stakeholder-requirements-analysis-expert/README.md) | Confirmed claims and candidate requirements, conflict/decision context and traceability |
| [User Story Generator](../user-story-generator/README.md) | Confirmed requirement IDs, behaviours, guardrails and candidate stories, not approved backlog |
| [User Story Sizing](../user-story-sizing-expert/README.md) | Existing estimates, clearly scoped candidate spikes/work and uncertainties, not assumed size |
| [Product Backlog Prioritisation](../product-backlog-prioritisation-expert/README.md) | Opportunity evidence, separate mandatory work and readiness, not a delivery rank |
| [Sprint Planner](../sprint-planner/README.md) | Ready candidate work, dependencies and verified capacity inputs (if supplied), not commitment |
| [Sprint Review & Delivery Insights](../sprint-review-delivery-insights-expert/README.md) | Outcome definitions, actual comparable observations and learning, not invented delivery metrics |
| [Product Roadmap & Strategy](../product-roadmap-strategy-expert/README.md) | Validated or candidate opportunities, outcome alignment, alternatives, dependencies and gates |
| [Business Case & Benefits Realisation](../business-case-benefits-realisation-expert/README.md) | Alternatives, incremental evidence, cost/benefit assumptions and attribution gaps |
| [Sprint Retrospective & Continuous Improvement](../sprint-retrospective-continuous-improvement-expert/README.md) | Protected team-level learnings and possible improvement experiments with evidence and constraints |

The recipient must independently ask blocking questions. Prepare a versioned handover envelope; do not claim a receiving skill executed, accepted, issued IDs or approved scope unless it actually did. The detailed contracts distinguish mapping from disposition and prior records from new proposals.

## Customise and improve your own copy

For a one-off preference, state it in your prompt. To change future behaviour, edit your own copy on a separate GitHub branch/fork or local folder. Keep the name and description in YAML frontmatter and do not break relative links.

| Change | Where to customise | Test before use |
|---|---|---|
| Research programme / cadence | M01 and method reference; input fields | Existing baseline and cadence, incomplete research scope |
| Evidence scale, source criteria, research taxonomy | M02 and validation reference | Independent vs duplicate evidence, conflict and missing counts |
| Segments, personas and accessibility | M03–M05 and intake | Supported vs inferred personas, underrepresented groups, accessible protocol |
| Adding research, UX, infrastructure, cybersecurity, privacy or other specialist roles | Intake and M08–M11 | Distinguish suggested role from authorised reviewer, availability/capacity unknown |
| Organisational scoring method, scale, weight or threshold | M07, calculator reference and helper/tests if applicable | Missing and invalid values, exact ties, units, sensitivity, mandatory gates |
| AI controls and decision gates | M09–M11 and validation reference | Denied/unknown permission, failed or missing accessibility, human oversight |
| Experiment design, outcome metric, review periods | M10 and intake | Separate process from outcomes; success, failure and unavailable evidence |
| Disclosure thresholds or audience | M02 and intake | Small groups, complementary suppression, distinctive quotations, unknown consent |
| New downstream skill / required fields | M12 and artefact contracts | Recipient native checkpoint, mapping and blocked disposition |
| Delivery capacity, holidays, percentage allocations | Use [Sprint Planner's guide](../sprint-planner/README.md) rather than adding unverified estimates here | Region-specific holidays, leave, allocations and specialist availability |

Example improvement request: “Review my SKILL.md, README and references. Propose a minimal versioned change to support [new requirement]. Retain evidence, privacy, accessibility, neutrality, clarification and human checkpoints. Update relevant tests, show changes, and do not publish or install until I approve.”

Test normal input, incomplete input, conflicting evidence and a situation that must fail a gate, plus relevant numerical tests. Update version and docs for behavioural changes. Commit to your own branch, review the diff, then merge and re-import or update your installed copy; a GitHub edit alone need not change an installed skill.

## Release notes

Version 1.1 strengthens the ten Step 4 findings DISC-ENH-001–010: guided evidence intake, independent evidence/coverage checks, privacy, persona and accessibility validation, deterministic score/sensitivity controls, option neutrality, AI safety controls, experiment maturity, formal change/duplicate traceability and receiving-skill coverage. See the [test report](TEST-REPORT.md) for the actual findings and checks.

All research, HR policy chatbot fixtures, stakeholder decisions and test outcomes in the report are fictional. No claim of actual customer research, operational performance, production permissions or investment approval is made. Use only authorised evidence and seek appropriate human review.
