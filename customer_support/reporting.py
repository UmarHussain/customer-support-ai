"""Markdown presentation of prepared statistics and reviewed findings."""

from .complaint_stats import ComplaintSummary, IssueRankings
from .models import ReviewedFindings


def format_measure(value: float | None, suffix: str = "") -> str:
    return "N/A" if value is None else f"{value:.2f}{suffix}"


def distribution(
    counts: dict[str, int], percentages: dict[str, float | None],
    unresolved: dict[str, int] | None = None,
) -> list[str]:
    lines = []
    for label, count in counts.items():
        share = format_measure(percentages[label], "%")
        line = f"- {label} — {count} ({share})"
        if unresolved is not None:
            line += f", {unresolved[label]} unresolved"
        lines.append(line)
    return lines


def baseline(summary: ComplaintSummary) -> list[str]:
    rating = format_measure(summary.mean_rating)
    if summary.mean_rating is not None:
        rating += " out of 5"
    return [
        "## Customer support summary", "",
        f"{summary.customers} customers submitted {summary.complaints} "
        f"complaints. Mean rating — {rating}.", "",
        f"Resolved — {summary.resolved} "
        f"({format_measure(summary.resolution_rate, '%')}). "
        f"Unresolved — {summary.unresolved}, including "
        f"{summary.unresolved_high} HIGH.", "",
        "### Channels", "",
        *distribution(summary.channels, summary.channel_percentages), "",
        "## Complaint analysis", "",
        "Python classified each complaint once per distribution. "
        "Shares use all complaints in the sample.", "",
        "### Categories", "",
        *distribution(summary.categories, summary.category_percentages), "",
        "### Priorities at intake", "",
        *distribution(summary.priorities, summary.priority_percentages,
                      summary.unresolved_priorities), "",
        f"Provisional MODERATE decisions requiring review — "
        f"{summary.provisional}.",
    ]


def issue_analysis(
    ranks: IssueRankings, reviewed: ReviewedFindings,
) -> list[str]:
    lines = [
        "## Critical and recurring issues", "",
        "### Critical issues", "",
        "Ranked by unresolved HIGH cases, then total HIGH cases, "
        "then complaint count.", "",
    ]
    for position, row in enumerate(ranks.critical, 1):
        unit = "complaint" if row.frequency == 1 else "complaints"
        lines.append(
            f"{position}. **{row.name}** — {row.unresolved_high} unresolved "
            f"HIGH, {row.high} HIGH overall, {row.frequency} {unit}."
        )
    lines.extend(["", "### Recurring issues by frequency", ""])
    recurring = [row for row in ranks.by_frequency if row.frequency >= 2]
    for row in recurring:
        lines.append(f"- {row.name} — {row.frequency} complaints")

    lines.extend(["", "### Reviewed findings", ""])
    shown = set()
    for row in ranks.critical + recurring:
        if row.issue_id in shown:
            continue
        shown.add(row.issue_id)
        issue = reviewed.issues[row.issue_id]
        members = ", ".join(sorted(issue["supporting_complaint_ids"]))
        lines.append(f"- **{row.name}** ({members})")
        for field, label in (
            ("description", "Observation"),
            ("customer_expectation", "Inferred expectation"),
            ("potential_business_impact", "Potential impact"),
        ):
            if field in issue:
                lines.append(f"  - {label} — {issue[field]}")
    return lines


def proposals(reviewed: ReviewedFindings) -> list[str]:
    lines = [
        "## Recommendations and action plan", "",
        "These reviewed AI proposals need management approval. Owners, "
        "timeframes and outcomes are suggestions only.", "",
    ]
    for key, proposal in reviewed.recommendations.items():
        issue = reviewed.issues[proposal["issue_id"]]
        lines.append(f"- **{issue['issue']}** — {proposal['recommendation']}")
        if "rationale" in proposal:
            lines.append(f"  - Rationale — {proposal['rationale']}")
        for action in reviewed.actions.values():
            if action["recommendation_id"] != key:
                continue
            lines.append(f"  - Action — {action['action']}")
            for field, label in (
                ("proposed_owner", "Proposed owner"),
                ("timeframe", "Proposed timeframe"),
                ("expected_outcome", "Expected outcome"),
            ):
                if field in action:
                    lines.append(f"    - {label} — {action[field]}")
    lines.extend(["", "### Selected reviewed drafts", ""])
    for key, draft in sorted(reviewed.selected_responses.items()):
        lines.append(f"- **{key}** — {draft}")
    return lines


def management_report(
    summary: ComplaintSummary, ranks: IssueRankings,
    reviewed: ReviewedFindings,
) -> str:
    return "\n".join([
        "# Customer support management report", "",
        *baseline(summary), "",
        *issue_analysis(ranks, reviewed), "",
        *proposals(reviewed), "",
        "## Reliability and limitations", "",
        "- Automated checks passed. The participant recorded a completed "
        "review of both AI stages. Exclusions have been applied.",
        "- Results describe this fictional sample only. Keyword rules can "
        "miss context or negation. Rankings cannot establish causes.",
        "- Expectations and impacts remain uncertain. Drafts are unsent. "
        "Staff should check each reply against the original complaint for "
        "errors, sensitive details and unsupported promises before use.", "",
    ])
