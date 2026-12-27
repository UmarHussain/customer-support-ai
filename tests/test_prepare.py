import csv
import io
import json
import shutil
import subprocess
import sys
import unittest
from datetime import date
from decimal import Decimal
from pathlib import Path
from tempfile import TemporaryDirectory
from contextlib import redirect_stdout, redirect_stderr
from unittest.mock import patch

from customer_support.data_io import load_records
from main import prepare

ROOT = Path(__file__).resolve().parents[1]


class PrepareTests(unittest.TestCase):
    def setUp(self):
        temp = TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.project = Path(temp.name) / "project"
        self.data = self.project / "data"
        self.data.mkdir(parents=True)
        (self.data / "customers.csv").write_text(
            "customer_id,customer_name,customer_email,customer_phone\n"
            "U02,Sam,sam@example.com,0002\n"
            "U01,Zoë,zoe@example.com,0001\n",
            encoding="utf-8",
        )
        (self.data / "complaints.csv").write_text(
            "complaint_id,customer_id,complaint_text,original_category,"
            "original_priority,customer_rating,channel,complaint_date,"
            "is_resolved,order_id,order_amount,resolution_description\n"
            "C03,U01,Still late!,delivery,high,1,chat,2026-01-03,FALSE,,,\n"
            "C01,U01,\"  Late, again.  \",DELIVERY,MODERATE,2,EMAIL,"
            "2026-01-01,True,O01,12.30,Delivered\n"
            "C02,U02,Login issue,ACCOUNT,LOW,4,PHONE,2026-01-02,false,,,\n",
            encoding="utf-8",
        )

    def test_typed_records(self):
        first, second, last = load_records(self.data)
        customer, complaint = first
        self.assertEqual(customer.customer_phone, "0001")
        self.assertEqual(complaint.customer_rating, 2)
        self.assertEqual(complaint.complaint_date, date(2026, 1, 1))
        self.assertEqual(complaint.order_id, "O01")
        self.assertEqual(complaint.order_amount, Decimal("12.30"))
        self.assertIs(complaint.is_resolved, True)
        self.assertEqual(complaint.resolution_description, "Delivered")
        self.assertEqual(second[0].customer_name, "Sam")
        self.assertIs(last[0], customer)
        unresolved = last[1]
        self.assertEqual(unresolved.channel, "CHAT")
        self.assertIs(unresolved.is_resolved, False)
        self.assertIsNone(unresolved.order_id)
        self.assertIsNone(unresolved.order_amount)
        self.assertIsNone(unresolved.resolution_description)

    def run_cli(self, *args):
        return subprocess.run(
            [sys.executable, "-X", "utf8", "main.py", *args],
            cwd=ROOT, capture_output=True, encoding="utf-8",
        )

    def prepare_copy(self):
        shutil.copy(ROOT / "main.py", self.project)
        shutil.copytree(
            ROOT / "customer_support", self.project / "customer_support",
            ignore=shutil.ignore_patterns("__pycache__"),
        )
        return subprocess.run(
            [sys.executable, "-X", "utf8", self.project / "main.py", "prepare"],
            cwd=self.project.parent, capture_output=True, encoding="utf-8",
        )

    def test_invalid_source_stops_prepare(self):
        self.assertEqual(self.prepare_copy().returncode, 0)
        before = self.export_bytes()
        path = self.data / "complaints.csv"
        path.write_text(path.read_text().replace("high", "urgent"))
        with (
            redirect_stdout(io.StringIO()) as stdout,
            redirect_stderr(io.StringIO()) as stderr,
        ):
            result = prepare(self.project)
        self.assertEqual(result, 1)
        self.assertEqual(stdout.getvalue(), "")
        self.assertIn(
            "complaints.csv row 2: original_priority", stderr.getvalue()
        )
        self.assertIn("No files changed", stderr.getvalue())
        self.assertEqual(self.export_bytes(), before)

    def export_bytes(self):
        return [path.read_bytes() for path in self.export_paths()]

    def export_paths(self):
        return [self.project / name for name in (
            "outputs/original_customer_complaints.csv",
            "outputs/processed_complaints.csv",
            "ai/stage_1/current_input.json",
        )]

    def test_exports(self):
        source = self.data / "complaints.csv"
        source.write_text(source.read_text(encoding="utf-8").replace(
            '  Late, again.  ', '  Late, ""again"".\nUnknown charge.  '
        ).replace('12.30', '0'), encoding="utf-8", newline="")
        before = [p.read_bytes() for p in self.data.glob("*.csv")]
        result = self.prepare_copy()
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertIn("Submission warning", result.stderr)
        first, second, third = self.export_paths()
        with first.open(encoding="utf-8", newline="") as handle:
            reader = csv.DictReader(handle)
            originals = list(reader)
            self.assertEqual(reader.fieldnames, [
                "complaint_id", "customer_id", "customer_name", "complaint_text",
                "original_category", "original_priority", "customer_rating",
                "channel", "complaint_date", "is_resolved", "order_id",
                "order_amount", "resolution_description",
            ])
        with second.open(encoding="utf-8", newline="") as handle:
            reader = csv.DictReader(handle)
            processed = list(reader)
            self.assertEqual(reader.fieldnames, list(originals[0]) + [
                "cleaned_complaint_text", "python_category", "python_priority",
                "category_evidence", "competing_category_evidence",
                "priority_evidence", "priority_review_required",
            ])
        self.assertEqual(
            [r['complaint_id'] for r in originals], ['C01', 'C02', 'C03']
        )
        self.assertEqual(originals[0]['customer_name'], 'Zoë')
        self.assertEqual(
            originals[0]['complaint_text'], '  Late, "again".\nUnknown charge.  '
        )
        self.assertEqual(originals[0]['order_amount'], '0.00')
        self.assertEqual(originals[1]['order_amount'], '')
        self.assertEqual(originals[0]['is_resolved'], 'true')
        self.assertEqual(originals[1]['is_resolved'], 'false')
        self.assertEqual(originals[0]['complaint_date'], '2026-01-01')
        for original, prediction in zip(originals, processed):
            self.assertEqual(original, {key: prediction[key] for key in original})
        self.assertIn(' | ', processed[0]['priority_evidence'])
        self.assertEqual(json.loads(third.read_text(encoding='utf-8')), {
            'complaints': [
                {key: row[key] for key in ('complaint_id', 'complaint_text')}
                for row in originals
            ]
        })
        exported = self.export_bytes()
        with redirect_stdout(io.StringIO()), redirect_stderr(io.StringIO()):
            self.assertEqual(prepare(self.project), 0)
        self.assertEqual(self.export_bytes(), exported)
        self.assertEqual(
            [p.read_bytes() for p in self.data.glob('*.csv')], before
        )

    def test_write_failure(self):
        self.assertEqual(self.prepare_copy().returncode, 0)
        paths = self.export_paths()
        for path in paths:
            path.write_bytes(b'previous')
        before = [p.read_bytes() for p in self.data.glob('*.csv')]
        original_replace = Path.replace

        def fail_second(path, target):
            if target == paths[1]:
                raise PermissionError('simulated replacement failure')
            return original_replace(path, target)

        with (
            patch.object(Path, 'replace', fail_second),
            redirect_stdout(io.StringIO()),
            redirect_stderr(io.StringIO()) as stderr,
        ):
            self.assertEqual(prepare(self.project), 1)
        self.assertNotEqual(paths[0].read_bytes(), b'previous')
        self.assertEqual(paths[1].read_bytes(), b'previous')
        self.assertEqual(paths[2].read_bytes(), b'previous')
        self.assertIn(
            'Refreshed: outputs/original_customer_complaints.csv',
            stderr.getvalue(),
        )
        self.assertIn(
            'Unchanged: outputs/processed_complaints.csv, ai/stage_1/current_input.json',
            stderr.getvalue(),
        )
        self.assertEqual(set(paths[1].parent.iterdir()), set(paths[:2]))
        self.assertEqual(
            [p.read_bytes() for p in self.data.glob('*.csv')], before
        )

    def test_prepare_from_another_directory(self):
        result = self.prepare_copy()
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertIn("Submission warning: 2 customers", result.stderr)
        self.assertIn("HIGH 1, MODERATE 1, LOW 1", result.stderr)
        first, second, third, summary = result.stdout.rstrip().split("\n\n")
        self.assertIn("Represented customers: 2", summary)
        self.assertIn("Total complaints: 3", summary)
        self.assertIn("Mean rating: 2.33", summary)
        self.assertIn("Resolution rate: 33.33%", summary)
        self.assertIn("Complaint ID: C01", first)
        self.assertIn("Customer: U01 - Zoë", first)
        self.assertIn("Complaint:   Late, again.  ", first)
        self.assertIn("Original priority: MODERATE", first)
        self.assertIn("Complaint ID: C02", second)
        self.assertIn("Customer: U02 - Sam", second)
        self.assertIn("Complaint ID: C03", third)
        self.assertIn("Customer: U01 - Zoë", third)
        self.assertIn("Original category: DELIVERY", third)
        self.assertIn("Original priority: HIGH", third)
        self.assertIn("Complaint: Still late!", third)
        self.assertNotIn("example.com", result.stdout)
        self.assertNotIn("0001", result.stdout)

    def test_category_ignores_labels_and_metadata(self):
        path = self.data / "complaints.csv"
        wording = "  Broken! Cannot LOG-IN.  "
        path.write_text(
            path.read_text().replace("  Late, again.  ", wording)
            .replace("Login issue", wording), encoding="utf-8"
        )
        result = self.prepare_copy()
        self.assertEqual(result.returncode, 0, result.stderr)
        first, second, _, _ = result.stdout.rstrip().split("\n\n")
        for block in (first, second):
            self.assertIn(f"Complaint: {wording}\n", block)
            self.assertIn("Cleaned text: broken cannot log in", block)
            self.assertIn("Python category: ACCOUNT", block)
            self.assertIn("Category evidence: cannot log in", block)
            self.assertIn("Competing evidence: PRODUCT_DEFECT: broken", block)

    def test_priority_ignores_labels_and_metadata(self):
        path = self.data / "complaints.csv"
        wording = "An unknown charge and please update my email"
        path.write_text(
            path.read_text().replace("  Late, again.  ", wording)
            .replace("Login issue", wording), encoding="utf-8"
        )
        result = self.prepare_copy()
        self.assertEqual(result.returncode, 0, result.stderr)
        first, second, _, _ = result.stdout.rstrip().split("\n\n")
        for block in (first, second):
            self.assertIn("Python priority: HIGH", block)
            self.assertIn("HIGH: unknown charge", block)
            self.assertIn("LOW: please update", block)
            self.assertIn("Priority review required: False", block)

    def test_help_and_unknown_command(self):
        help_result = self.run_cli("--help")
        self.assertEqual(help_result.returncode, 0)
        self.assertIn("prepare", help_result.stdout)
        invalid = self.run_cli("unknown")
        self.assertNotEqual(invalid.returncode, 0)
        self.assertIn("unknown", invalid.stderr)
