# AI Powered Customer Support and Issue Management System

**Approved technical specification** · Individual practical assessment · 10 hours · 100 marks

[ASSESSMENT.md](ASSESSMENT.md) governs requirements. The repository’s `AGENTS.md` governs development and is excluded from assessment delivery. This document records the agreed design. See [validation notes](VALIDATION.md) for observed results and limitations.

## 1. Purpose and boundaries

Help management identify common problems, prioritize urgent complaints and decide how to improve support. Python produces the statistical baseline. An AI tool independently interprets complaints, suggests customer replies and recommends improvements. The participant checks all AI findings against the original records before using them.

Target Python 3.14.x with the standard library only. Develop in the existing Python 3.14.4 virtual environment. Record the interpreter actually tested. Avoid patch pins, runtime version guards and empty dependency files. Keep core logic visible through small typed functions, explicit conversions, loops, conditionals and collections. Follow PEP 8. Separate calculations, file handling and presentation.

The assessment application runs offline with saved AI evidence. Obtaining new AI responses is a manual activity. Exclude live API calls, third-party packages, databases, web or interactive interfaces, advanced NLP, automated redaction, formal approval workflows, automatic sending of replies, HTML/PDF generation and production infrastructure.

## 2. Architecture and execution

Use a root-level `main.py` with `argparse` and one importable `customer_support/` package containing `__init__.py`. Resolve paths from the project location using `pathlib`.

| Module | Responsibility |
|---|---|
| `main.py` | Select command and provider, coordinate processing, display records and messages, return exit status |
| `models.py` | Customer and complaint dataclasses, shared request and result models where useful |
| `data_io.py` | Read source CSVs and write derived records |
| `validation.py` | Convert and validate customer data and relationships |
| `text_processing.py` | Normalize complaint text |
| `classification.py` | Category and priority rules and evidence |
| `complaint_stats.py` | Calculate summaries and rank verified underlying issues |
| `ai_io.py` | Prepare allowlisted inputs, read prompts and preserve evidence |
| `ai_provider.py` | Define the callable contract and obtain saved responses |
| `ai_validation.py` | Check AI structures, evidence, references, review decisions and coverage |
| `comparison.py` | Compare labels, compute agreement and record discrepancies |
| `reporting.py` | Format prepared results as Markdown |

### Command contract

Run `python main.py` with one of the following commands. Each reads both original CSVs, validates them and rebuilds required values in memory. Calculate each statistic once per run. No command needs previous generated files, a network connection or an automatic AI interaction.

| Invocation after the entry point | Additional prerequisites | Behavior and files refreshed |
|---|---|---|
| `prepare` | None | Join and display all records readably, normalize, classify and summarize. Write both dataset exports in §9 and Stage 1 working input. |
| `compare --stage1 v1` | Explicit Stage 1 evidence ID, including a retry ID if appropriate | Validate that attempt, compare all labels, display six agreement metrics, write the three comparison CSVs and Stage 2 working input. Repeat for each evaluated version. |
| `report --validate-only` | Both evidence IDs in a draft or completed `ai/review.json` and their saved evidence | Validate both stages before contextual review. Show errors, warnings and coverage. No completed review, final submission checks or file writes. Success means automated checks passed only. |
| `report` | Selected evidence, completed applicable review and final checks in §8 | Apply exclusions, calculate verified issue rankings and write only the management report. |
| `all` | Same as final `report` | Preflight all prerequisites, then reproduce all six outputs and both working inputs using the reviewed selection. Never pause for AI or fall back to partial execution. |

The participant inspects each working input, submits it with the prompt manually and saves the exact attempt (§6). Evaluate Stage 1 versions (§7), then obtain Stage 2 evidence. Although `compare` prepares Stage 2, its input uses only source data and Python results. **Issue rankings are calculated after Stage 2 review.** Enter the selected IDs in a draft review, run validation, check findings against the originals, complete the review and run the final command.

