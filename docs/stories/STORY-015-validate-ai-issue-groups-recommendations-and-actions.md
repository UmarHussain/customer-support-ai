# STORY-015 - Validate AI issue groups, recommendations and actions

## Objective

Check group membership and trace every action through its recommendation and issue.

## User Story

As an analyst,
I want to trace AI proposals back to complaints
So that I can detect missing coverage and invalid business links.

## Classification

- AFK · Part 3 · 35 minutes including verification and notes
- COMPLETED

## Assessment References

[Assessment](../ASSESSMENT.md) Part 3 items 5, 8, 10, Part 2 tasks 4, 6–7. Follow Important Instructions 1–5.

### Specification References

[Approved specification](../SPEC.md) §6, §7, §8. Apply §§1 and 10 throughout.

## Dependencies

- [STORY-010](./STORY-010-complete-the-comparison-command-and-stage-2-input.md)

## Scope

- **Mandatory assessment behavior** — Check whether issues and actions relate to the source complaints.
- **Approved technical detail** — Reuse the provider with Stage 2 snapshot checks and warning diagnostics.
- **Time-saving option** — Use sets and dictionaries for links. 016 still needs complete coverage and warnings. Keep approved behavior unless a change is explicitly authorized.

## Out of Scope

Semantic acceptance, ranking and final readiness.

## Technical Requirements

Enforce §7 arrays, types, required content, labels and unambiguous entity IDs. Rebuild expected business context independently of Stage 1.

## Expected Inputs and Outputs

Selected `ai/stage_2/<id>/` bundle and rebuilt input → validated graph, coverage and warnings.

## Learning Objectives

Use Python sets for distinct IDs and dictionary lookups for referential integrity like Java maps. Structural links cannot prove AI meaning.

## Acceptance Criteria

- [x] Reject malformed fields, duplicate entities, dangling parents, empty supporting lists and unknown, missing or overlapping complaint assignments.
- [x] Repeated IDs within one issue warn and count once. Mixed categories warn. A singleton alone is valid.
- [x] Allow multiple children per parent. Diagnose empty recommendations or actions without granting submission readiness.
- [x] Changed resolution invalidates Stage 2 while leaving Stage 1 reusable.

## Testing and Verification

[Observed results](../VALIDATION.md#stage-2-structural-checks) cover synthetic links, warning counts, evidence preservation and the v2 comparison replay.

Use synthetic valid and broken graphs plus temporary snapshots. Verify repeated references preserve raw evidence and compare exact coverage totals.

Use isolated synthetic fixtures in tests/ and temporary files for I/O. Run focused unittest checks and `python -m unittest discover -s tests` with the existing Python 3.14.4 environment. Fixture success never verifies genuine AI findings.

## Participant Actions

None required for this increment. Leave participant data, evidence and review decisions untouched.

## Definition of Done

Follow [AGENTS.md](../../AGENTS.md) completion rules, including current documentation and tracker evidence. Every accepted structural link traces to known records and semantic warnings remain visible.
