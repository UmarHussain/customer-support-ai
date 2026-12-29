# STORY-020 - Rank verified issues and enforce reporting prerequisites

## Objective

Calculate frequency, unresolved HIGH and total HIGH per accepted issue and identify the critical three.

## User Story

As a manager,
I want to rank verified underlying issues
So that I can distinguish frequent problems from urgent risks.

## Classification

- AFK · Part 3 · 30 minutes including verification and notes
- COMPLETED

## Assessment References

[Assessment](../ASSESSMENT.md) Part 3 items 8–10, 15–17. Follow Important Instructions 1–5.

### Specification References

[Approved specification](../SPEC.md) §3, §5, §8. Apply §§1 and 10 throughout.

## Dependencies

- [STORY-019](./STORY-019-enforce-review-decisions-and-exclusion-rules.md)

## Scope

- **Mandatory assessment behavior** — Identify three critical issues and recurring concerns.
- **Approved technical detail** — Gate final readiness on eligible sample, verified coverage, recurrence, usable actions and supported selected replies.
- **Time-saving option** — Use tuple sort keys. 021 still requires both rankings and every gate. Keep approved behavior unless a change is explicitly authorized.

## Out of Scope

Formatting, accepting AI rankings or filling missing issues.

## Technical Requirements

Use distinct accepted IDs, Python severity and source status. Apply both §5 orderings with name and ID ties. Require exactly one group per complaint after exclusions.

## Expected Inputs and Outputs

Reviewed fixture view and baseline → ranked issues, supporting counts and readiness diagnostics.

## Learning Objectives

Compare Python tuple sorting with Java Comparator chaining. Explain association versus causation.

## Acceptance Criteria

- [x] Group counts sum to complaint total. Two distinct IDs establish recurrence. A singleton can lead criticality.
- [x] Tie cases follow unresolved HIGH, HIGH, frequency, name and ID for criticality and count, name and ID for frequency.
- [x] Empty analysis returns no ranks. Fewer than three yields a shortfall and blocks final use.
- [x] Block inadequate sample, lost or overlapping coverage, no recurrence, no supported recommendation or recurring action, or missing accepted replies.

## Testing and Verification

[Observed results](../VALIDATION.md#issue-ranking-and-reporting-readiness) cover the hand ranking, ties, exclusions and reporting prerequisites.

Hand-rank shuffled fixtures with equal counts, repeated support and resolved HIGH cases. Independently remove each prerequisite and assert the failure reason.

Use isolated synthetic fixtures in tests/ and temporary files for I/O. Run focused unittest checks and `python -m unittest discover -s tests` with the existing Python 3.14.4 environment. Fixture success never verifies genuine AI findings.

## Participant Actions

None required for this increment. Leave participant data, evidence and review decisions untouched.

## Definition of Done

Follow [AGENTS.md](../../AGENTS.md) completion rules, including current documentation and tracker evidence. Only a complete reviewed fixture can pass all final gates and rankings are reproducible.
