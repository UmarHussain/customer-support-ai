# STORY-005 - Determine complaint urgency and review requirements

## Objective

Classify HIGH, MODERATE or LOW using explicit conditionals over text evidence.

## User Story

As a support employee,
I want to see urgency based on active impact
So that I can prioritize serious complaints and inspect uncertainty.

## Classification

- AFK · Part 1 · 25 minutes including verification and notes
- NOT_STARTED

## Assessment References

[Assessment](../ASSESSMENT.md) Part 1 items 7, 8, 10 and Part 3 item 3. Follow Important Instructions 1–5.

### Specification References

[Approved specification](../SPEC.md) §4. Apply §§1 and 10 throughout.

## Dependencies

- [STORY-004](./STORY-004-normalize-text-and-classify-complaint-categories.md)

## Scope

- **Mandatory assessment behavior** — Classify urgency with conditional statements.
- **Approved technical detail** — Keep matched cues by severity and mark provisional decisions separately.
- **Time-saving option** — Use a small cue list. 006 still requires the provisional flag and every severity. Keep approved behavior unless a change is explicitly authorized.

## Out of Scope

Operational resolution counts and AI priority comparison.

## Technical Requirements

Assess impact when written. Suppress only contradicted cues. Ignore category, later resolution, reference labels and tone alone.

## Expected Inputs and Outputs

Normalized complaint → python_priority, priority_evidence and priority_review_required.

## Learning Objectives

Use lists and conditionals to distinguish absence of evidence from a low-impact prediction in AI comparison.

## Acceptance Criteria

- [ ] Serious harm outranks active routine problems and minor requests. Retain all supported severity evidence.
- [ ] Multiple minor requests stay LOW. A negated severe cue leaves separate active impact intact.
- [ ] No evidence returns MODERATE with empty matches and review required. Supported MODERATE is unflagged.

## Testing and Verification

Exercise each §4 severity, conflicting cues, emotional wording and changed category/status with unchanged text. Inspect prepare results.

Use isolated synthetic fixtures in tests/ and temporary files for I/O. Run focused unittest checks and `python -m unittest discover -s tests` with the existing Python 3.14.4 environment. Fixture success never verifies genuine AI findings.

## Participant Actions

None required for this increment. Leave participant data, evidence and review decisions untouched.

## Definition of Done

Follow [AGENTS.md](../../AGENTS.md) completion rules, including current documentation and tracker evidence. Priority and uncertainty are observable separately for each record.
