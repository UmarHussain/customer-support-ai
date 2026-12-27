# STORY-025 - Verify the final submission and explain the solution

## Objective

Reconcile genuine outputs, demonstrate the solution and inspect all six submission deliverables.

## User Story

As a participant,
I want to verify and explain the complete submission
So that I can demonstrate reproducibility and independent understanding.

## Classification

- HITL · Part 3 · 40 minutes including verification and notes
- NOT_STARTED

## Assessment References

[Assessment](../ASSESSMENT.md) Part 3 items 1–17, workflow 1–5, submission 1–6, Important Instructions 1–5. Follow Important Instructions 1–5.

### Specification References

[Approved specification](../SPEC.md) §1, §2, §3, §5, §6, §7, §8, §9, §10. Apply §§1 and 10 throughout.

## Dependencies

- [STORY-022](./STORY-022-reproduce-the-complete-system-offline.md)
- [STORY-023](./STORY-023-complete-participant-review-and-select-safe-replies.md)
- [STORY-024](./STORY-024-complete-evaluator-documentation-and-reliability-guidance.md)

## Scope

- **Mandatory assessment behavior** — Provide all deliverables and independently explain the solution.

- **Budget** — The backlog totals 12 hours 50 minutes against 10 hours allocated. Protect roughly two hours for tests and documentation within the allocation. Preserve genuine refinement and participant verification.
- **Approved technical detail** — Replay selected evidence in a clean offline copy and verify exclusions from the delivery inventory.
- **Time-saving option** — Use a short inventory and oral walkthrough. No downstream stories. Preserve every submission check. Keep approved behavior unless a change is explicitly authorized.

## Out of Scope

Remote submission, commits, new features and unsupported verification claims.

## Technical Requirements

Use existing Python 3.14.4 environment and record the actual version. Preserve experiment notes before refreshing comparisons. Review privacy of all deliverables and follow §9 and AGENTS.md exclusions.

## Expected Inputs and Outputs

Originals, code, prompts, snapshots, responses and decisions → six verified outputs, refreshed inputs, reconciled documentation and submission inventory in validation notes.

## Learning Objectives

Explain Python collections, conversion, rules, tests and callable replay alongside genuine AI refinement, discrepancies and human judgment.

## Acceptance Criteria

- [ ] Discovery and prepare, compare --stage1 with selected ID, report --validate-only, report and all succeed offline. Clean all replay matches individual results and preserves originals and evidence.
- [ ] Manually reconcile sample variety, totals, unresolved counts, rankings, action links and safe replies against originals. Stop on discrepancies or private content.
- [ ] Inventory source, both original CSVs and processed views, AI bundles and review, workflow, management report and implementation/validation explanation. Exclude environments, caches, Git, agent instructions, progress, exercises and history.
- [ ] Record actual checks and limitations and explain the submission independently without treating AI findings as verified by automation alone.

## Testing and Verification

Run python `main.py` with each listed invocation using genuine evidence. Compare repeated runs, inspect all artifacts and links and confirm synthetic fixtures never appear as assessment evidence.

Record only observed results. Run applicable focused checks and regression discovery where available.

## Participant Actions

Personally inspect the submission, reconcile the report, confirm applicable review and explain implementation choices, failures and risks.

## Definition of Done

Follow [AGENTS.md](../../AGENTS.md) completion rules, including current documentation and tracker evidence. All six deliverables are accounted for, verified and explainable with no unresolved submission blocker.
