# Discovery methods, prioritisation and experiments — Version 1.1

Use this reference when selecting a discovery methodology, scoring opportunities/experiments, comparing alternatives or designing/evaluating research. The following are configurable working conventions, not universal mandatory scales or proof of outcomes. Obtain user/organisational confirmation for material choices before affected analysis; use approved alternatives when supplied.

## Select a discovery methodology

| Method | Apply when | Operational guidance |
| --- | --- | --- |
| Design Thinking | Explore a poorly understood human need | Empathise/research, define problem, ideate alternatives, prototype, test; label proposed vs executed |
| Double Diamond | Need broad exploration then focus | Discover and define problem; develop and evaluate alternatives; iterate as evidence changes |
| Continuous Discovery | Ongoing product/team learning | Maintain regular authorised customer touchpoints and outcome-driven opportunity/experiment backlog; frequency depends on capacity and research needs |
| Jobs to Be Done | Understand the progress users seek | Interview/observe triggers, contexts, actual alternatives/trade-offs and desired outcomes; separate reported emotional/social from inferred |
| Opportunity Solution Tree | Link outcome to opportunities, solutions and tests | Map outcome -> opportunities -> alternatives -> assumptions/tests, preserve multiple evidence links and unvalidated branches |
| Lean Startup | Test material solution/business hypotheses | Design small, safe Build–Measure–Learn cycles; collect evidence before learning decisions |
| Lean UX | Evaluate UX hypotheses collaboratively | State intended outcome, audience and intervention; test lightweight prototypes, capture usability/accessibility findings and adapt |
| Value Proposition Canvas | Align needs with potential value | Compare customer jobs, pains, gains against proposed solution/pain relievers/gain creators; do not infer fit from the canvas alone |
| Journey Mapping | Understand experience across stages and channels | Map current state with evidence; future state separate; include barriers, pain, outcomes and uncertainty |
| Service Blueprinting | Understand delivery dependencies | Link customer actions to frontstage, backstage, support process/system, dependencies, controls and blockers |
| Assumption Mapping | Identify high-consequence uncertainty | Compare importance/impact and evidence confidence (approved rubric), then investigate critical uncertain assumptions before lower-risk ones |
| 5 Whys / Fishbone | Analyse observed problems | Explore causal hypotheses; stop when evidence unavailable; no unverified causal attribution |

Match methods to decision, product lifecycle, research maturity, user access, sensitivity, time/resources and risk. Combine complementary methods if useful. Confirm protocol and consent, avoid duplicative collection, provide accessible participation, use existing evidence before new research. Do not simulate feedback or define one sample-size rule. Ask for target segments, inclusion/exclusion, recruitment frame, method, timeframe, coverage gaps and intended inference; distinguish purposeful qualitative sampling from population-representative quantitative designs. Check sampling bias, response/denominator and source independence. For high-stakes claims or statistical inference, require appropriate research/statistical review and verified method rather than overclaiming.

## Opportunity prioritisation working conventions

For each method, record method version, scoring horizon, eligible cohort, mandatory/excluded register, criterion definition, source and unit, approval, raw inputs, formula (if applicable), result, evidence strength, ties, constraints and decision. Ask for factors before calculation; no unknown-to-zero substitution. Higher scores do not establish business or delivery approval. Do not merge incomparable frameworks, different horizon/reach units or scores with dissimilar scales. Compare independently, report any conflicts and investigate.

| Method | Suggested configuration / validation |
| --- | --- |
| Opportunity Scoring | Approve comparable importance I and current satisfaction S scales with matching direction and range (e.g. 0–10, higher = more important/more satisfied). One proposed formula is I + max(I - S, 0); require approval of aggregation/weighting and survey denominator/cohort. Do not treat two different customer groups' means as one cohort unless weighting and coverage agreed. A high importance alone is not proof of unmet need; report I and S separately. |
| Impact vs Evidence | Use two approved dimensions, anchors and inclusive threshold definitions; high impact/low evidence = investigate; high impact/high evidence = consider downstream validation; low impact/low evidence = defer/investigate only if mandatory; low impact/high evidence = lower discretionary priority. Adjust to organisational method. Do not force numerical ranks from quadrants. Evidence is the strength of support, not confidence invented as a percentage. |
| RICE | Approve same reach population and time period, impact scale, confidence convention (fraction or explicitly converted %), effort units and estimation basis. Score = reach × impact × confidence ÷ positive comparable effort. Reach, impact, effort and confidence must have relevant supporting inputs; no arbitrary default or conversion of T-shirt sizes/story points to labour; distinguish discovery effort vs delivery effort; explicitly approve interpretation and scale before scoring. |
| ICE | Approve Impact, Confidence, Ease with same direction (higher ease = easier) and comparable anchored scales. Confirm formula (e.g. product I×C×E or arithmetic mean, not interchangeable). Evaluate experiment priority, not delivery readiness. |
| Kano | If using paired functional/dysfunctional responses, use approved survey wording, classification matrix, cohort and valid pair rules. Categorise each valid pair, count by feature/segment, show sample and missing/invalid pairs, ambiguous/tied classifications and contradictory/reverse/questionable results. Do not derive Kano category from generic preference statements. Qualitative provisional expectation is distinct from measured Kano. |
| Qualitative / organisational method | Use approved criteria, evidence-anchored labels and explicit trade-offs; no numeric score absent defined mapping. Validate ordering/directions, weights and constraints if scoring. Do not presume stakeholder votes are representative. |

