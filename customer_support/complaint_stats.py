from dataclasses import dataclass

from .models import CategoryResult, Complaint, PriorityResult, ReviewedFindings
from .validation import CATEGORIES, CHANNELS, PRIORITIES


@dataclass
class ComplaintSummary:
    customers: int
    complaints: int
    categories: dict[str, int]
    priorities: dict[str, int]
    channels: dict[str, int]
    resolved: int
    unresolved: int
    unresolved_priorities: dict[str, int]
    provisional: int
    mean_rating: float | None
    resolution_rate: float | None
    category_percentages: dict[str, float | None]
    priority_percentages: dict[str, float | None]
    channel_percentages: dict[str, float | None]

    @property
    def unresolved_high(self) -> int:
        return self.unresolved_priorities["HIGH"]


def percentage(count: int, total: int) -> float | None:
    return count / total * 100 if total else None


def distribution_percentages(
    counts: dict[str, int], total: int
) -> dict[str, float | None]:
    return {label: percentage(count, total) for label, count in counts.items()}


def calculate_summary(
    records: list[tuple[Complaint, CategoryResult, PriorityResult]],
) -> ComplaintSummary:
    customers = set()
    categories = dict.fromkeys(CATEGORIES, 0)
    priorities = dict.fromkeys(PRIORITIES, 0)
    channels = dict.fromkeys(CHANNELS, 0)
    unresolved_priorities = dict.fromkeys(PRIORITIES, 0)
    resolved = provisional = rating_total = 0

    for complaint, category, priority in records:
        customers.add(complaint.customer_id)
        categories[category.python_category] += 1
        priorities[priority.python_priority] += 1
        channels[complaint.channel] += 1
        rating_total += complaint.customer_rating
        if complaint.is_resolved:
            resolved += 1
        else:
            unresolved_priorities[priority.python_priority] += 1
        if priority.priority_review_required:
            provisional += 1

    total = len(records)
    categories = dict(sorted(
        categories.items(), key=lambda item: (-item[1], item[0])
    ))
    return ComplaintSummary(
        customers=len(customers),
        complaints=total,
        categories=categories,
        priorities=priorities,
        channels=channels,
        resolved=resolved,
        unresolved=total - resolved,
        unresolved_priorities=unresolved_priorities,
        provisional=provisional,
        mean_rating=rating_total / total if total else None,
        resolution_rate=percentage(resolved, total),
        category_percentages=distribution_percentages(categories, total),
        priority_percentages=distribution_percentages(priorities, total),
        channel_percentages=distribution_percentages(channels, total),
    )


@dataclass
class IssueCounts:
    issue_id: str
    name: str
    frequency: int
    high: int
    unresolved_high: int


@dataclass
class IssueRankings:
    by_frequency: list[IssueCounts]
    critical: list[IssueCounts]


def rank_issues(
    records: list[tuple[Complaint, CategoryResult, PriorityResult]],
    reviewed: ReviewedFindings,
) -> IssueRankings:
    """Rank only a complete partition of the validated complaints."""
    source = {
        complaint.complaint_id: (priority.python_priority, complaint.is_resolved)
        for complaint, _, priority in records
    }
    assigned = {}
    counts = []
    for key, issue in reviewed.issues.items():
        members = set(issue["supporting_complaint_ids"])
        if not members:
            raise ValueError(f"Issue {key} has no supporting complaints")
        high = unresolved = 0
        for identifier in sorted(members):
            if identifier not in source:
                raise ValueError(f"Issue {key}: unknown complaint {identifier}")
            if identifier in assigned:
                raise ValueError(
                    f"{identifier} belongs to both "
                    f"{assigned[identifier]} and {key}"
                )
            assigned[identifier] = key
            priority, resolved = source[identifier]
            if priority == "HIGH":
                high += 1
                if not resolved:
                    unresolved += 1
        counts.append(IssueCounts(
            key, issue["issue"], len(members), high, unresolved,
        ))

    missing = sorted(source.keys() - assigned.keys())
    if missing:
        raise ValueError(
            f"Missing verified assignments for {', '.join(missing)}. "
            "Obtain replacement Stage 2 evidence and review it again."
        )
    if assigned != reviewed.complaint_issues:
        raise ValueError("Reviewed assignments disagree with issue membership")

    frequency = sorted(counts, key=lambda row: (
        -row.frequency, row.name, row.issue_id,
    ))
    critical = sorted(counts, key=lambda row: (
        -row.unresolved_high, -row.high, -row.frequency, row.name, row.issue_id,
    ))
    return IssueRankings(frequency, critical[:3])
