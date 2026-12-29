from .models import Stage2Result
from .validation import CATEGORIES, PRIORITIES

STAGE1_FIELDS = (
    "complaint_id", "category", "priority", "issue_summary",
    "category_evidence", "priority_evidence", "customer_expectation",
    "suggested_response",
)


def validate_stage1(
    response: dict, complaint_texts: dict[str, str],
) -> tuple[dict[str, dict[str, str]], dict[str, list[str]]]:
    """Return validated rows and quotation warnings indexed by complaint ID."""
    if not isinstance(response, dict) or not isinstance(response.get("complaints"), list):
        raise ValueError("Stage 1: expected an object with a complaints array")
    results = {}
    warnings = {}
    for number, row in enumerate(response["complaints"], start=1):
        if not isinstance(row, dict):
            raise ValueError(f"Stage 1 result {number}: expected an object")
        for field in STAGE1_FIELDS:
            value = row.get(field)
            if not isinstance(value, str):
                raise ValueError(f"Stage 1 result {number}: {field} must be a string")
            if field not in ("category_evidence", "priority_evidence") and not value.strip():
                raise ValueError(f"Stage 1 result {number}: {field} is blank")
        identifier = row["complaint_id"]
        if identifier not in complaint_texts:
            raise ValueError(f"Stage 1: unknown complaint ID {identifier}")
        if identifier in results:
            raise ValueError(f"Stage 1: duplicate complaint ID {identifier}")
        for field, labels in (("category", CATEGORIES), ("priority", PRIORITIES)):
            if row[field] not in labels:
                raise ValueError(f"Stage 1 {identifier}: invalid {field}")
        flags = []
        for dimension in ("category", "priority"):
            quote = row[f"{dimension}_evidence"]
            if not quote.strip():
                flags.append(f"{dimension.upper()}_QUOTE_EMPTY")
            elif quote not in complaint_texts[identifier]:
                flags.append(f"{dimension.upper()}_QUOTE_NOT_FOUND")
        results[identifier] = {field: row[field] for field in STAGE1_FIELDS}
        warnings[identifier] = flags
    missing = sorted(complaint_texts.keys() - results.keys())
    if missing:
        raise ValueError(f"Stage 1: missing complaint IDs: {', '.join(missing)}")
    return results, warnings


def index_entities(
    rows: list, id_field: str, fields: tuple[str, ...], seen: set[str],
) -> dict[str, dict]:
    """Copy required strings and reserve IDs across all three arrays."""
    indexed = {}
    required = (id_field, *fields)
    for number, row in enumerate(rows, start=1):
        location = f"Stage 2 {id_field} row {number}"
        if not isinstance(row, dict):
            raise ValueError(f"{location}: expected an object")
        for field in required:
            value = row.get(field)
            if not isinstance(value, str) or not value.strip():
                raise ValueError(f"{location}: {field} needs nonblank text")
        identifier = row[id_field]
        if identifier in seen:
            raise ValueError(f"{location}: duplicate entity ID {identifier}")
        seen.add(identifier)
        indexed[identifier] = {field: row[field] for field in required}
    return indexed


def check_membership(
    rows: list[dict], issues: dict[str, dict],
    python_categories: dict[str, str], warnings: list[str],
) -> dict[str, str]:
    assignments = {}
    for row in rows:
        issue_id = row["issue_id"]
        location = f"Stage 2 {issue_id}"
        if row["category"] not in CATEGORIES:
            raise ValueError(f"{location}: invalid category")
        support = row.get("supporting_complaint_ids")
        if not isinstance(support, list) or not support:
            raise ValueError(
                f"{location}: expected nonempty supporting_complaint_ids list"
            )
        members = []
        categories = set()
        for complaint_id in support:
            if not isinstance(complaint_id, str) or not complaint_id.strip():
                raise ValueError(f"{location}: invalid supporting ID")
            if complaint_id not in python_categories:
                raise ValueError(
                    f"{location}: unknown complaint {complaint_id}"
                )
            previous = assignments.get(complaint_id)
            if previous == issue_id:
                warnings.append(
                    f"{issue_id}: repeated complaint {complaint_id}"
                )
                continue
            if previous is not None:
                raise ValueError(
                    f"Stage 2 {complaint_id}: assigned to both "
                    f"{previous} and {issue_id}"
                )
            assignments[complaint_id] = issue_id
            members.append(complaint_id)
            categories.add(python_categories[complaint_id])
        issues[issue_id]["supporting_complaint_ids"] = members
        if len(categories) > 1:
            warnings.append(f"{issue_id}: mixed Python categories")

    missing = sorted(python_categories.keys() - assignments.keys())
    if missing:
        missing_ids = ", ".join(missing)
        raise ValueError(f"Stage 2: missing complaint IDs: {missing_ids}")
    return assignments


def validate_stage2(
    response: dict, python_categories: dict[str, str],
) -> Stage2Result:
    """Check coverage and links without changing the provider response."""
    arrays = ("issues", "recommendations", "action_plan")
    if not isinstance(response, dict) or set(response) != set(arrays):
        raise ValueError(
            "Stage 2: expected only issues, recommendations and action_plan"
        )
    warnings = []
    for name in arrays:
        if not isinstance(response[name], list):
            raise ValueError(f"Stage 2: expected {name} array")
        if not response[name]:
            warnings.append(f"Stage 2: empty {name} array")

    seen = set()
    issues = index_entities(
        response["issues"], "issue_id",
        ("issue", "category", "description", "customer_expectation",
         "potential_business_impact"), seen,
    )
    assignments = check_membership(
        response["issues"], issues, python_categories, warnings,
    )
    recommendations = index_entities(
        response["recommendations"], "recommendation_id",
        ("issue_id", "recommendation", "rationale"), seen,
    )
    for key, recommendation in recommendations.items():
        parent = recommendation["issue_id"]
        if parent not in issues:
            raise ValueError(f"Stage 2 {key}: unknown issue {parent}")

    actions = index_entities(
        response["action_plan"], "action_id",
        ("recommendation_id", "action", "proposed_owner", "timeframe",
         "expected_outcome"), seen,
    )
    for key, action in actions.items():
        parent = action["recommendation_id"]
        if parent not in recommendations:
            raise ValueError(f"Stage 2 {key}: unknown recommendation {parent}")

    return Stage2Result(
        issues, recommendations, actions, assignments, warnings,
    )
