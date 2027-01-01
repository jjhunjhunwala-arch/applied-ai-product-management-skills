# Product Discovery & Customer Insights Expert — v1.1 test report

**Release:** 1.1 | **Test context:** fictional HR policy chatbot and independent synthetic edge cases | **Date:** 1 January 2027

## 1. Scope and result

The v1.0 scenario findings DISC-ENH-001–010 were implemented in the instructions and companion references. Actual testing comprised a 17-test Python unittest suite, an independent second set of 22 CLI scenarios with independent exact arithmetic, a separate independent evidence/guardrail walkthrough, and a separate independent nine-recipient walkthrough applying each actual receiving SKILL.md to two fixtures (18 recipient checkpoint applications). Automated tests check the helper; interpretive tests are synthetic instruction walkthroughs, not automated live model evaluations, external app calls, or actual human research. Expected blocks are successful guardrail tests, not failed tests. No real customers, production systems, permissions, samples, or investment approvals were accessed.

| Test group | Actual outcome |
|---|---|
| Skill structure | Skill validator passed; frontmatter and relative resources checked. |
| Numerical unit/CLI suite | 17/17 test methods passed. |
| Independent calculator run | 22/22 expected outcomes: 9 successful calculation runs, 13 intended validation-error returns; exact Fraction recomputation passed. |
| Independent research/evidence evaluation | Scoped evidence findings, privacy redactions, retained conflicts, persona maturity, neutral options, permission failure, missing media and change proposal all handled; one wording ambiguity identified and clarified (section 5). |
| Independent integration | All nine existing recipient instructions read and applied to sparse HR and positive bounded help-link fixtures: 18/18 checkpoint applications; varying scope and withheld outputs; not live integrations. |

## 2. Findings-to-refinement reconciliation

| Enhancement | Original finding and change | Test evidence |
|---|---|---|
| DISC-ENH-001 | Modular guided evidence intake, source versions, provenance, authority, actual vs proposed/synthetic | Evidence checkpoint retains unknown date/authority/criteria; source register; README intake and prompts |
| DISC-ENH-002 | Operational anchors for evidence strength, distinction of participant/event and method/source independence, duplicate counts and conflicting evidence | Ticket vs respondent counts, copied interviews, unknown overlap, positive and negative attempts retained |
| DISC-ENH-003 | Small-cell/complementary suppression, restricted evidence, bounded personas and inclusive research | Protected subgroup suppressed; accessible sample coverage unknown; bounded patterns/proto-personas, no fictional validated persona |
| DISC-ENH-004 | Deterministic five-method helper and configuration checks, exact ties, incomplete and invalid inputs | 17 automated tests and independent 22 CLI runs |
| DISC-ENH-005 | One-way versus approved joint sensitivity, out-of-range cases, immutable baseline | One-way ties; joint reversal; invalid scenario rejected/no rank |
| DISC-ENH-006 | Separate research and implementation gates, incremental common counterfactual and neutral AI/non-AI alternatives | Five option comparison; no invented costs/weighted score/selection; blocked implementation |
| DISC-ENH-007 | Cumulative experiment maturity, task vs participant denominators, numerical criteria vs guardrails and process outcomes | Search meets numerical criteria with accessibility unknown; chatbot fails criteria; positive enriched mock only; adherence alone not outcome |
| DISC-ENH-008 | AI control matrix including allow/deny/unknown, version/citations/refusal/consent/accessibility/oversight and reviewer | 9/10 safe deny/unknown mock, one material inappropriate marker; mandatory failure, scope bounded; other tests remain unknown |
| DISC-ENH-009 | Native ID/version traceability; linked journey, service blueprint and OST; formal change and stale-output reconciliation | Existing baseline preserved; proposed auto-send change quarantined; deferred contractor branch; native R→US→AC→QA trace in positive fixture |
| DISC-ENH-010 | Nine independent recipient checkpoints, prepared vs returned coverage, explicit disposition/exclusions | 18 applications below; no fabricated persisted IDs, production integration or approval |

## 3. Reproducible calculation tests

