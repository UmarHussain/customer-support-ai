# STORY-018 - Verify business findings against original complaints

## Objective

Check each issue member, expectation, impact, recommendation and action against originals.

## User Story

As a participant,
I want to verify every proposed business finding
So that I can keep unsupported conclusions out of management use.

## Classification

- HITL · Part 2 · 35 minutes including verification and notes
- COMPLETED · 2026-12-29 · The participant checked every finding and retained Stage 2 v1 with the [documented caveats](../VALIDATION.md#stage-2-business-findings-audit).

## Assessment References

[Assessment](../ASSESSMENT.md) Part 2 tasks 4, 6–7, AI requirements 4–5, Part 3 items 8, 10. Follow Important Instructions 1–5.

### Specification References

[Approved specification](../SPEC.md) §5, §6, §7, §8. Apply §§1 and 10 throughout.

## Dependencies

- [STORY-016](./STORY-016-validate-selected-evidence-without-final-approval.md)
- [STORY-017](./STORY-017-conduct-the-stage-2-business-analysis.md)

## Scope

- **Mandatory assessment behavior** — Verify AI findings against original customer information.
- **Approved technical detail** — Record warning dispositions and trace rejected claims to exact entities.
- **Time-saving option** — Summarize successful groups together. 023 and 024 still require full review and specific exceptions. Keep approved behavior unless a change is explicitly authorized.

## Out of Scope

Completing review, manually repairing group membership or ranking issues.

## Technical Requirements

Run automated validation first. Separate observed patterns, inferred needs and suggested actions. Treat unsupported membership as a group failure needing replacement.

## Expected Inputs and Outputs

`python main.py report --validate-only` → contextual audit in `docs/VALIDATION.md` for the selected pair.

## Learning Objectives

Distinguish set coverage in Python from semantic coherence of AI groups.

## Acceptance Criteria

- [x] Failed automated checks halt contextual use. After success check every member including singletons and mixed categories.
- [x] Record repeated-ID and other warning dispositions, unsupported claims, causal overreach and questionable owners or commitments.
- [x] Trace each action to complaints. If membership fails, preserve the attempt, obtain a replacement, reset review and repeat checks before acceptance.

## Testing and Verification

Reconcile distinct IDs to originals, inspect all descriptions and proposals and verify a supported recurring problem has actionable recommendations. Record shortfalls explicitly.

Record only observed results. Run applicable focused checks and regression discovery where available.

Python 3.14.4 passed validation for Stage 1 `v2` and Stage 2 `v1`, 21 focused tests and 53 discovery tests. Codex reconciled 32 distinct IDs across 25 groups and traced six actions to six recurring issues. The participant agreed that ISS006 groups two personal detail changes despite mixed Python categories. No membership failed or required replacement. The [draft](../../ai/review.json) remains incomplete.

## Participant Actions

Personally evaluate every finding and document successes, exceptions and replacement decisions. Keep the draft incomplete.

## Definition of Done

Follow [AGENTS.md](../../AGENTS.md) completion rules, including current documentation and tracker evidence. The applicable pair has a documented contextual audit with no unresolved coverage failure.