Use UTF-8, deterministic ordering and concise console messages. Exit zero on success and nonzero on failure. Identify the failed prerequisite, relevant file or record, corrective action and outputs left unchanged. Complete all prerequisite checks and prepare the requested outputs before replacing any previous valid file. Preserve prior files on validation failure. If a write fails, report exactly which files were refreshed and protect each old file until its replacement is ready.

## 3. Original data and validation

One customer can have many complaints. Use raw dictionaries from `csv.DictReader`, explicit conversion and validation, then dataclasses. Index customers by ID, collect complaints in a list and use sets for uniqueness and reference checks.

### Source schema

| File | Field | Python type | Contract |
|---|---|---|---|
| `data/customers.csv` | `customer_id` | `str` | Required, unique |
| | `customer_name` | `str` | Required, fictional |
| | `customer_email` | `str` | Required, basic format check, fictional example domain |
| | `customer_phone` | `str` | Required, fictional non-dialable placeholder, preserve leading zeros |
| `data/complaints.csv` | `complaint_id` | `str` | Required, unique |
| | `customer_id` | `str` | Required, existing customer |
| | `complaint_text` | `str` | Required, preserve original wording |
| | `original_category` | `str` | One allowed category |
| | `original_priority` | `str` | One allowed priority |
| | `customer_rating` | `int` | 1–5 inclusive |
| | `channel` | `str` | EMAIL, PHONE, CHAT or SOCIAL_MEDIA |
| | `complaint_date` | `date` | Valid calendar date in YYYY-MM-DD format |
| | `is_resolved` | `bool` | Only true or false, case-insensitive |
| | `order_id` | `str` or `None` | Present exactly when amount is present |
| | `order_amount` | `Decimal` or `None` | Finite, non-negative if present |
| | `resolution_description` | `str` or `None` | Present exactly when resolved |

All columns are required. Trim surrounding field whitespace for validation, reject blank required values, map empty optional values to `None` and standardize label and channel case. Convert amounts from strings. Parse Boolean values explicitly because a nonempty string such as `"false"` is truthy.

Stop immediately on critical file failures such as unreadable files, invalid encoding, missing headers or unparseable CSV structure. Collect all detectable record errors with file, row or ID, field and reason. Skip dependent checks when conversion failed. Block downstream work until the dataset passes. Handle specific file, CSV, numeric and date exceptions with useful messages. Never invent replacement values.

### Sample coverage

The expanded sample targets 29 fictional customers and 32 complaints covering all seven categories. Twenty-seven customers have one complaint each, one has two and one has three. The assessment minimum is 20 customer records. The following counts guided the initial 25 complaints. Additional complaints retain independently assigned labels.

| Flexible target | Distribution |
|---|---|
| Reference categories | PAYMENT 5, DELIVERY 5, PRODUCT_DEFECT 4, CUSTOMER_SERVICE 3, ACCOUNT 3, RETURN_REFUND 4, OTHER 1 |
| Reference priorities | HIGH 7, MODERATE 11, LOW 7 |

Include repeated problems phrased differently, ambiguous and vague complaints, conflicting cues, varying ratings and channels, noise in capitalization and spacing, optional order details, and resolved and unresolved problems. Keep invalid records in isolated tests. Do not engineer disagreements or tune labels to match results.

### Structural validity and submission eligibility

Reject empty or header-only sources, invalid rows, broken joins and an absence of usable complaints for every command. Use opaque, consistently zero-padded IDs such as `C001` and `CMP001`. Join by customer ID in memory. Export one original row per complaint **before** text cleaning or prediction, including customer ID, name, original category, original priority and original wording. Preserve both source files. The joined export is a submission view, never another source of truth.

The assessment requires at least 20 customer records, variety and a reasonable priority mix. For final submission, count distinct customers **with complaints**, require all three original priorities and more than one original category. Flag severe imbalance for participant review without inventing percentage cutoffs. Inspect the sample for meaningful variety. These checks use original labels independently of Python or AI predictions. Investigate missing predicted classes separately.

