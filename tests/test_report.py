import io
import json
import sys
import unittest
from contextlib import redirect_stderr, redirect_stdout
from pathlib import Path
from tempfile import TemporaryDirectory
from unittest.mock import patch

import main
from customer_support.ai_io import stage1_content, stage2_content
from customer_support.complaint_stats import calculate_summary
from customer_support.data_io import load_records
from customer_support.reporting import baseline


class ReportTests(unittest.TestCase):
    def setUp(self):
        temp = TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.root = Path(temp.name)
        self.report = self.root / "outputs/management_report.md"
        data = self.root / "data"
        data.mkdir()
        customers = ["customer_id,customer_name,customer_email,customer_phone"]
        complaints = [
            "complaint_id,customer_id,complaint_text,original_category,"
            "original_priority,customer_rating,channel,complaint_date,"
            "is_resolved,order_id,order_amount,resolution_description"
        ]
        groups = [
            ("Delay", "Late delivery", "DELIVERY", "MODERATE", 17),
            ("Unclear request", "Unclear", "OTHER", "LOW", 1),
            ("Double billing", "Charged twice", "PAYMENT", "HIGH", 2),
        ]
        issues, replies = [], []
        for name, text, category, priority, count in groups:
            members = []
            for _ in range(count):
                number = len(replies) + 1
                key = f"C{number:02}"
                members.append(key)
                customers.append(
                    f"USER{number},Private,{number}@example.com,000123"
                )
                status = "false,,,"
                if number == 20:
                    status = "true,ORD9,34.56,Fixed"
                complaints.append(
                    f"{key},USER{number},{text} SECRET,{category},{priority},"
                    f"3,CHAT,2026-01-01,{status}"
                )
                replies.append(dict(
                    complaint_id=key, category=category, priority=priority,
                    category_evidence=text, priority_evidence=text,
                    customer_expectation="Help", issue_summary="Fixture",
                    suggested_response="Sorry for the delay. Let’s check."
                    if number == 1 else "Unselected",
                ))
            issues.append(dict(
                issue_id=category, issue=name, category=category,
                supporting_complaint_ids=members, description=text,
                customer_expectation="Tracking update" if count == 17
                else "Help", potential_business_impact="Unsafe" if count == 1
                else "Repeat contacts",
            ))
        sources = {"customers": customers, "complaints": complaints}
        for name, rows in sources.items():
            path = data / f"{name}.csv"
            path.write_text("\n".join(rows), encoding="utf-8")
        records = load_records(data)
        processed = main.classify_records(records)
        analysis = dict(
            issues=issues,
            recommendations=[
                dict(recommendation_id="R", issue_id="DELIVERY",
                     recommendation="Improve tracking", rationale="Fewer calls"),
                dict(recommendation_id="X", issue_id="PAYMENT",
                     recommendation="Rejected", rationale="Unsupported"),
            ],
            action_plan=[
                dict(action_id=key + "1", recommendation_id=key, action=action,
                     proposed_owner="Support", timeframe="Next month",
                     expected_outcome="Fewer calls")
                for key, action in [("R", "Test alerts"), ("X", "Refund now")]
            ],
        )
        summary = calculate_summary(processed)
        for stage, content, result in (
            ("stage_1", stage1_content(records), {"complaints": replies}),
            ("stage_2", stage2_content(processed, summary), analysis),
        ):
            folder = self.root / "ai" / stage / "fixture"
            folder.mkdir(parents=True)
            (folder / "prompt.md").write_bytes(b"Test")
            (folder / "input.json").write_text(content, encoding="utf-8")
            (folder / "response.txt").write_bytes(json.dumps(result).encode())
        self.review = dict(
            stage_1_version="fixture", stage_2_version="fixture",
            review_completed=True, selected_response_ids=["C01"],
            excluded_findings=[
                dict(stage="stage_2", record_id="OTHER",
                     field="potential_business_impact", reason="Unsupported"),
                dict(stage="stage_2", record_id="X", field=None,
                     reason="Test"),
            ],
        )

    def snapshot(self):
        return {p: p.read_bytes() for p in self.root.rglob("*") if p.is_file()}

    def run_report(self, expected):
        path = self.root / "ai/review.json"
        path.write_bytes(json.dumps(self.review).encode())
        before = self.snapshot()
        err = io.StringIO()
        with (
            patch.object(main, "__file__", str(self.root / "main.py")),
            patch.object(sys, "argv", ["main.py", "report"]),
            redirect_stdout(io.StringIO()), redirect_stderr(err),
        ):
            status = main.main()
        self.assertEqual(status, expected, err.getvalue())
        if not expected:
            before[self.report] = self.report.read_bytes()
        self.assertEqual(self.snapshot(), before)
        return err.getvalue()

    def test_report_only_from_sources_and_reviewed_attempts(self):
        self.run_report(0)
        report = self.report.read_text(encoding="utf-8")
        self.assertEqual(
            [line[3:] for line in report.splitlines()
             if line.startswith("## ")],
            ["Customer support summary", "Complaint analysis",
             "Critical and recurring issues",
             "Recommendations and action plan",
             "Reliability and limitations"],
        )
        for fragment in (
            "20 customers submitted 20 complaints", "3.00 out of 5",
            "Resolved — 1 (5.00%)", "Unresolved — 19, including 1 HIGH",
            "CHAT — 20 (100.00%)", "DELIVERY — 17 (85.00%)",
            "HIGH — 2 (10.00%), 1 unresolved", "LOW — 0 (0.00%)",
            "MODERATE — 18 (90.00%), 18 unresolved", "review — 1",
            "1. **Double billing** — 1 unresolved HIGH, 2 HIGH overall",
            "2. **Delay**", "3. **Unclear request**",
            "Delay — 17 complaints\n- Double billing — 2 complaints",
            "Tracking update", "Potential impact — Repeat contacts",
            "**Delay** — Improve tracking", "Test alerts", "Support",
            "Next month", "Expected outcome — Fewer calls", "**C01** — Sorry",
            "Let’s check", "1 complaint.",
            "completed review", "fictional sample", "unsent",
        ):
            self.assertIn(fragment, report)
        for fragment in (
            "SECRET", "USER", "Private", "@example", "000123", "ORD9", "34.56",
            "Fixed", "Unsafe", "Rejected", "Refund now", "Unselected",
        ):
            self.assertNotIn(fragment, report)
        self.run_report(0)
        self.assertEqual(report, self.report.read_text(encoding="utf-8"))

    def test_failed_checks_preserve_every_file(self):
        self.report.parent.mkdir()
        self.report.write_bytes(b"prior")
        (self.report.parent / "processed_complaints.csv").write_bytes(b"old")
        self.review["review_completed"] = False
        self.assertIn("review_completed", self.run_report(1))
        self.review["review_completed"] = True
        self.review["selected_response_ids"] = []
        self.assertIn("accepted reply", self.run_report(1))
        (self.root / "ai/stage_2/fixture/input.json").write_bytes(b"{}")
        self.assertIn("stale input", self.run_report(1))

    def test_empty_baseline(self):
        lines = baseline(calculate_summary([]))
        self.assertIn("- EMAIL — 0 (N/A)", lines)
        self.assertIn("Resolved — 0 (N/A)", "\n".join(lines))
