# STORY-011 - Conduct the initial independent AI analysis

## Objective

Design and submit a useful structured prompt with relevant inspected context.

## User Story

As a participant,
I want to obtain a baseline AI interpretation
So that I can evaluate an independent structured analysis.

## Classification

- HITL · Part 2 · 20 minutes including verification and notes
- COMPLETED · 2026-12-28 · [Baseline v1](../AI_WORKFLOW.md) and [checks](../VALIDATION.md)

## Assessment References

[Assessment](../ASSESSMENT.md) Part 2 tasks 1–3, 5–6, AI requirements 1, 3, 6, submission 3. Follow Important Instructions 1–5.

### Specification References

[Approved specification](../SPEC.md) §4, §6, §7. Apply §§1 and 10 throughout.

## Dependencies

- [STORY-001](./STORY-001-create-the-original-sample-dataset.md)
- [STORY-007](./STORY-007-complete-the-preparation-command-and-dataset-exports.md)

## Scope

- **Mandatory assessment behavior** — Prompt AI for independent classifications, expectations and replies.
- **Approved technical detail** — Archive an exact baseline attempt with distinct retry IDs.
- **Time-saving option** — Use one full interaction when reliable. 012 still needs complete preserved evidence. Keep approved behavior unless a change is explicitly authorized.

## Out of Scope

Scoring, refinement or providing expected labels.

## Technical Requirements

Describe shared business definitions, allowed labels, eight fields, verbatim evidence and safe drafts. Withhold rules, reference labels and metadata.

## Expected Inputs and Outputs

Run `python main.py prepare` on originals. Archive `prompt.md`, `input.json` and `response.txt` under `ai/stage_1/v1/` or distinct attempt IDs.

## Learning Objectives

Distinguish Python JSON structure from model compliance and independent inference.

## Acceptance Criteria

- [x] Every ID and text is inspected against originals. Sensitive text stops sharing until corrected and regenerated.
- [x] A fresh conversation receives only the inspected prompt and input. Save the complete response even if malformed.
- [x] Preserve failures unchanged. Unchanged retries receive fresh IDs and changed instructions receive new versions. No retries were reported.

## Testing and Verification

Check sample variety and unresolved warnings, compare saved input to working JSON, record tool, available model, date, purpose and attempt IDs in workflow and validation notes. Defer contextual scoring.

Record only observed results. Run applicable focused checks and regression discovery where available.

## Participant Actions

Personally inspect, submit and preserve genuine attempts. Never substitute fixtures or edit raw output.

## Definition of Done

Follow [AGENTS.md](../../AGENTS.md) completion rules, including current documentation and tracker evidence. A genuine baseline is available for automated evaluation with its provenance recorded.
