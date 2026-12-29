# AI workflow

## Independent baseline

Stage 1 asks for an independent interpretation, supporting quotations, likely customer expectations and draft replies. The [v1 prompt](../ai/stage_1/v1/prompt.md) gives business definitions and the output format. It withholds original labels, Python rules and predictions.

1. Run `python main.py prepare`. Compare every ID and text in the [input snapshot](../ai/stage_1/v1/input.json) with [the original complaints](../data/complaints.csv) and check that the snapshot matches the [working input](../ai/stage_1/current_input.json). Inspect the prompt and free text for sensitive details. If found, stop, correct the fictional source and regenerate before sharing.
2. In a fresh conversation without project context, send only the exact prompt and input together. Record the tool, visible model settings, date and attempt ID.
3. Save the entire reply as UTF-8 `response.txt` alongside the prompt and snapshot. Preserve even malformed output, including fences or prose. Never overwrite an attempt. Use a new directory such as `v1_retry_1` for an identical retry and a new version for any instruction change.

Python controls which fields it exports. A model can still omit IDs, misquote text or infer an unsupported outcome. Automated checks precede human review against the originals. Keep all replies unsent.

On 2026-12-28 the participant inspected both files and used a fresh ChatGPT conversation with GPT-6.3 Astra and Medium reasoning for the independent baseline (`v1`). The participant saved the [complete response](../ai/stage_1/v1/response.txt) unchanged. No retries were reported.

## Check the baseline

Run `python main.py compare --stage1 v1` before reviewing the content. If structural validation fails, record the failure and wait for a valid replacement. For each ID, read the [original wording](../data/complaints.csv) and assess the active request and impact at the time. Check both labels and excerpts, the summary, the inferred expectation and the draft reply, even on full agreement. Separate differences in judgment from unsupported claims. Check whether the reply offers a practical next step without assuming a policy, promising an outcome or requesting sensitive information. Preserve the [version-specific findings](VALIDATION.md) before another comparison replaces the exports.

The participant reviewed all 32 v1 results individually. All 64 excerpts matched literally, yet one summary inferred a fulfillment error without knowing the size ordered. Of 13 flagged drafts, 11 omitted an ownership check. The main refinement target is to make sensitive actions conditional on verification and avoid promising unconfirmed services. The [audit](VALIDATION.md) also records differences in urgency judgments. No instructions or rules changed during evaluation.

## Stage 1 prompt refinement

The participant chose one additional paragraph in the [v2 prompt](../ai/stage_1/v2/prompt.md). It asks drafts to explain secure ownership checks before disclosure or sensitive changes, avoid collecting private details in the reply and leave unconfirmed services or priority handling conditional. The test is whether replies address those risks while still offering a useful next step. The prompt gives no example answers, previous results or record-specific hints.

The [v2 input](../ai/stage_1/v2/input.json) repeats the same complaints in the same order. The labels, definitions, eight output fields, reference data and Python rules stay fixed. This lets us check the same cases again. Unlike replaying a saved Python test fixture, a fresh model run can vary even with identical instructions. Differences between runs alone cannot establish what caused them.

On 2026-12-29 the participant inspected both files, submitted them together once in a fresh, unpersonalized ChatGPT Temporary Chat and saved the [full v2 response](../ai/stage_1/v2/response.txt) unchanged. GPT-6.3 Astra with Medium reasoning matched the baseline settings. The [capture checks](VALIDATION.md) leave both versions available for review.

## Stage 1 evidence selection

On 2026-12-29 the participant agreed with the [findings for all 32 complaints](VALIDATION.md#independent-review-of-all-32-v2-results) and selected **`v2`**. It addresses all 11 previously missed ownership checks and replaces three offers of priority handling with checks on available options. These safety improvements outweigh the weaker priority excerpt in C-120037 and the disputed labels in C-120090 and C-120109. Six drafts still warrant revision.

Python and AI agreed on one fewer category and one more priority. The extra priority match came from a device that reappeared after removal. All three sources now say MODERATE, although a failed security control warrants escalation. One run per prompt and differences in how the reviews were conducted limit what we can attribute to the new paragraph.

Run `python main.py compare --stage1 v2` to reproduce the selected comparison. Both attempts remain intact. The participant decided which replies to include during the paired review.

## Stage 2 business analysis

On 2026-12-29, Codex prepared the [v1 prompt](../ai/stage_2/v1/prompt.md) and [input snapshot](../ai/stage_2/v1/input.json) from the selected comparison. The purpose is to identify recurring support problems, infer expectations and possible impacts, and propose linked improvements. Python counts rule-based predictions. Several complaints can share a category while describing different problems, so the prompt asks for one primary issue per complaint and allows singletons.

On 2026-12-29, the participant inspected both files, submitted them together in a fresh ChatGPT Temporary Chat using GPT-6.3 Astra with High reasoning and saved the [entire reply](../ai/stage_2/v1/response.txt) unchanged. There were no retries. The participant created the [incomplete review](../ai/review.json) for Stage 1 `v2` and Stage 2 `v1`. Preserve failed attempts under their own IDs and start a fresh incomplete review whenever either selection changes.

Run `python main.py report --validate-only` first. Stop if either stage fails. After success, check every member against the [original wording](../data/complaints.csv), including singletons and groups with matching Python labels. Record warning decisions in the [audit](VALIDATION.md#stage-2-business-findings-audit). If membership fails, obtain replacement evidence and repeat validation and review for the new pair. Keep the original attempt intact.

Trace each action through its `recommendation_id` and the recommendation’s `issue_id` to every `supporting_complaint_ids` entry. For example, ACT005 leads through REC005 to ISS007. C-120037 refers to the wrong shipment's delivery update, while C-120056 disputes receipt. Checking shipment identity helps distinguish the two cases. Whether that check reduces repeat contacts would need separate evidence.

## Record review decisions

Follow the [review rules in §8](SPEC.md#8-validation-comparison-and-review). Give a reason for each exclusion. Use JSON `null` in `field` to reject a whole record. For example, an unsupported impact can be omitted while keeping the issue and its members. If membership is unsupported, reject the group and obtain fresh evidence. Select only drafts personally checked against the original complaints. Only the participant can mark the review complete.

If either attempt or the context behind a decision changes, reset completion and repeat the relevant checks. Matching IDs and input snapshots cannot detect every in-place edit to a prompt, response or review, or prove that a person checked the content. Preserve each attempt unchanged.

On 2026-12-29 the participant completed [the review](../ai/review.json) for Stage 1 `v2` and Stage 2 `v1`, accepting the remaining findings after 15 field exclusions. The [decision checks](VALIDATION.md#participant-review-and-reply-selection) explain why six replies were excluded and four were selected as unsent drafts.
