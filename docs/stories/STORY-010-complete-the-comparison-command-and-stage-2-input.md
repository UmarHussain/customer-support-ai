# STORY-010 - Complete the comparison command and Stage 2 input

## Objective

Show six metrics and export comparison evidence and allowlisted business context.

## User Story

As an analyst,
I want to export a reproducible attempt comparison
So that I can inspect disagreement and prepare business analysis.

## Classification

- AFK · Part 3 · 25 minutes including verification and notes
- NOT_STARTED

## Assessment References

[Assessment](../ASSESSMENT.md) Part 3 items 4–7, Part 2 AI requirements 3, 6. Follow Important Instructions 1–5.

### Specification References

[Approved specification](../SPEC.md) §2, §6, §7, §8, §9. Apply §§1 and 10 throughout.

## Dependencies

- [STORY-009](./STORY-009-compare-original-python-and-ai-classifications.md)

## Scope

- **Mandatory assessment behavior** — Identify discrepancies and provide relevant AI context.
- **Approved technical detail** — Finish compare with explicit selection, exact three CSV contracts and the Stage 2 allowlist.
- **Time-saving option** — Reuse 007 formatting and protection. 012 and 015 require all four artifacts. Keep approved behavior unless a change is explicitly authorized.

## Out of Scope

Manual evaluations, AI submission and issue rankings.

## Technical Requirements

Rebuild both sources. Apply §9 ordering, quotation fidelity and ID-only references. Stage 2 uses only §7 statistics and source/Python complaint fields.

## Expected Inputs and Outputs

`python main.py compare --stage1 v1` → `outputs/classification_comparison.csv`, `outputs/discrepancies.csv`, `outputs/agreement_summary.csv` and `ai/stage_2/current_input.json`.

## Learning Objectives

Distinguish serialization from calculation and avoid leaking independent AI results into another stage.

## Acceptance Criteria

- [ ] Check 10/18/5 headers, six rows in prescribed pair/dimension order, two decimals and percent signs only on console. No disagreements gives a header-only discrepancy file.
- [ ] Warnings survive agreement. No names or order fields appear. Stage 2 counts reconcile, include zeros and use Boolean status.
- [ ] Switching valid attempts leaves Stage 2 input identical. Missing ID or stale attempt fails without replacement. Ineligible valid data warns.

## Testing and Verification

Run explicit version and retry fixtures without prior outputs. Compare JSON key sets, types, CSV rows and console metrics. Exercise failure and protected writes.

Use isolated synthetic fixtures in tests/ and temporary files for I/O. Run focused unittest checks and `python -m unittest discover -s tests` with the existing Python 3.14.4 environment. Fixture success never verifies genuine AI findings.

## Participant Actions

None required for this increment. Leave participant data, evidence and review decisions untouched.

## Definition of Done

Follow [AGENTS.md](../../AGENTS.md) completion rules, including current documentation and tracker evidence. Four artifacts reproduce from named evidence and originals alone.
