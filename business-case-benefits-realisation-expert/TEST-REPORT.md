# Version 1.1 — validation report

Release candidate: recovered full Version 1.1 instructions and dependency-free periodic financial model, with numerical payback refinements. All fixtures below are synthetic. Test results demonstrate calculator behaviour and instruction-level workflow handling only; not audited financial advice, actual savings, approved investment or live integration. Independent workflow testing means separate AI agents applying the actual skill instructions, not professional independent assurance.

## 1. Reproducible calculator regression suite

From the skill folder, run `python3 scripts/test_financial_model.py` (Python 3.9+; standard library only).

**23/23 automated test methods passed**, including multiple subcases and independent Decimal PV calculations, covering ROI, NPV, BCR, IRR, undiscounted and discounted payback, lifecycle TCO, cost-effectiveness, scenarios, one-way sensitivity, break-even, switching, missing/invalid inputs, cash-only boundary, incompatible bases/horizons, and CLI error handling. Skill metadata validation also passed.

A separate agent independently rechecked the final calculator: **83 CLI invocations (64 valid outputs, 19 expected error outputs), 1,580 independent Decimal and expected-status assertions passed.** Baseline reruns were identical and the revised payback crossing, near-zero residual, temporary crossing and large-later-flow cases were verified. Calculator SHA-256: `246d309d4ffc560bb1007918283dd76cc104abf2e0db81db31b06b38834236e2`.

Two findings resolved before release:
- Invalid IRR bounds are now rejected even for all-zero or no-sign-change flows. Bounded IRR is numerical, not certification of all global roots.
- At exact discounted break-even, tiny float residuals could change the payback crossing. Payback uses a scale-aware tolerance through the current period (eight floating point ulps of cumulative absolute flows); labels near-zero thresholds explicitly rather than claiming definite recovery. Added zero-threshold and later large-flow regression tests. Nonconventional near-tangent/close roots still require external verification.

## 2. HR chatbot financial fixture

AUD, real 8% annual rate; period zero and 3 end-year flows. Do-nothing is incremental zero counterfactual only, not zero absolute BAU cost. Do minimum B: costs [12000,4000,4000,4000], economic benefits [0,7200,14400,14400]; full chatbot C: costs [50000,12000,12000,12000], economic benefits [0,21600,43200,43200]. Forecast 100/300 gross avoided enquiries per month × 80% attribution × 15 minutes × $60/hour; 50% year-one ramp, then full ramp, no adoption double count.

| Metric | B | C |
|---|---:|---:|
| Lifecycle incremental TCO | 24,000 | 86,000 |
| Economic benefits | 36,000 | 108,000 |
| Undiscounted net value | 12,000 | 22,000 |
| ROI | 50.00% | 25.58% |
| NPV | 8,135.14 | 10,405.43 |
| IRR candidate (−90% to +500% bounds) | 36.58% | 17.50% |
| BCR | 1.3647 | 1.1286 |
| Payback (period end) | Y2 | Y3 |
| Discounted payback | Y3 | Y3 |
| Forecast cost per attributable enquiry | 10.00 | 11.94 |
| Discounted break-even gross monthly enquiries | 73.28 | 265.82 |
| Undiscounted break-even gross monthly enquiries | 66.67 | 238.89 |

Cash classifications unknown: only economic model is supported. All-cost-cash/no-benefits example is a hypothetical boundary (not a cash forecast); zero cash receipts do not establish actual costs or savings.

| NPV scenario | B | C |
|---|---:|---:|
| Conservative (initial +20%, operating +10%, volume −20%) | −1,384.40 | −20,953.21 |
| Base | 8,135.14 | 10,405.43 |
| Optimistic (initial −10%, operating −10%, volume +20%) | 16,454.69 | 36,764.06 |

| One-way NPV | B low / high input | C low / high input |
|---|---:|---:|
| Initial cost −20% / +20% | 10,535.14 / 5,735.14 | 20,405.43 / 405.43 |
| Operating cost −20% / +20% | 10,196.82 / 6,073.46 | 16,590.46 / 4,220.39 |
| Volume −20% / +20% | 2,046.44 / 14,223.85 | −7,860.69 / 28,671.54 |
| Discount rate 5% / 12% | 9,464.64 / 6,550.47 | 14,393.91 / 5,651.42 |

Switch C against B: C monthly gross volume 292.54, C initial cost 52,270.28, or a common 10.8132% discount rate (each varied separately, other assumptions fixed). Verified NPV equality; conservative scenario reverses the base ranking. C's higher base NPV does not override gates or affordability; B's higher ROI/BCR does not make it comparable in scope or implementation approved. Full secure retrieval stays blocked; no investment decision.

Independent checks of multiple IRRs (−100,230,−132: 10% and 20%), a tangent root (−100,200,−100: approximately 0%, nonconventional candidate), negative return, no root in range, no sign change and all-zero flows. Additional exact double-root fixture (−100,220,−121) returned two extremely close numerical candidates around 10%, flagged ambiguous. Near-tangent fixture (−100,220,−121.000000000001) has no mathematical real root but returned a provisional numerical candidate with negligible residual, flagged nonconventional and requiring verification. Do not interpret that candidate as an actual or unique IRR. The skill withholds causal/eligibility claims and uses comparable NPV when IRR is ambiguous.

## 3. Independent functional workflow scenarios

### Non-financial assessment, missing score and cost of delay

Approved synthetic weights 25/30/20/15/10%, higher-is-better scale 1–5, normalisation (score−1)/4.

