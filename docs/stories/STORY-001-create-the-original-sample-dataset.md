# STORY-001 - Create the original sample dataset

## Objective

Author at least 20 customer records with the five assessed details across the join, diverse categories and all priorities.

## User Story

As a participant,
I want to work from varied fictional complaints
So that I can demonstrate different support outcomes without exposing real people.

## Classification

- HITL · Part 1 · 40 minutes including verification and notes
- NOT_STARTED

## Assessment References

[Assessment](../ASSESSMENT.md) Part 1 Dataset Creation, submission 2. Follow Important Instructions 1–5.

### Specification References

[Approved specification](../SPEC.md) §3, §6. Apply §§1 and 10 throughout.

## Dependencies

None

## Scope

- **Mandatory assessment behavior** — Create 20 or more varied customer records with all assessed fields.
- **Approved technical detail** — Use the §3 two-file design and independently assign reference labels before predictions.
- **Time-saving option** — Skip balancing exact target frequencies. 011 still requires genuine variety and inspected text. Keep approved behavior unless a change is explicitly authorized.

## Out of Scope

Loading, predictions and deliberately invalid data.

## Technical Requirements

Use opaque padded IDs, example-domain email, non-dialable phones and fictional free text. Keep original wording. Never engineer disagreements.

## Expected Inputs and Outputs

Participant writes `data/customers.csv` and `data/complaints.csv` against §3.

## Learning Objectives

Relate Python dictionary keys to customer identity and distinguish reference labels from AI inputs.

## Acceptance Criteria

- [ ] 20 customers link to 25 complaints, 15 customers once and five twice.
- [ ] Check unique keys, matching references, valid optional pairs and no real identifiers in text.
- [ ] Include paraphrased recurring issues, ambiguity, conflicting cues, noise, varied ratings, channels and both resolution states.

## Testing and Verification

Manually tally links and original labels, inspect every row against §3 and record coverage and any imbalance. Keep invalid examples in tests only.

Record only observed results. Run applicable focused checks and regression discovery where available.

## Participant Actions

Personally write both CSVs, inspect privacy and explain why the sample represents different impacts.

## Definition of Done

Follow [AGENTS.md](../../AGENTS.md) completion rules, including current documentation and tracker evidence. Both originals are independently authored and the sample audit is recorded.
