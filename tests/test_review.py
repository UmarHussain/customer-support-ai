import json
import unittest
from copy import deepcopy
from datetime import date
from pathlib import Path
from tempfile import TemporaryDirectory

from customer_support.ai_io import (
    read_json_object, stage1_content, stage2_content,
)
from customer_support.ai_validation import apply_review
from customer_support.comparison import compare_classifications
from customer_support.complaint_stats import calculate_summary
from customer_support.models import Complaint, Customer
from main import classify_records, load_stage1, load_stage2


def exclusion(key, field, stage="stage_2"):
    return {
        "stage": stage, "record_id": key, "field": field, "reason": "Fixture",
    }


class ReviewTests(unittest.TestCase):
    def setUp(self):
        temp = TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        root = Path(temp.name)
        customer = Customer("U1", "Fixture", "fixture@example.com", "0001")
        records = []
        rows = []
        issues = []
        for number, text in enumerate(("Late delivery", "Missing parcel"), 1):
            key = f"C{number}"
            records.append((customer, Complaint(
                key, "U1", text, "DELIVERY", "MODERATE", 2, "CHAT",
                date(2026, 1, 1), False, None, None, None,
            )))
            rows.append({
                "complaint_id": key, "category": "OTHER", "priority": "LOW",
                "category_evidence": text, "priority_evidence": "",
                "issue_summary": text, "customer_expectation": "Update",
                "suggested_response": f"Draft {number}",
            })
            issues.append({
                "issue_id": f"I{number}", "issue": text,
                "category": "DELIVERY",
                "description": text, "supporting_complaint_ids": [key],
                "customer_expectation": "Update",
                "potential_business_impact": "Churn",
            })
        graph = {
            "issues": issues,
            "recommendations": [{
                "recommendation_id": key, "issue_id": parent,
                "recommendation": "Check tracking", "rationale": "Find delays",
            } for key, parent in (("R1", "I1"), ("R2", "I1"), ("R3", "I2"))],
            "action_plan": [{
                "action_id": key, "recommendation_id": parent,
                "action": "Check logs", "proposed_owner": "Support",
                "timeframe": "Daily", "expected_outcome": "Earlier detection",
            } for key, parent in (
                ("A1", "R1"), ("A2", "R1"), ("A3", "R2"), ("A4", "R3"),
            )],
        }
        self.processed = classify_records(records)
        summary = calculate_summary(self.processed)
        self.ai = root / "ai"
        for name, snapshot, response in (
            ("stage_1/v2_retry_1", stage1_content(records),
             {"complaints": rows}),
            ("stage_2/v1", stage2_content(self.processed, summary), graph),
        ):
            directory = self.ai / name
            directory.mkdir(parents=True)
            (directory / "prompt.md").write_bytes(b"Fixture")
            (directory / "input.json").write_text(snapshot, encoding="utf-8")
            (directory / "response.txt").write_text(
                json.dumps(response), encoding="utf-8",
            )
        self.first, self.warnings = load_stage1(root, "v2_retry_1", records)
        self.second = load_stage2(root, "v1", records)
        self.review = {
            "stage_1_version": "v2_retry_1", "stage_2_version": "v1",
            "review_completed": True, "excluded_findings": [],
            "selected_response_ids": ["C1"],
        }

    def apply(self, review):
        inputs = (review, self.first, self.second)
        before = deepcopy(inputs)
        try:
            return apply_review(
                *inputs, stage_1_version="v2_retry_1", stage_2_version="v1",
            )
        finally:
            self.assertEqual(inputs, before)

    def snapshot(self):
        return {p: p.read_bytes() for p in self.ai.rglob("*") if p.is_file()}

    def test_completed_review_accepts_unlisted_findings(self):
        result = self.apply(self.review)
        self.assertEqual(result.complaints, self.first)
        self.assertEqual(result.selected_responses, {"C1": "Draft 1"})
        self.assertEqual(result.issues, self.second.issues)
        self.assertEqual(result.recommendations, self.second.recommendations)
        self.assertEqual(result.actions, self.second.actions)
        self.assertEqual(result.complaint_issues, self.second.complaint_issues)

    def test_saved_review_and_raw_comparisons_stay_intact(self):
        path = self.ai / "review.json"
        with self.assertRaisesRegex(ValueError, "review.json"):
            read_json_object(path)
        self.review["excluded_findings"] = [
            exclusion("C1", "category", "stage_1"),
            exclusion("C1", "category_evidence", "stage_1"),
            exclusion("C2", None, "stage_1"),
        ]
        path.write_text(json.dumps(self.review), encoding="utf-8")
        before = self.snapshot()
        args = self.processed, self.first, self.warnings
        baseline = compare_classifications(*args)
        result = self.apply(read_json_object(path))
        self.assertEqual(set(result.complaints), {"C1"})
        self.assertNotIn("category", result.complaints["C1"])
        self.assertNotIn("category_evidence", result.complaints["C1"])
        self.assertEqual(result.selected_responses, {"C1": "Draft 1"})
        self.assertEqual(result.complaint_issues, {"C1": "I1", "C2": "I2"})
        self.assertEqual(compare_classifications(*args), baseline)
        self.assertEqual(self.snapshot(), before)

        self.review["selected_response_ids"] = ["C2"]
        path.write_text(json.dumps(self.review), encoding="utf-8")
        before = self.snapshot()
        with self.assertRaisesRegex(ValueError, "excluded reply C2"):
            self.apply(read_json_object(path))
        self.assertEqual(self.snapshot(), before)

    def test_required_keys_types_and_exact_pair(self):
        invalid = [None, []]
        for key in self.review:
            missing = self.review.copy()
            del missing[key]
            invalid.append(missing)
        for key, values in (
            ("review_completed", (False, "false", "true", 1, None)),
            ("stage_1_version", ("v2", "V2_retry_1", [], None)),
            ("stage_2_version", ("v1 ", "v2", "", 1)),
            ("excluded_findings", (None, {}, "C1", [False])),
            ("selected_response_ids", (None, {}, "C1", [1], [[]], ["I1"],
                                       ["C1", "C1"])),
        ):
            for value in values:
                invalid.append({**self.review, key: value})
        for review in invalid:
            with self.subTest(review=review), self.assertRaisesRegex(
                ValueError, "review.json",
            ):
                self.apply(review)

    def test_invalid_exclusions_even_below_a_rejected_issue(self):
        valid = exclusion("R1", "rationale")
        invalid = []
        for key in valid:
            missing = valid.copy()
            del missing[key]
            invalid.append(missing)
        for key, values in (
            ("stage", ("stage_3", "stage_1", [])),
            ("record_id", ("unknown", "C1", [])),
            ("field", ("unknown", "action", "", [], 1)),
            ("reason", (" \t", None, 1)),
        ):
            for value in values:
                invalid.append({**valid, key: value})
        for decision in invalid:
            with self.subTest(decision=decision), self.assertRaisesRegex(
                ValueError, "excluded_findings",
            ):
                self.apply(dict(self.review, excluded_findings=[
                    exclusion("I1", None), decision,
                ]))

    def test_ids_links_and_membership_are_protected(self):
        for decision in (
            exclusion("C1", "complaint_id", "stage_1"),
            exclusion("I1", "issue_id"),
            exclusion("I1", "supporting_complaint_ids"),
            exclusion("R1", "recommendation_id"), exclusion("R1", "issue_id"),
            exclusion("A1", "action_id"), exclusion("A1", "recommendation_id"),
        ):
            with self.subTest(decision=decision), self.assertRaisesRegex(
                ValueError, "cannot exclude",
            ):
                self.apply(dict(self.review, excluded_findings=[decision]))

    def test_selected_reply_conflicts(self):
        for field in (None, "suggested_response"):
            self.review["excluded_findings"] = [
                exclusion("C1", field, "stage_1"),
            ]
            with self.assertRaisesRegex(ValueError, "excluded reply C1"):
                self.apply(self.review)
            result = self.apply(dict(self.review, selected_response_ids=[]))
            self.assertEqual(result.selected_responses, {})
            self.assertNotIn(
                "suggested_response", result.complaints.get("C1", {}),
            )

    def test_narrative_omissions_preserve_links_and_independent_copies(self):
        self.review["excluded_findings"] = [
            exclusion("I1", "customer_expectation"),
            exclusion("I1", "potential_business_impact"),
            exclusion("R1", "rationale"), exclusion("A1", "expected_outcome"),
        ]
        result = self.apply(self.review)
        self.assertNotIn("customer_expectation", result.issues["I1"])
        self.assertNotIn("potential_business_impact", result.issues["I1"])
        self.assertNotIn("rationale", result.recommendations["R1"])
        self.assertNotIn("expected_outcome", result.actions["A1"])
        self.assertEqual(result.actions["A1"]["recommendation_id"], "R1")
        self.assertEqual(result.recommendations["R1"]["issue_id"], "I1")
        members = result.issues["I1"]["supporting_complaint_ids"]
        self.assertEqual(members, ["C1"])
        self.assertIsNot(
            members, self.second.issues["I1"]["supporting_complaint_ids"],
        )

    def test_rejection_cascades_only_to_descendants(self):
        for key, essential, issues, recommendations, actions in (
            ("I1", "issue", {"I2"}, {"R3"}, {"A4"}),
            ("R1", "recommendation", {"I1", "I2"}, {"R2", "R3"}, {"A3", "A4"}),
            ("A1", "action", {"I1", "I2"}, {"R1", "R2", "R3"},
             {"A2", "A3", "A4"}),
        ):
            for field in (None, essential):
                with self.subTest(key=key, field=field):
                    self.review["excluded_findings"] = [exclusion(key, field)]
                    result = self.apply(self.review)
                    self.assertEqual(set(result.issues), issues)
                    self.assertEqual(
                        set(result.recommendations), recommendations,
                    )
                    self.assertEqual(set(result.actions), actions)
                    expected = self.second.complaint_issues
                    if key == "I1":
                        expected = {"C2": "I2"}
                    self.assertEqual(result.complaint_issues, expected)
                    self.assertEqual(
                        result.selected_responses, {"C1": "Draft 1"},
                    )
