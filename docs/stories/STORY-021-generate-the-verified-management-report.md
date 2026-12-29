# STORY-021 - Generate the verified management report

## Objective

Present totals, category and priority distributions, frequent and critical issues, improvements, action plan and selected drafts.

## User Story

As a manager,
I want to read a concise management report
So that I can decide which issues and responses need attention.

## Classification

- AFK · Part 3 · 35 minutes including verification and notes
- COMPLETED

## Assessment References

[Assessment](../ASSESSMENT.md) Part 3 items 8–17, submission 5. Follow Important Instructions 1–5.

### Specification References

[Approved specification](../SPEC.md) §2, §5, §8, §9. Apply §§1 and 10 throughout.

## Dependencies

- [STORY-020](./STORY-020-rank-verified-issues-and-enforce-reporting-prerequisites.md)

## Scope

- **Mandatory assessment behavior** — Generate the management report with statistics and proposals.
- **Approved technical detail** — Generate five §9 Markdown sections with sample limits, provisional counts and verification status.
- **Time-saving option** — Use concise lists. 022 requires the same complete report content. Keep approved behavior unless a change is explicitly authorized.

## Out of Scope

Detailed classifier evaluation, writing other exports or sending replies.

## Technical Requirements

Format prepared results only. Limit excerpts, omit identifying and order details, distinguish proposed owners and timeframes from commitments and exclude unsupported narratives.

## Expected Inputs and Outputs

`python main.py report` → `outputs/management_report.md` only, from original files and reviewed selections.

## Learning Objectives

Separate Python presentation from calculation and label AI inferences and draft replies responsibly.

## Acceptance Criteria

- [x] Check all five sections, baseline numbers, three supported rankings, recurrence, accepted expectations and potential impacts.
- [x] Recommendations connect to actions with owners, timeframes and outcomes. Only selected supported drafts appear.
- [x] Excluded claims and private fields are absent. Failed gates preserve an existing report and other artifacts.

## Testing and Verification

[Observed results](../VALIDATION.md#management-report) cover synthetic report generation and the genuine incomplete-review stop.

Run temporary reviewed fixtures without generated inputs. Assert key values and headings, zero and unavailable formatting, unsafe excluded content absence and nonzero failures without whole-document snapshots.

Use isolated synthetic fixtures in tests/ and temporary files for I/O. Run focused unittest checks and `python -m unittest discover -s tests` with the existing Python 3.14.4 environment. Fixture success never verifies genuine AI findings.

## Participant Actions

None required for this increment. Leave participant data, evidence and review decisions untouched.

## Definition of Done

Follow [AGENTS.md](../../AGENTS.md) completion rules, including current documentation and tracker evidence. A successful report refreshes only the permitted Markdown file and conveys limitations.
