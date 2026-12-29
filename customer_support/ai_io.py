import json
import re
from pathlib import Path

from .complaint_stats import ComplaintSummary
from .models import AIRequest, CategoryResult, Complaint, Customer, PriorityResult


def stage2_input(
    records: list[tuple[Complaint, CategoryResult, PriorityResult]],
    summary: ComplaintSummary,
) -> dict:
    """Build the same allowlisted context for export and evidence checks."""
    statistics = {
        "total_complaints": summary.complaints,
        "resolved_count": summary.resolved,
        "unresolved_count": summary.unresolved,
        "category_counts": summary.categories,
        "priority_counts": summary.priorities,
    }
    complaints = []
    for complaint, category, priority in sorted(
        records, key=lambda record: record[0].complaint_id
    ):
        complaints.append({
            "complaint_id": complaint.complaint_id,
            "complaint_text": complaint.complaint_text,
            "python_category": category.python_category,
            "python_priority": priority.python_priority,
            "is_resolved": complaint.is_resolved,
        })
    return {"statistics": statistics, "complaints": complaints}


def stage2_content(
    records: list[tuple[Complaint, CategoryResult, PriorityResult]],
    summary: ComplaintSummary,
) -> str:
    return json.dumps(
        stage2_input(records, summary), ensure_ascii=False, indent=2,
    ) + "\n"


def stage1_content(records: list[tuple[Customer, Complaint]]) -> str:
    """Build the independent analysis input from an explicit allowlist."""
    complaints = []
    for _, complaint in sorted(records, key=lambda record: record[1].complaint_id):
        complaints.append({
            "complaint_id": complaint.complaint_id,
            "complaint_text": complaint.complaint_text,
        })
    return json.dumps(
        {"complaints": complaints}, ensure_ascii=False, indent=2
    ) + "\n"


def attempt_path(ai_dir: Path, stage: str, evidence_id: str) -> Path:
    if stage not in ("stage_1", "stage_2"):
        raise ValueError(f"Unknown AI stage: {stage}")
    if not re.fullmatch(r"[A-Za-z0-9_-]+", evidence_id):
        raise ValueError("Supply a named evidence ID using letters, digits, - or _")
    return ai_dir / stage / evidence_id


def read_text(path: Path) -> str:
    try:
        return path.read_bytes().decode("utf-8")
    except (OSError, UnicodeError) as error:
        raise ValueError(f"Cannot read evidence {path}: {error}") from error


def read_json_object(path: Path) -> dict:
    def reject_constant(value: str) -> None:
        raise ValueError(f"{path}: invalid JSON constant {value}")

    try:
        value = json.loads(read_text(path), parse_constant=reject_constant)
    except json.JSONDecodeError as error:
        raise ValueError(
            f"{path}: invalid JSON at line {error.lineno}, "
            f"column {error.colno}: {error.msg}"
        ) from error
    if not isinstance(value, dict):
        raise ValueError(f"{path}: expected a JSON object")
    return value


def selected_attempt(ai_dir: Path, review: dict, stage: str) -> str:
    """Match the exact directory name even on case-insensitive filesystems."""
    key = f"{stage}_version"
    evidence_id = review.get(key)
    if not isinstance(evidence_id, str) or not evidence_id.strip():
        raise ValueError(f"review.json: {key} needs a nonblank evidence ID")
    try:
        directory = attempt_path(ai_dir, stage, evidence_id)
    except ValueError as error:
        raise ValueError(f"review.json: {key}: {error}") from error
    try:
        for entry in directory.parent.iterdir():
            if entry.name == evidence_id and entry.is_dir():
                return evidence_id
    except OSError as error:
        raise ValueError(f"Cannot read {directory.parent}: {error}") from error
    raise ValueError(f"review.json: {key} has no exact match at {directory}")


def check_stage2_types(snapshot: dict, path: Path) -> None:
    """After equality, distinguish JSON booleans, integers and floats."""
    for row in snapshot["complaints"]:
        if not isinstance(row["is_resolved"], bool):
            raise ValueError(f"{path}: expected Boolean is_resolved")
    for field, value in snapshot["statistics"].items():
        counts = value.values() if isinstance(value, dict) else [value]
        if any(type(count) is not int for count in counts):
            raise ValueError(f"{path}: expected integer counts in {field}")


def load_request(
    ai_dir: Path, stage: str, evidence_id: str, expected_input: dict,
    expected_prompt: str | None = None,
) -> AIRequest:
    directory = attempt_path(ai_dir, stage, evidence_id)
    prompt = read_text(directory / "prompt.md")
    if not prompt.strip():
        raise ValueError(f"{directory / 'prompt.md'}: empty prompt")
    if expected_prompt is not None and prompt != expected_prompt:
        raise ValueError(f"{directory / 'prompt.md'}: prompt mismatch")
    path = directory / "input.json"
    snapshot = read_json_object(path)
    if snapshot != expected_input:
        raise ValueError(f"{path}: stale input; obtain fresh evidence")
    if stage == "stage_2":
        check_stage2_types(snapshot, path)
    return AIRequest(stage, evidence_id, prompt, snapshot)
