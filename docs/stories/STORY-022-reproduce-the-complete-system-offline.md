# STORY-022 - Reproduce the complete system offline

## Objective

Integrate processing, comparisons, reviewed AI findings and reporting in one offline run.

## User Story

As an evaluator,
I want to reproduce the complete assessment offline
So that I can inspect consistent outputs from saved evidence.

## Classification

- AFK · Part 3 · 30 minutes including verification and notes
- COMPLETED

## Assessment References

[Assessment](../ASSESSMENT.md) Part 3 items 1–17, workflow 1–2. Follow Important Instructions 1–5.

### Specification References

[Approved specification](../SPEC.md) §1, §2, §6, §8, §9, §10. Apply §§1 and 10 throughout.

## Dependencies

- [STORY-021](./STORY-021-generate-the-verified-management-report.md)

## Scope

- **Mandatory assessment behavior** — Integrate Python processing and AI analysis consistently.
- **Approved technical detail** — Preflight all prerequisites before replacing any artifact and expose precise failure status.
- **Time-saving option** — Reuse command preparation routines. 024 and 025 still need complete deterministic replay. Keep approved behavior unless a change is explicitly authorized.

## Out of Scope

Live calls, prompts for input, automatic fallback or editing evidence.

## Technical Requirements

Rebuild from sources once, reuse statistics and selected attempts, check saved snapshots before working replacement and prepare all output content before writes. Protect each file until ready.

## Expected Inputs and Outputs

`python main.py all` → five §9 CSVs, management_report.md and both stage `current_input.json` files.

## Learning Objectives

Compare orchestration with a Java application service. Separate deterministic file replay from variable AI generation.

## Acceptance Criteria

- [x] An empty output area produces exactly six outputs and two inputs matching individual commands. Repeated runs are byte-stable.
- [x] Stale evidence, incomplete review or final shortfalls fail before any replacement, without partial fallback.
- [x] An injected write failure identifies refreshed and untouched files and preserves the failing old file. Originals, evidence, decisions and docs remain unchanged.

## Testing and Verification

[Observed results](../VALIDATION.md#offline-replay) cover synthetic replay, failure handling and the genuine incomplete-review stop.

Run temporary fixture integration from another directory with no network or prior exports. Seed old files, change stage context, simulate write errors and compare contents and exit codes.

Use isolated synthetic fixtures in tests/ and temporary files for I/O. Run focused unittest checks and `python -m unittest discover -s tests` with the existing Python 3.14.4 environment. Fixture success never verifies genuine AI findings.

## Participant Actions

None required for this increment. Leave participant data, evidence and review decisions untouched.

## Definition of Done

Follow [AGENTS.md](../../AGENTS.md) completion rules, including current documentation and tracker evidence. Offline fixture replay passes independently of the genuine submission audit.
