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


class ValidateOnlyTests(unittest.TestCase):
    def setUp(self):
        temp = TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.root = Path(temp.name)
        data = self.root / "data"
        data.mkdir()
        (data / "customers.csv").write_bytes(
            b"customer_id,customer_name,customer_email,customer_phone\n"
            b"U1,Fixture,test@example.com,0001\n"
        )
        (data / "complaints.csv").write_bytes(
            b"complaint_id,customer_id,complaint_text,original_category,"
            b"original_priority,customer_rating,channel,complaint_date,"
            b"is_resolved,order_id,order_amount,resolution_description\n"
            b"C1,U1,Late delivery,DELIVERY,MODERATE,2,CHAT,2026-01-01,false,,,\n"
            b"C2,U1,Charged twice,PAYMENT,HIGH,1,CHAT,2026-01-02,false,,,\n"
        )
        records = load_records(data)
        processed = main.classify_records(records)
        self.first = self.root / "ai/stage_1/v2_retry_1"
        self.second = self.root / "ai/stage_2/v1"
        for directory in (self.first, self.second):
            directory.mkdir(parents=True)
            (directory / "prompt.md").write_bytes(b"Fixture")
        (self.first / "input.json").write_text(
            stage1_content(records), encoding="utf-8",
        )
        (self.second / "input.json").write_text(
            stage2_content(processed, calculate_summary(processed)),
            encoding="utf-8",
        )
        rows = [{
            "complaint_id": complaint.complaint_id,
            "category": complaint.original_category,
            "priority": complaint.original_priority,
            "category_evidence": "", "priority_evidence": "unmatched",
            "issue_summary": "Fixture", "customer_expectation": "Fixture",
            "suggested_response": "Fixture",
        } for _, complaint in records]
        self.save(self.first / "response.txt", {"complaints": rows})
        self.save(self.second / "response.txt", {
            "issues": [{
                "issue_id": "I1", "issue": "Fixture", "category": "DELIVERY",
                "description": "Fixture", "customer_expectation": "Fixture",
                "potential_business_impact": "Fixture",
                "supporting_complaint_ids": ["C1", "C2", "C1"],
            }],
            "recommendations": [], "action_plan": [],
        })
        self.review = self.root / "ai/review.json"
        self.ids = {"stage_1_version": "v2_retry_1", "stage_2_version": "v1"}
        self.save(self.review, self.ids)

    def save(self, path, value):
        path.write_text(json.dumps(value), encoding="utf-8")

    def snapshot(self):
        return {
            path: path.read_bytes() if path.is_file() else None
            for path in self.root.rglob("*")
        }

    def check_run(self, expected):
        before = self.snapshot()
        out, err = io.StringIO(), io.StringIO()
        with (
            patch.object(main, "__file__", str(self.root / "main.py")),
            patch.object(sys, "argv", ["main.py", "report", "--validate-only"]),
            redirect_stdout(out), redirect_stderr(err),
        ):
            status = main.main()
        self.assertEqual(self.snapshot(), before)
        self.assertEqual(status, expected, err.getvalue())
        if expected:
            self.assertIn("No files changed", err.getvalue())
            self.assertNotIn("passed", out.getvalue())
        return out.getvalue(), err.getvalue()

    def test_ids_alone_show_distinct_coverage_and_warnings(self):
        out, err = self.check_run(0)
        self.assertIn("Stage 1 v2_retry_1 coverage: 2/2", out)
        self.assertIn("Stage 2 v1 coverage: 2/2", out)
        self.assertIn("Automated checks passed only", out)
        for message in (
            "need 20", "C1: CATEGORY_QUOTE_EMPTY", "C2: PRIORITY_QUOTE_NOT_FOUND",
            "I1: repeated complaint C1", "I1: mixed Python categories",
            "empty recommendations", "empty action_plan",
        ):
            self.assertIn(message, err)

    def test_only_selections_matter_and_exports_are_ignored(self):
        (self.root / "outputs").mkdir()
        (self.root / "outputs/management_report.md").write_bytes(b"prior")
        for directory in (self.first, self.second):
            (directory.parent / "current_input.json").write_bytes(b"stale")
        for completed in (True, False, "unfinished"):
            self.save(self.review, dict(
                self.ids, review_completed=completed, excluded_findings=[],
                selected_response_ids=["C1"],
            ))
            self.check_run(0)
        (self.second / "response.txt").write_bytes(b"{}")
        out, err = self.check_run(1)
        self.assertIn("Stage 1 v2_retry_1 coverage", out)
        self.assertIn("Stage 2", err)

    def test_missing_or_malformed_review(self):
        self.review.unlink()
        for raw in (None, b"{", b"[]"):
            if raw is not None:
                self.review.write_bytes(raw)
            self.assertIn("review.json", self.check_run(1)[1])

    def test_exact_stage_scoped_ids(self):
        self.save(self.review, {})
        _, err = self.check_run(1)
        for key in self.ids:
            self.assertIn(key, err)
            for value in (None, 1, [], " ", "../v1", "v1 ", "V1", "absent"):
                with self.subTest(key=key, value=value):
                    self.save(self.review, {**self.ids, key: value})
                    self.assertIn(key, self.check_run(1)[1])

    def test_both_attempts_checked_independently(self):
        (self.first / "input.json").write_bytes(b"{}")
        out, err = self.check_run(1)
        self.assertIn("stale input", err)
        self.assertIn("Stage 2 v1 coverage", out)
        (self.second / "input.json").write_bytes(b"{}")
        self.assertEqual(self.check_run(1)[1].count("stale input"), 2)

    def test_invalid_sources_block_evidence_checks(self):
        (self.root / "data/customers.csv").write_bytes(b"")
        out, err = self.check_run(1)
        self.assertIn("customers.csv", err)
        self.assertNotIn("coverage", out)
