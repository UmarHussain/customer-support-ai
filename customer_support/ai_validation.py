from .complaint_stats import IssueRankings, rank_issues
from .models import (
    CategoryResult, Complaint, PriorityResult, ReviewedFindings, Stage2Result,
)
from .validation import CATEGORIES, PRIORITIES, assess_complaints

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


def _check_review(
    review: dict, stage_1_version: str, stage_2_version: str,
) -> None:
    if not isinstance(review, dict):
        raise ValueError("review.json: expected a review object")
    for key, expected in (
        ("stage_1_version", stage_1_version),
        ("stage_2_version", stage_2_version),
    ):
        value = review.get(key)
        if (not isinstance(value, str) or not value.strip()
                or value != expected):
            raise ValueError(
                f"review.json: {key} must match {expected} exactly. "
                "Review the new pair if either selection changed."
            )
    if review.get("review_completed") is not True:
        raise ValueError(
            "review.json: participant must set review_completed to true "
            "after checking this pair"
        )
    for key in ("excluded_findings", "selected_response_ids"):
        if not isinstance(review.get(key), list):
            raise ValueError(f"review.json: {key} must be an array")


def _index_exclusions(
    exclusions: list, stage1: dict, stage2: Stage2Result,
) -> tuple[dict[str, set[str | None]], dict[str, set[str | None]]]:
    """Check against the original rows so decision order never matters."""
    protected = {
        "complaint_id", "issue_id", "recommendation_id", "action_id",
        "supporting_complaint_ids",
    }
    business = stage2.issues | stage2.recommendations | stage2.actions
    excluded = {"stage_1": {}, "stage_2": {}}
    for index, entry in enumerate(exclusions):
        location = f"review.json: excluded_findings[{index}]"
        if not isinstance(entry, dict):
            raise ValueError(f"{location}: expected an object")
        stage = entry.get("stage")
        if stage not in ("stage_1", "stage_2"):
            raise ValueError(f"{location}: unknown stage {stage}")
        rows = stage1 if stage == "stage_1" else business
        key = entry.get("record_id")
        if not isinstance(key, str) or key not in rows:
            raise ValueError(f"{location}: unknown {stage} record_id {key}")
        reason = entry.get("reason")
        if not isinstance(reason, str) or not reason.strip():
            raise ValueError(f"{location}: {key} needs a nonblank reason")
        if "field" not in entry:
            raise ValueError(f"{location}: specify field or null for {key}")
        field = entry["field"]
        if field is not None:
            if not isinstance(field, str) or field not in rows[key]:
                raise ValueError(
                    f"{location}: unknown field {field} for {key}"
                )
            if field in protected:
                raise ValueError(
                    f"{location}: cannot exclude {field} from {key}. "
                    "Use null to reject the whole record."
                )
        excluded[stage].setdefault(key, set()).add(field)
    return excluded["stage_1"], excluded["stage_2"]


def _selected_responses(
    ids: list, stage1: dict, accepted: dict,
) -> dict[str, str]:
    selected = {}
    for key in ids:
        if not isinstance(key, str) or key not in stage1:
            raise ValueError(f"review.json: unknown selected reply ID {key}")
        if key in selected:
            raise ValueError(f"review.json: duplicate selected reply {key}")
        if key not in accepted or "suggested_response" not in accepted[key]:
            raise ValueError(
                f"review.json: remove excluded reply {key} from selection"
            )
        selected[key] = accepted[key]["suggested_response"]
    return selected


def _accepted_fields(row: dict, excluded: set) -> dict:
    return {key: value for key, value in row.items() if key not in excluded}


def apply_review(
    review: dict, stage1: dict[str, dict[str, str]], stage2: Stage2Result,
    *, stage_1_version: str, stage_2_version: str,
) -> ReviewedFindings:
    """Match the review against the IDs used to load both validated stages."""
    _check_review(review, stage_1_version, stage_2_version)
    first, second = _index_exclusions(
        review["excluded_findings"], stage1, stage2,
    )

    complaints = {}
    for key, row in stage1.items():
        fields = first.get(key, set())
        if None not in fields:
            complaints[key] = _accepted_fields(row, fields)
    selected = _selected_responses(
        review["selected_response_ids"], stage1, complaints,
    )

    issues = {}
    assignments = {}
    for key, row in stage2.issues.items():
        fields = second.get(key, set())
        if None in fields or "issue" in fields:
            continue
        issues[key] = _accepted_fields(row, fields)
        members = list(row["supporting_complaint_ids"])
        issues[key]["supporting_complaint_ids"] = members
        for complaint_id in members:
            assignments[complaint_id] = key

    recommendations = {}
    for key, row in stage2.recommendations.items():
        fields = second.get(key, set())
        if (row["issue_id"] in issues and None not in fields
                and "recommendation" not in fields):
            recommendations[key] = _accepted_fields(row, fields)

    actions = {}
    for key, row in stage2.actions.items():
        fields = second.get(key, set())
        if (row["recommendation_id"] in recommendations and None not in fields
                and "action" not in fields):
            actions[key] = _accepted_fields(row, fields)

    return ReviewedFindings(
        complaints, selected, issues, recommendations, actions, assignments,
    )


def require_reporting_ready(
    records: list[tuple[Complaint, CategoryResult, PriorityResult]],
    reviewed: ReviewedFindings,
) -> IssueRankings:
    """Run final checks after evidence validation and apply_review."""
    ranks = rank_issues(records, reviewed)
    gaps, _ = assess_complaints([complaint for complaint, _, _ in records])
    if len(ranks.critical) < 3:
        gaps.append(f"Only {len(ranks.critical)} verified issues, need 3")
    recurring = {
        row.issue_id for row in ranks.by_frequency if row.frequency >= 2
    }
    if not recurring:
        gaps.append("Need a recurring issue with two distinct complaints")
    if not reviewed.recommendations:
        gaps.append("Need an accepted recommendation")
    recurring_proposals = {
        key for key, proposal in reviewed.recommendations.items()
        if proposal["issue_id"] in recurring
    }
    if not any(
        action["recommendation_id"] in recurring_proposals
        and "proposed_owner" in action and "timeframe" in action
        for action in reviewed.actions.values()
    ):
        gaps.append("Need an accepted action with owner and timeframe "
                    "for a recurring issue")
    if not reviewed.selected_responses:
        gaps.append("Select at least one accepted reply in review.json")
    if gaps:
        raise ValueError("Reporting blocked. " + ". ".join(gaps))
    return ranks
