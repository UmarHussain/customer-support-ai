# STORY-009 - Compare original, Python and AI classifications

## Objective

Compute category and priority comparisons and agreement for each source pair.

## User Story

As an analyst,
I want to compare all three classification sources
So that I can locate disagreements without assuming a ground truth.

## Classification

- AFK · Part 3 · 25 minutes including verification and notes
- NOT_STARTED

## Assessment References

[Assessment](../ASSESSMENT.md) Part 3 items 6–7. Follow Important Instructions 1–5.

### Specification References

[Approved specification](../SPEC.md) §5, §8, §9. Apply §§1 and 10 throughout.

## Dependencies

- [STORY-008](./STORY-008-load-and-validate-saved-stage-1-ai-evidence.md)

## Scope

- **Mandatory assessment behavior** — Compare Python and AI classifications.
- **Approved technical detail** — Prepare discrepancy observations from evidence, competing rules, provisional flags and warnings.
- **Time-saving option** — Use one comparison routine for both dimensions. 010 still needs all outcomes and six metrics. Keep approved behavior unless a change is explicitly authorized.

## Out of Scope

CSV formatting, human explanations or majority voting.

## Technical Requirements

Apply §8 equality cases independently and preserve original, Python and AI values. One discrepancy per complaint with either dimension different.

## Expected Inputs and Outputs

Checked results and baseline by ID → comparisons, discrepancies and six numerator/denominator metrics.

## Learning Objectives

Use tuples for pairwise iteration and distinguish agreement from accuracy.

## Acceptance Criteria

- [ ] Each dimension supports ALL_AGREE, PYTHON_DIFFERS, AI_DIFFERS, ORIGINAL_DIFFERS and ALL_DIFFER.
- [ ] Two differing dimensions yield one discrepancy. Full agreement preserves warnings and yields no discrepancy.
- [ ] All six percentages use the complete denominator. Zero matches gives zero and empty comparison gives None.

## Testing and Verification

Hand-check fixtures covering every equality pattern, one-third agreement, shuffled results and changed reference labels. Confirm observations state facts only.

Use isolated synthetic fixtures in tests/ and temporary files for I/O. Run focused unittest checks and `python -m unittest discover -s tests` with the existing Python 3.14.4 environment. Fixture success never verifies genuine AI findings.

## Participant Actions

None required for this increment. Leave participant data, evidence and review decisions untouched.

## Definition of Done

Follow [AGENTS.md](../../AGENTS.md) completion rules, including current documentation and tracker evidence. The three datasets reconcile without mutating any labels.
