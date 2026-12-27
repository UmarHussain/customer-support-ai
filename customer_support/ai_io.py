import json

from .models import Complaint, Customer


def stage1_content(records: list[tuple[Customer, Complaint]]) -> str:
    """Build the independent analysis input from an explicit allowlist."""
    complaints = []
    for _, complaint in records:
        complaints.append({
            "complaint_id": complaint.complaint_id,
            "complaint_text": complaint.complaint_text,
        })
    return json.dumps(
        {"complaints": complaints}, ensure_ascii=False, indent=2
    ) + "\n"
