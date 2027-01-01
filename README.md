# Applied AI Product Management Skills

**Reusable, tested and customisable AI skills for the product management lifecycle.**

A practical, growing portfolio of AI-assisted workflows for product managers, business analysts, product owners and Agile delivery teams. Each skill is a reusable Markdown instruction file, with companion references or scripts where applicable, a user guide, copy-ready prompts, customisation options, test findings and human-review safeguards.

## Skills library

| Skill | Version | What it helps you do | Instructions | User guide |
| --- | --- | --- | --- | --- |
| Product Discovery & Customer Insights Expert | 1.1 | Synthesise research, validate needs, compare alternatives, design experiments and apply DISCOVER | [SKILL.md](./product-discovery-customer-insights-expert/SKILL.md) | [README](./product-discovery-customer-insights-expert/README.md) |
| Business Case & Benefits Realisation Expert | 1.1 | Evaluate investment options, lifecycle value, sensitivity, benefits realisation and BENEFIT validation | [SKILL.md](./business-case-benefits-realisation-expert/SKILL.md) | [README](./business-case-benefits-realisation-expert/README.md) |
| Product Roadmap & Strategy Expert | 1.1 | Develop evidence-led strategies, six roadmap views, scenarios, benefits and ROADMAP validation | [SKILL.md](./product-roadmap-strategy-expert/SKILL.md) | [README](./product-roadmap-strategy-expert/README.md) |
| Stakeholder & Requirements Analysis Expert | 1.1 | Reconcile stakeholder evidence, validate requirements using TRACE and prepare story handover | [SKILL.md](./stakeholder-requirements-analysis-expert/SKILL.md) | [README](./stakeholder-requirements-analysis-expert/README.md) |
| User Story Generator | 1.2 | Turn business requirements, meeting evidence and feedback into testable draft stories | [SKILL.md](./user-story-generator/SKILL.md) | [README](./user-story-generator/README.md) |
| User Story Sizing Expert | 1.1 | Assess readiness, relative size, uncertainty and story splitting using INVEST and CREDIT | [SKILL.md](./user-story-sizing-expert/SKILL.md) | [README](./user-story-sizing-expert/README.md) |
| Product Backlog Prioritisation Expert | 1.1 | Compare evidence-based priorities, mandatory work, dependencies and sensitivity using seven approaches and VALUE | [SKILL.md](./product-backlog-prioritisation-expert/SKILL.md) | [README](./product-backlog-prioritisation-expert/README.md) |
| Sprint Planner | 1.2 | Prioritise with RICE/WSJF and forecast realistic delivery using role capacity, dependencies and SPRINT | [SKILL.md](./sprint-planner/SKILL.md) | [README](./sprint-planner/README.md) |
| Sprint Review & Delivery Insights Expert | 1.1 | Review actual delivery, product value, quality, capacity and improvement actions using REVIEW | [SKILL.md](./sprint-review-delivery-insights-expert/SKILL.md) | [README](./sprint-review-delivery-insights-expert/README.md) |
| Sprint Retrospective & Continuous Improvement Expert | 1.1 | Facilitate blameless retrospectives, verify causes, prioritise and evaluate PDCA experiments using IMPROVE | [SKILL.md](./sprint-retrospective-continuous-improvement-expert/SKILL.md) | [README](./sprint-retrospective-continuous-improvement-expert/README.md) |

## How the skills work together

```mermaid
flowchart LR
    X[Product Discovery and Customer Insights Expert] -->|Customer needs and evidence| F[Stakeholder and Requirements Analysis Expert]
    X <-->|Opportunities, outcomes and learning| R[Product Roadmap and Strategy Expert]
    X -->|Alternatives and benefit evidence| BC[Business Case and Benefits Realisation Expert]
    X -->|Opportunity evidence| P[Product Backlog Prioritisation Expert]
    BC[Business Case and Benefits Realisation Expert] <-->|Options, strategy, outcomes| R[Product Roadmap and Strategy Expert]
    R --> F[Stakeholder and Requirements Analysis Expert]
    A[Requirements and stakeholder evidence] --> F[Stakeholder and Requirements Analysis Expert]
    F --> B[User Story Generator]
    B --> C[User Story Sizing Expert]
    C --> P[Product Backlog Prioritisation Expert]
    P --> D[Sprint Planner]
    D --> E[Sprint Review and Delivery Insights Expert]
    E -->|Observed product outcomes| X
    E -->|Validated learning| B
    E -->|Refined estimates and capacity| D
    E -->|Outcome evidence and reprioritisation| P
    E -->|Validated outcomes and strategy review| R
    E -->|Verified benefit and cost evidence| BC
    E -->|Delivery evidence| T[Sprint Retrospective and Continuous Improvement Expert]
    T -->|Approved improvement candidates| D
    T -->|Evidence and reprioritisation| P
    T -->|Measured improvement outcomes| E
```

