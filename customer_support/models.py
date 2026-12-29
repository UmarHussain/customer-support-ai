from dataclasses import dataclass
from datetime import date
from decimal import Decimal


@dataclass
class Customer:
    customer_id: str
    customer_name: str
    customer_email: str
    customer_phone: str


@dataclass
class Complaint:
    complaint_id: str
    customer_id: str
    complaint_text: str
    original_category: str
    original_priority: str
    customer_rating: int
    channel: str
    complaint_date: date
    is_resolved: bool
    order_id: str | None
    order_amount: Decimal | None
    resolution_description: str | None


@dataclass
class CategoryResult:
    cleaned_complaint_text: str
    python_category: str
    category_evidence: list[str]
    competing_category_evidence: list[str]


@dataclass
class PriorityResult:
    python_priority: str
    priority_evidence: list[str]
    priority_review_required: bool


@dataclass
class AIRequest:
    stage: str
    evidence_id: str
    prompt: str
    input_data: dict


@dataclass
class Stage2Result:
    """Structural checks only. Each complaint maps to one primary issue."""

    issues: dict[str, dict]
    recommendations: dict[str, dict]
    actions: dict[str, dict]
    complaint_issues: dict[str, str]
    warnings: list[str]


@dataclass
class ReviewedFindings:
    """Accepted content only. Exclusions can leave gaps in coverage."""

    complaints: dict[str, dict[str, str]]
    selected_responses: dict[str, str]
    issues: dict[str, dict]
    recommendations: dict[str, dict]
    actions: dict[str, dict]
    complaint_issues: dict[str, str]
