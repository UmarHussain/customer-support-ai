# STORY-024 - Complete evaluator documentation and reliability guidance

## Objective

Consolidate setup, Python processing, AI experiments, validation, limitations and a future employee assistant design.

## User Story

As an evaluator,
I want to follow the implementation and reliability evidence
So that I can understand and reproduce the participant’s solution.

## Classification

- AFK · Part 3 · 30 minutes including verification and notes
- COMPLETED · 2026-12-29 · [Evaluator checks](../VALIDATION.md#evaluator-checks) cover the documented commands, links and evidence. Genuine report and replay verification remain pending.

## Assessment References

[Assessment](../ASSESSMENT.md) Part 3 workflow 1–5, submission 4, 6, Important Instructions 2–5. Follow Important Instructions 1–5.

### Specification References

[Approved specification](../SPEC.md) §1, §2, §4, §6, §7, §8, §9, §10. Apply §§1 and 10 throughout.

## Dependencies

- [STORY-014](./STORY-014-evaluate-the-refinement-and-select-stage-1-evidence.md)
- [STORY-018](./STORY-018-verify-business-findings-against-original-complaints.md)
- [STORY-022](./STORY-022-reproduce-the-complete-system-offline.md)

## Scope

- **Mandatory assessment behavior** — Explain implementation, validation, risks and future staff assistance.
- **Approved technical detail** — Link exact command contracts, evidence ownership, review invalidation and offline replay instructions.
- **Time-saving option** — Use a short flow list and cross-links. 025 still needs all three documents and actual evidence. Keep approved behavior unless a change is explicitly authorized.

## Out of Scope

Inventing results, certifying understanding or implementing a future client.

## Technical Requirements

Explain consistency and variability, risk controls, manual inspection, evidence limits and employee review with stronger privacy and a replaceable callable. Keep experimental findings grounded in recorded observations.

## Expected Inputs and Outputs

Repository and recorded checks → `README.md`, `docs/AI_WORKFLOW.md` and `docs/VALIDATION.md`.

## Learning Objectives

Explain how a future Python callable client could propose AI drafts for staff review without changing the current offline implementation.

## Acceptance Criteria

- [x] README covers environment creation, activation, actually tested version, all commands, tests, implementation, limitations and working links.
- [x] Workflow covers processing through reporting, controlled refinement, accuracy checks, privacy, risks and staff assistance.
- [x] Validation traces attempts, failures, warnings, metrics, discrepancy reasons, regressions and contextual checks. Explicitly distinguish pending genuine replay from observed results.

## Testing and Verification

Resolve links, check command syntax against implemented help, trace claims to evidence and verify no unsupported compatibility or review claims. Preserve authored notes.

Use isolated synthetic fixtures in tests/ and temporary files for I/O. Run focused unittest checks and `python -m unittest discover -s tests` with the existing Python 3.14.4 environment. Fixture success never verifies genuine AI findings.

## Participant Actions

None required for this increment. Leave participant data, evidence and review decisions untouched.

## Definition of Done

Follow [AGENTS.md](../../AGENTS.md) completion rules, including current documentation and tracker evidence. An evaluator can follow the documented flow and locate evidence without relying on development notes.
