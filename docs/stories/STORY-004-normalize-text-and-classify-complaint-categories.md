# STORY-004 - Normalize text and classify complaint categories

## Objective

Clean text and classify each complaint from its wording alone.

## User Story

As a support analyst,
I want to see the main problem and competing evidence
So that I can understand a repeatable category decision.

## Classification

- AFK · Part 1 · 30 minutes including verification and notes
- COMPLETED · [Verification](../VALIDATION.md)

## Assessment References

[Assessment](../ASSESSMENT.md) Part 1 items 5, 6, 8, 10 and Part 3 item 2. Follow Important Instructions 1–5.

### Specification References

[Approved specification](../SPEC.md) §4. Apply §§1 and 10 throughout.

## Dependencies

- [STORY-002](./STORY-002-load-join-and-display-customer-complaints.md)

## Scope

- **Mandatory assessment behavior** — Clean text and classify categories in Python.
- **Approved technical detail** — Expose winning and competing matches with the approved precedence and targeted suppression.
- **Time-saving option** — Keep the phrase dictionary compact. 005 and 006 still require stable normalization and complete labels. Keep approved behavior unless a change is explicitly authorized.

## Out of Scope

Priority scoring, advanced NLP and tuning to AI answers.

## Technical Requirements

Lowercase and normalize punctuation and spacing idempotently while preserving numbers, apostrophes and negation. Prefer specific phrases over keywords, then §4 tie order.

## Expected Inputs and Outputs

Original wording → cleaned text, Python category and evidence available during prepare processing.

## Learning Objectives

Use ordered rules and string operations. Contrast deterministic matches with independent AI interpretation.

## Acceptance Criteria

- [x] Repeated cleaning gives identical results and leaves source wording intact.
- [x] Each specific category wins a representative case. Generic or unmatched text yields OTHER.
- [x] Phrase strength and equal-strength ties select the expected winner and retain competitors.
- [x] Negated duplicate charging is suppressed while active missing delivery survives a resolved payment mention.

## Testing and Verification

Use table-driven tests for all categories, word boundaries, noise, negation and ties. Vary metadata and reference labels without changing predictions.

Use isolated synthetic fixtures in tests/ and temporary files for I/O. Run focused unittest checks and `python -m unittest discover -s tests` with the existing Python 3.14.4 environment. Fixture success never verifies genuine AI findings.

## Participant Actions

None required for this increment. Leave participant data, evidence and review decisions untouched.

## Definition of Done

Follow [AGENTS.md](../../AGENTS.md) completion rules, including current documentation and tracker evidence. Every complaint yields one explainable category independent of labels.
