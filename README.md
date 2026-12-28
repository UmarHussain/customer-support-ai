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

The dataset includes intentional inconsistencies for review. Structural checks and limited phrase rules cannot establish label accuracy. Saved Stage 1 evidence can now be loaded by explicit attempt ID through the application functions. The loader checks the exact input snapshot, optional expected prompt, JSON structure, permitted labels and complete complaint coverage. Empty or unmatched supporting excerpts produce per-complaint warnings. The [comparison module](customer_support/comparison.py) joins validated results by complaint ID, retains all three labels and calculates six pairwise agreement percentages. Discrepancy rows preserve evidence and factual observations; agreeing rows retain warnings. Agreement alone cannot establish accuracy or factual correctness. The comparison command, exports and genuine AI analysis remain pending. See [validation notes](docs/VALIDATION.md) and the [technical specification](docs/SPEC.md).
