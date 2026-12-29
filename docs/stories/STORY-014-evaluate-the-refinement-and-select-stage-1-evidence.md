# STORY-014 - Evaluate the refinement and select Stage 1 evidence

## Objective

Evaluate every revised finding and explain improvements, regressions and unchanged results.

## User Story

As a participant,
I want to select the best supported Stage 1 attempt
So that I can retain safe findings and explain disagreements.

## Classification

- HITL · Part 2 · 40 minutes including verification and notes
- COMPLETED · 2026-12-29 · The participant accepted the [32 findings](../VALIDATION.md#independent-review-of-all-32-v2-results) and [selected v2](../AI_WORKFLOW.md#stage-1-evidence-selection).

## Assessment References

[Assessment](../ASSESSMENT.md) Part 2 tasks 1–3, 5–6, AI requirements 2, 4–5, Part 3 items 6–7. Follow Important Instructions 1–5.

### Specification References

[Approved specification](../SPEC.md) §6, §7, §8. Apply §§1 and 10 throughout.

## Dependencies

- [STORY-013](./STORY-013-conduct-a-genuine-prompt-refinement-experiment.md)

## Scope

- **Mandatory assessment behavior** — Verify revised findings and explain discrepancies.
- **Approved technical detail** — Compare fixed-condition evidence and select an explicit attempt ID.
- **Time-saving option** — Use a compact side-by-side table. 017 and 024 still need rationale and per-attempt findings. Keep approved behavior unless a change is explicitly authorized.

## Out of Scope

Completing review or forcing version two to win.

## Technical Requirements

Preserve earlier observations before overwriting exports. Favor factual support and safety over agreement. Disclose model variability and investigate missing predicted classes.

## Expected Inputs and Outputs

`python main.py compare --stage1 v2` using actual ID → `docs/VALIDATION.md` results and `docs/AI_WORKFLOW.md` selection rationale.

## Learning Objectives

Explain Python comparison outcomes, uncertainty and limits of attributing changes to prompting.

## Acceptance Criteria

- [x] Confirm baseline notes exist first. Block stale or invalid revisions before contextual review.
- [x] Every result including agreements is checked for interpretation, evidence, expectations, labels and reply safety. Explain each discrepancy or grouped pattern.
- [x] Record the same §7 measurements as baseline, including warnings and unsupported claims. Justify selection even if tied or worse.

## Testing and Verification

Reconcile all six rates, coverage and differences against preserved baseline observations. Preserve revised observations before rerunning compare for a different selected ID.

The [revision audit](../VALIDATION.md#stage-1-revision-audit) reconciled all six rates, 23 discrepancies and nine full agreements. All 64 excerpts matched. The selected v2 replay reproduced four files exactly. Python 3.14.4 passed 13 focused tests and 38 discovery tests.

## Participant Actions

Personally verify originals, document regressions and select the supported attempt. Preserve rejected attempts.

## Definition of Done

Follow [AGENTS.md](../../AGENTS.md) completion rules, including current documentation and tracker evidence. The selected ID and experiment record are traceable without assuming that agreement proves correctness.