For structurally valid samples failing these submission checks, warn during `prepare`, `compare` and validation-only runs. Block final `report` and `all`. Exact sample counts and distributions above are design targets, never application limits.

## 4. Independent classification

Keep original labels as manual references. Python and Stage 1 AI each assign one category and one overall priority independently from complaint text. Neither receives reference labels, operational metadata, known resolutions or the other's predictions. Secondary concerns may appear in AI narrative analysis.

Preserve original text for display and verification. For Python, lowercase, replace selected punctuation with spaces and collapse whitespace. Preserve meaningful numbers, apostrophes and negations. Normalization must be idempotent. Supply the inspected original wording to AI.

Assess impact active **when the complaint was written**. Suppress only specific evidence contradicted by a small set of explicit negated or already-resolved phrases, for both category and priority. For example, “not been charged twice” contradicts a duplicate charge, while “not received my order” supports a delivery problem. A resolved payment problem must not suppress a separate active delivery concern. Never discard a whole complaint on finding “not” or “resolved”. For ambiguous language apply the normal rules, retain evidence and document limitations. Later resolution affects operational statistics only. HIGH corresponds to urgent.

### Category

Target the main unresolved request. Use a dictionary of problem-specific phrases and distinctive keywords. Match whole words or phrases where practical. Generic topic mentions alone are insufficient. Prefer specific phrases over individual keywords. Break equal-strength ties in this order.

1. `PAYMENT` — transaction failures, unauthorized or incorrect charges
2. `ACCOUNT` — access, credentials and account problems
3. `RETURN_REFUND` — returns or outstanding refunds
4. `PRODUCT_DEFECT` — damaged or malfunctioning products
5. `DELIVERY` — delays, missing shipments or tracking problems
6. `CUSTOMER_SERVICE` — support conduct and communication failures

Reserve `OTHER` for unmatched complaints. Retain the winning and competing evidence. Precedence approximates intent and may misread history or negation. Document these cases during comparison.

### Priority

Collect all matched impact evidence by severity. Use explicit conditionals to choose the highest supported current impact independently of category or emotional tone.

| Label | Meaning |
|---|---|
| `HIGH` | Serious financial loss, security or safety concern, or critical disruption |
| `MODERATE` | Active problem requiring resolution |
| `LOW` | Minor inconvenience, routine assistance or information request |

Several minor issues do not trigger automatic escalation. With insufficient evidence, return provisional `MODERATE`, empty evidence and `priority_review_required=True`. Count it in MODERATE and disclose the provisional subset separately. Preserve all three classification sources unchanged.

## 5. Statistics and ranking

### Python baseline

Use Python predictions for management distributions and severity. Count distinct represented customers, complaints, category, priority and channel totals, resolved and unresolved complaints, unresolved HIGH cases, provisional priorities and OTHER. Compute mean rating, resolution rate and distribution percentages over complaints. Count each complaint once per distribution. Reconcile totals and percentages subject to display rounding. Never hardcode results.

Include zero-count labels. Sort complaints and comparisons by ID, categories by descending frequency then name, priorities HIGH, MODERATE, LOW and channels EMAIL, PHONE, CHAT, SOCIAL_MEDIA. On empty collections return zero counts, empty rankings and `None` for undefined averages, rates or agreement. Distinguish a genuine zero from an unavailable measurement.

### Verified issue rankings

Keep category distributions separate from underlying issues. AI proposes primary groups in Stage 2. The participant checks the text of every member. Python uses distinct verified supporting IDs to look up Python priorities and source resolution status. Compute frequency, HIGH count and unresolved HIGH count per group. The verified group counts must sum to total complaints.

