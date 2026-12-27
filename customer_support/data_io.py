import csv
from pathlib import Path

from .models import Complaint, Customer
from .validation import parse_complaint, parse_customer


def read_rows(path: Path) -> list[dict[str, str]]:
    with path.open(encoding="utf-8", newline="") as source:
        rows = list(csv.DictReader(source, strict=True))
    if not rows:
        raise ValueError(f"{path.name} has no records")
    return rows


def load_records(data_dir: Path) -> list[tuple[Customer, Complaint]]:
    customers: dict[str, Customer] = {}
    for row in read_rows(data_dir / "customers.csv"):
        customer = parse_customer(row)
        customers[customer.customer_id] = customer

    complaints = [
        parse_complaint(row) for row in read_rows(data_dir / "complaints.csv")
    ]
    complaints.sort(key=lambda complaint: complaint.complaint_id)
    return [(customers[item.customer_id], item) for item in complaints]
