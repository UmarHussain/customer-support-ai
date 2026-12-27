# STORY-008 - Load and validate saved Stage 1 AI evidence

## Objective

Obtain saved Stage 1 results and validate coverage, labels and supporting quotations.

## User Story

As an analyst,
I want to replay a named independent AI attempt
So that I can detect stale or unusable evidence before comparison.

## Classification

- AFK · Part 3 · 35 minutes including verification and notes
- NOT_STARTED

## Assessment References

[Assessment](../ASSESSMENT.md) Part 3 items 5–6, Part 2 AI requirements 4–5, submission 3. Follow Important Instructions 1–5.

### Specification References

[Approved specification](../SPEC.md) §2, §6, §7, §8. Apply §§1 and 10 throughout.

## Dependencies

- [STORY-007](./STORY-007-complete-the-preparation-command-and-dataset-exports.md)

## Scope

- **Mandatory assessment behavior** — Check AI analysis against original complaints.
- **Approved technical detail** — Pass the §6 callable from `main.py` and check exact attempt identity and snapshots outside it.
- **Time-saving option** — Use one file-reading function. 009 and 015 need the same request and failure behavior. Keep approved behavior unless a change is explicitly authorized.

## Out of Scope

Agreement calculations, repairs, automatic retries or a live client.

## Technical Requirements

Read complete UTF-8 text, parse only a JSON object and report parse locations. Rebuild ordered input for native equality and compare any supplied prompt exactly. Never choose latest implicitly.

## Expected Inputs and Outputs

Explicit stage_1 ID → `ai/stage_1/<id>/prompt.md`, `input.json` and `response.txt` → checked results and per-ID warnings.

## Learning Objectives

Explain `Callable[[AIRequest], dict]` as one request returning a dictionary. Compare passing a function versus invoking it with Java method references and a replaceable functional interface.

## Acceptance Criteria

- [ ] A named retry loads independently. Missing files, changed text or prompt mismatch block. Excluded metadata alone need not invalidate input.
- [ ] Reject fences, prose, malformed or non-object JSON, bad types, missing fields, blank mandatory content, invalid labels and missing, duplicate or unknown IDs.
- [ ] Empty and unmatched quotations produce the four §8 warning codes by field, even for agreement. Matching excerpts remain verbatim.

## Testing and Verification

Use callable fixtures for validation and temporary files for parsing, prompt comparison and snapshot drift. Check raw bytes remain unchanged on failure.

Use isolated synthetic fixtures in tests/ and temporary files for I/O. Run focused unittest checks and `python -m unittest discover -s tests` with the existing Python 3.14.4 environment. Fixture success never verifies genuine AI findings.

## Participant Actions

None required for this increment. Leave participant data, evidence and review decisions untouched.

## Definition of Done

Follow [AGENTS.md](../../AGENTS.md) completion rules, including current documentation and tracker evidence. Validated results and warnings are usable without claiming factual correctness.
