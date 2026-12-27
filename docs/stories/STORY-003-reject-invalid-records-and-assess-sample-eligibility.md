# STORY-003 - Reject invalid records and assess sample eligibility

## Objective

Convert and validate both files, reject structural failures and collect independent row problems.

## User Story

As a support employee,
I want to see actionable input errors before analysis
So that I can correct bad records without losing valid outputs.

## Classification

- AFK · Part 1 · 35 minutes including verification and notes
- COMPLETED · [Verification](../VALIDATION.md)

## Assessment References

[Assessment](../ASSESSMENT.md) Part 1 items 3, 4, 11, Dataset Creation. Follow Important Instructions 1–5.

### Specification References

[Approved specification](../SPEC.md) §2, §3. Apply §§1 and 10 throughout.

## Dependencies

- [STORY-002](./STORY-002-load-join-and-display-customer-complaints.md)

## Scope

- **Mandatory assessment behavior** — Convert numerical fields and handle invalid records and exceptions.
- **Approved technical detail** — Separate structural validity from submission eligibility using original labels and represented customers.
- **Time-saving option** — Use simple error strings. 007 still needs errors and separate eligibility reasons. Keep approved behavior unless a change is explicitly authorized.

## Out of Scope

Prediction quality and enforcement of final report gates in 020.

## Technical Requirements

Apply all §3 field rules, case and whitespace conventions, uniqueness, joins and paired optional fields. Preserve raw wording. Catch specific exceptions and skip checks dependent on failed conversions.

## Expected Inputs and Outputs

Both CSVs → typed records or file, row or ID, field and reason diagnostics plus eligibility findings.

## Learning Objectives

Compare Decimal from strings with BigDecimal, date with LocalDate and Python exceptions with Java catches. Explain why bool("false") misleads and why AI needs valid inputs.

## Acceptance Criteria

- [x] Ratings 1 and 5, zero amounts, mixed-case false and leap dates convert correctly. Reject 0/6, nonfinite or negative amounts, bad dates and nonliteral Booleans.
- [x] Collect blank, duplicate, orphan, invalid label/contact/channel and inconsistent optional-field errors together. Block downstream work.
- [x] Unreadable, malformed, empty, header-only, missing-column and invalid UTF-8 files stop processing.
- [x] 19 represented customers warn, 20 can qualify. Missing priorities or a single category warn independently. Flag imbalance for inspection without invented cutoffs.

## Testing and Verification

Use temporary files and subtests for each field, multiple simultaneous errors and an unrepresented customer. Check nonzero structural failure and successful small-sample preparation with warning.

Use isolated synthetic fixtures in tests/ and temporary files for I/O. Run focused unittest checks and `python -m unittest discover -s tests` with the existing Python 3.14.4 environment. Fixture success never verifies genuine AI findings.

## Participant Actions

None required for this increment. Leave participant data, evidence and review decisions untouched.

## Definition of Done

Follow [AGENTS.md](../../AGENTS.md) completion rules, including current documentation and tracker evidence. Invalid rows cannot reach analysis and eligibility can be reused by every command.
