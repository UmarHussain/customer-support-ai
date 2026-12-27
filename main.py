import argparse
import sys
from pathlib import Path

from customer_support.classification import classify_category, classify_priority
from customer_support.complaint_stats import ComplaintSummary, calculate_summary
from customer_support.data_io import load_records
from customer_support.models import (
    CategoryResult, Complaint, Customer, PriorityResult,
)
from customer_support.validation import assess_sample


def display_record(
    customer: Customer, complaint: Complaint, result: CategoryResult,
    priority: PriorityResult,
) -> None:
    print(f"Complaint ID: {complaint.complaint_id}")
    print(f"Customer: {customer.customer_id} - {customer.customer_name}")
    print(f"Original category: {complaint.original_category}")
    print(f"Original priority: {complaint.original_priority}")
    print(f"Complaint: {complaint.complaint_text}")
    print(f"Cleaned text: {result.cleaned_complaint_text}")
    print(f"Python category: {result.python_category}")
    print("Category evidence:", " | ".join(result.category_evidence) or "None")
    print("Competing evidence:",
          " | ".join(result.competing_category_evidence) or "None")
    print(f"Python priority: {priority.python_priority}")
    print("Priority evidence:", " | ".join(priority.priority_evidence) or "None")
    print(f"Priority review required: {priority.priority_review_required}")
    print()


def format_measure(value: float | None, suffix: str = "") -> str:
    return "N/A" if value is None else f"{value:.2f}{suffix}"


def display_distribution(
    title: str, counts: dict[str, int], percentages: dict[str, float | None]
) -> None:
    print(title)
    for label, count in counts.items():
        print(f"  {label}: {count} ({format_measure(percentages[label], '%')})")


def display_summary(summary: ComplaintSummary) -> None:
    print("Complaint statistics (Python predictions)")
    print(f"Represented customers: {summary.customers}")
    print(f"Total complaints: {summary.complaints}")
    print(f"Mean rating: {format_measure(summary.mean_rating)}")
    print(f"Resolved: {summary.resolved}")
    print(f"Unresolved: {summary.unresolved}")
    print(f"Resolution rate: {format_measure(summary.resolution_rate, '%')}")
    print(f"Unresolved HIGH: {summary.unresolved_high}")
    print(f"Provisional priorities: {summary.provisional}")
    display_distribution(
        "Categories", summary.categories, summary.category_percentages
    )
    display_distribution(
        "Priorities", summary.priorities, summary.priority_percentages
    )
    display_distribution(
        "Channels", summary.channels, summary.channel_percentages
    )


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
    processed = []
    for customer, complaint in records:
        result = classify_category(complaint.complaint_text)
        priority = classify_priority(complaint.complaint_text)
        display_record(customer, complaint, result, priority)
        processed.append((complaint, result, priority))
    display_summary(calculate_summary(processed))
    return 0


if __name__ == "__main__":
    sys.exit(main())