Use each skill individually or as a workflow. Product discovery connects authorised customer research, problem and opportunity validation, solution-neutral options and experiments to strategy, requirements, prioritisation and benefits. It does not imply delivery readiness; each recipient applies its own checkpoint. Business case evaluation connects strategy to investment decisions and benefits measurement. The review provides evidence for future requirements, sizing, planning and benefits reviews. The retrospective uses those observations and protected team feedback to investigate ways of working, design measurable improvement experiments and feed validated learning back into the portfolio. Human validation is required at each handoff.

## Why this portfolio?

- **Practical:** Built around repeatable enterprise product management tasks.
- **Evidence-based:** Each skill clarifies material gaps and labels assumptions and uncertainty.
- **Adaptable:** Team-specific methods, roles, calendars, estimates and reporting preferences can be supplied.
- **Reusable:** Markdown instructions can be used in compatible skill-enabled AI environments, or as context where native skills are unavailable.
- **Transparent:** Each skill records fictional scenario tests, limitations and human review requirements rather than claiming real-world production validation.

## Getting started with any skill

1. Select the skill in the portfolio table and open its SKILL.md.
2. Download the Markdown file using GitHub's raw/download option. Keep its name as SKILL.md. For skills with companion references or helper scripts, download the whole skill folder and preserve its structure (Business Case, Sprint Retrospective and Product Discovery include deterministic Python calculators).
3. Import it into an AI platform that supports skills, following that platform's installation instructions. If it does not support skills, attach or paste the instructions into a new conversation alongside your approved input. Available capabilities vary by platform.
4. Invoke the skill by name using one of the example prompts below or in the relevant README.
5. Answer blocking clarification questions. Review the draft and its quality checks before using it in a real backlog.
6. Save reviewed outputs for the next skill. Share only approved data; remove unnecessary confidential or personal information.

### Portfolio quick-start prompts

| Goal | Example prompt (copy and adapt) |
| --- | --- |
| Discover and validate customer opportunities | Use Product Discovery & Customer Insights Expert. Guide evidence intake, customer segmentation, JTBD, journeys, opportunity prioritisation, neutral options, AI suitability, experiments and DISCOVER. Ask blocking questions first; preserve privacy and do not assume a solution. |
| Build a business case and benefits plan | Use Business Case & Benefits Realisation Expert. Guide me through financial intake, eligibility gates, cash versus economic value, options, scenarios, benefit ownership and BENEFIT validation. Ask blocking questions first. |
| Build a product strategy and roadmap | Use Product Roadmap & Strategy Expert. Guide me through strategic intake, outcomes, roadmap views, gates, scenarios, resources, measures and ROADMAP validation. |
| Analyse requirements | Use Stakeholder & Requirements Analysis Expert. Combine my authorised evidence, identify conflicts, ask blocking questions, apply TRACE and prepare a requirements handover. |
| Generate stories | Use User Story Generator. Convert my attached requirements into Advanced user stories with Given/When/Then criteria. Ask blocking clarification questions first. |
| Size stories | Use User Story Sizing Expert. Apply our team estimation scale, INVEST and CREDIT. Ask about blockers before sizing and propose safe story splits. |
| Prioritise backlog | Use Product Backlog Prioritisation Expert. Recommend a framework for my horizon, confirm scoring inputs, separate mandatory work and dependencies, compare scenarios and apply VALUE. |
| Plan a sprint | Use Sprint Planner. Guide me through the sprint calendar, team roles, allocations, holidays, leave and contingency. Confirm my calculated capacity before creating a forecast. |
| Review a sprint | Use Sprint Review & Delivery Insights Expert. Compare the original forecast with actual delivery and evidence, clarify missing inputs, and produce metrics, improvement actions and REVIEW validation. |
| Run a retrospective | Use Sprint Retrospective & Continuous Improvement Expert. Guide evidence intake, protect sensitive feedback, investigate root causes, prioritise with an approved method, design PDCA experiments and apply IMPROVE. Ask blocking questions first. |

See each skill's README for more complete prompts, input templates, expected outputs and tailoring options.

## Repository structure

