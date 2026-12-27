# STORY-023 - Complete participant review and select safe replies

## Objective

Confirm contextual verification and select professional, empathetic, supported draft replies.

## User Story

As a participant,
I want to record decisions for the exact reviewed attempts
So that I can ensure management receives supported findings and safe drafts.

## Classification

- HITL · Part 3 · 25 minutes including verification and notes
- NOT_STARTED

## Assessment References

[Assessment](../ASSESSMENT.md) Part 3 items 5, 9–10, workflow 3–4, Important Instructions 3–4. Follow Important Instructions 1–5.

### Specification References

[Approved specification](../SPEC.md) §6, §8. Apply §§1 and 10 throughout.

## Dependencies

- [STORY-018](./STORY-018-verify-business-findings-against-original-complaints.md)
- [STORY-019](./STORY-019-enforce-review-decisions-and-exclusion-rules.md)

## Scope

- **Mandatory assessment behavior** — Check suggested replies for accuracy and safety.
- **Approved technical detail** — Personally complete the pair-specific decision file with explicit exclusions.
- **Time-saving option** — Use concise reasons. 025 still needs every affected entity and supported selection. Keep approved behavior unless a change is explicitly authorized.

## Out of Scope

Automated completion, sending replies and editing evidence.

## Technical Requirements

Revalidate before review, reconcile both stages’ prior checks including agreements and revisit changed context. Reject fabricated policies, compensation, deadlines, promises, completed actions and sensitive requests.

## Expected Inputs and Outputs

`ai/review.json` draft and contextual notes → participant-maintained decisions and `docs/VALIDATION.md` dispositions.

## Learning Objectives

Explain why Python can check schema and ID consistency but cannot certify actual human review.

## Acceptance Criteria

- [ ] The exact pair passes `python main.py report --validate-only` first. Any changed selection resets completion and requires renewed checks.
- [ ] Every rejection has a reason and appropriate field or whole-record scope. Unsupported groups require replacement, never reassignment.
- [ ] Selected IDs are distinct, allowed and individually safe. Leave completion false when evidence or review is incomplete.

## Testing and Verification

Cross-check all decisions with originals and warning notes. Use the 019 validator on the completed pair and check no excluded reply survives. Validation-only success alone is insufficient.

Record only observed results. Run applicable focused checks and regression discovery where available.

## Participant Actions

Only the participant edits `ai/review.json` and sets review_completed true after all applicable checks. Record the decision basis.

## Definition of Done

Follow [AGENTS.md](../../AGENTS.md) completion rules, including current documentation and tracker evidence. A personally verified pair has consistent exclusions and safe draft selections ready for final preflight.
