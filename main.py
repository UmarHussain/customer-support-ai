import argparse
import json
import sys
from functools import partial
from pathlib import Path

from customer_support.ai_io import load_request, stage1_content
from customer_support.ai_provider import AIProvider, read_saved_response
from customer_support.ai_validation import validate_stage1
from customer_support.classification import classify_category, classify_priority
from customer_support.complaint_stats import ComplaintSummary, calculate_summary
from customer_support.data_io import (
    ORIGINAL_FIELDS, PROCESSED_FIELDS, csv_content, load_records,
    original_row, processed_row, replace_file,
)
from customer_support.models import (
    CategoryResult, Complaint, Customer, PriorityResult,
)
from customer_support.validation import assess_sample


def load_stage1(
    project: Path, evidence_id: str, records: list[tuple[Customer, Complaint]],
    provider: AIProvider | None = None, expected_prompt: str | None = None,
) -> tuple[dict[str, dict[str, str]], dict[str, list[str]]]:
    ai_dir = project / "ai"
    request = load_request(
        ai_dir, "stage_1", evidence_id, json.loads(stage1_content(records)),
        expected_prompt,
    )
    if provider is None:
        provider = partial(read_saved_response, ai_dir=ai_dir)

    response = provider(request)
    texts = {complaint.complaint_id: complaint.complaint_text
             for _, complaint in records}
    return validate_stage1(response, texts)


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


def prepare(project: Path) -> int:
    data_dir = project / "data"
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
    originals = [
        original_row(customer, complaint) for customer, complaint in records
    ]
    exported = []
    processed = []
    for (customer, complaint), original in zip(records, originals, strict=True):
        result = classify_category(complaint.complaint_text)
        priority = classify_priority(complaint.complaint_text)
        display_record(customer, complaint, result, priority)
        processed.append((complaint, result, priority))
        exported.append(processed_row(original, result, priority))
    display_summary(calculate_summary(processed))
    outputs = {
        "outputs/original_customer_complaints.csv": csv_content(
            ORIGINAL_FIELDS, originals
        ),
        "outputs/processed_complaints.csv": csv_content(
            PROCESSED_FIELDS, exported
        ),
        "ai/stage_1/current_input.json": stage1_content(records),
    }
    refreshed = []
    for name, content in outputs.items():
        try:
            replace_file(project / name, content)
        except OSError as error:
            unchanged = [item for item in outputs if item not in refreshed]
            print(f"Cannot write {name}: {error}", file=sys.stderr)
            print(f"Refreshed: {', '.join(refreshed) or 'None'}", file=sys.stderr)
            print(f"Unchanged: {', '.join(unchanged)}", file=sys.stderr)
            print("Correct the write failure and retry prepare.", file=sys.stderr)
            return 1
        refreshed.append(name)
    print("Refreshed: " + ", ".join(refreshed), file=sys.stderr)
    print("Inspect all Stage 1 complaint text before sharing.", file=sys.stderr)
    return 0


def main() -> int:
    parser = argparse.ArgumentParser(description="Customer support records")
    commands = parser.add_subparsers(required=True)
    commands.add_parser("prepare", help="Display complaints and prepare exports")
    parser.parse_args()
    return prepare(Path(__file__).resolve().parent)


if __name__ == "__main__":
    sys.exit(main())
