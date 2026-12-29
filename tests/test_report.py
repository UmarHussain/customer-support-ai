import io
import json
import sys
import unittest
from contextlib import chdir, redirect_stderr, redirect_stdout
from pathlib import Path
from tempfile import TemporaryDirectory
from unittest.mock import patch

import main
from customer_support.ai_io import stage1_content, stage2_content
from customer_support.complaint_stats import calculate_summary
from customer_support.data_io import load_records
from customer_support.reporting import baseline


class ReviewedProject(unittest.TestCase):
    def setUp(self):
        temp = TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.root = Path(temp.name).resolve()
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

    def run_command(self, expected, *args):
        err = io.StringIO()
        with (
            chdir(self.root.parent),
            patch.object(main, "__file__", str(self.root / "main.py")),
            patch.object(sys, "argv", ["main.py", *args]),
            patch("socket.socket", side_effect=AssertionError("Offline only")),
            redirect_stdout(io.StringIO()), redirect_stderr(err),
        ):
            status = main.main()
        self.assertEqual(status, expected, err.getvalue())
        return err.getvalue()


class ReportTests(ReviewedProject):
    def run_report(self, expected):
        path = self.root / "ai/review.json"
        path.write_bytes(json.dumps(self.review).encode())
        before = self.snapshot()
        message = self.run_command(expected, "report")
        if not expected:
            before[self.report] = self.report.read_bytes()
        self.assertEqual(self.snapshot(), before)
        return message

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


class OfflineReplayTests(ReviewedProject):
    files = (
        "outputs/original_customer_complaints.csv",
        "outputs/processed_complaints.csv",
        "ai/stage_1/current_input.json",
        "outputs/classification_comparison.csv",
        "outputs/discrepancies.csv",
        "outputs/agreement_summary.csv",
        "ai/stage_2/current_input.json",
        "outputs/management_report.md",
    )

    def setUp(self):
        super().setUp()
        self.decisions = self.root / "ai/review.json"
        self.decisions.write_bytes(json.dumps(self.review).encode())
        (self.root / "docs").mkdir()
        (self.root / "docs/VALIDATION.md").write_bytes(b"Author notes")

    def seed_old_files(self):
        self.report.parent.mkdir(exist_ok=True)
        for name in self.files:
            (self.root / name).write_bytes(b"old")

    def test_clean_replay_matches_repeat_and_individual_commands(self):
        before = self.snapshot()
        with (
            patch.object(main, "load_records", wraps=load_records) as load,
            patch.object(
                main, "calculate_summary", wraps=calculate_summary
            ) as stats,
            patch.object(
                main, "classify_records", wraps=main.classify_records
            ) as classify,
        ):
            self.run_command(0, "all")
        for operation in (load, stats, classify):
            operation.assert_called_once()
        replay = self.snapshot()
        self.assertEqual(replay.keys() - before.keys(),
                         {self.root / name for name in self.files})
        for path, content in before.items():
            self.assertEqual(replay[path], content)
        self.run_command(0, "all")
        self.assertEqual(self.snapshot(), replay)
        self.seed_old_files()
        self.run_command(0, "prepare")
        self.run_command(0, "compare", "--stage1", "fixture")
        self.run_command(0, "report")
        self.assertEqual(self.snapshot(), replay)

    def test_preflight_preserves_all_files(self):
        self.seed_old_files()
        complaints = self.root / "data/complaints.csv"
        source = complaints.read_bytes()
        draft = dict(self.review, review_completed=False)
        no_replies = dict(self.review, selected_response_ids=[])
        cases = [
            (complaints, source.replace(b"SECRET", b"Changed"), "Stage 1"),
            (complaints, source.replace(b"true,ORD9,34.56,Fixed", b"false,,,"),
             "Stage 2"),
            (self.decisions, json.dumps(draft).encode(), "review_completed"),
            (self.decisions, json.dumps(no_replies).encode(), "accepted reply"),
        ]
        for path, changed, reason in cases:
            with self.subTest(reason=reason):
                original = path.read_bytes()
                path.write_bytes(changed)
                before = self.snapshot()
                with patch.object(main, "replace_file") as write:
                    message = self.run_command(1, "all")
                write.assert_not_called()
                self.assertIn(reason, message)
                if path == complaints:
                    self.assertIn(f"Cannot validate {reason}", message)
                    self.assertIn("stale input", message)
                self.assertEqual(self.snapshot(), before)
                path.write_bytes(original)

    def test_failed_replacement_preserves_old_file_and_lists_progress(self):
        self.run_command(0, "all")
        complete = self.snapshot()
        self.seed_old_files()
        expected = self.snapshot()
        replace = Path.replace

        def fail_on_comparison(temporary, destination):
            if destination == self.root / self.files[3]:
                raise PermissionError("Locked")
            return replace(temporary, destination)

        with patch.object(Path, "replace", fail_on_comparison):
            message = self.run_command(1, "all")
        for name in self.files[:3]:
            expected[self.root / name] = complete[self.root / name]
        self.assertEqual(self.snapshot(), expected)
        lines = message.splitlines()
        self.assertIn("Refreshed: " + ", ".join(self.files[:3]), lines)
        self.assertIn("Unchanged: " + ", ".join(self.files[3:]), lines)
        self.assertIn(f"Cannot write {self.files[3]}: Locked", message)
