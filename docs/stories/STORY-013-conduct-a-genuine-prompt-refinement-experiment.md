# STORY-013 - Conduct a genuine prompt refinement experiment

## Objective

Refine general instructions in response to observed baseline findings.

## User Story

As a participant,
I want to test a focused prompt revision
So that I can assess whether observed weaknesses improve.

## Classification

- HITL · Part 2 · 20 minutes including verification and notes
- COMPLETED · 2026-12-29 · [Capture and checks](../VALIDATION.md). The participant submitted v2 once and saved the complete reply.

## Assessment References

[Assessment](../ASSESSMENT.md) Part 2 AI requirements 1–3, 6, submission 3. Follow Important Instructions 1–5.

### Specification References

[Approved specification](../SPEC.md) §6, §7. Apply §§1 and 10 throughout.

## Dependencies

- [STORY-012](./STORY-012-evaluate-the-baseline-ai-analysis.md)

## Scope

- **Mandatory assessment behavior** — Refine prompts based on observed weaknesses.
- **Approved technical detail** — Maintain a controlled experiment with exact immutable attempt bundles.
- **Time-saving option** — Change one concise instruction group. 014 still requires a genuine second version. Keep approved behavior unless a change is explicitly authorized.

## Out of Scope

Record-specific hints, prior answers and selecting the winner.

## Technical Requirements

Freeze ordered data, rules, reference labels, definitions and schema. Use a fresh conversation and comparable tool/model conditions when possible.

## Expected Inputs and Outputs

Baseline observations and inspected input → `ai/stage_1/v2/` `prompt.md`, `input.json`, `response.txt` and `docs/AI_WORKFLOW.md` rationale.

## Learning Objectives

Compare controlled variables with repeatable Python fixtures and recognize model variability.

## Acceptance Criteria

- [x] The [prompt change](../AI_WORKFLOW.md#stage-1-prompt-refinement) addresses documented draft safety concerns without revealing expected answers.
- [x] Input equality and unchanged rules are confirmed before sharing. Drift stops the experiment.
- [x] The [genuine revised response](../../ai/stage_1/v2/response.txt) is saved intact. No retry was used.

## Testing and Verification

Compare prompt versions, inspect free text again, record model conditions, ID and date and log failed attempts with their own IDs.

Record only observed results. Run applicable focused checks and regression discovery where available.

## Participant Actions

Personally refine, inspect, submit and archive the new attempt without overwriting baseline evidence.

## Definition of Done

Follow [AGENTS.md](../../AGENTS.md) completion rules, including current documentation and tracker evidence. Two distinct genuine prompt versions can be evaluated on identical data.
