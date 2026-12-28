import json
import unittest
from dataclasses import replace
from datetime import date
from pathlib import Path
from tempfile import TemporaryDirectory

from customer_support.ai_io import stage1_content
from customer_support.ai_validation import validate_stage1
from customer_support.models import Complaint, Customer
from main import load_stage1


class Stage1Tests(unittest.TestCase):
    def setUp(self):
        temporary = TemporaryDirectory()
        self.addCleanup(temporary.cleanup)
        self.project = Path(temporary.name)
        customer = Customer("C01", "Fixture", "fixture@example.com", "0001")
        complaint = Complaint(
            "CMP01", "C01", "Late! Still waiting.", "DELIVERY", "MODERATE",
            2, "CHAT", date(2026, 1, 1), False, None, None, None,
        )
        self.records = [(customer, complaint)]
        self.row = {
            "complaint_id": "CMP01", "category": "DELIVERY", "priority": "MODERATE",
            "issue_summary": "Fixture summary", "category_evidence": "Late!",
            "priority_evidence": "Still waiting.", "customer_expectation": "Fixture expectation",
            "suggested_response": "Fixture response",
        }
        self.directory = self.project / "ai/stage_1/v1_retry_1"
        self.directory.mkdir(parents=True)
        self.prompt = self.directory / "prompt.md"
        self.prompt.write_bytes(b"Fixture prompt\r\n")
        self.snapshot = self.directory / "input.json"
        self.snapshot.write_text(stage1_content(self.records), encoding="utf-8")
        self.response = self.directory / "response.txt"
        self.response.write_text(json.dumps({"complaints": [self.row]}), encoding="utf-8")

    def load(self, **kwargs):
        return load_stage1(self.project, "v1_retry_1", self.records, **kwargs)

    def test_named_retry_and_exact_prompt(self):
        result, warnings = self.load(expected_prompt="Fixture prompt\r\n")
        self.assertEqual(result, {"CMP01": self.row})
        self.assertEqual(warnings, {"CMP01": []})
        with self.assertRaisesRegex(ValueError, "prompt mismatch"):
            self.load(expected_prompt="Fixture prompt\n")
        with self.assertRaisesRegex(ValueError, "v1"):
            load_stage1(self.project, "v1", self.records)

    def test_snapshot_drift_and_excluded_metadata(self):
        customer, complaint = self.records[0]
        self.records = [(customer, replace(complaint, original_priority="HIGH", customer_rating=5))]
        self.load()
        self.records = [(customer, replace(complaint, complaint_text="Different text"))]
        before = self.snapshot.read_bytes()
        with self.assertRaisesRegex(ValueError, "stale input"):
            self.load()
        self.assertEqual(self.snapshot.read_bytes(), before)

    def test_missing_files(self):
        for path in (self.prompt, self.snapshot, self.response):
            with self.subTest(path=path):
                before = path.read_bytes()
                path.unlink()
                with self.assertRaisesRegex(ValueError, path.name):
                    self.load()
                path.write_bytes(before)

    def test_invalid_raw_responses_stay_unchanged(self):
        for raw in (b"```json\n{}\n```", b"Here is {}", b'{\n"x":}', b'[]', b'null', b'{"x":NaN}', b'\xff'):
            with self.subTest(raw=raw):
                self.response.write_bytes(raw)
                with self.assertRaisesRegex(ValueError, "response.txt"):
                    self.load()
                self.assertEqual(self.response.read_bytes(), raw)
        self.response.write_bytes(b'{\n"x":}')
        with self.assertRaisesRegex(ValueError, "line 2, column 5"):
            self.load()

    def test_invalid_shapes_and_coverage(self):
        invalid = [None, {}, {"complaints": {}}, {"complaints": [1]},
                   {"complaints": []}, {"complaints": [self.row, self.row]}]
        for field in self.row:
            missing = dict(self.row)
            del missing[field]
            invalid.append({"complaints": [missing]})
            invalid.append({"complaints": [dict(self.row, **{field: 1})]})
            if not field.endswith("_evidence"):
                invalid.append({"complaints": [dict(self.row, **{field: " "})]})
        for field, value in (("category", "UNKNOWN"), ("priority", "URGENT"),
                             ("complaint_id", "UNKNOWN")):
            invalid.append({"complaints": [dict(self.row, **{field: value})]})
        for response in invalid:
            with self.subTest(response=response), self.assertRaises(ValueError):
                self.load(provider=lambda request: response)

    def test_callable_and_quote_warnings(self):
        def fixture(request):
            self.assertEqual(request.stage, "stage_1")
            self.assertEqual(request.evidence_id, "v1_retry_1")
            self.assertEqual(request.prompt, "Fixture prompt\r\n")
            self.assertEqual(request.input_data, json.loads(stage1_content(self.records)))
            return {"complaints": [dict(self.row, category_evidence="", priority_evidence="Waiting")]}

        results, warnings = self.load(provider=fixture)
        self.assertEqual(results["CMP01"]["priority_evidence"], "Waiting")
        self.assertEqual(warnings["CMP01"], ["CATEGORY_QUOTE_EMPTY", "PRIORITY_QUOTE_NOT_FOUND"])
        row = dict(self.row, category_evidence="late!", priority_evidence="")
        _, warnings = validate_stage1({"complaints": [row]}, {"CMP01": "Late! Still waiting."})
        self.assertEqual(warnings["CMP01"], ["CATEGORY_QUOTE_NOT_FOUND", "PRIORITY_QUOTE_EMPTY"])
