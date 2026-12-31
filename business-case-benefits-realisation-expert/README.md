# Business Case & Benefits Realisation Expert

**Version 1.1 | Applied AI Product Management Skills portfolio**

Build decision-ready, evidence-based draft business cases and benefits realisation plans for products, technology, AI, procurement, process improvement and transformation. Adapt the assessment to the organisation's governance, size and risk. This skill complements the seven other skills in this portfolio; it does not approve investment or replace Finance, security, procurement or business decision-makers.

## What it produces

- Executive decision brief, strategic alignment, counterfactual and options catalogue including do nothing and do minimum.
- Separate mandatory eligibility gates, affordability and delivery readiness; approved criteria, weighted non-financial evaluation and options rationale.
- Incremental lifecycle cost and benefit models, resource/effort reconciliation, cash-only and economic assessment (kept separate).
- ROI, NPV, IRR, payback, discounted payback, TCO, BCR, break-even, cost-effectiveness and cost-benefit analysis where evidence supports each metric.
- Conservative, base and optimistic scenarios, one-way sensitivity, switching thresholds and optional probabilistic analysis only with approved distributions and methodology.
- Benefits map, ownership, attribution, maturity, evidence, KPI measurement, realisation and sustainment plan.
- Risk, assumption, conflict, decision and change registers; explicit stage gates, post-implementation review and BENEFIT quality checks.
- Structured handover to the other seven product management skills.

## Install and start

1. Open this folder on GitHub. Download [SKILL.md](SKILL.md) and [scripts/financial_model.py](scripts/financial_model.py), preserving the folder hierarchy and filenames. The README is for humans; it is not needed inside the installed skill.
2. In a skill-enabled AI environment, import the folder using the platform's skill creation/import facility. Keep the bundled calculator with the skill. If the environment only accepts Markdown, paste or attach SKILL.md as instructions and supply the script separately if execution is supported. If not, ask for supported deterministic calculations and checks; never claim the script ran.
3. Invoke the skill by name (or use an @skill mention when available). Give it your approved inputs, documents and decision context. Use synthetic data first.
4. Complete the guided intake. Answer the blocking questions, explicitly mark unavailable fields, and approve only assumptions you are authorised to approve.
5. Review the draft, source trail, calculations, eligibility gates, limitations and BENEFIT checks before seeking finance/sponsor/domain approvals. Share outputs downstream only when appropriate.
6. To update your installed copy in future, import the revised folder; changing the GitHub copy alone does not update a separately installed skill.

## Guided financial intake

Use this form or provide an authorised spreadsheet/transcript; the skill can prefill known information. Blank means **unknown**, not zero.

| Section | Enter or attach |
|---|---|
| Decision | Case ID/version; problem; options; sponsor; approval role; decision and deadline; strategy/OKRs |
| Counterfactual | Current process, period, volumes, service outcomes, existing costs, BAU trend, avoidable vs sunk costs |
| Scope/gates | Population, requirements, exclusions, mandatory controls, evidence, security/architecture, procurement and release approval |
| Financial basis | Currency, valuation date/price basis, horizon, period timing, real or nominal discount rate, tax/FX/inflation and accounting assumptions, affordability/funding |
| Implementation | Role effort with original units, approved rates, licences, integration, tests, adoption, change, migration, assurance, contingency, residual and exit costs |
| Operating | Annual or monthly licence, support, hosting, maintenance, contract changes, staffing and decommissioning |
| Benefits | Baseline, target, unique event/cohort/window, beneficiary, volume, rate/unit, adoption, ramp, attribution, persistence, cash/noncash, owner and evidence |
| Evaluation | Criteria/weights, scoring anchors, direction, mandatory gates; scenario changes and bounds; approved IRR range |
| Portfolio | Source cost IDs, total, shares, unallocated remainder, overlaps and shared benefit pool |
| Delivery/PIR | Approved baseline, original estimates, readiness, actual launch/spend/outcomes, comparison cohort, ledger evidence, risks, actions and review dates |

