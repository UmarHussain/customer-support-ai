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

Each block shows the original wording, cleaned text, Python category and supporting and competing matches. The [category rules](customer_support/classification.py) use complaint text alone. Phrases outrank single words and dictionary order breaks ties. Unmatched text receives `OTHER`. Only a small set of explicit negations and resolved issues is recognized.

File failures stop loading immediately. For invalid records, correct the listed fields and rerun the command. A failed run exits with code 1 and leaves files unchanged. Valid samples still display with submission warnings for fewer than 20 distinct customers with complaints, missing original priorities or fewer than two original categories. Review the original priority counts for imbalance.

The dataset includes intentional inconsistencies for review. Structural checks cannot establish label accuracy. Priority prediction, statistics, exports and AI analysis remain pending. See [validation notes](docs/VALIDATION.md) and the [technical specification](docs/SPEC.md).
