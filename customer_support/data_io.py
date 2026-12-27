import csv
from dataclasses import fields
from pathlib import Path

from .models import Complaint, Customer
from .validation import validate_records


def read_rows(
    path: Path, model: type[Customer] | type[Complaint]
) -> list[dict[str, str]]:
    required = {field.name for field in fields(model)}
    try:
        with path.open(encoding="utf-8", newline="") as source:
            reader = csv.DictReader(source, strict=True)
            headers = reader.fieldnames
            if not headers:
                raise ValueError(f"{path.name}: missing header")
            missing = required.difference(headers)
            if missing:
                names = ", ".join(sorted(missing))
                raise ValueError(f"{path.name}: missing columns: {names}")
            if len(set(headers)) != len(headers) or "" in headers:
                raise ValueError(f"{path.name}: duplicate or empty header")

            rows = []
            for row in reader:
                if None in row or None in row.values():
                    raise ValueError(
                        f"{path.name} line {reader.line_num}: "
                        "wrong column count"
                    )
                rows.append({
                    key: row[key] for key in headers if key in required
                })
    except UnicodeDecodeError as error:
        raise ValueError(f"{path.name}: expected UTF-8") from error
    except csv.Error as error:
        raise ValueError(f"{path.name}: malformed CSV: {error}") from error
    except OSError as error:
        raise ValueError(f"{path.name}: cannot read file: {error}") from error

    if not rows:
        raise ValueError(f"{path.name}: no records")
    return rows


def load_records(data_dir: Path) -> list[tuple[Customer, Complaint]]:
    customers = read_rows(data_dir / "customers.csv", Customer)
    complaints = read_rows(data_dir / "complaints.csv", Complaint)
    return validate_records(customers, complaints)