Example cost line: `COST-001 | OPT-003 | Y0 | configuration | 29 developer-days | AUD 900/day | economic labour proxy | incremental | approved synthetic input | owner: Delivery`.

Example benefit line: `BEN-001 | HR enquiry reduction | permanent employees | 300 gross enquiries/month avoided | 80% attributable | 15 min | AUD 60/hour | 50% ramp Y1, 100% Y2+ | noncash capacity | owner P&C | target/forecast only`. Mark actuals separately.

## Copy-ready example prompts

### 1. Start a complete business case
> Use Business Case & Benefits Realisation Expert. Guide me through financial intake for my attached product proposal. Compare do nothing, do minimum and credible solution options. Ask blocking questions first. Build incremental economic and cash-only models separately, evaluate ROI, NPV, IRR, payback, discounted payback, lifecycle TCO, BCR and break-even; provide the eligibility register, weighted non-financial assessment, risk register, BENEFIT validation and a draft decision brief. Do not invent costs or approve investment.

### 2. Review a fictional HR policy chatbot
> Use the skill to compare incremental costs and noncash employee-support value for two synthetic options. AUD real, 3 annual periods, period zero implementation and end-year flows, 8% annual discount rate, IRR search range -90% to 500%. Do-minimum costs [12000,4000,4000,4000] and benefits [0,7200,14400,14400]; full chatbot costs [50000,12000,12000,12000] and benefits [0,21600,43200,43200]. Benefits are valuation of released capacity, not cash savings. Cash costs are unclassified. Secure retrieval is blocked pending permission enforcement and a technical spike. Do nothing is an incremental comparator, not an eligible full-scope alternative. Preserve conditional gates; compare economics but withhold funding/implementation approval. Show formula checks and questions needed for an actual recommendation.

### 3. Sensitivity and switching
> Freeze my approved base inputs. Model conservative (implementation +20%, opex +10%, benefit volume -20%), base and optimistic (implementation -10%, opex -10%, volume +20%). Hold everything else constant. Run one-way ±20% sensitivity on initial cost, opex and volume and 5%/8%/12% discount rates. Solve the NPV-zero benefit threshold and NPV switching threshold between options. Check feasibility and verify equality at the threshold. Show rank changes without altering mandatory eligibility.

### 4. Nonfinancial evaluation and mandatory work
> Assess these options using our approved 1–5 scale and weights: strategic alignment 25%, requirements 30%, employee experience 20%, feasibility 15%, maintainability 10%. Identify evidence and score gaps, reverse direction only as approved, do not score missing data as zero. Keep mandatory privacy/security gates separate from weighted scores and financial rankings.

### 5. Shared portfolio investments
> Reconcile this shared platform investment across products. The approved source cost is AUD 100,000 and authorised shares are 60% and 30%; the remainder is unallocated. Identify duplicate cost and benefit IDs, overlapping beneficiary cohorts and periods, reconcile allocated plus unallocated amounts to source totals and do not consolidate overlapping benefits until resolved.

### 6. Benefits realisation and post-implementation review
> Use the approved case baseline, actual launch date, ledger and service reporting to review benefit delivery. Separate planned, observed, attributed, verified cash savings and noncash capacity. Check cohort/timeframe comparability and alternative explanations. Create a maturity and owner register, corrective actions and sustainment plan. Do not annualise unevidenced outcomes or infer causality.

### 7. Partial data and ambiguous IRR
> I have approved estimated costs and benefit flows but no discount rate or reliable cash classification. Complete only supported undiscounted economic results, ask for missing information, and label the scoped partial case. Separately analyse these annual net flows [-100,230,-132] for IRR on an approved -90% to 500% search range. Flag multiple candidates, verify residuals and explain why IRR alone cannot select an option.

### 8. Change control and investment gates
> Compare my frozen baseline with a proposed 15% implementation increase and later launch. Do not change approved scope, targets or decision status until authorised. Produce change/decision records, affected forecasts, gates and benefits review triggers, and confirm investigation vs funding vs implementation vs release vs benefits acceptance separately.

