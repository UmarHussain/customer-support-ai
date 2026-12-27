import argparse
import sys
from pathlib import Path

from customer_support.data_io import load_records
from customer_support.models import Complaint, Customer
from customer_support.validation import assess_sample


def display_record(customer: Customer, complaint: Complaint) -> None:
    print(f"Complaint ID: {complaint.complaint_id}")
    print(f"Customer: {customer.customer_id} - {customer.customer_name}")
    print(f"Original category: {complaint.original_category}")
    print(f"Original priority: {complaint.original_priority}")
    print(f"Complaint: {complaint.complaint_text}")
    print()


def main() -> int:
    parser = argparse.ArgumentParser(description="Customer support records")
    commands = parser.add_subparsers(required=True)
    commands.add_parser("prepare", help="Display complaints in complaint ID order")
    parser.parse_args()

    data_dir = Path(__file__).resolve().parent / "data"
    try:
        records = load_records(data_dir)
    except ValueError as error:
        print(
            f"Cannot load records:\n{error}\n"
            "Correct the source files and retry. No files changed.",
            file=sys.stderr,
        )
        return 1

    reasons, review = assess_sample(records)
    for reason in reasons:
        print(f"Submission warning: {reason}", file=sys.stderr)
    print(review, file=sys.stderr)
    for customer, complaint in records:
        display_record(customer, complaint)
    return 0


if __name__ == "__main__":
    sys.exit(main())
