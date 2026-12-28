import csv
import io
from dataclasses import fields
from pathlib import Path
from tempfile import NamedTemporaryFile

from .models import CategoryResult, Complaint, Customer, PriorityResult
from .validation import validate_records


COMPARISON_FIELDS = (
    "complaint_id", "original_category", "python_category", "ai_category",
    "category_comparison", "original_priority", "python_priority",
    "ai_priority", "priority_comparison", "ai_validation_warnings",
)
DISCREPANCY_FIELDS = (
    "complaint_id", "complaint_text", "original_category", "python_category",
    "ai_category", "category_comparison", "original_priority",
    "python_priority", "ai_priority", "priority_comparison",
    "python_category_evidence", "python_competing_category_evidence",
    "python_priority_evidence", "priority_review_required",
    "ai_category_evidence", "ai_priority_evidence", "ai_validation_warnings",
    "observations",
)
AGREEMENT_FIELDS = (
    "comparison", "dimension", "matching_records", "total_records",
    "agreement_percentage",
)


def comparison_row(row: dict) -> dict:
    formatted = row.copy()
    for key, value in row.items():
        if isinstance(value, list):
            formatted[key] = " | ".join(value)
        elif isinstance(value, bool):
            formatted[key] = str(value).lower()
        elif key == "agreement_percentage" and value is not None:
            formatted[key] = f"{value:.2f}"
    return formatted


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


ORIGINAL_FIELDS = (
    "complaint_id", "customer_id", "customer_name", "complaint_text",
    "original_category", "original_priority", "customer_rating", "channel",
    "complaint_date", "is_resolved", "order_id", "order_amount",
    "resolution_description",
)
PROCESSED_FIELDS = ORIGINAL_FIELDS + (
    "cleaned_complaint_text", "python_category", "python_priority",
    "category_evidence", "competing_category_evidence", "priority_evidence",
    "priority_review_required",
)


def original_row(customer: Customer, complaint: Complaint) -> dict:
    return {
        "complaint_id": complaint.complaint_id,
        "customer_id": customer.customer_id,
        "customer_name": customer.customer_name,
        "complaint_text": complaint.complaint_text,
        "original_category": complaint.original_category,
        "original_priority": complaint.original_priority,
        "customer_rating": complaint.customer_rating,
        "channel": complaint.channel,
        "complaint_date": complaint.complaint_date.isoformat(),
        "is_resolved": str(complaint.is_resolved).lower(),
        "order_id": complaint.order_id,
        "order_amount": (
            None if complaint.order_amount is None
            else f"{complaint.order_amount:.2f}"
        ),
        "resolution_description": complaint.resolution_description,
    }


def processed_row(
    original: dict, category: CategoryResult, priority: PriorityResult,
) -> dict:
    return {
        **original,
        "cleaned_complaint_text": category.cleaned_complaint_text,
        "python_category": category.python_category,
        "python_priority": priority.python_priority,
        "category_evidence": " | ".join(category.category_evidence),
        "competing_category_evidence": " | ".join(
            category.competing_category_evidence
        ),
        "priority_evidence": " | ".join(priority.priority_evidence),
        "priority_review_required": str(
            priority.priority_review_required
        ).lower(),
    }


def csv_content(headers: tuple[str, ...], rows: list[dict]) -> str:
    with io.StringIO(newline="") as buffer:
        writer = csv.DictWriter(buffer, fieldnames=headers)
        writer.writeheader()
        writer.writerows(rows)
        return buffer.getvalue()


def replace_file(path: Path, content: str) -> None:
    """Write beside the destination, then replace only after closing the file."""
    path.parent.mkdir(parents=True, exist_ok=True)
    temporary = None
    try:
        with NamedTemporaryFile(
            mode="w", encoding="utf-8", newline="", dir=path.parent,
            delete=False,
        ) as handle:
            temporary = Path(handle.name)
            handle.write(content)
        temporary.replace(path)
    finally:
        if temporary is not None:
            temporary.unlink(missing_ok=True)