### Configurable Kano paired-answer coding

Use only if the organisation agrees to this conventional working classification and the survey uses matching response options. Classifications: A Attractive, O One-dimensional, M Must-be, I Indifferent, R Reverse, Q Questionable. Row = functional (feature present), column = dysfunctional (feature absent); counts are participant-level pairs, not two independent responses.

| Functional / Dysfunctional | Like | Expect/Must be | Neutral | Can live with | Dislike |
| --- | --- | --- | --- | --- | --- |
| Like | Q | A | A | A | O |
| Expect/Must be | R | I | I | I | M |
| Neutral | R | I | I | I | M |
| Can live with | R | I | I | I | M |
| Dislike | R | R | R | R | Q |

Check wording translations/interpretation and consent; exclude missing/invalid pair with reason; retain reverse/questionable and tie information instead of forcing a category. Display all counts, denominator and segment differences. Do not override mandatory accessibility, safety, policy or privacy on the basis of a Kano result.

### Calculation validation and sensitivity

Validate no duplicate scoped IDs; complete inputs, finite values, allowed scales/directions, positive denominators, consistent units/timeframe. Check reach/sample population and confidence semantics (not a statistical probability unless validated). Use a trusted calculator or local computation where available; independently recalculate at least a representative value, edge cases and ties before presenting results. Keep exact arithmetic before rounding for display; do not break ties without approved criterion. If computation unavailable, report only checked calculations and limitation. For partial inputs show scored/eligible, missing blockers, no forced placement of incomplete entries. For sensitivity changes, state user-approved plausible ranges, recompute each scenario separately, report stable/changed rank, thresholds, sources and implications; preserve the baseline. If scenario assumptions not supplied, propose them, don't use as approved. Maintain value/learning rank separately from dependency sequence, readiness, available resources, mandatory gate and actual approval.

## Solution comparison

Start with a clear problem/outcome and current-state counterfactual. Compare do-nothing, do-minimum and credible alternative approaches; include a non-AI option where AI is considered and alternative mechanisms as appropriate. Consider product/content, process, people/service, search/navigation, workflow automation, platform enhancement or AI only where relevant. Evaluate option eligibility before weighted trade-offs; set hard gates and responsible authorities. If weighted scoring is requested, confirm dimensions, definitions, scales, weights, evidence, directions, aggregation and handling of incomplete factors; show calculations and trade-offs, distinguish unranked unknown/eligible pending gate from failed option. Where costs or benefits absent, say unknown; request Business Case & Benefits Realisation Expert for investment modelling, Sizing for estimates, rather than creating arbitrary values.

## Experiment selection and evaluation

| Hypothesis or uncertainty | Suggested test | What it can support / cannot establish |
| --- | --- | --- |
| Need/context | Interview, contextual observation, diary study, support/analytics review | Reported or observed job/problem and patterns; not prevalence unless representative |
| Preference/importance | Survey, concept comparison, qualitative trade-off exercise | Sample-specific preferences; not actual adoption |
| Interface/wayfinding | Accessible task-based prototype usability test | Task success, time, errors, comprehension in tested context; not production reliability |
| Alternatives/value proposition | Concept test, storyboard, limited safe trial | Perceived utility/observed behaviour in specified setting; no realised value assumed |
| Feasibility | Authorised technical spike, controlled test | Bounded technical finding, not release certification |
| AI accuracy/grounding | Review labelled test questions, expected outcomes, citations, refusals and unsupported cases | Performance against approved fixture, not broad accuracy or security assurance |
| AI permissions/safety | Authorised isolated tests of allowed/denied/unknown attributes, failure/fallback | Verified controls only within tested scope; mandatory unresolved failures block |
| Adoption/business outcome | Approved pilot or controlled comparison, validated analytics and longitudinal follow-up | Observed adoption/outcome under comparable definitions; causal attribution needs supported design and review |

Define beforehand: HYP statement and falsification criterion, baseline/comparator (or explicitly no baseline with scoped conclusion), unit/cohort and denominator, method, accessibility accommodations, sampling rationale, approved success/failure/inconclusive criteria, guardrails/stop conditions, data access/consent, trial window, decision authority, reviewer and actual-result fields. Where no design/approval/actual data, propose before advancing. Distinguish completion of research activities/adherence from observed behaviour and outcome effectiveness. For rates, show numerator, denominator, unit, exclusions and time windows; avoid inference from zero denominator, unpaired/incompatible data or unknown sample counts. For quantitative claims use approved statistical method and assumptions; report analysis limits and human specialist review if warranted. Record contradictory qualitative evidence rather than averaging away. Check adverse outcomes even if primary target met. For failed experiments, learn and propose revise/stop only; no automatic implementation, adoption, benefit, release or change approval.
