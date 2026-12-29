# Customer Support and Issue Management

The sample contains 29 fictional customers and 32 complaints across seven categories. Open [customers.csv](data/customers.csv) and [complaints.csv](data/complaints.csv) as UTF-8 CSV files. Match records by `customer_id`. Treat identifiers and phone placeholders as text to preserve leading zeros.

## Run locally

Tested with Python 3.14.4 using only the standard library. From the project root in Windows PowerShell, run `py -3.14 -m venv .venv` once if the environment is missing. Then run

```powershell
.\.venv\Scripts\Activate.ps1
python main.py --help
python main.py prepare
python -m unittest discover -s tests
```

`prepare` validates both CSVs before displaying one block per complaint in complaint ID order. Repeat contacts retain separate complaints. Names stay local. Phone numbers and email addresses are omitted from the display.

Each block shows the original wording, cleaned text, Python category and priority, supporting matches, and whether the priority needs review. The [classification rules](customer_support/classification.py) use complaint text alone. Category phrases outrank single words and dictionary order breaks ties. Unmatched category text receives `OTHER`. Priority takes the highest supported impact and keeps all severity matches. With no impact cue, it provisionally assigns `MODERATE` and marks review required. Only a small set of explicit negations and resolved issues is recognized.

File failures stop loading immediately. For invalid records, correct the listed fields and rerun the command. Invalid sources exit with code 1 and preserve prior exports. Valid samples still display with submission warnings for fewer than 20 distinct customers with complaints, missing original priorities or fewer than two original categories. Review the original priority counts for imbalance.

After the records, `prepare` displays [complaint statistics](customer_support/complaint_stats.py), including represented customers, mean rating, resolution rate, unresolved HIGH and provisional priorities, and category, priority and channel distributions. Percentages use all complaints as the denominator. Zero-count labels remain visible, and undefined measurements display as N/A.

`prepare` also refreshes three UTF-8 files in complaint ID order:

- [Original joined complaints](outputs/original_customer_complaints.csv) preserves original wording and reference labels with 13 columns.
- [Processed complaints](outputs/processed_complaints.csv) includes the original columns plus seven cleaning, prediction and evidence columns.
- [Stage 1 input](ai/stage_1/current_input.json) contains only complaint IDs and original texts. Inspect every complaint before sharing it with an AI tool.

Both CSV exports omit email addresses and phone numbers. All three files are prepared before replacement. If a write fails, the command exits with code 1 and lists refreshed and unchanged files. Correct the write issue and rerun `prepare`.

## Obtain an independent analysis

Follow the [manual AI workflow](docs/AI_WORKFLOW.md) to inspect each prompt and input, submit them in a fresh conversation and preserve the exact reply. The [v2 prompt](ai/stage_1/v2/prompt.md) adds guidance on ownership checks and conditional offers to the [baseline](ai/stage_1/v1/prompt.md). Both use identical complaint data. The application runs offline.

## Compare a saved Stage 1 attempt