| Option | Scores | Weighted /100 | Gate |
|---|---|---:|---|
| Do nothing | 1,1,2,5,4 | 27.50 | Comparator only |
| Do minimum | 3,2,3,4,4 | 48.75 | Conditional limited scope |
| Full | 5,5,5,2,3 | 83.75 | Mandatory permissions pending |

With C feasibility unavailable: four of five criteria, 85% weight coverage, 80 known weighted points; aggregate and rank withheld, no zero fill/reweighting. One-month cost-of-delay fixture: 240 attributable enquiries × $15 = $3,600 foregone noncash economic value, not proven cash loss or extrapolated annual amount. Missing discount rate suppresses discounted metrics only; missing cost/benefit array entries rejected, not zero-filled. Missing material comparable option evidence withholds recommendation. Optional probability/Monte Carlo not executed; no approved distributions were provided for the business case and the bundled script does not implement stochastic methods.

### Post-implementation review (synthetic matched-month actuals)

Frozen target 700 from 1,000 baseline; observed 760 (240 fewer, 24% reduction, 80% of target reduction, actual 60 above target). Verified synthetic attribution 75% = 180 enquiries, 45 capacity hours at 15 minutes and $60/hour = $2,700 noncash attributable value for that matched month only. No cash savings evidence, no extrapolation. Benefit-owner sign-off and persistence absent; recorded observed with confirmed attribution evidence, not fully verified/sustained maturity. Proposed target 800 remains unapproved; frozen target retained. $52k invoice vs $50k economic proxy: arithmetic $2k difference, not a comparable budget overrun. Funding/operational acceptance/release unknown. Full financial metrics withheld without comparable flows and required assumptions. Actions: reconcile Finance cost basis and evidence of any cash reduction, benefit-owner review and monitoring, authorised decision on proposed target, obtain gate evidence.

BENEFIT disposition: B not assessable (strategy linkage incomplete); E1 conditional on scoped KPI evidence; N not assessable (full comparison absent); E2 not assessable (funding/readiness); F conditional for correctly separated capacity value, full appraisal not assessable; I conditional for attribution, actual benefit sign-off unknown; T conditional for baseline control, sustainment unassessable. No premature closure.

### Shared portfolio costs and duplicate benefits

Master cost $100k; A $60k, B $30k, $10k unallocated, counted once. Same 240 events reported twice, requested shares 75% + 40% = 115% (276 claims, 36 excess); no double-counted consolidated benefit or invented reallocation. Separate distinct verified ledger and owner-confirmed $3k cash reduction retained; unsupported $4k claim excluded, no $7k combined value. Cost allocations do not establish causal benefit shares. BENEFIT F passes scoped cost reconciliation; N/I fail unresolved duplicate attribution, E1 evidence gap, other gate/strategy/sustainment checks not assessable. Corrective actions: portfolio benefit authority resolve causal scope, Finance determine approved allocation of remainder or leave unallocated, verify unsupported cash claim, review sustainment and close only with approval.

## 4. Seven recipient skill tests (independent instruction-level runs)

A structured synthetic HR chatbot handover was independently processed using the actual seven recipient instructions. Original role-days (developers, QA, BA) and stable IDs retained: seven stories 27/14/7.5; SPIKE-001 2/1/1; total 29/15/8.5 = 52.5. Historical role capacities 14/7/6 are not a future approved baseline. All eight work IDs and dependency nodes reconciled; no cycle. Root candidate set US-001, US-002, SPIKE-001 totals 8/4/2.5, not a sprint selection. US-003 conditional on US-001 and spike; US-004 depends on US-002/003, downstream US-005–007 conditional. 6/6 targets retained; 0/6 actual or measurement-ready in supplied handover. No approved selected option or authority/acceptance artefacts supplied.

| Recipient | Executed checkpoint and supported outcome |
|---|---|
| Roadmap & Strategy | Conditional logical discovery/dependency roadmap; no calendar dates, investment or feasibility assumed; KPI anchor six months after actual launch. |
| Stakeholder & Requirements | Nine proposed requirements + shared platform constraint mapped conceptually to existing story IDs; TRACE authority and safe-rule gaps; no fake AC/QA links. |
| User Story Generator | Core permission, metadata, citation, profile, consent and routing gaps identified; no final stories/AC generated without confirmed actionable baseline. |
| User Story Sizing | Original 8/8 role-day vectors, INVEST/CREDIT readiness gaps and scoped spike retained; no unsupported conversion/re-estimation. |
| Backlog Prioritisation | Mandatory work and enabling spike separate from value rank; VALUE scoring blocked without approved method/inputs; zero scored not zero value. |
| Sprint Planner | SPRINT current capacity/DoD/priority/specialist gap identified; no forecast or scheduling blocked implementation. |
| Sprint Review & Delivery Insights | REVIEW scoped evidence gap; no actual, velocity, carryover, quality, cost variance or realised benefit invented. |

**7/7 recipient checkpoint compatibility checks passed for this deliberately incomplete fixture.** This is not complete approved end-to-end delivery output or live system integration. Further complete stakeholder-approved case and technical rollout tests are needed before operational use. No other skill instructions were modified.

## 5. Release boundary

Validation supports public educational/workflow use of v1.1. Finance and relevant organisational decision authorities must review material assumptions, actual evidence, funding/security/release decisions and benefits acceptance. The script only supports equal periodic nonnegative line totals (2–31 entries), bounded rates, finite values and end-period timing; no irregular dated flows, tax/FX, financing or stochastic model. Near-tangent/borderline thresholds require independent numerical review.
