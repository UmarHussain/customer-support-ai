import re
from datetime import date
from decimal import Decimal, InvalidOperation

from .models import Complaint, Customer

CATEGORIES = (
    "PAYMENT", "DELIVERY", "PRODUCT_DEFECT", "CUSTOMER_SERVICE",
    "ACCOUNT", "RETURN_REFUND", "OTHER",
)
PRIORITIES = ("HIGH", "MODERATE", "LOW")
CHANNELS = ("EMAIL", "PHONE", "CHAT", "SOCIAL_MEDIA")
OPTIONAL = ("order_id", "order_amount", "resolution_description")


def check_fields(
    row: dict[str, str], key: str, seen: set[str], errors: list[str]
) -> dict[str, str]:
    values = {name: value.strip() for name, value in row.items()}
    for name, value in values.items():
        if not value and name not in OPTIONAL:
            errors.append(f"{name}: required")

    identifier = values[key]
    if identifier:
        if identifier in seen:
            errors.append(f"{key}: duplicate ID")
        seen.add(identifier)
    return values


def parse_customer(
    row: dict[str, str], seen: set[str], errors: list[str]
) -> Customer | None:
    values = check_fields(row, "customer_id", seen, errors)
    email = values["customer_email"]
    phone = values["customer_phone"]
    if email and not re.fullmatch(
        r"[^@\s]+@example\.(com|org|net)", email.lower()
    ):
        errors.append(
            "customer_email: use example.com, example.org or example.net"
        )
    if phone and not re.fullmatch(r"000[0-9]+|000-000-[0-9]{4}", phone):
        errors.append("customer_phone: use a placeholder like 000-000-0001")
    if errors:
        return None
    return Customer(
        values["customer_id"], values["customer_name"], email, phone
    )


def parse_rating(text: str, errors: list[str]) -> int | None:
    if not text:
        return None
    try:
        rating = int(text)
    except ValueError:
        errors.append("customer_rating: expected an integer")
        return None
    if not 1 <= rating <= 5:
        errors.append("customer_rating: must be between 1 and 5")
        return None
    return rating


def parse_date(text: str, errors: list[str]) -> date | None:
    if not text:
        return None
    try:
        day = date.fromisoformat(text)
        if day.isoformat() == text:
            return day
    except ValueError:
        pass
    errors.append("complaint_date: expected a valid YYYY-MM-DD date")
    return None


def parse_amount(text: str, errors: list[str]) -> Decimal | None:
    if not text:
        return None
    try:
        amount = Decimal(text)
    except InvalidOperation:
        errors.append("order_amount: expected a decimal number")
        return None
    if not amount.is_finite() or amount < 0:
        errors.append("order_amount: must be finite and non-negative")
        return None
    return amount


def parse_complaint(
    row: dict[str, str], seen: set[str], customer_ids: set[str],
    errors: list[str],
) -> Complaint | None:
    values = check_fields(row, "complaint_id", seen, errors)
    customer_id = values["customer_id"]
    if customer_id and customer_id not in customer_ids:
        errors.append("customer_id: no matching customer")

    for name, choices in (
        ("original_category", CATEGORIES),
        ("original_priority", PRIORITIES),
        ("channel", CHANNELS),
    ):
        value = values[name].upper()
        values[name] = value
        if value and value not in choices:
            errors.append(f"{name}: expected one of {', '.join(choices)}")

    rating = parse_rating(values["customer_rating"], errors)
    day = parse_date(values["complaint_date"], errors)
    amount = parse_amount(values["order_amount"], errors)
    if bool(values["order_id"]) != bool(values["order_amount"]):
        errors.append("order_id and order_amount: supply both or neither")

    resolved = values["is_resolved"].lower()
    description = values["resolution_description"]
    if resolved and resolved not in ("true", "false"):
        errors.append("is_resolved: expected true or false")
    elif resolved == "true" and not description:
        errors.append("resolution_description: required when resolved")
    elif resolved == "false" and description:
        errors.append("resolution_description: leave blank when unresolved")

    if errors or rating is None or day is None:
        return None
    return Complaint(
        complaint_id=values["complaint_id"],
        customer_id=customer_id,
        complaint_text=row["complaint_text"],
        original_category=values["original_category"],
        original_priority=values["original_priority"],
        customer_rating=rating,
        channel=values["channel"],
        complaint_date=day,
        is_resolved=resolved == "true",
        order_id=values["order_id"] or None,
        order_amount=amount,
        resolution_description=description or None,
    )


def validate_records(
    customer_rows: list[dict[str, str]], complaint_rows: list[dict[str, str]]
) -> list[tuple[Customer, Complaint]]:
    problems = []
    customers = {}
    customer_ids = set()
    for number, row in enumerate(customer_rows, start=2):
        errors = []
        customer = parse_customer(row, customer_ids, errors)
        if customer:
            customers[customer.customer_id] = customer
        for error in errors:
            problems.append(f"customers.csv row {number}: {error}")

    complaints = []
    complaint_ids = set()
    for number, row in enumerate(complaint_rows, start=2):
        errors = []
        item = parse_complaint(row, complaint_ids, customer_ids, errors)
        if item:
            complaints.append(item)
        for error in errors:
            problems.append(f"complaints.csv row {number}: {error}")

    if problems:
        raise ValueError("\n".join(problems))
    complaints.sort(key=lambda complaint: complaint.complaint_id)
    return [(customers[item.customer_id], item) for item in complaints]


def assess_sample(
    records: list[tuple[Customer, Complaint]],
) -> tuple[list[str], str]:
    return assess_complaints([complaint for _, complaint in records])


def assess_complaints(complaints: list[Complaint]) -> tuple[list[str], str]:
    """Return submission gaps separately from the participant's mix review."""
    represented = set()
    categories = set()
    counts = dict.fromkeys(PRIORITIES, 0)
    for complaint in complaints:
        represented.add(complaint.customer_id)
        categories.add(complaint.original_category)
        counts[complaint.original_priority] += 1

    reasons = []
    if len(represented) < 20:
        reasons.append(
            f"{len(represented)} customers with complaints, need 20"
        )
    missing = [label for label in PRIORITIES if counts[label] == 0]
    if missing:
        reasons.append(f"Missing original priorities: {', '.join(missing)}")
    if len(categories) < 2:
        reasons.append("Need at least two original categories")

    mix = ", ".join(f"{label} {count}" for label, count in counts.items())
    return reasons, f"Review original priorities for severe imbalance: {mix}"
