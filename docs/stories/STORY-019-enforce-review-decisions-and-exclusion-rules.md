# STORY-019 - Enforce review decisions and exclusion rules

## Objective

Apply participant exclusions and validate accepted reply selections without changing comparisons.

## User Story

As a manager,
I want to use only participant-accepted findings
So that I can avoid rejected claims and unsafe replies.

## Classification

- AFK · Part 3 · 35 minutes including verification and notes
- COMPLETED

## Assessment References

[Assessment](../ASSESSMENT.md) Part 3 items 5, 9–10, workflow 3–4. Follow Important Instructions 1–5.

### Specification References

[Approved specification](../SPEC.md) §6, §8. Apply §§1 and 10 throughout.

## Dependencies

- [STORY-016](./STORY-016-validate-selected-evidence-without-final-approval.md)

## Scope

- **Mandatory assessment behavior** — Keep unsupported conclusions out of final findings.
- **Approved technical detail** — Enforce full review schema and exact pair binding with downward-only cascades.
- **Time-saving option** — Use small filtering functions. 020 and 023 still require all field and link rules. Keep approved behavior unless a change is explicitly authorized.

## Out of Scope

Authoring real review, deciding truth or final coverage checks.

## Technical Requirements

Use §8 field and whole-record rules. Never remove membership or links by field. A new selection requires renewed review. Document procedural limits of detecting in-place changes.

## Expected Inputs and Outputs

Synthetic `ai/review.json` plus validated pair → filtered findings and selected drafts or blocking diagnostics.

## Learning Objectives

Use Python dictionaries, None and strict Boolean checks to model AI review decisions.

## Acceptance Criteria

- [x] Reject missing, incomplete, mismatched or mistyped review, blank reasons, unknown stages/IDs/fields, repeated selections and excluded replies.
- [x] Stage 1 field exclusions leave raw comparisons intact. Stage 2 narrative omission preserves a supported group. Reject attempts to edit membership.
- [x] Whole issue rejection removes descendants. Essential proposal rejection drops that item and its descendants only. Siblings and parents survive.

## Testing and Verification

[Observed results](../VALIDATION.md#review-decisions-and-exclusions) cover synthetic decisions, original comparisons, saved file integrity and read-only validation of the genuine draft.

Use isolated review fixtures for null field, false versus string flags, direct and whole-record conflicts and cascades. Compare original evidence and decisions before and after.

Use isolated synthetic fixtures in tests/ and temporary files for I/O. Run focused unittest checks and `python -m unittest discover -s tests` with the existing Python 3.14.4 environment. Fixture success never verifies genuine AI findings.

## Participant Actions

None required for this increment. Leave participant data, evidence and review decisions untouched.

## Definition of Done

Follow [AGENTS.md](../../AGENTS.md) completion rules, including current documentation and tracker evidence. Only explicitly applicable completed fixtures produce a filtered view. No genuine decisions are written.
