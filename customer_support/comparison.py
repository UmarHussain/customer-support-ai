from dataclasses import dataclass

from .complaint_stats import percentage
from .models import CategoryResult, Complaint, PriorityResult


@dataclass
class ComparisonResult:
    comparisons: list[dict]
    discrepancies: list[dict]
    agreement_summary: list[dict]


def comparison_outcome(original: str, python: str, ai: str) -> str:
    if original == python == ai:
        return "ALL_AGREE"
    if original == ai:
        return "PYTHON_DIFFERS"
    if original == python:
        return "AI_DIFFERS"
    if python == ai:
        return "ORIGINAL_DIFFERS"
    return "ALL_DIFFER"


def calculate_agreement(comparisons: list[dict]) -> list[dict]:
    summary = []
    total = len(comparisons)
    pairs = (("python", "ai"), ("python", "original"), ("ai", "original"))
    for first, second in pairs:
        for dimension in ("category", "priority"):
            matches = 0
            for row in comparisons:
                if row[f"{first}_{dimension}"] == row[f"{second}_{dimension}"]:
                    matches += 1
            summary.append({
                "comparison": f"{first}_{second}".upper(),
                "dimension": dimension.upper(),
                "matching_records": matches,
                "total_records": total,
                "agreement_percentage": percentage(matches, total),
            })
    return summary


def compare_classifications(
    records: list[tuple[Complaint, CategoryResult, PriorityResult]],
    ai_results: dict[str, dict[str, str]],
    warnings: dict[str, list[str]],
) -> ComparisonResult:
    """Compare the complete baseline with already validated Stage 1 results."""
    identifiers = {complaint.complaint_id for complaint, _, _ in records}
    if (len(identifiers) != len(records) or identifiers != ai_results.keys()
            or identifiers != warnings.keys()):
        raise ValueError("Comparison requires matching, unique complaint IDs")

    comparisons = []
    discrepancies = []
    for complaint, category, priority in sorted(
        records, key=lambda record: record[0].complaint_id
    ):
        identifier = complaint.complaint_id
        ai = ai_results[identifier]
        row = {
            "complaint_id": identifier,
            "original_category": complaint.original_category,
            "python_category": category.python_category,
            "ai_category": ai["category"],
            "category_comparison": comparison_outcome(
                complaint.original_category, category.python_category,
                ai["category"],
            ),
            "original_priority": complaint.original_priority,
            "python_priority": priority.python_priority,
            "ai_priority": ai["priority"],
            "priority_comparison": comparison_outcome(
                complaint.original_priority, priority.python_priority,
                ai["priority"],
            ),
            "ai_validation_warnings": list(warnings[identifier]),
        }
        comparisons.append(row)
        if (row["category_comparison"] == "ALL_AGREE"
                and row["priority_comparison"] == "ALL_AGREE"):
            continue

        observations = []
        if row["category_comparison"] != "ALL_AGREE":
            observations.append("Category labels differ.")
        if row["priority_comparison"] != "ALL_AGREE":
            observations.append("Priority labels differ.")
        if category.competing_category_evidence:
            observations.append("Competing Python category rules matched.")
        if priority.priority_review_required:
            observations.append("Python priority is provisional.")
        for warning in warnings[identifier]:
            observations.append(f"AI quotation warning: {warning}")

        discrepancies.append({
            **row,
            "complaint_text": complaint.complaint_text,
            "python_category_evidence": list(category.category_evidence),
            "python_competing_category_evidence": list(
                category.competing_category_evidence
            ),
            "python_priority_evidence": list(priority.priority_evidence),
            "priority_review_required": priority.priority_review_required,
            "ai_category_evidence": ai["category_evidence"],
            "ai_priority_evidence": ai["priority_evidence"],
            "observations": observations,
        })

    return ComparisonResult(comparisons, discrepancies, calculate_agreement(comparisons))
