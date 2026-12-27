from datetime import date
from decimal import Decimal

from .models import Complaint, Customer


def parse_customer(row: dict[str, str]) -> Customer:
    return Customer(
        customer_id=row["customer_id"].strip(),
        customer_name=row["customer_name"].strip(),
        customer_email=row["customer_email"].strip(),
        customer_phone=row["customer_phone"].strip(),
    )


def parse_complaint(row: dict[str, str]) -> Complaint:
    resolved = row["is_resolved"].strip().lower()
    if resolved not in ("true", "false"):
        raise ValueError("is_resolved must be true or false")

    amount = row["order_amount"].strip()
    return Complaint(
        complaint_id=row["complaint_id"].strip(),
        customer_id=row["customer_id"].strip(),
        complaint_text=row["complaint_text"],
        original_category=row["original_category"].strip().upper(),
        original_priority=row["original_priority"].strip().upper(),
        customer_rating=int(row["customer_rating"]),
        channel=row["channel"].strip().upper(),
        complaint_date=date.fromisoformat(row["complaint_date"].strip()),
        is_resolved=resolved == "true",
        order_id=row["order_id"].strip() or None,
        order_amount=Decimal(amount) if amount else None,
        resolution_description=row["resolution_description"].strip() or None,
    )