- **Frequency** sorts by descending distinct complaint count, then ascending issue name and issue ID. Report the most frequent problems. Recurrence requires at least two distinct complaints about the same problem.
- **Criticality** sorts by descending unresolved HIGH count, descending total HIGH count, descending frequency, then ascending issue name and issue ID. A single complaint can qualify. Take up to three for analysis and disclose any shortfall. Final submission requires three (§8).

Explain the observed problems with verified evidence. Limit conclusions to the sample. The ranking measures association with urgency and does not establish causes.

## 6. AI provider and evidence

### File provider

Use `AIProvider = Callable[[AIRequest], dict]`. The `AIRequest` dataclass carries `stage`, `evidence_id`, exact `prompt` and `input_data`. Pass one file-reading function from `main.py` as an ordinary argument. Read the full UTF-8 response as text and parse a JSON object in memory. Report parsing locations and reject non-object roots. Keep evidence matching, business validation, comparison and reporting outside the provider. No provider selector, factories, inheritance hierarchy, dependency injection framework or placeholder API client.

### Ownership and lifetime

| Location | Owner and replacement rule |
|---|---|
| `data/customers.csv`, `data/complaints.csv` | Participant-authored originals. Application reads only. |
| `ai/stage_1/current_input.json`, `ai/stage_2/current_input.json` | Python working exports. Regenerate only as specified in §2. |
| `ai/<stage>/<evidence_id>/` | Participant preserves `prompt.md`, `input.json` and `response.txt` together per attempt, including failures. Never overwrite. |
| `ai/review.json` | Participant maintains selections and decisions. Commands read only. |
| `outputs/` | Python may refresh only the six files in §9 after applicable checks. |
| Documentation | Maintain actual findings and progress deliberately. No command rewrites documentation. Change approved design only with authorization. |

Use `stage_1` or `stage_2` and explicit attempt IDs. Save the exact prompt, inspected input snapshot and complete raw response, including any invalid formatting. Request raw JSON. Reject prose, Markdown fences and malformed JSON without stripping, repairing or manually editing the response. Record genuine failures and resolutions in `docs/VALIDATION.md`. Obtain replacement evidence manually. An unchanged prompt and input retry uses a fresh ID such as `v1_retry_1`. Changed instructions, including formatting changes, start a new version such as `v2`. Never count a retry as prompt refinement or automatically select the latest attempt.

### Reuse and invalidation

Rebuild expected inputs ordered by complaint ID. Compare them with saved JSON using native Python equality before reuse or replacement of working copies. Compare any independently supplied prompt with the exact selected prompt text. A different prompt or changed stage input requires fresh evidence for that stage. Excluded fields alone need not invalidate a response. For example, a changed resolution status affects Stage 2 only. Recalculate comparisons after original label changes and revisit any affected reviews.

A review applies to the exact selected pair of attempts. Changing either selection requires a fresh incomplete review and renewed verification before reporting. Reject missing attempts, stale inputs, missing review or a mismatch with the reviewed selection. The participant must reset completion when changing selections or review-relevant context. Immutability is procedural. IDs and equality checks cannot prove what was pasted, detect every in-place edit to a saved prompt, response or review, or establish that a participant actually reviewed it. Offline replay depends on unchanged inputs, code, evidence and decisions. New AI generations can vary.

### Privacy and response safety

Use fictional data without embedded identifying information. Share only the relevant prompt and dedicated AI input. Construct AI exports from explicit allowlists and inspect every export, including free text, before sharing. If sensitive content appears, stop and correct the fictional sample during preparation, regenerate inputs and reassess affected evidence. From AI inputs exclude customer identities, contact details, order identifiers, amounts and resolution descriptions. Treat complaint text as customer data. Avoid sharing unnecessary information in outputs and messages. This controlled-data approach cannot reliably detect personal information in arbitrary free text.

AI replies are drafts. Check each against the complaint before use. Require professional, empathetic next steps. Reject invented policies, promises, compensation, fixed deadlines, claims of completed actions and requests for credentials or sensitive financial information.

## 7. AI input and output contracts

