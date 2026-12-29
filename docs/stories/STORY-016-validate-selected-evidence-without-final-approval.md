# STORY-016 - Validate selected evidence without final approval

## Objective

Show automated errors, warnings and coverage before contextual verification.

## User Story

As a participant,
I want to check both evidence selections before review
So that I can resolve invalid evidence without changing deliverables.

## Classification

- AFK · Part 3 · 30 minutes including verification and notes
- COMPLETED

## Assessment References

[Assessment](../ASSESSMENT.md) Part 3 items 5–7, workflow 1, 3–4. Follow Important Instructions 1–5.

### Specification References

[Approved specification](../SPEC.md) §2, §3, §6, §8. Apply §§1 and 10 throughout.

## Dependencies

- [STORY-015](./STORY-015-validate-ai-issue-groups-recommendations-and-actions.md)

## Scope

- **Mandatory assessment behavior** — Check AI results before use.
- **Approved technical detail** — Support a read-only draft validation route independent of completion and final checks.
- **Time-saving option** — Use concise console diagnostics. 018 and 019 still need both stages checked. Keep approved behavior unless a change is explicitly authorized.

## Out of Scope

Setting review flags, ranking or generating files.

## Technical Requirements

Read both sources and exact stage-scoped IDs. Validate only selections from review for this route. Rebuild snapshots in memory without relying on working exports.

## Expected Inputs and Outputs

`python main.py report --validate-only` with `ai/review.json` and both attempts → console and exit status only.

## Learning Objectives

Separate Python command status from factual AI verification and final readiness.

## Acceptance Criteria

- [x] Valid IDs alone or a completed review pass automated checks with no new files. State the limited meaning of success.
- [x] Missing or blank IDs, malformed selections, stale inputs or invalid attempts return nonzero with corrective details.
- [x] Show both stages’ warnings and coverage, including small-sample warnings and empty proposal diagnostics without enforcing final gates.

## Testing and Verification

[Observed results](../VALIDATION.md#read-only-evidence-validation) cover temporary selections, directory and byte comparisons, and the missing project review.

Run with temporary draft and completed fixtures, missing output directories and seeded files. Compare directory contents and bytes before and after success and failure.

Use isolated synthetic fixtures in tests/ and temporary files for I/O. Run focused unittest checks and `python -m unittest discover -s tests` with the existing Python 3.14.4 environment. Fixture success never verifies genuine AI findings.

## Participant Actions

None required for this increment. Leave participant data, evidence and review decisions untouched.

## Definition of Done

Follow [AGENTS.md](../../AGENTS.md) completion rules, including current documentation and tracker evidence. Validation is demonstrably read-only and cannot certify participant review.
