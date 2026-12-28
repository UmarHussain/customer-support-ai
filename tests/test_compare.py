import csv
import io
import json
import sys
import unittest
from contextlib import redirect_stderr, redirect_stdout
from pathlib import Path
from tempfile import TemporaryDirectory
from unittest.mock import patch

import main
from customer_support.validation import CATEGORIES, PRIORITIES


class CompareTests(unittest.TestCase):
    def setUp(self):
        temp = TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.root = Path(temp.name)
        data = self.root / "data"
        data.mkdir()
        (data / "customers.csv").write_text(
            "customer_id,customer_name,customer_email,customer_phone\n"
            "U01,Fixture,example@example.com,0001\n", encoding="utf-8",
        )
        (data / "complaints.csv").write_text(
            "complaint_id,customer_id,complaint_text,original_category,"
            "original_priority,customer_rating,channel,complaint_date,"
            "is_resolved,order_id,order_amount,resolution_description\n"
            'C02,U01,"Late delivery, again.",DELIVERY,MODERATE,2,CHAT,'
            "2026-01-02,false,,,\n"
            'C01,U01,"Late delivery, again.",DELIVERY,MODERATE,3,EMAIL,'
            "2026-01-01,true,O01,12.30,Delivered\n", encoding="utf-8",
        )
        complaints = [
            {"complaint_id": key, "complaint_text": "Late delivery, again."}
            for key in ("C01", "C02")
        ]
        self.quote = '  "Late",\nagain.  '
        for attempt in ("v1", "v1_retry_1"):
            directory = self.root / "ai/stage_1" / attempt
            directory.mkdir(parents=True)
            (directory / "prompt.md").write_text("Synthetic", encoding="utf-8")
            (directory / "input.json").write_text(
                json.dumps({"complaints": complaints}), encoding="utf-8",
            )
            rows = []
            for item in reversed(complaints):
                differs = attempt == "v1" and item["complaint_id"] == "C02"
                rows.append({
                    "complaint_id": item["complaint_id"],
                    "category": "PAYMENT" if differs else "DELIVERY",
                    "priority": "MODERATE", "category_evidence": self.quote,
                    "priority_evidence": "", "issue_summary": "Fixture",
                    "customer_expectation": "Fixture",
                    "suggested_response": "Fixture",
                })
            (directory / "response.txt").write_text(
                json.dumps({"complaints": rows}), encoding="utf-8",
            )
        self.stage2 = self.root / "ai/stage_2/current_input.json"

    def invoke(self, *args):
        out, err = io.StringIO(), io.StringIO()
        with (
            patch.object(main, "__file__", str(self.root / "main.py")),
            patch.object(sys, "argv", ["main.py", "compare", *args]),
            redirect_stdout(out), redirect_stderr(err),
        ):
            status = main.main()
        self.stdout = out.getvalue()
        self.stderr = err.getvalue()
        return status

    def read_csv(self, name):
        path = self.root / "outputs" / name
        with path.open(encoding="utf-8", newline="") as source:
            return list(csv.reader(source))

    def test_exports_and_retry(self):
        self.assertEqual(self.invoke("--stage1", "v1"), 0, self.stderr)
        self.assertIn("Submission warning", self.stderr)
        self.assertIn("C01: CATEGORY_QUOTE_NOT_FOUND", self.stderr)
        header, first, second = self.read_csv("classification_comparison.csv")
        labels = (
            "original_category python_category ai_category category_comparison "
            "original_priority python_priority ai_priority priority_comparison"
        ).split()
        self.assertEqual(header, ["complaint_id", *labels, "ai_validation_warnings"])
        self.assertEqual([first[0], second[0]], ["C01", "C02"])
        self.assertEqual(first[-1], "CATEGORY_QUOTE_NOT_FOUND | PRIORITY_QUOTE_EMPTY")
        fields, row = self.read_csv("discrepancies.csv")
        self.assertEqual(fields, [
            "complaint_id", "complaint_text", *labels, "python_category_evidence",
            "python_competing_category_evidence", "python_priority_evidence",
            "priority_review_required", "ai_category_evidence",
            "ai_priority_evidence", "ai_validation_warnings", "observations",
        ])
        self.assertEqual(row[:2], ["C02", "Late delivery, again."])
        self.assertEqual(row[10:17], [
            "late delivery", "", "MODERATE: late", "false", self.quote, "", first[-1],
        ])
        header, *metrics = self.read_csv("agreement_summary.csv")
        self.assertEqual(header, [
            "comparison", "dimension", "matching_records", "total_records",
            "agreement_percentage",
        ])
        expected = []
        for pair in ("PYTHON_AI", "PYTHON_ORIGINAL", "AI_ORIGINAL"):
            for dimension in ("CATEGORY", "PRIORITY"):
                half = dimension == "CATEGORY" and pair != "PYTHON_ORIGINAL"
                expected.append([pair, dimension, "1" if half else "2",
                                 "2", "50.00" if half else "100.00"])
        self.assertEqual(metrics, expected)
        self.assertEqual(self.stdout.splitlines()[1:], [
            f"{r[0]} {r[1]}: {r[4]}%" for r in expected
        ])
        before = self.stage2.read_bytes()
        payload = json.loads(before)
        self.assertEqual(set(payload), {"statistics", "complaints"})
        self.assertEqual(payload["statistics"], {
            "total_complaints": 2, "resolved_count": 1, "unresolved_count": 1,
            "category_counts": {**dict.fromkeys(CATEGORIES, 0), "DELIVERY": 2},
            "priority_counts": {**dict.fromkeys(PRIORITIES, 0), "MODERATE": 2},
        })
        self.assertEqual(len(payload["complaints"]), 2)
        for item, key in zip(payload["complaints"], ("C01", "C02")):
            self.assertIs(item["is_resolved"], key == "C01")
            self.assertEqual(item, {
                "complaint_id": key, "complaint_text": "Late delivery, again.",
                "python_category": "DELIVERY", "python_priority": "MODERATE",
                "is_resolved": key == "C01",
            })
        self.assertEqual(self.invoke("--stage1", "v1_retry_1"), 0)
        self.assertEqual(self.stage2.read_bytes(), before)
        self.assertEqual(self.read_csv("discrepancies.csv"), [fields])

    def test_invalid_selection_preserves_files(self):
        self.assertEqual(self.invoke("--stage1", "v1"), 0)
        paths = [self.stage2, *(self.root / "outputs").glob("*.csv")]
        before = [path.read_bytes() for path in paths]
        with self.assertRaises(SystemExit) as error:
            self.invoke()
        self.assertEqual(error.exception.code, 2)
        self.assertEqual(self.invoke("--stage1", "missing"), 1)
        snapshot = self.root / "ai/stage_1/v1/input.json"
        snapshot.write_bytes(b"{}")
        self.assertEqual(self.invoke("--stage1", "v1"), 1)
        self.assertIn("stale input", self.stderr)
        self.assertEqual([path.read_bytes() for path in paths], before)

    def test_failed_replacement_reports_partial_refresh(self):
        self.assertEqual(self.invoke("--stage1", "v1"), 0)
        previous = self.read_csv("discrepancies.csv")
        replace = Path.replace

        def fail_second(path, target):
            if target.name == "discrepancies.csv":
                raise PermissionError("fixture")
            return replace(path, target)

        with patch.object(Path, "replace", fail_second):
            self.assertEqual(self.invoke("--stage1", "v1_retry_1"), 1)
        self.assertIn("Refreshed: outputs/classification_comparison.csv\n", self.stderr)
        self.assertIn("Unchanged: outputs/discrepancies.csv, "
                      "outputs/agreement_summary.csv, ai/stage_2/current_input.json",
                      self.stderr)
        self.assertEqual(self.read_csv("discrepancies.csv"), previous)
