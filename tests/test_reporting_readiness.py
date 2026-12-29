import unittest
from datetime import date

from customer_support.ai_validation import (
    apply_review, require_reporting_ready, validate_stage1, validate_stage2,
)
from customer_support.complaint_stats import rank_issues
from customer_support.models import CategoryResult, Complaint, PriorityResult


def record(number):
    key = f"C{number:02}"
    resolved = number in (2, 3, 4)
    complaint = Complaint(
        key, f"U{number}", "Synthetic complaint",
        "ACCOUNT" if number % 2 else "OTHER",
        ("LOW", "MODERATE", "HIGH")[number % 3], 3, "CHAT",
        date(2026, 1, 1), resolved, None, None, "Fixed" if resolved else None,
    )
    return (
        complaint, CategoryResult("synthetic complaint", "ACCOUNT", [], []),
        PriorityResult("HIGH" if number <= 4 else "LOW", [], False),
    )


class ReportingTests(unittest.TestCase):
    def setUp(self):
        self.records = [record(i) for i in range(1, 21)]
        self.ids = [row[0].complaint_id for row in self.records]
        self.groups = [
            ("E", "Common", self.ids[10:]),
            ("D", "Routine", self.ids[6:10]),
            ("C", "Delay", self.ids[3:6]),
            ("B", "Billing", self.ids[1:3]),
            ("A", "Access", self.ids[:1]),
        ]

    def reviewed(self, parent="B", exclusions=(), select=True):
        texts = dict.fromkeys(self.ids, "Synthetic complaint")
        first, _ = validate_stage1({"complaints": [
            dict(complaint_id=key, category="ACCOUNT", priority="LOW",
                 issue_summary="Test", customer_expectation="Help",
                 category_evidence="", priority_evidence="",
                 suggested_response="Draft")
            for key in self.ids
        ]}, texts)
        second = validate_stage2({
            "issues": [
                dict(issue_id=key, issue=name, category="ACCOUNT",
                     supporting_complaint_ids=members, description="Test",
                     customer_expectation="Help",
                     potential_business_impact="Risk")
                for key, name, members in self.groups
            ],
            "recommendations": [
                dict(recommendation_id="R", issue_id=parent,
                     recommendation="Investigate", rationale="Test")
            ] if parent else [],
            "action_plan": [
                dict(action_id="T", recommendation_id="R", action="Check",
                     proposed_owner="Support", timeframe="Daily",
                     expected_outcome="Earlier detection")
            ] if parent else [],
        }, dict.fromkeys(self.ids, "ACCOUNT"))
        return apply_review({
            "stage_1_version": "test1", "stage_2_version": "test2",
            "review_completed": True,
            "selected_response_ids": ["C01"] if select else [],
            "excluded_findings": [
                dict(stage="stage_2", record_id=key, field=field, reason="Test")
                for key, field in exclusions
            ],
        }, first, second, stage_1_version="test1", stage_2_version="test2")

    def test_complete_review_and_shuffled_counts(self):
        view = self.reviewed()
        ranks = require_reporting_ready(self.records, view)
        self.assertEqual([
            (row.issue_id, row.frequency, row.high, row.unresolved_high)
            for row in ranks.by_frequency
        ], [
            ("E", 10, 0, 0), ("D", 4, 0, 0), ("C", 3, 1, 0),
            ("B", 2, 2, 0), ("A", 1, 1, 1),
        ])
        self.assertEqual(sum(row.frequency for row in ranks.by_frequency), 20)
        self.assertEqual([r.issue_id for r in ranks.critical], list("ABC"))
        view.issues["A"]["supporting_complaint_ids"].append("C01")
        view.issues = dict(reversed(view.issues.items()))
        self.assertEqual(require_reporting_ready(self.records[::-1], view), ranks)

    def test_frequency_then_name_then_id_break_severity_ties(self):
        for _, _, priority in self.records:
            priority.python_priority = "LOW"
        self.groups = [
            ("C", "Same", self.ids[:5]), ("A", "Zebra", self.ids[5:10]),
            ("B", "Same", self.ids[10:15]), ("D", "Alpha", self.ids[15:19]),
            ("E", "Alpha", self.ids[19:]),
        ]
        ranks = require_reporting_ready(self.records, self.reviewed())
        order = [r.issue_id for r in ranks.by_frequency]
        self.assertEqual(order, list("BCADE"))
        self.assertEqual([r.issue_id for r in ranks.critical], list("BCA"))

    def test_empty_and_short_analysis(self):
        self.groups = self.groups[:1] + [("B", "Billing", self.ids[:10])]
        view = self.reviewed()
        self.assertEqual(len(rank_issues(self.records, view).critical), 2)
        with self.assertRaisesRegex(ValueError, "Only 2 verified.*need 3"):
            require_reporting_ready(self.records, view)
        self.groups = self.ids = []
        empty = self.reviewed(parent=None, select=False)
        ranks = rank_issues([], empty)
        self.assertEqual((ranks.by_frequency, ranks.critical), ([], []))
        with self.assertRaisesRegex(ValueError, "Only 0 verified issues"):
            require_reporting_ready([], empty)

    def test_coverage_after_exclusions_and_overlap(self):
        with self.assertRaisesRegex(ValueError, "Missing verified.*C01"):
            view = self.reviewed(exclusions=[("A", None)])
            require_reporting_ready(self.records, view)
        view = self.reviewed()
        view.issues["B"]["supporting_complaint_ids"][0] = "C01"
        with self.assertRaisesRegex(ValueError, "C01 belongs to both"):
            require_reporting_ready(self.records, view)

    def test_repeated_id_alone_is_not_recurring(self):
        self.groups = [(key, "Test", [key, key]) for key in self.ids]
        with self.assertRaisesRegex(ValueError, "two distinct complaints"):
            require_reporting_ready(self.records, self.reviewed(parent="C01"))

    def test_original_sample_requirements(self):
        for field, value, reason in (
            ("customer_id", "U1", "need 20"),
            ("original_category", "OTHER", "two original categories"),
            ("original_priority", "LOW", "Missing original priorities"),
        ):
            with self.subTest(field=field):
                records = [record(i) for i in range(1, 21)]
                for complaint, _, _ in records:
                    setattr(complaint, field, value)
                with self.assertRaisesRegex(ValueError, reason):
                    require_reporting_ready(records, self.reviewed())

    def test_accepted_proposals_and_replies(self):
        for options, reason in (
            (dict(exclusions=[("R", None)]), "accepted recommendation"),
            (dict(exclusions=[("T", None)]), "accepted action"),
            (dict(exclusions=[("T", "proposed_owner")]), "owner"),
            (dict(exclusions=[("T", "timeframe")]), "timeframe"),
            (dict(parent="A"), "action.*recurring issue"),
            (dict(select=False), "accepted reply"),
        ):
            with self.subTest(options=options):
                with self.assertRaisesRegex(ValueError, reason):
                    view = self.reviewed(**options)
                    require_reporting_ready(self.records, view)
