# Guided intake and validation — v1.1

Use only the relevant modules. Ask for missing blocking items, not all fields again. Unknown/unavailable is a valid answer; preserve authorised fictional fixtures as synthetic. Keep protected raw sources in their approved location.

| Module | Guided fields |
|---|---|
| Review context | RET-ID/version; team/scope; Agile method; time window; objective; audience/authority; scope exclusions |
| Baseline | Goal, original items and estimates/units, definitions, role capacity, dependencies, DoD, decisions |
| Actuals | Source, dates, reported status versus verified completion, confirmed carryover, actual capacity/effort, scope revisions, quality, guardrails and outcomes |
| Evidence | SRC-ID; accessible? permission? consent? audience? page/row/time if available; period, claim, evidence class, restrictions, gaps |
| Privacy | Approved audience, minimum aggregation threshold, cohort sizes, risk of re-identification, suppression/redaction, consent, confidential escalation route |
| History | Prior RET/ACT/EXP IDs, definitions, time windows, scope/cohort, comparable baseline and actual, prior status and decisions |
| Scoring | Method, horizon, approved scale/anchors and directions, scoring evidence, mandatory classification, readiness, dependencies, authority; for voting use aggregates only and approved privacy release |
| Experiment | Hypothesis, outcome vs adherence vs guardrail, baseline, target, unit, denominator, window, test design, owner role, effort, decision rights and review trigger |
| Governance | Confirmed vs suggested owner, approval status, escalation, change version, disposition and affected downstream skills |

## Validation log

Record RET-ID, output scope, evidence links, prerequisite, checkpoint status (ready/blocked/scoped), limitation, available evidence, withheld conclusions and resolution owner. A scoped report may finish without pretending that blocked outputs passed.

Root cause gate: specify symptom, evidence of temporal order, mechanism, direct test or corroboration, competing explanations, scope and reviewer. Record per-claim status. With appropriate reviewer validation, an independently reproduced failure can establish a specific immediate cause without proving a wider organisational root cause. Without validation, record the supported mechanism pending review, not a verified cause. Do not use unapproved sensitive source material as corroboration.

Historical comparability: record definition, units, denominator, cohort, window, DoD, scope changes, evidence coverage and comparison rationale for each series. Compare only adequately aligned periods; explicitly qualify minor explainable differences. Do not compare incompatible point scales or verified with reported-only counts.

## Deterministic scoring

Run `python scripts/score_improvements.py --input inputs.json` from skill root, or feed JSON on stdin. No third-party dependencies. The JSON object must include `approved: true`, `method`, `items` with unique string IDs, Boolean `mandatory` and `readiness` (ready, blocked, unknown). Numerical scores use an explicitly agreed inclusive two-number scale, e.g. `scale: [1,5]`. ICE needs `formula: "product"` or `"mean"` and impact/confidence/ease. WSJF needs value/time_criticality/risk_reduction and positive job_size on `size_scale` (same units for all candidates). Impact vs Effort needs impact/effort and approved inclusive high thresholds `impact_high` / `effort_high`. Voting needs authorised aggregate release, eligible_count, participant_count, tokens_per_participant, minimum_group, and aggregate votes on each discretionary item (including actual zero). Confirm budget, voting method and privacy independently; this tool only supports aggregate token allocation; other methods require separate approved validation. A participant count meeting minimum does not guarantee anonymity. Do not input personal votes or private comments. The helper rejects malformed configuration/invalid numeric input and does not rank missing factors; voting with missing counts withholds the whole vote ranking. Exact ties share competition rank; score text uses exact integers or fractions (including terminating fractions). Quadrants do not imply rank. Mandatory items are separate; readiness is echoed, not established by scores. Review complete-cohort coverage and gate dependencies separately; the calculator does not schedule work or approve a release.

## Experiments and action reconciliation

Maintain action ID, previous IDs/merge or supersession rationale, action status, experiment maturity, evidence, approval and outcome status. Use one canonical action for duplicates; preserve related but distinct actions with shared links. Distinguish process compliance (e.g. percent of eligible items with a review checklist) from outcome (e.g. blocked handoff time) and guardrail (e.g. security exceptions). Report denominator, comparable baseline, target and actual for each; no success inferred from compliance only. Evaluated does not mean effective; adoption and sustained effect are distinct evidence gates.

## Handover coverage

For each actual recipient route, list eligible canonical source IDs and classify each as mapped, blocked, deferred, omitted or not applicable, with reason. Separate mapped/eligible from disposition/eligible (zero denominator N/A). Carry source/version, original estimates and units, gates, approval status, unknowns and evidence classes. Verify receiving skill's input and blocking checkpoint rather than copying a recommendation as approval. Record recipient invocation and result separately from proposed transfer; if no execution, mark not executed. Privacy and data minimisation override coverage. Reconcile after revisions.