### 9. Integrate with the portfolio
> Use my approved roadmap, TRACE requirements, existing stories, INVEST/CREDIT sizing, VALUE priorities, SPRINT forecast and REVIEW evidence as inputs. Preserve IDs, estimate units, approved changes and dependencies. Return structured handovers with coverage and blocked/deferred IDs for all seven skills. Do not assume forecast capacity is future availability or planned targets are actuals.

## Deterministic calculator (optional with Python 3.9+)

The bundled [financial_model.py](scripts/financial_model.py) uses Python 3.9+ and only the standard library. It accepts validated *aggregated incremental* nonnegative cost and benefit totals for equal periodic intervals, 2–31 entries including inception. It does not validate source evidence, make accounting classifications or decide eligibility. Run one JSON per perspective and option. Specify a real/nominal price basis consistent with the effective period rate. Distinguish a known zero from missing data; do not replace unresolved inputs with zero.

Save this **synthetic** example as `model.json` (IRR bounds and 8% rate are illustrative approved test inputs, not defaults):

```json
{
  "basis": "economic",
  "currency": "AUD",
  "period": "year",
  "price_basis": "real",
  "benefits": [0, 21600, 43200, 43200],
  "costs": [50000, 12000, 12000, 12000],
  "discount_rate": 0.08,
  "irr_bounds": [-0.9, 5],
  "outcomes": 7200
}
```

Run from the skill folder:

```bash
python3 scripts/financial_model.py --input model.json
```

Run the reproducible synthetic suite with `python3 scripts/test_financial_model.py` after downloading [the test script](scripts/test_financial_model.py). See [TEST-REPORT.md](TEST-REPORT.md) for independent workflow tests and model results.

Output includes total benefits/cost, net flow, incremental TCO, undiscounted ROI, present values, NPV, BCR, IRR candidates with residuals and search bounds, period-end payback and discounted payback, benefit multipliers for NPV-zero and undiscounted break-even, optional cost per outcome. For a missing rate use null; discounted metrics remain null. For missing IRR range use null; IRR with mixed signs is not assessable. Null outputs are not zero. Negative rates within script limits can be used only if approved. Bounds must lie in [-0.99,100] decimal; numerical candidates are bounded, with near-tangent/close roots requiring specialist verification. Payback near a numerical zero is marked at threshold within numerical tolerance (not a definite recovery), and temporary recovery is flagged. Script discount-rate limits are also [-0.99,100]. Irregular dated cash flows, tax, financing, FX, probability simulations and unapproved intra-period interpolation are not implemented. Treat the model as decision support, not audited financial software.

For benefit switching, pass a JSON object containing `option_a` and `option_b`, each a full model with compatible basis, horizon, currency, price basis, period and rate. The output scales A's benefits to equal B's NPV, holding A costs and B fixed. Validate feasibility and recalculate at the threshold. For scenarios generate a separate model per approved set of changed inputs and compare outputs. For nonlinear switches or other metrics use appropriate independent calculations.

## BENEFIT validation

| Check | Meaning |
|---|---|
| B | Business alignment and measurable need |
| E1 | Evidence, assumptions and counterfactual |
| N | Net value, alternatives, eligibility and reconciliation |
| E2 | Execution feasibility, funding, dependencies and readiness |
| F | Financial integrity, classification, units and formulas |
| I | Impact, attribution and accountable owners |
| T | Tracking, transition and sustained benefit |

Use Pass, Conditional Pass, Fail and Not Assessable for each dimension and affected scope. Do not average scores or hide blockers. Keep mandatory gate status independent. Adapt gate names, not their underlying decisions: discovery, option evaluation, funding, delivery readiness, release/operational acceptance, and benefits review.

## Customise confidently

