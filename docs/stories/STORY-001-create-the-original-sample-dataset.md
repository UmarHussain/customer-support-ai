# STORY-001 - Create the original sample dataset

## Objective

Author at least 20 customer records with the five assessed details across the join, diverse categories and all priorities.

## User Story

As a participant,
I want to work from varied fictional complaints
So that I can demonstrate different support outcomes without exposing real people.

## Classification

- HITL · Part 1 · 40 minutes including verification and notes
- COMPLETED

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

- [x] 29 customers link to 32 complaints across all seven categories, 27 customers once, one twice and one three times.
- [x] Check unique keys, matching references, valid optional pairs and no real identifiers in text.
- [x] Include paraphrased recurring issues, ambiguity, conflicting cues, noise, varied ratings, channels and both resolution states.

## Testing and Verification

Manually tally links and original labels, inspect every row against §3 and record coverage and any imbalance. Keep invalid examples in tests only.

Record only observed results. Run applicable focused checks and regression discovery where available.

### Draft audit

2026-12-27 — Read-only Python 3.14.4 CSV checks and text inspection. Both headers match. All 20 customers have unique IDs, example.com emails and non-dialable phone placeholders. All 87 complaints reference existing customers, but only three customers appear (29 each). Lines 3 and 4 share a complaint ID. Remove contact details from complaint text on lines 8 and 14 and order IDs on lines 3 and 19.

For counting only, ignored the repeated category on lines 2–4 (13 fields instead of 12). All 87 dates use the wrong format. 62 categories are outside the allowed set, 37 priorities say MEDIUM and 17 channels say Wattsapp. HIGH appears 35 times and LOW 15. All five ratings occur. The 42 resolved rows have descriptions. All 45 unresolved rows need empty descriptions. Twelve rows use literal placeholders for absent order pairs. Recurring concerns and mixed cues appear, but capitalization and spacing show little variation. Recheck the participant's selected sample against all criteria.

### Working sample

2026-12-27 — The participant's latest 87-row draft already had unique IDs. Preserved a byte-for-byte local copy in `original/complaints-87-draft.csv`. It contains identifiers and must stay outside submission. With editing requested, Codex selected 25 existing complaints, redistributed fictional customer links, standardized PAYMENTS to PAYMENT, RETURNS to RETURN_REFUND, MEDIUM to MODERATE and Wattsapp to CHAT, and corrected dates, columns and optional fields. Removed an order ID from C-120025 and an email address from C-120036. No new complaints or severity judgements were supplied.

Python 3.14.4 read-back checks passed for field counts, IDs, links, allowed labels, dates, ratings, channels, resolution fields and order pairs. Fifteen customers occur once and five twice. PAYMENT 8, DELIVERY 8, ACCOUNT 5, RETURN_REFUND 4. HIGH 8, MODERATE 10, LOW 7. CHAT 13, EMAIL 7, PHONE 5. All five ratings appear. Twelve resolved and 13 unresolved. No obvious contact or order identifiers found in selected text. Product and service labels are absent. Participant to review selection, links, privacy, independent labels, impact and natural text variation before completion.

### Expanded sample

2026-12-27 — Restored C-120098, C-120104 and C-120109 from the participant's draft. Kept the first 25 rows byte-for-byte intact. Python 3.14.4 checks confirmed 28 unique complaints across 20 customers. C41763 has three complaints, six customers have two and 13 have one. All links, field counts, label values, dates, ratings and optional pairs passed. DELIVERY 9, PAYMENT 8, ACCOUNT 7, RETURN_REFUND 4. HIGH 9, MODERATE 11, LOW 8. Thirteen resolved and 15 unresolved. Participant review of assignments, privacy, labels and variety remains open.

### Customer distribution and text variation

2026-12-27 — Added casing, internal spacing and punctuation variations to eight complaints. Verified that the words and their order were unchanged. Reassigned five existing complaints to Customer 21 through Customer 25 using the participant's alias pattern. Python 3.14.4 checks found 23 customers with one complaint, one with two and one with three. Reserved Customer 26 through Customer 29 for four participant-authored draft complaints pending their reference categories.

### Category coverage

2026-12-27 — Restored four participant-authored complaints for Customer 26 through Customer 29. At the participant's request, Codex assigned provisional categories to C-120043 and C-120079 (PRODUCT_DEFECT), C-120062 (CUSTOMER_SERVICE) and C-120047 (OTHER). These four labels are AI-assisted and await participant evaluation. The original draft priorities were retained with MEDIUM standardized to MODERATE.

Python 3.14.4 read-back checks passed for 29 customers, 32 unique complaints, links, field formats and optional pairs. The previous rows were unchanged. Counts were DELIVERY 9, PAYMENT 8, ACCOUNT 7, RETURN_REFUND 4, PRODUCT_DEFECT 2, CUSTOMER_SERVICE 1 and OTHER 1. HIGH 10, MODERATE 13, LOW 9. Fourteen resolved and 18 unresolved. Two categories have only one example each.

### Resolution review after participant edits

The saved sample now has 19 unresolved and 13 resolved rows. C-120036 violates the optional resolution rule. C-120049 has a delivery update for a payment-card request. C-120035 describes an instruction and needs confirmation of the outcome. Original edits preserved for participant correction. A direct CSV check of the [separate synthetic examples](../../tests/fixtures/resolution_noise/README.md) found the two expected field-rule violations. The other two examples require contextual review.

At the participant's request, Codex appended fictional follow-up details to C-120037, C-120090, C-120109 and C-120043. These AI-assisted additions need participant review for wording and impact. CSV read-back confirmed only those four text fields changed. C-120036 remains the only resolution field violation.

The participant identified C-120025 as a deliberate priority error. The recorded label is LOW and the participant's intended priority is HIGH. Restored the original complaint wording without the added reversal or receipt scenario. Treat the recorded label as a known data quality issue during review.

2026-12-27 — Cleared only the resolution description on C-120036, retaining its unresolved status. Python 3.14.4 read-back confirmed every other field was unchanged. All 19 unresolved rows had empty descriptions and all 13 resolved rows had descriptions. The participant requested that all remaining noise be preserved.

### Pre-commit verification

Python 3.14.4 CSV checks confirmed the headers, customer links, 32 unique complaint IDs, field formats, paired order details and resolution fields. No exact customer field values appeared in complaint or resolution text. This check cannot establish privacy. Both expected resolution rule violations were detected in the isolated fixtures. Test discovery found zero automated tests. The participant requested that personal review remain pending.

## Final review

2026-12-27 — The participant confirmed completion of the personal check after the edits above. [Validation notes](../VALIDATION.md) record the final checks and limitations. Recurring billing and delivery complaints include competing cues, inconsistent case, spacing and punctuation. The sample covers all five ratings, three channels and both resolution states.

## Participant Actions

Personally write both CSVs, inspect privacy and explain why the sample represents different impacts.

## Definition of Done

Follow [AGENTS.md](../../AGENTS.md) completion rules, including current documentation and tracker evidence. Both originals are independently authored and the sample audit is recorded.