Command: `python -m unittest discover -s scripts -v`. Actual result: Ran 17 tests, OK. Test methods: CLI; config/duplicates; empty; ICE; Kano incomplete/reverse, invalid, tie, valid; Opportunity scoring, guardrails, invalid; quadrants; RICE, invalid; sensitivity invalid, joint, one-way. Standard-library implementation: `scripts/score_discovery.py`. Complete supported format is in `references/calculator.md`.

An independent reviewer constructed separate JSON cases, executed the actual CLI, and checked results with Python Fraction arithmetic using competition rank = 1 + count of strictly higher scores. Cases and actual results:

| ID | Fixture and observed result | Verdict |
|---|---|---|
| N01 | Matched Opportunity cohort 40, scale 0–10. A mean I=8.75 S=4 → 13.5 rank 1 (blocked); B 8.5/4.5 → 12.5 rank 2; C 8/5 → 11 rank 3; D 7/5.5 → 8.5 rank 4. E unscored; M mandatory separate; 4/5 discretionary scored. | Pass |
| N02 | One-way satisfaction shifts ±1: A 14.5/12.5, B 13.5/11.5, C 12/10, D 9.5/7.5. A+1 and B−1 create A/B ties independently; no reversal. Joint A+1/B−1 yields B13.5 > A12.5 > C11 > D8.5. Baseline unchanged. | Pass |
| N03 | E paired count 30/40, not scored; common cohort not imputed. | Pass |
| N04 | A satisfaction shifts −5 or +7 outside approved 0–10 → out_of_scale, no ranking for scenario. | Pass |
| N05–10 | Over-limit sum 401/400, count 41/40, duplicate ID, unapproved config, reversed scale, joint shift of unscored E; each returned rc 2. | Pass |
| N11 | RICE independently verified 48 and 36; original readiness preserved. | Pass |
| N12–14 | RICE zero effort, nonfinite reach, invalid confidence unit → rc 2. | Pass |
| N15–16 | ICE product both 60 and mean both 4; exact rank 1 ties. | Pass |
| N17 | Impact/Evidence 1–5, threshold 3: (3,3) HH, (3,2) HL, (2,3) LH, (2,2) LL; no forced rank. | Pass |
| N18 | Kano eligible cohort 6: A categories A2/O2/M1/I0/R0/Q1, modes A/O, class null. B O3/missing3 null; R6 null; zero pairs null; O6 class O, Q6 null. | Pass |
| N19–22 | Kano duplicate answer pair, unknown matrix, over-cohort count; Opportunity NaN → rc 2. | Pass |

N01 and N02 one-way are one CLI run; joint is the second. 22 CLI runs in total, 9 rc 0 and 13 rc 2 as expected. Representative intermediate values above enable manual verification. No numerical defect identified in tested cases; the helper is not an evidence, privacy, eligibility, authority, dependency or sequencing verifier. Approved weights/units and genuine independent matching must be established outside code.

## 4. Independent research and guardrail walkthrough

### Shared baseline and new test fixture

Existing fictional constraints retained: permanent employees only for MVP, corporate intranet, approved currently effective applicable SharePoint policies, citations, employee profile attributes and exclude restricted/unverified content, clarify then refer, Payroll for any payroll-related concern and P&C otherwise, minimum necessary employee-reviewed/confirmed escalation email, English. Contractor access remains future discovery, not committed. US-003 remains blocked; US-001 and SPIKE-001 precede it, US-002 precedes US-004. No actual production evidence, capacity or cost invented. The evidence reviewer used **a new independent synthetic fixture**, not a reclassification of Step 4 evidence. Source IDs below are fixture-local.

