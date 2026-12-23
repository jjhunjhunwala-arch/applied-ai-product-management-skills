# User Story Generator

**Version 1.2**

A reusable AI skill designed to transform business requirements into structured, actionable and testable Agile user stories.

[Back to the Applied AI Product Management Skills portfolio](../README.md)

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

## Installation and use

Download [SKILL.md](./SKILL.md) and follow the [portfolio getting-started guide](../README.md#getting-started-with-any-skill). See the example prompts and input checklist below.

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

English-only processing, Given/When/Then acceptance criteria, the blocking checkpoint, source traceability and human review are intentional guardrails. For a permanent alternative output template or workflow default, follow the [shared maintenance process](../README.md#customise-and-improve-your-own-copy-of-any-skill).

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
