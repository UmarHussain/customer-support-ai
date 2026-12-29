import argparse
import json
import sys
from functools import partial
from pathlib import Path

from customer_support.ai_io import (
    load_request, read_json_object, selected_attempt, stage1_content,
    stage2_content, stage2_input,
)
from customer_support.ai_provider import AIProvider, read_saved_response
from customer_support.ai_validation import (
    apply_review, require_reporting_ready, validate_stage1, validate_stage2,
)
from customer_support.classification import classify_category, classify_priority
from customer_support.comparison import ComparisonResult, compare_classifications
from customer_support.complaint_stats import ComplaintSummary, calculate_summary
from customer_support.data_io import (
    AGREEMENT_FIELDS, COMPARISON_FIELDS, DISCREPANCY_FIELDS, comparison_row,
    ORIGINAL_FIELDS, PROCESSED_FIELDS, csv_content, load_records,
    original_row, processed_row, replace_file,
)
from customer_support.models import (
    CategoryResult, Complaint, Customer, PriorityResult, Stage2Result,
)
from customer_support.reporting import format_measure, management_report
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


def classify_records(
    records: list[tuple[Customer, Complaint]],
) -> list[tuple[Complaint, CategoryResult, PriorityResult]]:
    processed = []
    for _, complaint in records:
        category = classify_category(complaint.complaint_text)
        priority = classify_priority(complaint.complaint_text)
        processed.append((complaint, category, priority))
    return processed


def load_stage2(
    project: Path, evidence_id: str, records: list[tuple[Customer, Complaint]],
    provider: AIProvider | None = None, expected_prompt: str | None = None,
) -> Stage2Result:
    processed = classify_records(records)
    return load_prepared_stage2(
        project, evidence_id, processed, calculate_summary(processed),
        provider, expected_prompt,
    )


def load_prepared_stage2(
    project: Path, evidence_id: str,
    processed: list[tuple[Complaint, CategoryResult, PriorityResult]],
    summary: ComplaintSummary, provider: AIProvider | None = None,
    expected_prompt: str | None = None,
) -> Stage2Result:
    ai_dir = project / "ai"
    request = load_request(
        ai_dir, "stage_2", evidence_id, stage2_input(processed, summary),
        expected_prompt,
    )
    if provider is None:
        provider = partial(read_saved_response, ai_dir=ai_dir)

    categories = {
        complaint.complaint_id: category.python_category
        for complaint, category, _ in processed
    }
    return validate_stage2(provider(request), categories)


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


def load_sample(project: Path) -> list[tuple[Customer, Complaint]]:
    records = load_records(project / "data")
    reasons, review = assess_sample(records)
    for reason in reasons:
        print(f"Submission warning: {reason}", file=sys.stderr)
    print(review, file=sys.stderr)
    return records


def prepare(project: Path) -> int:
    try:
        records = load_sample(project)
    except ValueError as error:
        print(
            f"Cannot load records:\n{error}\n"
            "Correct the source files and retry. No files changed.",
            file=sys.stderr,
        )
        return 1

    processed = classify_records(records)
    for (customer, complaint), (_, category, priority) in zip(
        records, processed, strict=True
    ):
        display_record(customer, complaint, category, priority)
    display_summary(calculate_summary(processed))
    return refresh(project, preparation_outputs(records, processed), "prepare", 1)


def preparation_outputs(
    records: list[tuple[Customer, Complaint]],
    processed: list[tuple[Complaint, CategoryResult, PriorityResult]],
) -> dict[str, str]:
    originals = [
        original_row(customer, complaint) for customer, complaint in records
    ]
    exported = [
        processed_row(original, category, priority)
        for original, (_, category, priority) in zip(
            originals, processed, strict=True
        )
    ]
    return {
        "outputs/original_customer_complaints.csv": csv_content(
            ORIGINAL_FIELDS, originals
        ),
        "outputs/processed_complaints.csv": csv_content(
            PROCESSED_FIELDS, exported
        ),
        "ai/stage_1/current_input.json": stage1_content(records),
    }


def compare(project: Path, evidence_id: str) -> int:
    try:
        records = load_sample(project)
        results, warnings = load_stage1(project, evidence_id, records)
    except ValueError as error:
        print(
            f"Cannot compare Stage 1 {evidence_id}: {error}\n"
            "Check the sources and select valid evidence. No files changed.",
            file=sys.stderr,
        )
        return 1

    processed = classify_records(records)
    for _, complaint in records:
        for warning in warnings[complaint.complaint_id]:
            print(f"{complaint.complaint_id}: {warning}", file=sys.stderr)

    result = compare_classifications(processed, results, warnings)
    print(f"Classification agreement for Stage 1 {evidence_id}")
    for row in result.agreement_summary:
        measure = format_measure(row["agreement_percentage"], "%")
        print(f"{row['comparison']} {row['dimension']}: {measure}")

    outputs = comparison_outputs(result, processed, calculate_summary(processed))
    return refresh(project, outputs, "compare", 2)


