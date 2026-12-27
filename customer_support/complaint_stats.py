from dataclasses import dataclass

from .models import CategoryResult, Complaint, PriorityResult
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
    unresolved_high: int
    provisional: int
    mean_rating: float | None
    resolution_rate: float | None
    category_percentages: dict[str, float | None]
    priority_percentages: dict[str, float | None]
    channel_percentages: dict[str, float | None]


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
    resolved = unresolved_high = provisional = rating_total = 0

    for complaint, category, priority in records:
        customers.add(complaint.customer_id)
        categories[category.python_category] += 1
        priorities[priority.python_priority] += 1
        channels[complaint.channel] += 1
        rating_total += complaint.customer_rating
        if complaint.is_resolved:
            resolved += 1
        elif priority.python_priority == "HIGH":
            unresolved_high += 1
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
        unresolved_high=unresolved_high,
        provisional=provisional,
        mean_rating=rating_total / total if total else None,
        resolution_rate=percentage(resolved, total),
        category_percentages=distribution_percentages(categories, total),
        priority_percentages=distribution_percentages(priorities, total),
        channel_percentages=distribution_percentages(channels, total),
    )
