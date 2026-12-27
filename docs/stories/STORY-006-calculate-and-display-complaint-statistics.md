# STORY-006 - Calculate and display complaint statistics

## Objective

Calculate and display complaint totals and distributions from Python predictions.

## User Story

As a manager,
I want to see reconciled complaint statistics
So that I can understand volume and unresolved urgency.

## Classification

- AFK · Part 1 · 25 minutes including verification and notes
- NOT_STARTED

## Assessment References

[Assessment](../ASSESSMENT.md) Part 1 items 9, 10, 12 and Part 3 items 4, 12–14. Follow Important Instructions 1–5.

### Specification References

[Approved specification](../SPEC.md) §5, §9. Apply §§1 and 10 throughout.

## Dependencies

- [STORY-005](./STORY-005-determine-complaint-urgency-and-review-requirements.md)

## Scope

- **Mandatory assessment behavior** — Count complaints by category and summarize processed records.
- **Approved technical detail** — Include represented customers, mean rating, resolution rate, channels, OTHER, provisional and unresolved HIGH counts.
- **Time-saving option** — Use simple loops and one summary structure. 007 and 010 still consume exact counts. Keep approved behavior unless a change is explicitly authorized.

## Out of Scope

Underlying issue rankings and AI-generated statistics.

## Technical Requirements

Compute each measure once per run using §5 denominators and ordering. Keep full precision until §9 presentation.

## Expected Inputs and Outputs

Processed complaints → reusable counts, rates and prepare console summary.

## Learning Objectives

Compare dictionary accumulation with Java collectors. Distinguish measured statistics from AI claims.

## Acceptance Criteria

- [ ] Repeated customers count once as customers and once per complaint in distributions.
- [ ] Totals reconcile, zero labels remain visible and provisional cases count within MODERATE.
- [ ] Empty input to calculations yields zero counts and undefined means/rates displayed as N/A. Genuine zero remains zero.
- [ ] Tied frequencies use name order and fixed priority/channel orders survive shuffled input.

## Testing and Verification

Hand-calculate a small fixture with mixed resolution, multiple complaints per customer and rounding. Check rates, mean, unresolved HIGH and empty helper results.

Use isolated synthetic fixtures in tests/ and temporary files for I/O. Run focused unittest checks and `python -m unittest discover -s tests` with the existing Python 3.14.4 environment. Fixture success never verifies genuine AI findings.

## Participant Actions

None required for this increment. Leave participant data, evidence and review decisions untouched.

## Definition of Done

Follow [AGENTS.md](../../AGENTS.md) completion rules, including current documentation and tracker evidence. Displayed and reusable statistics agree with independent fixture arithmetic.
