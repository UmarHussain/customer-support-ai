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