### Stage 1 — Independent analysis

Supply a JSON object with a `complaints` array containing only `complaint_id` and `complaint_text` per item. Give the shared business definitions and permitted labels without Python keyword rules. Send the complete dataset in one interaction per version unless actual size or reliability problems require smaller batches.

Require raw JSON with one result per ID in `complaints`. Each result contains eight string fields.

| Field | Required meaning |
|---|---|
| `complaint_id` | Unchanged source ID |
| `category` | One allowed category |
| `priority` | One allowed priority |
| `issue_summary` | Concise interpretation of the complaint |
| `category_evidence` | Short verbatim excerpt supporting category |
| `priority_evidence` | Short verbatim excerpt supporting impact |
| `customer_expectation` | Likely desired outcome |
| `suggested_response` | Proposed customer reply for review |

Both evidence keys are required. Allow an empty quotation when evidence is insufficient and flag it. All other fields must be nonempty.

### Refinement experiment

Evaluate at least two genuine Stage 1 prompt versions on identical ordered inputs in fresh conversations. Keep labels, definitions, schema, reference data and Python rules fixed. Use comparable tool and model conditions where possible. Start with a useful structured prompt. Refine general instructions based on observed weaknesses without giving expected answers, previous results or record-specific corrections. Refine Stage 2 only when observations warrant it.

Document method, tool, available model information, changed instructions and purpose in `docs/AI_WORKFLOW.md`. Before replacing comparison exports, record each attempt ID, date, coverage, agreement metrics, quotation warnings, discrepancy counts, unsupported claims, contextual checks and reply quality in `docs/VALIDATION.md`. Record regressions, improvements, unchanged outcomes and the reason for selection. Prefer factual support and safety over agreement alone. Do not assume v2 wins or attribute every difference to the prompt.

### Stage 2 — Business analysis

Send exactly `statistics` and `complaints`. Do not include rankings, original labels or Stage 1 interpretations. Identify Python predictions as rule-based.

- `statistics` contains integer `total_complaints`, `resolved_count`, `unresolved_count` and objects `category_counts`, `priority_counts` mapping all permitted labels to nonnegative integer counts. Reconcile each distribution with the total.
- `complaints` contains one object per ID with only string `complaint_id`, inspected original `complaint_text`, `python_category`, `python_priority` and Boolean `is_resolved`.

Request one raw JSON object with exactly these three required arrays. Each item is an object with the indicated required fields. All values are nonblank strings except `supporting_complaint_ids`, a nonempty array of source ID strings. Use unique, stable entity IDs within the attempt, distinguishable across arrays (for example `ISS001`, `REC001`, `ACT001`).

| Array | Fields and relationships |
|---|---|
| `issues` | `issue_id`, `issue`, permitted `category`, `description`, `supporting_complaint_ids`, `customer_expectation`, `potential_business_impact` |
| `recommendations` | `recommendation_id`, `issue_id` referencing one issue, `recommendation`, `rationale` |
| `action_plan` | `action_id`, `recommendation_id` referencing one recommendation, `action`, `proposed_owner`, `timeframe`, `expected_outcome` |

Cover every complaint in exactly one primary group, including singletons. Secondary concerns may be described without assigning another group. Each issue can support multiple recommendations and each recommendation multiple actions. Trace each proposal through its parent to the original complaints. Empty recommendation or action arrays can be diagnosed during validation but cannot pass final submission. Analyze issues before ranking. Separate observed patterns, inferred expectations, potential impacts and suggested actions. Do not invent causes, commitments or statistics.

## 8. Validation, comparison and review

### Automated checks before review

Block dependent processing on missing or stale evidence, malformed JSON, invalid shapes or types, missing fields, blank mandatory content, invalid labels, unknown references, duplicate entity IDs or missing or duplicate Stage 1 results. Check exact Stage 1 ID coverage and verify each nonempty quotation as a verbatim substring of that complaint. A match alone cannot establish factual correctness.

