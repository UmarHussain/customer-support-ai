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

`prepare` currently reads valid CSVs and displays one block per complaint in complaint ID order. The loader looks up each customer by ID, so repeat contacts retain separate complaints. Names stay local. Phone numbers and email addresses are omitted from the display.

The dataset includes intentional inconsistencies for review. This increment does not perform comprehensive validation, classification, exports or AI analysis. See [validation notes](docs/VALIDATION.md) and the [technical specification](docs/SPEC.md).
