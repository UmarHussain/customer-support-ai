# STORY-002 - Load, join and display customer complaints

## Objective

Load valid rows, organize customer information and display joined records through the initial prepare path.

## User Story

As a support employee,
I want to see each complaint alongside its customer
So that I can recognize repeat contacts without losing records.

## Classification

- AFK · Part 1 · 35 minutes including verification and notes
- COMPLETED · [Verification](../VALIDATION.md)

## Assessment References

[Assessment](../ASSESSMENT.md) Part 1 items 1–3, 8, 10, submission 1. Follow Important Instructions 1–5.

### Specification References

[Approved specification](../SPEC.md) §1, §2, §3. Apply §§1 and 10 throughout.

## Dependencies

None

## Scope

- **Mandatory assessment behavior** — Load, organize and display all customer records.
- **Approved technical detail** — Preserve `main.py` verbatim in `learning/python_basics.py` before replacement. Use argparse, project-relative pathlib paths and the approved package.
- **Time-saving option** — Use plain labeled lines. 003 and 004 only need typed records. Keep approved behavior unless a change is explicitly authorized.

## Out of Scope

Comprehensive validation in 003, predictions and final exports.

## Technical Requirements

Read both files with UTF-8 DictReader, explicitly convert valid values into dataclasses and index customers by ID. Keep the exercise outside imports.

## Expected Inputs and Outputs

Valid temporary source pair → `python main.py prepare` → readable ID-ordered records.

## Learning Objectives

Compare unittest.TestCase assertions and setup with JUnit. Explain why AI checks require correctly joined records.

Compare dataclasses and type hints with Java records and static types. Map dict, list and set to Map, List and Set. Keep identity out of later AI context.

## Acceptance Criteria

- [x] The exercise copy matches the previous file and importing application code runs no exercise.
- [x] Two complaints for one customer display twice with correct name, original text and labels, even from another working directory.
- [x] Leading phone zeros survive loading and an unknown CLI command exits nonzero.

## Testing and Verification

Capture console output for shuffled valid fixtures, inspect typed fields and verify CLI help and invalid invocation. Start README setup and activation guidance.

Use isolated synthetic fixtures in tests/ and temporary files for I/O. Run focused unittest checks and `python -m unittest discover -s tests` with the existing Python 3.14.4 environment. Fixture success never verifies genuine AI findings.

## Participant Actions

None required for this increment. Leave participant data, evidence and review decisions untouched.

## Definition of Done

Follow [AGENTS.md](../../AGENTS.md) completion rules, including current documentation and tracker evidence. The joined display works on fixtures without touching the placeholder.