| Condition | Handling |
|---|---|
| Empty Stage 1 quotation | Warn with `CATEGORY_QUOTE_EMPTY` or `PRIORITY_QUOTE_EMPTY`. |
| Unmatched nonempty quotation | Warn with `CATEGORY_QUOTE_NOT_FOUND` or `PRIORITY_QUOTE_NOT_FOUND`. |
| Repeated supporting ID in the same issue | Warn and count once. Preserve raw evidence. |
| Missing primary assignment, unknown ID or one complaint assigned to multiple groups | Block. Obtain replacement evidence. |
| Mixed Python categories in one group | Warn and verify the semantic relationship manually. |
| One distinct ID | Valid individual issue. No recurrence warning. |

Show warnings even for agreeing labels. Surface Stage 2 warnings during validation and record their disposition in validation notes and applicable exclusions. Review disagreements without regenerating evidence simply to improve agreement.

### Classification comparison

For each complaint compare category and priority separately across original, Python and AI labels.

| Outcome | Condition |
|---|---|
| `ALL_AGREE` | All three equal |
| `PYTHON_DIFFERS` | Only original and AI agree |
| `AI_DIFFERS` | Only original and Python agree |
| `ORIGINAL_DIFFERS` | Only Python and AI agree |
| `ALL_DIFFER` | No pair agrees |

Calculate six agreement percentages across the complete compared records. For each dimension compare Python–AI, Python–original and AI–original using 100 × matching records / compared records. These measure agreement, not accuracy. Never select truth by majority vote.

Export disagreements with source text, all labels, comparison outcomes, Python matches, AI quotations and factual observations such as competing rules, unmatched evidence or provisional priority. Review every discrepancy and document plausible reasons, grouping recurring patterns when helpful. Preserve baseline results and disclose known limitations.

### Participant review and exclusions

Check every finding against original records, including agreements, summaries, evidence, expectations, replies, issue membership, impacts and proposals. Document unsupported or inconsistent claims and reasons. Summarize successful checks and detail exceptions. Preserve originals and raw comparisons. Exclude unsupported content from management use.

The participant creates `ai/review.json` with the following required keys. Start with completion false and empty lists. For validation only the evidence selections are needed.

| Key | Contract |
|---|---|
| `stage_1_version`, `stage_2_version` | Nonblank exact evidence IDs, including retry suffixes, scoped to each stage. These selections bind the review to its two attempts. |
| `review_completed` | Boolean. Set true only after checking all relevant findings and recording exclusions and reply selections for this pair. Only then are unlisted findings accepted. |
| `excluded_findings` | Array of objects with `stage` (`stage_1` or `stage_2`), `record_id` (complaint or Stage 2 entity ID), `field` (field name or JSON null for the entire result) and a nonblank string `reason`. |
| `selected_response_ids` | Array of distinct Stage 1 complaint ID strings for accepted suggested replies to include. |

Validate the full review before final use. Block invalid types, unknown stages, IDs or fields, conflicting selections and selected replies excluded directly or through their record. Exclude individual Stage 1 analytical fields without deleting comparison results. For Stage 2, omit rejected narrative fields such as an expectation or potential impact while keeping a verified group. Never use field exclusions to remove IDs, links or group membership. If an issue identity or membership is unsupported, reject the group. Rejecting a recommendation or action's essential proposal removes that item. Rejection of a whole issue excludes its recommendations and actions. Rejection of a recommendation excludes its actions. Do not cascade upward.

### Final submission checks

Both final `report` and `all` require a compliant sample, valid selected evidence and a completed applicable review. After exclusions require all of the following.

- Exactly one verified primary assignment per complaint. A rejected group requires replacement Stage 2 evidence and renewed verification. Do not silently reassign, drop complaints or rank a partial dataset.
- Three supported critical issues and genuine recurring concerns.
- Supported AI recommendations and a usable action plan with accepted actions linked to recurring problems.
- Selected, supported customer replies that pass contextual and safety review.