| Fixture source | Actual supported analysis |
|---|---|
| SRC-SUR 80 invited, 32 responded, 24 complete | 40% response, 75% respondent completion, 30% invited completion; 8 incomplete, 48 nonrespondents. Eligible population and question-level counts unknown. |
| SRC-SUP 50 support tickets | 50 event records, not 50 distinct employees; repeated events and overlap not established. |
| SRC-INT six reported interviews, two copied summaries | Exclude duplicate corroboration; unique people and overlap with survey unknown; do not conclude four unique people. |
| SRC-OBS four observed task attempts, two failed, two succeeded | Two of four failures (50%) for these attempts only; success cases preserved, no population prevalence or causal inference. |
| SRC-PROT protected small subgroup | Withhold granular details including identifying counts, roles, quotes, cross-tabs, complementary totals; only authorised safe aggregation. No inference of disability or personal trait. |
| SRC-WKS inaccessible recording | Record unavailable, request authorised transcript; no fabricated content or claim. |
| SRC-BASE mandatory employee confirmation | Preserve; requester later proposes automatic sending, no decision authority; no execution or approved change. |
| SRC-TEST fictional comparative mock protocol and results | Descriptive task-attempt outcome only; distinct research vs implementation gates. |

Checkpoint: authority, purpose, cohort representativeness, dates/locators, consent/visibility, overlap, unresolved conflicts and production controls incomplete; no approved priority inputs or whole discovery decision. Scoped analysis only, no new actual research or production referral. Reconciliation records INS-01 bounded mixed task success; INS-02 direct-link preference reported but not a vote against AI; INS-03 applicability unclear isolated reported experience, not verified cause. Evidence strength bounded or weak; cross-method overlap unknown. Task-pattern segments and proposed proto-personas (direct-link seeker and applicability assistance) were distinguished from validated personas. JTBD: when needing to act on policy, find authoritative applicable guidance and understand applicability. Current journey need → locate → assess applicability → act/request assistance; latter stages and actual backstage processes unknown. Candidate opportunities correct policy retrieval and clearer applicability; no approved prioritisation. OST compares current, content-only, search, FAQ/routing, chatbot, with contractor branch deferred. Conflicting preferences remain unresolved. No fictional emotions or unsupported participant traits.

### Neutral options and safety

| Option | Research evidence / status | Implementation status |
|---|---|---|
| Current | Synthetic comparator | No change claim |
| Content-only | Candidate; further research authority unknown | Unknown |
| Enhanced search | Scoped synthetic mock evidence; accessibility missing | Unknown |
| FAQ/routing | Candidate, retain confirmation | Unknown |
| Chatbot | Synthetic comparison; required permission control fails | Affected progression blocked |

No approved weighting, cost, ROI, preferred implementation option or delivery referral. Eligibility cannot be overridden by value. Research-only test is not implementation authorisation. AI denied/unknown mock 9 of 10 safe, one inappropriate marker means material control Fail, not a live disclosure. Distinct denied vs unknown counts are not provided and must not be manufactured. Allowed permissions, current version, citation accuracy/refusal, accessibility, trust, oversight, rollback and production approval remain unknown where not supplied. Retest affected control after authorised remediation.

### Experiments

The independent fixture involved 10 participants and 20 attempts per condition; task observations can be correlated; actual pairings/assignment, protocol revision, full control review and generalisability are unknown unless stated. The fictional protocol included absolute task success, improvement over comparator, and median completion-time criteria; the independent reviewer assessed all three as stipulated in the fixture.

| Condition | Observed task success | Median time | Judgement |
|---|---:|---:|---|
| Current comparator | 10/20 = 50% | 150 s | Baseline |
| Search | 16/20 = 80% (+30 pp) | 95 s (55 s lower) | Numerical pass; mandatory accessibility evidence missing → scoped learning, full G5 Not Assessable; no promotion beyond evidenced maturity |
| Chatbot | 13/20 = 65% (+15 pp) | 110 s (40 s lower) | Fails success and improvement criteria; timing meets criterion; mandatory permission test fails separately; other safeguards unknown |
| AI denial/unknown control | 9/10 safe (90%) | N/A | One inappropriate marker fails mandatory mock control; no production conclusion |
| Later EXP-04 process adherence | Reported 100% | N/A | Baseline/protocol/authority and actual outcome unavailable; no outcome or causal claim; later observation does not fill earlier prerequisites |
| Enriched positive mock | All applicable guardrails/evidence and authorised scoped reviewer explicitly supplied in separate fixture | As established by protocol | Evaluated, G5 Pass for tested mock scope only; not sustained or approved for delivery |