```text
README.md
LICENSE
product-discovery-customer-insights-expert/
  SKILL.md
  README.md
  TEST-REPORT.md
  references/
    artefact-contracts.md
    calculator.md
    discovery-methods.md
    validation-and-intake.md
  scripts/
    score_discovery.py
    test_score_discovery.py
business-case-benefits-realisation-expert/
  SKILL.md
  README.md
  TEST-REPORT.md
  scripts/
    financial_model.py
    test_financial_model.py
product-roadmap-strategy-expert/
  SKILL.md
  README.md
stakeholder-requirements-analysis-expert/
  SKILL.md
  README.md
user-story-generator/
  SKILL.md
  README.md
user-story-sizing-expert/
  SKILL.md
  README.md
product-backlog-prioritisation-expert/
  SKILL.md
  README.md
sprint-planner/
  SKILL.md
  README.md
sprint-review-delivery-insights-expert/
  SKILL.md
  README.md
sprint-retrospective-continuous-improvement-expert/
  SKILL.md
  README.md
  TEST-REPORT.md
  references/
    validation-and-intake.md
  scripts/
    score_improvements.py
    test_score_improvements.py
```

Each folder contains a reusable skill and its complete user documentation. See the respective READMEs for input templates, examples and scenario results.

## Customise and improve your own copy of any skill

There are two ways to tailor the skills:

- **For one conversation:** Tell the skill your preference in a prompt. For example, add a UX Designer resource, use a modified Fibonacci scale or choose Summary story output. The reusable instructions do not change.
- **For future conversations:** Edit your own copy of SKILL.md. This changes the reusable behaviour, not just one run. Updating GitHub alone does not update an independently installed copy.

### Beginner-friendly GitHub maintenance

1. If you are not the repository owner, fork the repository or download your own copy rather than editing the original.
2. Open the specific skill's SKILL.md. Keep a backup or work on a separate branch so the working release remains available.
3. Edit the relevant section only. Preserve the YAML frontmatter (name and description) and keep the surrounding Markdown structure.
4. For AI-assisted editing, give your AI the current skill file and describe the change. Use the prompt below.
5. Review the proposed changes, including any changes to quality/safety guardrails. Update the README examples, change summary and skill version if behaviour changes; documentation-only changes need not change the skill version.
6. Test a normal case, an incomplete-input case and a case designed to expose the changed behaviour. Confirm the original checks still work and manually verify calculations where relevant. Record what passed, failed or remains untested.
7. Save your revised file and README to your own GitHub branch/copy with a descriptive change message. Review the change before merging into your main branch.
8. Re-import or update the installed skill on your chosen platform; verify the version and run a smoke test. A GitHub copy and an installed copy may need separate updates.

### Reusable skill-improvement prompt

```text
Review my attached SKILL.md and README.md. Propose a minimal versioned revision to support [describe my new need]. Keep existing behaviour and blocking clarification, evidence, safety and human-review guardrails unless I explicitly approve a justified change. Show the sections changed, update the README with example prompts and usage guidance, and propose tests for normal inputs, missing information and edge cases. Do not publish or install the revision until I ask you to.
```

For a detailed resource, holiday and percentage allocation customisation guide, see the [Sprint Planner README](./sprint-planner/README.md). For estimation methods and calibration, see the [User Story Sizing Expert README](./user-story-sizing-expert/README.md).

## Quality and human oversight

All generated business cases, investment recommendations, requirements, estimates, forecasts and review recommendations are drafts, not approved commitments. Distinguish modelled noncash value from realised cash savings and seek authorised finance review. Review stakeholder requirements, technical scope, security, privacy, resource availability, testing evidence, metrics and decisions before using outputs. Share only data you are authorised to supply; do not publish confidential enterprise or personal information.

The skills have been iteratively refined and exercised with fictional enterprise scenarios, including a shared HR policy chatbot case. Specific testing scope and known limitations are documented in each skill's README. They have not been validated against every team, technology or live enterprise integration. DISCOVER, BENEFIT, ROADMAP, TRACE, CREDIT, VALUE, SPRINT, REVIEW and IMPROVE are portfolio-specific qualitative checklists, not industry standards.

## Development approach

1. Define the business purpose.
2. Agree inputs, outputs and guardrails.
3. Write reusable skill instructions.
4. Test with realistic and incomplete-data scenarios.
5. Evaluate findings, refine, validate and document the release.

## Portfolio roadmap

Potential future additions include deeper AI use case evaluation, AI governance and product performance analysis. These are planned ideas, not currently published skills.

## Licence

See the existing [GPL-3.0 licence](./LICENSE). Developed using AI-assisted product discovery, iterative testing and human review.