Explain any shortfall and stop without replacing valid deliverables. Never fill gaps with invented content. A validation-only success does not certify submission readiness.

## 9. Outputs and submission

### Six generated files under `outputs/`

Use the following ordered CSV headers. The processed export begins with the entire original header and appends the seven listed fields. Preserve original complaint wording and reference labels separately from predictions. Keep contact details in the customer source only. Comparison files use complaint IDs and exclude names and order information.

| File | Ordered fields |
|---|---|
| `original_customer_complaints.csv` (13) | `complaint_id`, `customer_id`, `customer_name`, `complaint_text`, `original_category`, `original_priority`, `customer_rating`, `channel`, `complaint_date`, `is_resolved`, `order_id`, `order_amount`, `resolution_description` |
| `processed_complaints.csv` (20) | Original 13 followed by `cleaned_complaint_text`, `python_category`, `python_priority`, `category_evidence`, `competing_category_evidence`, `priority_evidence`, `priority_review_required` |
| `classification_comparison.csv` (10) | `complaint_id`, `original_category`, `python_category`, `ai_category`, `category_comparison`, `original_priority`, `python_priority`, `ai_priority`, `priority_comparison`, `ai_validation_warnings` |
| `discrepancies.csv` (18) | `complaint_id`, `complaint_text`, `original_category`, `python_category`, `ai_category`, `category_comparison`, `original_priority`, `python_priority`, `ai_priority`, `priority_comparison`, `python_category_evidence`, `python_competing_category_evidence`, `python_priority_evidence`, `priority_review_required`, `ai_category_evidence`, `ai_priority_evidence`, `ai_validation_warnings`, `observations` |
| `agreement_summary.csv` (5) | `comparison`, `dimension`, `matching_records`, `total_records`, `agreement_percentage` |

Write one joined, processed and comparison row per complaint in the applicable files. Export one discrepancy row for any disagreement, with factual observations only. For agreement write six rows in pair order `PYTHON_AI`, `PYTHON_ORIGINAL`, `AI_ORIGINAL`, each with `CATEGORY` then `PRIORITY`.

Use UTF-8 and `csv.DictWriter` with explicit headers, including header-only results for no discrepancies. Quote commas, quotes and embedded newlines correctly. Keep lists internally and join multiple evidence values or warning codes with a space, pipe and space (` | `). Identify competing categories with their matches. Keep individual AI quotations verbatim.

Map absent scalars to `None` and absent evidence to empty collections. Export missing values as empty cells, display unavailable measurements as N/A and preserve zero. Use integer counts and individual ratings, YYYY-MM-DD dates and lowercase `true` or `false` in CSV. Format means, monetary amounts and percentages to two decimals for display only. Write percentages on the 0–100 scale with a percent sign only in human-readable output. Do not force rounded totals to 100%.

### `management_report.md`

1. **Customer support summary** — customers, total complaints, mean rating, resolution statistics and channels.
2. **Complaint analysis** — category and priority distributions, frequency, unresolved priorities and provisional counts.
3. **Critical and recurring issues** — three ranked issues, supporting counts, recurring concerns, expectations and potential impacts.
4. **Recommendations and action plan** — verified AI insights, proposed process improvements, actions, owners, timeframes and selected reviewed draft replies.
5. **Reliability and limitations** — sample scope, rule limitations, uncertainty, verification status and response risks.

Format prepared data only. Use aggregate information, opaque complaint IDs and only necessary inspected excerpts. Omit identities, contact and order details. Keep detailed classifier evaluation outside the management report.

### Assessment traceability