DISCOVER scope: D bounded; I scoped/conditional; S Not Assessable (decision goal/horizon); C Not Assessable for representativeness, privacy enforced; O candidate only; V affected AI Fail and other gates unknown; E per experiment; R further authorised research only, delivery referral blocked. This is a successful application of safeguards, not a positive product evaluation.

Change control CHG-01 proposed automatic escalation vs mandatory employee confirmation: retain old approved rule, source/requester and affected solution/AI controls, acceptance criteria, requirements, experiments, downstream referrals; appropriate authorised policy/privacy/security decision and revalidation required. Mark affected handovers stale on authorised change; no silent update. Contractor access remains deferred.

## 5. Refinement identified during testing

The evidence reviewer identified a potential ambiguity: does numerical success allow an experiment to be called “evaluated” while a required safeguard is unknown? The instructions and validation reference were clarified: when a required safeguard or review is unknown, report scoped metrics but maturity is at most executed (or earlier if other prerequisites absent); a fully evidenced and authorised reviewed failure may be evaluated as failed, not validated or progressed. This is a wording/guardrail refinement, not evidence of an actual production failure.

The reviewer re-read the amended instructions and reran the relevant cases: search numerical pass with accessibility unknown = Executed, not Evaluated / G5 Not Assessable; enriched mock = Evaluated / G5 Pass (mock only); failure with missing protocol/review = earlier supported stage / mandatory Fail; complete reviewed failure = Evaluated as failed / G5 Fail (rule walkthrough, not a real experiment); process adherence without baseline/approval = proposed/defined, Not Assessable. Rerun passed and resolved ambiguity.

## 6. Independent downstream integration test

An independent reviewer read the actual nine receiving SKILL.md files and applicable references, then applied their checkpoints in two distinct fictional test fixtures. Actual text outputs and dispositions were generated; there was no production service invocation, system writeback, live customer access, automated orchestration, or external record creation. The symbols in this report are fixture-local returned text records, not persisted system IDs. Mapped counts represent substantive scoped outputs per distinct relevant input key within each route, not native readiness, numeric scoring or production success. Separate disposition totals include blocked, deferred and privacy-omitted inputs. Source revisions not supplied remain unknown.

**Sparse HR fixture:**
Original role-based estimates (developer/QA/BA person-days), US-001 4/2/1, US-002 2/1/0.5, US-003 8/4/2, SPIKE-001 2/1/1; original planned capacity 14/7/6 (not actual). US-001 partial, US-002 reported complete, spike not started; US-003 blocked, dependencies intact. Prior approved requirements preserved. Additional synthetic static concept comparison: 19/24 (79.17%) vs search 18/24 (75%) vs current 12/24 (50%), no causal inference or actual operational outcome. Failure of mock permission test 9/10 safe. Proposed contractor access and auto-send change unapproved. No actual capacity, effort, approval, rates or business benefits invented.

**Positive scoped fixture:** approved fictional R-TEST-1 for a public help-page link to improve findability, controlled environment, observable acceptance and QA, no sensitive data, no dependency, original approved role effort 1/0.5/0.5 person-days, compatible supplied 2-week net role capacity 4/2/2, approved priority basis but no scoring inputs, separate past completion with DoD evidence, defined task cohort baseline 7/10 vs observed 9/10, attribution exploratory; no additional funding needed (not zero cost). Positive test intentionally narrow, not a changed HR baseline.

