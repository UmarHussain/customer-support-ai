# AI workflow

## From complaints to decisions

For offline evaluation, follow the [replay instructions](../README.md#reproduce-the-outputs-offline). Only the participant obtains new AI evidence. The [ownership rules](SPEC.md#ownership-and-lifetime) separate the original CSVs, archived attempts and participant decisions from the working inputs and outputs that Python can replace.

1. **Prepare.** Python validates and joins the CSVs, preserves original wording and labels, then classifies each complaint from its text. Later resolution affects operational counts. Urgency reflects the impact at the time of contact.
2. **Compare.** Stage 1 receives only complaint IDs and original text. Python checks the saved response and compares category and priority for each pair of sources. Review every result against the original, including agreements, before selecting an attempt.
3. **Group.** Stage 2 receives the [working input](../ai/stage_2/current_input.json) with IDs, original text, Python predictions, resolution flags and aggregate counts. It sees no reference labels, Stage 1 conclusions or rankings. It proposes primary issues, recommendations and actions.
4. **Review and report.** Validate both attempts, check the meaning of each finding, then record exclusions and select drafts. Python applies the completed review before it ranks issues and formats the report.

### Consistency and limits

[Normalization](../customer_support/text_processing.py) makes differences in case, spacing and selected punctuation less likely to change a match. The [rules](../customer_support/classification.py) prefer phrases to single words and break ties in dictionary order. They keep competing matches. Priority uses the strongest active impact cue independently of category. Missing evidence gives `OTHER` for category or provisional `MODERATE` for priority. The latter counts toward MODERATE and is also flagged for review.

Fixed rules and ordering make saved runs repeatable under unchanged conditions. They can also repeat mistakes. The rules handle only specific negations and resolved phrases, and their vocabulary is limited. Python recognized an email change in C-120036 but missed the name change in C-120074. Both concern personal details. That explains the [ISS006 warning](VALIDATION.md#recurring-issues) and why a person checked the group.

### Before sharing either input

Inspect the exact prompt and every field of the [allowlisted export](../customer_support/ai_io.py), including the free text. Keep customer IDs, names, contact details, order IDs, amounts and resolution descriptions out of both stages. Never submit the joined CSV. Field selection cannot detect a secret typed into a complaint. Stop if sensitive content appears, correct the fictional sample during preparation, regenerate and reassess affected evidence before sharing.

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

On 2026-12-29, the participant inspected both files, submitted them together in a fresh ChatGPT Temporary Chat using GPT-6.3 Astra with High reasoning and saved the [entire reply](../ai/stage_2/v1/response.txt) unchanged. There were no retries. The participant initially created a [draft review](VALIDATION.md#stage-2-input-inspection) for Stage 1 `v2` and Stage 2 `v1`.

Run `python main.py report --validate-only` first. It needs only the exact `stage_1_version` and `stage_2_version` selections in `ai/review.json`. The [validator](../customer_support/ai_validation.py) flags repeated IDs within one issue and counts them once. Missing or overlapping assignments block validation. Stop if either stage fails.

After success, check every member against the [original wording](../data/complaints.csv), including singletons and groups with matching Python labels. Record warning decisions in the [audit](VALIDATION.md#stage-2-business-findings-audit). If membership fails, obtain replacement evidence and repeat validation and review for the new pair. Keep the original attempt intact.

Trace each action through its `recommendation_id` and the recommendation’s `issue_id` to every `supporting_complaint_ids` entry. For example, ACT005 leads through REC005 to ISS007. C-120037 refers to the wrong shipment's delivery update, while C-120056 disputes receipt. Checking shipment identity helps distinguish the two cases. Whether that check reduces repeat contacts would need separate evidence.

## Record review decisions

Follow the [review rules in §8](SPEC.md#8-validation-comparison-and-review). Give a reason for each exclusion. Use JSON `null` in `field` to reject a whole record. For example, an unsupported impact can be omitted while keeping the issue and its members. If membership is unsupported, reject the group and obtain fresh evidence. Select only drafts personally checked against the original complaints. Only the participant can mark the review complete.

Before selecting a reply, read the original request alongside the draft. Check the chronology, scope and urgency. Require an empathetic, practical next step. Reject invented policies, promises of compensation, fixed deadlines, claims of completed work and requests for credentials or financial details. Check ownership through a secure channel before any disclosure or sensitive change. For C-120109, all three priorities agreed, yet the returning device warranted escalation and the draft overstated how often it returned.

Set `review_completed` to true last. This accepts all unlisted findings. Exclusions leave raw comparisons intact. Rejecting an issue removes its linked recommendations and actions. Rejecting a recommendation removes its actions. Never use exclusions to reassign a complaint.

On 2026-12-29 the participant completed [the review](../ai/review.json) for Stage 1 `v2` and Stage 2 `v1`, accepting the remaining findings after 15 field exclusions. The [decision checks](VALIDATION.md#participant-review-and-reply-selection) explain why six replies were excluded and four were selected as unsent drafts.

## When to repeat the analysis

The [evidence loader](../customer_support/ai_io.py) compares each saved input with data rebuilt from the originals. Follow the [reuse rules](SPEC.md#reuse-and-invalidation) even when a command succeeds.

- A changed prompt or input needs fresh evidence for that stage. Changed complaint wording affects both stages. A changed resolution flag affects only Stage 2. A change to reference labels alone requires new comparisons and reconsideration of affected decisions.
- Keep every exact `prompt.md`, `input.json` and raw `response.txt` together under its own attempt ID, including failed attempts. Record failures and resolutions in [validation notes](VALIDATION.md). Never repair malformed JSON or overwrite an archive.
- Changing either selected ID requires a fresh incomplete review and renewed verification of the pair. Reset completion if the context behind a decision changes. Rerun `report --validate-only` before contextual review. IDs and matching inputs cannot prove what was pasted, detect every in-place edit or establish that someone read the evidence.

## From reviewed groups to the report

[Ranking](../customer_support/complaint_stats.py) requires exactly one accepted primary issue per complaint. Frequency counts distinct complaint IDs. Two or more establish recurrence in this sample. Criticality sorts by unresolved Python HIGH count, then total HIGH count, then frequency, all descending. Both rankings break ties by issue name and ID in ascending order. A singleton can be critical. These counts describe urgency in the sample and cannot establish causes.

Both `report` and `all` enforce the [final checks](SPEC.md#final-submission-checks). The sample needs at least 20 represented customers, multiple original categories and all three original priorities. Reporting also needs three critical issues, an accepted recommendation with an action, owner and timeframe for a recurring problem, and a selected supported draft. Treat expectations as inferences, impacts as possibilities and actions as proposals. Check the resulting report against the originals and exclusions before relying on it.

## Future staff assistant

Today [main.py](../main.py) binds the evidence directory to the [file reader](../customer_support/ai_provider.py) with `partial`. Its type, `Callable[[AIRequest], dict]`, describes a function that takes one request and returns a dictionary. Passing `provider` passes the function itself, like a Java method reference. Writing `provider(request)` calls it. The request carries the stage, evidence ID, prompt and input.

A future client could implement the same callable and propose a draft beside the complaint for an employee. Before any external request, restrict case access by role, redact identifiers from free text and have staff inspect the minimum necessary context. Protect saved attempts with access controls and retention limits. Keep validation outside the client and preserve each attempt for review.

Show the supporting text and warnings next to the draft. An employee would verify the facts, account permissions and available remedies, then edit, reject or approve the draft. Route uncertain or high-risk cases to a specialist. Leave sending to the employee. The current application has no live client or delivery channel.
