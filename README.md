# Customer Support and Issue Management

This offline Python application classifies 32 complaints from 29 fictional customers, compares the results with saved AI analyses and uses reviewed findings to prepare a management report. It never contacts an AI service or sends a reply.

Start with the [management report](outputs/management_report.md). Four of the 19 unresolved complaints have a Python HIGH rating. Two concern duplicate billing and two concern disputed or unfamiliar charges. The [submission checks and inventory](docs/VALIDATION.md#final-submission) show how to trace these counts and reproduce the report using the [reviewed pair](ai/review.json), Stage 1 `v2` and Stage 2 `v1`.

## Run locally

Tested with Python 3.14.4 and the standard library only. From the project root in Windows PowerShell, create the environment once with `py -3.14 -m venv .venv` if it is missing. Activate it and check the saved evidence before writing anything.

```powershell
.\.venv\Scripts\Activate.ps1
python --version
python main.py --help
python main.py report --validate-only
python -m unittest discover -s tests
```

Expect 32/32 complaints at each stage and a mixed-category warning for ISS006. The [business findings audit](docs/VALIDATION.md#stage-2-business-findings-audit) explains why the two requests belong together. Validation alone skips participant decisions and final readiness checks.

## Reproduce the outputs offline

Use a working copy with [main.py](main.py), the [Python package](customer_support/), both [original CSVs](data/) and the [saved attempts and review](ai/). No previous exports or new AI submissions are needed. To rebuild the complete set from the reviewed pair, run

```powershell
python main.py all
```

For a step-by-step replay, run the individual commands below in order in a second copy. Each command reads the originals independently. Compare the five CSVs, Markdown report and two working inputs byte for byte across both copies and after repeating `all`. Keep the code, data, evidence and decisions unchanged.

| Command | What to inspect |
|---|---|
| `python main.py prepare` | Displays each complaint, rule matches and statistics. Writes the [joined originals](outputs/original_customer_complaints.csv), [processed records](outputs/processed_complaints.csv) and [Stage 1 input](ai/stage_1/current_input.json). |
| `python main.py compare --stage1 v2` | Checks the selected Stage 1 snapshot and response. Writes [all labels and warnings](outputs/classification_comparison.csv), [disagreements](outputs/discrepancies.csv), [six agreement rates](outputs/agreement_summary.csv) and the [Stage 2 input](ai/stage_2/current_input.json). |
| `python main.py report` | Applies the completed review, checks eligibility and ranks issues. Writes only the [management report](outputs/management_report.md). |

To inspect the baseline, run `python main.py compare --stage1 v1`. Both versions write the same paths. Preserve each version’s findings before switching and rerun the v2 comparison to restore the selected results. See the [command contract](docs/SPEC.md#command-contract) and [output definitions](docs/SPEC.md#9-outputs-and-submission).

Stop on a nonzero exit. Source or prerequisite failures leave prior files intact. For stale evidence, follow the [replacement rules](docs/AI_WORKFLOW.md#when-to-repeat-the-analysis). A write failure can leave a partially refreshed set. Check the listed files, correct the write problem and rerun the command before using them.

## How to interpret the results

- [Validation](customer_support/validation.py) converts ratings, dates, resolution flags and amounts to `int`, `date`, `bool` and `Decimal`. Sets detect duplicate IDs. A dictionary joins [customers](data/customers.csv) to [complaints](data/complaints.csv) by `customer_id`. The sorted list of paired [dataclasses](customer_support/models.py) keeps repeat complaints separate. Read the CSVs as UTF-8 and keep IDs and phone placeholders as text.
- [Python rules](customer_support/classification.py) and Stage 1 AI independently classify the complaint text. Original labels are fallible references. [Statistics](customer_support/complaint_stats.py) count complaints using Python predictions. [Comparisons](customer_support/comparison.py) retain all three sources, even when the participant excludes a finding from management use.
- The [AI workflow](docs/AI_WORKFLOW.md) explains the prompt experiment, privacy checks and ranking. The [participant excluded 15 fields and selected four unsent drafts](docs/VALIDATION.md#participant-decisions). Literal matches and unanimous labels can still miss a security concern. This small sample cannot establish causes or predict performance on other customers.