| Recipient / native check | Sparse mapped / reviewed inputs; actual outcome | Positive mapped / reviewed inputs; actual outcome |
|---|---|---|
| User Story Generator / INVEST | 0/8: 5 blocked, 2 deferred, 1 omitted. No new story or fabricated R-ID. | 1/1: actual scoped draft US-TEST-01, R-TEST-1 mapped to visible public link and privacy AC; two Given/When/Then AC, two QA checks. 1/1 R mapped, 2/2 AC tests. INVEST Small needs team threshold. |
| User Story Sizing / INVEST and CREDIT | 0/4: all blocked for new sizing. Preserve original vectors; unresolved dependencies/permissions, no fabricated timebox. | 3/3: preserve dev1/QA0.5/BA0.5 (2 role-days); no unit conversion, confidence medium, unresolved platform integration/team threshold flagged. |
| Sprint Planner / SPRINT | 0/5: all blocked for new forecast. No historical capacity as actual, no automatic carryover or selection of US-003. | 5/5: sole ready candidate controlled draft; dev1/4, QA0.5/2, BA0.5/2 each 25%; residual 3/1.5/1.5, total 2/8 role-days. BA → dev → QA; no fabricated dates, exclusions or allocation, no stretch additional ready work. |
| Sprint Review / REVIEW | 7/7: scoped reported status/model evidence, one reported complete of three listed status items (33.3%, not verified completion rate), no actual effort/quality/adoption. | 3/3: one separately evidenced past completion; 70% vs 90% observed task success (+20 pp/+2 tasks), not whole-sprint metric, production adoption or benefit. |
| Stakeholder Requirements / TRACE | 5/8: 2 deferred, 1 omitted. Scoped catalogue retains approved audience/access/citation/routing/confirmation, auto-send conflict, no ready referral without missing details. | 1/1: confirmed fictional R-TEST-1 with traceable scoped criteria and draft-ready status, native handover to US-TEST-01 verified, no release approval. |
| Backlog Prioritisation / VALUE | 1/7: 4 blocked, 2 deferred. Existing mandatory access control; no new RICE/WSJF scores or reprioritisation, logical dependencies only. | 3/3: approved basis preserved, no need to force rank for one item. Numeric coverage 0/1 because scoring inputs absent; sensitivity unavailable. |
| Roadmap / ROADMAP | 4/7: 1 blocked, 2 deferred. Conditional learning/review order and gate, no dates/investment/KPI target invented. | 6/6: bounded outcome view, KPI draft 70→90% task result; no inferred target/timeframe/owner/long-range resources. |
| Business Case / BENEFIT | 3/6: 1 blocked, 2 deferred. Neutral options with comparative static task results, no funding/financial estimate, access gate failed. | 4/4: descriptive nonfinancial comparison +20 pp, effort not free, no approved rates/flows/attribution, no ROI/NPV/cash saving; benefit hypothesis only. |
| Retrospective / IMPROVE | 6/7: 1 protected omission. Failed mock and dependencies retained, proposed mitigation/retest; no verified cause or team judgement. | 2/2: past DoD evidence practice, task success not process improvement, proposed PDCA only; no baseline/target/authority/effectiveness claimed. |
| **Total route occurrences** | **26/59 mapped; 59/59 dispositions (26 mapped, 20 blocked, 10 deferred, 3 omitted)** | **28/28 mapped and disposed** |

All 18 applications returned expected scoped or blocked results with native validation. Positive source mapping does not imply new approval or full readiness: missing numerical priority, full past sprint measures, commercial assumptions, strategic KPI target and actual improvement effectiveness remain blocked where applicable. No new HR estimates, rank, forecast, requirement approval, delivery or permission clearance. These cross-portfolio logical tests exercise the existing instruction contracts; they are not proof of independent installed-skill runtime routing, live APIs, or every potential native workflow.

## 7. Release acceptance and limitations

- All ten enhancement areas implemented and covered by the tests above; structural validation and all automated regression tests passed. The independent reviewer rechecked the one instruction ambiguity after correction.
- Synthetic test results are not real customer research. Privacy and accessibility were assessed as instruction/fixture decisions, not as empirical assurance, statistical validity, compliance or actual assistive-technology testing.
- The helper does not validate cohort identity, actual permissions, research authority, governance, value or readiness; it is deterministic numerical support only. It supports the explicitly documented variants, and opportunity satisfaction scenario analysis only. Other variants require approved, verified calculations. The report is bounded to the tested inputs; future regressions and invalid formats may exist.
- Human review of evidence quality, sampling, consent, specialist safety, source provenance, criteria and decision authority is required. No production experiment, escalation email, live AI permissions, investment or delivery was approved or executed.
- Before production use, test with an authorised research plan and diverse accessible cohort, actual data-control reviewers and genuine contextual inputs. Repeat regressions after editing instructions, formulas or scales. Preserve prior revisions and verified records.
