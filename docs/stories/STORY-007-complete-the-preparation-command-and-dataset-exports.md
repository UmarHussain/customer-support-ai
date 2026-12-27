# STORY-007 - Complete the preparation command and dataset exports

## Objective

Display all records and summaries and provide original and processed submission views.

## User Story

As a participant,
I want to prepare processed data and a safe analysis input
So that I can start independent AI analysis from validated sources.

## Classification

- AFK · Part 3 · 35 minutes including verification and notes
- COMPLETED · [Verification](../VALIDATION.md)

## Assessment References

[Assessment](../ASSESSMENT.md) Part 3 item 1, Part 1 items 2, 12, Part 2 AI requirements 3, 6, submission 2. Follow Important Instructions 1–5.

### Specification References

[Approved specification](../SPEC.md) §2, §3, §6, §7, §9. Apply §§1 and 10 throughout.

## Dependencies

- [STORY-003](./STORY-003-reject-invalid-records-and-assess-sample-eligibility.md)
- [STORY-006](./STORY-006-calculate-and-display-complaint-statistics.md)

## Scope

- **Mandatory assessment behavior** — Provide processed data and protect sensitive AI context.
- **Approved technical detail** — Finish prepare with protected CSV writes and an explicit Stage 1 allowlist.
- **Time-saving option** — Share a small write helper. 008 and 011 still require exact ordered JSON. Keep approved behavior unless a change is explicitly authorized.

## Out of Scope

Sending data, reading responses or approving free text.

## Technical Requirements

Build the original view before cleaning. Apply §9 DictWriter headers, missing values, formatting and evidence separators. Prepare all content before replacement and protect each old file until ready.

## Expected Inputs and Outputs

`python main.py prepare` → `outputs/original_customer_complaints.csv`, `outputs/processed_complaints.csv` and `ai/stage_1/current_input.json`.

## Learning Objectives

Use context managers like Java try-with-resources. Explain positive allowlisting for AI.

## Acceptance Criteria

- [x] Exact 13/20 headers and ID-ordered rows preserve wording and labels, exclude contacts and round-trip commas, quotes and newlines.
- [x] Working JSON contains only ordered complaint IDs and original texts in complaints. No predictions or identities appear as fields.
- [x] Small valid samples warn and succeed. Invalid sources preserve prior files. Write failures identify refreshed and unchanged files.

## Testing and Verification

Run prepare against temporary shuffled data, check UTF-8, booleans, dates, zero versus blank, decimal precision and pipe separators. Inject a write failure and compare source bytes.

Use isolated synthetic fixtures in tests/ and temporary files for I/O. Run focused unittest checks and `python -m unittest discover -s tests` with the existing Python 3.14.4 environment. Fixture success never verifies genuine AI findings.

## Participant Actions

None required for this increment. Leave participant data, evidence and review decisions untouched.

## Definition of Done

Follow [AGENTS.md](../../AGENTS.md) completion rules, including current documentation and tracker evidence. All three artifacts reproduce from sources alone and manual inspection remains required before sharing.
