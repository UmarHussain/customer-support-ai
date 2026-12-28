# STORY-012 - Evaluate the baseline AI analysis

## Objective

Run automated comparison before checking every baseline result against originals.

## User Story

As a participant,
I want to audit baseline classifications and drafts
So that I can identify evidence-based refinement goals.

## Classification

- HITL · Part 2 · 35 minutes including verification and notes
- COMPLETED · 2026-12-28 · [v1 benchmark and participant decisions](../VALIDATION.md). All 32 IDs reviewed. Passed 13 focused and 38 total tests.

## Assessment References

[Assessment](../ASSESSMENT.md) Part 2 tasks 1–3, 5–6, AI requirements 4–5, Part 3 items 6–7. Follow Important Instructions 1–5.

### Specification References

[Approved specification](../SPEC.md) §6, §7, §8. Apply §§1 and 10 throughout.

## Dependencies

- [STORY-010](./STORY-010-complete-the-comparison-command-and-stage-2-input.md)
- [STORY-011](./STORY-011-conduct-the-initial-independent-ai-analysis.md)

## Scope

- **Mandatory assessment behavior** — Check all findings and identify unsupported conclusions.
- **Approved technical detail** — Record a version-specific benchmark before replacing any exports.
- **Time-saving option** — Group repeated explanations. 013 still needs observed weaknesses and 014 needs the full benchmark. Keep approved behavior unless a change is explicitly authorized.

## Out of Scope

Changing rules, labels or instructions during evaluation.

## Technical Requirements

Distinguish unsupported claims from classification differences. Check issue summaries, quotations, expectations and reply safety even where all labels agree.

## Expected Inputs and Outputs

`python main.py compare --stage1 v1` with actual attempt ID → baseline entry in `docs/VALIDATION.md`.

## Learning Objectives

Interpret Python agreement denominators and detect plausible but unsupported AI statements.

## Acceptance Criteria

- [x] Structural failures stop contextual checks and remain recorded until replacement passes. The saved v1 passed without a replacement.
- [x] Every ID including agreements has been checked. Explain discrepancies, quotation warnings and unsupported or unsafe drafts.
- [x] Preserve date, ID, coverage, six metrics, discrepancy and warning counts, contextual observations and reply quality before another comparison.

## Testing and Verification

Reconcile counts against CSVs and sample membership against originals. Check absent quotations and reject invented promises even on matching labels.

Record only observed results. Run applicable focused checks and regression discovery where available.

## Participant Actions

Personally review all results and record successful checks, exceptions, plausible reasons and refinement targets.

## Definition of Done

Follow [AGENTS.md](../../AGENTS.md) completion rules, including current documentation and tracker evidence. Baseline evidence and measured weaknesses remain accessible after export replacement.