The participant selected [v2](ai/stage_1/v2/response.txt) for its improved ownership checks and more cautious handling of urgent requests. The [revision audit](docs/VALIDATION.md#stage-1-revision-audit) covers all 32 complaints and flags six drafts.

Run `python main.py compare --stage1 v2` to reproduce those files. Use `v1` to replay the baseline. Each attempt directory contains the exact `prompt.md`, `input.json` and `response.txt`. Substitute the exact retry ID when applicable. The command rebuilds both sources and checks the snapshot, response structure, labels and ID coverage before refreshing files. Missing or stale evidence leaves prior files unchanged.

The [comparison](customer_support/comparison.py) displays six pairwise agreement percentages for category and priority. Under `outputs/`, inspect `classification_comparison.csv` for all labels and quotation warnings, `discrepancies.csv` for disagreements and evidence, and `agreement_summary.csv` for counts and percentages. Preserve each attempt’s metrics and observations before rerunning. Check agreements too. The sample contains intentional inconsistencies and agreement cannot establish accuracy.

Inspect `ai/stage_2/current_input.json` before sharing. It contains complaint IDs, original text, resolution flags, rule-based Python predictions and counts. Changing Stage 1 predictions alone leaves this input unchanged.

The [v1 benchmark](docs/VALIDATION.md#agreement-on-v1) preserves all six rates and 24 discrepancies. The v2 comparison has 23 discrepancies. Even with full label agreement, C-120109 raised a security concern and its draft overstated the number of times the device returned. See the [selection rationale](docs/AI_WORKFLOW.md#stage-1-evidence-selection) and [review criteria](docs/SPEC.md).

## Stage 2 business analysis

The [business analysis prompt](ai/stage_2/v1/prompt.md) asks for primary issues, inferred expectations, possible impacts and linked actions. Check the [snapshot](ai/stage_2/v1/input.json) against the working input and follow the [manual capture steps](docs/AI_WORKFLOW.md#stage-2-business-analysis). The [input checks](docs/VALIDATION.md#stage-2-input-inspection) reconcile the Python counts.

## Check Stage 2 findings

The [validator](customer_support/ai_validation.py) checks that every complaint belongs to one primary issue and traces actions through recommendations to those issues. It counts repeated references within a group once and flags them for review, along with mixed Python categories and empty proposal lists. A change in resolution status requires fresh Stage 2 evidence.

The [completed review](ai/review.json) pairs Stage 1 `v2` with the [Stage 2 v1 response](ai/stage_2/v1/response.txt). If either attempt changes, start a fresh incomplete review. The two selection keys alone are sufficient for `python main.py report --validate-only`. It rebuilds both inputs from the original CSVs, shows coverage and warnings, and leaves all files unchanged.

On exit code 1, stop and check the named source, selection or evidence file. Obtain fresh evidence for stale inputs. Exit code 0 means only that automated checks passed. The [business findings audit](docs/VALIDATION.md#stage-2-business-findings-audit) traces 32 complaints to six recurring issues and 19 individual issues. It explains the mixed categories in ISS006 and checks all six proposed actions.

## Apply review decisions

The participant [excluded 15 fields](docs/VALIDATION.md#participant-review-and-reply-selection), including all six flagged drafts, and selected four unsent replies for C-120032, C-120043, C-120056 and C-120061. All 25 groups and six proposed actions remain supported.

Only the participant edits [the review](ai/review.json). After checking both stages against the originals, record each excluded field or record with a reason and select distinct, supported draft IDs. Set `review_completed` to `true` last. This accepts all unlisted findings. See the [pair checks](docs/VALIDATION.md#participant-review-and-reply-selection).

The internal [`apply_review` function](customer_support/ai_validation.py) checks the completed review against both validated attempt IDs. It returns filtered findings and selected drafts separately from the original comparisons. Rejecting an issue also removes its linked recommendations and actions. The [review tests](docs/VALIDATION.md#review-decisions-and-exclusions) use synthetic decisions. The validation-only command still accepts drafts and skips this step.

After review, [issue rankings](customer_support/complaint_stats.py) require exactly one accepted group per complaint. Frequency counts distinct complaints. Criticality prioritizes unresolved Python HIGH cases, then all HIGH cases, then frequency. Both use name and ID to settle ties. The internal `require_reporting_ready` check also requires an eligible sample, three issues, an accepted recommendation with an action for a recurring issue, and a selected draft. See the [fixture results](docs/VALIDATION.md#issue-ranking-and-reporting-readiness).

## Generate the management report

After the participant completes the review and selects supported replies, run `python main.py report`. It rebuilds the baseline from both original CSVs, checks the selected evidence, applies exclusions and ranks verified issues. It refreshes only `outputs/management_report.md`. A failed prerequisite leaves prior files unchanged.

The [report formatter](customer_support/reporting.py) separates frequent concerns from urgent ones and links proposed actions to recommendations. Selected replies remain unsent drafts. [Report checks](docs/VALIDATION.md#management-report) used temporary synthetic evidence.

## Reproduce everything offline

After the same review checks pass, run `python main.py all`. It reads the originals and the saved attempts selected in `ai/review.json`. No previous exports, network access or new AI responses are needed. It prepares five CSVs, the management report and both stages’ `current_input.json` files in memory before writing.

Failed prerequisites leave every file unchanged. A write failure stops the run and lists refreshed and unchanged files. Fix the write problem and rerun `all` before using the set. [Offline replay checks](docs/VALIDATION.md#offline-replay) used a synthetic completed review. The management report and replay with the participant's decisions still need verification.
