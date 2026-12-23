# User Story Generator

**Version 1.2**

A reusable AI skill designed to transform business requirements into structured, actionable and testable Agile user stories.

## AI product management skills portfolio

| Skill | Version | Documentation | Download |
| --- | --- | --- | --- |
| User Story Generator | 1.2 | This README | [SKILL.md](./SKILL.md) |
| User Story Sizing Expert | 1.1 | [README](./user-story-sizing-expert/README.md) | [SKILL.md](./user-story-sizing-expert/SKILL.md) |
| Sprint Planner | 1.2 | [README](./sprint-planner/README.md) | [SKILL.md](./sprint-planner/SKILL.md) |
| Sprint Review & Delivery Insights Expert | 1.1 | [README](./sprint-review-delivery-insights-expert/README.md) | [SKILL.md](./sprint-review-delivery-insights-expert/SKILL.md) |

Use the generator to create and refine user stories, then the sizing expert to assess estimation readiness, relative size, uncertainty and decomposition. Use the Sprint Planner to turn the estimated backlog into a capacity-validated draft sprint forecast. Use the Sprint Review & Delivery Insights Expert to assess actual delivery, quality, value and capacity, and feed validated improvements into future sizing and planning. All stories, estimates, forecasts and reviews require human review.

## Business problem

Business requirements are often scattered across stakeholder meetings, feature requests and supporting documents. Converting these into consistent, development-ready draft user stories requires significant manual effort.

## Skill capabilities

- Extract business requirements from structured and unstructured inputs.
- Analyse meeting transcripts and accessible audio/video recordings.
- Identify ambiguities and ask clarifying questions.
- Generate Agile user stories.
- Create Given/When/Then acceptance criteria.
- Identify edge cases and non-functional requirements.
- Generate traceable QA test scenarios.
- Evaluate user stories using INVEST principles.
- Maintain traceability to source requirements.

## Target audience

- Product Managers
- Business Analysts
- Product Owners
- Software Development Teams
- QA Specialists

## Getting started with any skill

1. Select the skill in the portfolio table and open its SKILL.md.
2. Download the Markdown file using GitHub's raw/download option. Keep its name as SKILL.md.
3. Import it into an AI platform that supports skills, following that platform's installation instructions. If it does not support skills, attach or paste the instructions into a new conversation alongside your approved input. Available capabilities vary by platform.
4. Invoke the skill by name using one of the example prompts below or in the relevant README.
5. Answer blocking clarification questions. Review the draft and its quality checks before using it in a real backlog.
6. Save reviewed outputs for the next skill. Share only approved data; remove unnecessary confidential or personal information.

### Portfolio quick-start prompts

| Goal | Example prompt (copy and adapt) |
| --- | --- |
| Generate stories | Use User Story Generator. Convert my attached requirements into Advanced user stories with Given/When/Then criteria. Ask blocking clarification questions first. |
| Size stories | Use User Story Sizing Expert. Apply our team estimation scale, INVEST and CREDIT. Ask about blockers before sizing and propose safe story splits. |
| Plan a sprint | Use Sprint Planner. Guide me through the sprint calendar, team roles, allocations, holidays, leave and contingency. Confirm my calculated capacity before creating a forecast. |
| Review a sprint | Use Sprint Review & Delivery Insights Expert. Compare the original forecast with actual delivery and evidence, clarify missing inputs, and produce metrics, improvement actions and REVIEW validation. |

See each skill's README for more complete prompts, input templates, expected outputs and tailoring options.

## User Story Generator: input checklist

| Input | Examples |
| --- | --- |
| Business need | Feature request, problem, desired workflow |
| Users and objective | Persona, intended business outcome |
| Rules and constraints | Eligibility, permissions, privacy, accessibility, policy |
| Sources | English requirement documents, stakeholder responses, meeting notes, transcripts or accessible authorised recordings |
| Desired output | Summary, Standard or Advanced (default); existing requirement/story IDs if refining |

### Example prompts

**1. Generate a new backlog**

```text
Use User Story Generator to convert the attached business requirements into Advanced user stories. Identify the intended users and business objective. Ask blocking clarification questions before generating. Include Given/When/Then acceptance criteria, edge cases, non-functional requirements, traceable QA scenarios and INVEST checks. Label confirmed requirements, proposed behaviours and open questions separately.
```

**2. Generate from meetings**

```text
Use User Story Generator to analyse my approved English meeting transcript or accessible recording. Distinguish confirmed decisions from suggestions, identify conflicting requirements and cite source sections or timestamps where available. If the media is inaccessible, ask me for a transcript. Clarify blocking gaps before generating Advanced stories and traceable QA scenarios.
```

**3. Refine or split an existing story**

```text
Use User Story Generator to refine US-003 from the attached backlog. Keep original IDs and requirement links, preserve mandatory access, privacy and security controls, and propose smaller valuable vertical slices. Identify confirmed and proposed criteria separately. Ask blocking questions before changing scope.
```

**4. Change the output detail**

```text
Use User Story Generator in Summary mode for our refinement meeting. Keep story IDs, user stories, key Given/When/Then criteria, clarification, traceability and material open questions. Do not drop confirmed requirements or safety controls.
```

### How to tailor the generator

| Change for this run | What to tell the skill |
| --- | --- |
| Output depth | Summary, Standard or Advanced |
| Domain | Supply the product, personas, rules and approved source material |
| IDs or tracking | Supply existing IDs and request a specific ID prefix for new items while preserving existing IDs |
| QA emphasis | Request accessibility, security, failure or boundary scenarios as applicable |
| Prioritisation | Supply stakeholder-confirmed priorities; do not invent a priority |

English-only processing, Given/When/Then acceptance criteria, the blocking checkpoint, source traceability and human review are intentional guardrails. For a permanent alternative output template or workflow default, follow the maintenance process below.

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

## Human oversight

All generated user stories are drafts and require stakeholder, technical and QA validation before implementation.

## Testing

The skill has been tested using fictional enterprise scenarios, including:

- HR policy chatbot
- Employee annual leave balance
- IT support ticket self-service
- Stakeholder meeting transcript

Direct audio/video processing depends on platform capabilities and has not yet been independently tested.

## Development approach

The skill was developed through an iterative AI workflow:

1. Define the purpose.
2. Identify inputs and outputs.
3. Create reusable skill instructions.
4. Test using realistic business scenarios.
5. Evaluate and refine based on findings.

## Changelog

- **v1.2:** Added meeting transcripts and audio/video recording support.
- **v1.1:** Improved clarification, traceability and quality assurance.
- **v1.0:** Initial skill development.

Developed using AI-assisted product discovery, iterative testing and human review.