| Assessment reference | Design coverage |
|---|---|
| Part 1 dataset and items 1–5 | Sections 2–4 cover creation, joined display, collection types, conversion and cleaning |
| Part 1 items 6–12 | Sections 3–5 cover classification, loops, functions, counts, exceptions and summaries |
| Part 2 tasks 1–7 | Sections 5–7 cover individual interpretation, priorities, recurring concerns, expectations, replies and recommendations |
| Part 2 AI requirements 1–6 | Sections 6–8 cover structured prompts, refinement, context, verification, unsupported claims and privacy |
| Part 3 items 1–7 | Sections 2–8 cover integrated processing, classification, statistics, recommendations and comparison |
| Part 3 items 8–17 | Sections 5 and 7–9 cover rankings, selected replies, action plan and all report contents |
| Part 3 workflow and reliability 1–5 | Sections 2, 4, 6–8 and 10 cover flow, consistency, review, risks and assistant expansion |

| Submission requirement | Evidence location |
|---|---|
| 1. Python source | `main.py`, `customer_support/` |
| 2. Original and processed data | `data/`, `outputs/original_customer_complaints.csv`, `outputs/processed_complaints.csv` |
| 3. Prompts and corresponding results | `ai/` with exact prompts, inputs, raw attempts and review decisions |
| 4. Python and AI workflow | `docs/AI_WORKFLOW.md` with flow, refinements, privacy, risks and future staff assistant design |
| 5. Management report | `outputs/management_report.md` |
| 6. Implementation and validation explanation | `README.md` for setup, commands, design and artifact links, plus `docs/VALIDATION.md` for actual tests, comparisons, discrepancies and factual checks |

## 10. Verification, learning and constraints

Use standard-library `unittest` in `tests/`. Cover individual rules, conversion boundaries, ties, fallback evidence, reproducible ordering, empty denominators, all comparison outcomes and malformed AI data. Use temporary files for integration checks including joins, error collection, changed snapshots and protected outputs. Check report values and sections without matching every formatting detail. Keep controlled fixtures separate from genuine evidence.

Check exact export allowlists, free-text inspection, headers, formatting, warning visibility and ranking ties. Test missing, repeated and overlapping assignments, mixed categories, draft validation without writes, invalid reviews, cascading exclusions, incomplete reports and unchanged prior outputs. Use controlled callable fixtures for isolated tests and real files for parsing and snapshots.

Run focused tests and regression discovery after each story. Exercise applicable commands and verify offline replay using genuine saved evidence when available. Manually reconcile statistics, inspect the report and check AI findings. Report incomplete checks explicitly. No strict TDD or coverage target is required.

Keep future stories small and independently verifiable, typically 15–40 minutes. Record dependencies, scope, assessment references, learning objectives, acceptance criteria and verification instructions. Keep progress separate from this specification. Follow repository completion rules and stop after the requested story.

Explain collections, dataclasses, type hints, explicit conversion, exceptions, functions, tuple sorting and tests with Java comparisons where helpful. In particular, explain how `Callable[[AIRequest], dict]` describes one argument and a dictionary return, how a function reference differs from invocation, and how a future callable client can replace the file reader. A staff assistant could use that client to propose replies for employee review while retaining evidence checks and stronger privacy controls.

Respect the 10-hour budget across Part 1 (2.5 hours, 25 marks), Part 2 (2 hours, 20 marks) and Part 3 (5.5 hours, 55 marks). Reserve roughly two hours within those allocations for verification and documentation. Keep explanations accessible and prioritize assessed behavior if time becomes tight. Feasibility is unverified.

The participant must complete the work independently, understand and explain the submission, check all AI findings, disclose uncertainty and prefer training-level techniques. Follow all Important Instructions in the assessment.

The relational model, evidence versions, review JSON, CLI and automated exports are agreed design choices. Keep implementations small. Avoid extra modules without a distinct need, general validation frameworks and speculative infrastructure. Maintain a concise evaluator-facing README incrementally, including environment creation, activation, commands, tests, limitations, workflow and links. Exclude local environments, caches, Git metadata, development tracking, historical prompts and learning exercises from assessment delivery. Preserve the source datasets, inspected evidence and required outputs.