def comparison_outputs(
    result: ComparisonResult,
    processed: list[tuple[Complaint, CategoryResult, PriorityResult]],
    summary: ComplaintSummary,
) -> dict[str, str]:
    return {
        "outputs/classification_comparison.csv": csv_content(
            COMPARISON_FIELDS, [comparison_row(r) for r in result.comparisons]
        ),
        "outputs/discrepancies.csv": csv_content(
            DISCREPANCY_FIELDS, [comparison_row(r) for r in result.discrepancies]
        ),
        "outputs/agreement_summary.csv": csv_content(
            AGREEMENT_FIELDS, [comparison_row(r) for r in result.agreement_summary]
        ),
        "ai/stage_2/current_input.json": stage2_content(processed, summary),
    }


def report(project: Path, validate_only: bool, *, replay: bool = False) -> int:
    ai_dir = project / "ai"
    try:
        records = load_sample(project)
    except ValueError as error:
        print(f"Cannot validate: {error}\nCorrect the indicated file and retry. "
              "No files changed.", file=sys.stderr)
        return 1
    try:
        review = read_json_object(ai_dir / "review.json")
    except ValueError as error:
        print(f"{error}\nProvide ai/review.json with stage_1_version and "
              "stage_2_version. No files changed.", file=sys.stderr)
        return 1

    failed = False
    try:
        first = selected_attempt(ai_dir, review, "stage_1")
        results, warnings = load_stage1(project, first, records)
        print(f"Stage 1 {first} coverage: {len(results)}/{len(records)} complaints")
        for identifier in sorted(warnings):
            for warning in warnings[identifier]:
                print(f"Stage 1 {identifier}: {warning}", file=sys.stderr)
    except ValueError as error:
        print(f"Cannot validate Stage 1: {error}", file=sys.stderr)
        failed = True

    try:
        second = selected_attempt(ai_dir, review, "stage_2")
        processed = classify_records(records)
        summary = calculate_summary(processed)
        graph = load_prepared_stage2(project, second, processed, summary)
        print(f"Stage 2 {second} coverage: "
              f"{len(graph.complaint_issues)}/{len(records)} complaints, "
              f"{len(graph.issues)} issues, "
              f"{len(graph.recommendations)} recommendations, "
              f"{len(graph.actions)} actions")
        for warning in graph.warnings:
            print(warning, file=sys.stderr)
    except ValueError as error:
        print(f"Cannot validate Stage 2: {error}", file=sys.stderr)
        failed = True

    if failed:
        print("Check ai/review.json and select valid saved attempts or obtain "
              "fresh evidence. No files changed.", file=sys.stderr)
        return 1
    if validate_only:
        print("Automated checks passed only. Participant review and "
              "submission readiness were not checked. No files changed.")
        return 0

    try:
        reviewed = apply_review(
            review, results, graph,
            stage_1_version=first, stage_2_version=second,
        )
        ranks = require_reporting_ready(processed, reviewed)
    except ValueError as error:
        print(f"Cannot generate report: {error}\nCheck the sample, evidence "
              "and ai/review.json. No files changed.", file=sys.stderr)
        return 1
    outputs = {}
    if replay:
        comparison = compare_classifications(processed, results, warnings)
        outputs.update(preparation_outputs(records, processed))
        outputs.update(comparison_outputs(comparison, processed, summary))
    outputs["outputs/management_report.md"] = management_report(
        summary, ranks, reviewed
    )
    return refresh(project, outputs, "all" if replay else "report")


def refresh(
    project: Path, outputs: dict[str, str], command: str,
    stage: int | None = None,
) -> int:
    refreshed = []
    for name, content in outputs.items():
        try:
            replace_file(project / name, content)
        except OSError as error:
            unchanged = [item for item in outputs if item not in refreshed]
            print(f"Cannot write {name}: {error}", file=sys.stderr)
            print(f"Refreshed: {', '.join(refreshed) or 'None'}", file=sys.stderr)
            print(f"Unchanged: {', '.join(unchanged)}", file=sys.stderr)
            print(f"Correct the write failure and retry {command}.", file=sys.stderr)
            return 1
        refreshed.append(name)
    print("Refreshed: " + ", ".join(refreshed), file=sys.stderr)
    if stage is not None:
        print(f"Inspect all Stage {stage} complaint text before sharing.",
              file=sys.stderr)
    return 0


def main() -> int:
    parser = argparse.ArgumentParser(description="Customer support records")
    commands = parser.add_subparsers(dest="command", required=True)
    commands.add_parser("prepare", help="Display complaints and prepare exports")
    commands.add_parser("all", help="Reproduce all outputs offline after review")
    comparison = commands.add_parser("compare", help="Compare saved Stage 1 labels")
    comparison.add_argument("--stage1", required=True, help="Stage 1 attempt ID")
    reporting = commands.add_parser("report", help="Write management report")
    reporting.add_argument("--validate-only", action="store_true",
                           help="Check both attempts without writing files")
    args = parser.parse_args()
    project = Path(__file__).resolve().parent
    if args.command == "all":
        return report(project, validate_only=False, replay=True)
    if args.command == "report":
        return report(project, args.validate_only)
    if args.command == "compare":
        return compare(project, args.stage1)
    return prepare(project)


if __name__ == "__main__":
    sys.exit(main())
