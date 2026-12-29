# STORY-017 - Conduct the Stage 2 business analysis

## Objective

Request underlying issues, expectations, potential impacts, recommendations and linked actions.

## User Story

As a participant,
I want to obtain business recommendations grounded in complaint data
So that I can identify recurring problems and possible actions.

## Classification

- HITL · Part 2 · 20 minutes including verification and notes
- COMPLETED · 2026-12-29 · The participant [archived Stage 2 v1](../AI_WORKFLOW.md#stage-2-business-analysis) and created the [draft review](../../ai/review.json) for Stage 1 v2 and Stage 2 v1.

## Assessment References

[Assessment](../ASSESSMENT.md) Part 2 tasks 4, 6–7, AI requirements 1, 3, 6, Part 3 items 5, 10. Follow Important Instructions 1–5.

### Specification References

[Approved specification](../SPEC.md) §6, §7, §8. Apply §§1 and 10 throughout.

## Dependencies

- [STORY-014](./STORY-014-evaluate-the-refinement-and-select-stage-1-evidence.md)

## Scope

- **Mandatory assessment behavior** — Identify recurring problems and recommend process improvements.
- **Approved technical detail** — Save a separate Stage 2 attempt and create a draft bound to both selected IDs.
- **Time-saving option** — Use a single structured interaction. 018 still needs complete provenance and a draft. Keep approved behavior unless a change is explicitly authorized.

## Out of Scope

Contextual acceptance, rankings and automatic review completion.

## Technical Requirements

Inspect exact §7 allowlist and free text. Identify rule-based predictions and require one primary group per complaint including singletons, linked proposals and no invented causes or statistics.

## Expected Inputs and Outputs

Selected compare input `ai/stage_2/current_input.json` → `ai/stage_2/<id>/prompt.md`, `input.json`, `response.txt` and participant-owned `ai/review.json`.

## Learning Objectives

Distinguish Python statistics from AI hypotheses and trace nested JSON references.

## Acceptance Criteria

- [x] Reconcile totals and inspect every text. Stop on sensitive content, rankings, original labels or Stage 1 interpretations.
- [x] Preserve exact requests and raw responses including failures under fresh IDs. Refine only for observed reasons.
- [x] Draft names both exact attempts with review_completed false and empty decision lists. A changed pair starts fresh.

## Testing and Verification

Record tool, model if known, date and purpose in workflow and validation notes. Compare snapshot and working input. Leave automated and contextual checks to 018.

Record only observed results. Run applicable focused checks and regression discovery where available.

The [capture checks](../VALIDATION.md#stage-2-input-inspection) reconciled all 32 records, confirmed an exact snapshot and checked the incomplete draft. The participant reported one submission and no retries. Python 3.14.4 passed 18 focused tests and 53 discovery tests. The genuine findings remain unverified.

## Participant Actions

Personally inspect, submit and archive business analysis and author the incomplete review.

## Definition of Done

Follow [AGENTS.md](../../AGENTS.md) completion rules, including current documentation and tracker evidence. The genuine pair is identifiable for validation without any asserted approval.