| What to change | Where and how |
|---|---|
| Business case template / proportionality | Section 1: add organisation-specific thresholds, approval levels and reporting format; retain risk override |
| Currency, rate, tax, price conventions | Sections 1/4/5: define approved period-effective rate, discount policy, accounting treatment; test calculations and avoid real/nominal mismatch |
| Additional resource costs or allocation | Section 4: add cost categories and roles, define rates and approved allocations; preserve original effort units and reconcile shared costs |
| Add/remove evaluation criteria | Section 6: define anchors, directions, weights, normalisation and aggregation; ask approval before scoring, keep eligibility separate |
| Scenario rules and thresholds | Section 7: modify approved factors, bounds, switching metric and probability assumptions; rerun baseline and edge cases |
| Benefits maturity and KPI definitions | Section 8: add evidence requirements, benefit categories and measurement frequency; retain actual vs forecast, attribution and noncash safeguards |
| Governance / gates | Section 9: map organisational gate authorities and evidence, versioning/review cadence; do not merge funding with delivery or release readiness |
| New calculator method | Update the Python script, its limits and schema documentation; run independent expected-value and negative/ambiguous/invalid-input tests before release |
| Handover fields | Section 11: add organisation IDs, field mapping and recipient requirements; never force readiness or drop traceability |

For a single run, put your preferences in your prompt. For permanent changes, fork/download the portfolio, create a working branch, edit SKILL.md and any scripts, update the README and version, test normal/missing/edge scenarios, review the diff, commit and merge in your own repository. Reimport the skill and smoke-test the installed version. Keep a working prior version. No confidential inputs or actual costs should be committed to a public repository.

**Reusable improvement prompt:** “Review my SKILL.md, calculator and README. Propose a minimal versioned change for [new requirement]. Preserve blocking questions, evidence, eligibility, human oversight and cash/economic separation. Explain formulas and changes, update examples, test normal, incomplete, negative and ambiguous inputs, and show verification. Do not publish or install until I approve.”

## Test evidence and limitations

**23/23 reproducible calculator test methods passed**. A separate independent calculator recheck exercised 83 CLI invocations (64 valid, 19 expected rejects) and passed 1,580 Decimal/expected-status assertions. Independent AI-assisted workflow tests were also performed for the incomplete and ambiguous investment cases, weighted evaluation, post-implementation actuals, shared costs, duplicate benefits and all seven downstream checkpoints. The complete technical [TEST-REPORT.md](TEST-REPORT.md) includes inputs, expected outcomes, defects addressed, calculation results and test boundaries.

| Selected synthetic result | Do minimum | Full chatbot |
| --- | ---: | ---: |
| Economic NPV | AUD 8,135.14 | AUD 10,405.43 |
| ROI | 50.00% | 25.58% |
| IRR candidate | 36.58% | 17.50% |
| BCR | 1.3647 | 1.1286 |
| Period-end payback | Y2 | Y3 |
| Discounted payback | Y3 | Y3 |

Independent shared-cost test reconciled $100k once (60k + 30k + 10k unallocated); overlapping 115% benefit claims were withheld. Matched-month actuals showed 240 observed fewer enquiries and 180 attributable, 45 hours and $2,700 noncash value; no ledger evidence for cash savings. All seven downstream checkpoints preserved evidence gaps rather than fabricating approvals or results.

All test inputs are fictional, and results are synthetic AI-assisted checks, not actual organisational evidence, professional financial advice, audited financial models or live system validation. Independent reviewers and approved Finance/security/business authorities remain necessary. Probabilistic simulations require separate approved modelling; the bundled script does not perform Monte Carlo. Actual benefits need comparable operational and ledger evidence, and blocked permission enforcement remains blocked.

## Other skills

- [Product Roadmap & Strategy Expert](../product-roadmap-strategy-expert/README.md)
- [Stakeholder & Requirements Analysis Expert](../stakeholder-requirements-analysis-expert/README.md)
- [User Story Generator](../user-story-generator/README.md)
- [User Story Sizing Expert](../user-story-sizing-expert/README.md)
- [Product Backlog Prioritisation Expert](../product-backlog-prioritisation-expert/README.md)
- [Sprint Planner](../sprint-planner/README.md)
- [Sprint Review & Delivery Insights Expert](../sprint-review-delivery-insights-expert/README.md)

See the [portfolio licence](../LICENSE). 
