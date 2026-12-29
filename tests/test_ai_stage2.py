import json
import unittest
from copy import deepcopy
from dataclasses import replace
from datetime import date
from pathlib import Path
from tempfile import TemporaryDirectory

from customer_support.ai_io import stage1_content
from customer_support.ai_validation import validate_stage2
from customer_support.models import Complaint, Customer
from customer_support.validation import CATEGORIES, PRIORITIES
from main import load_stage1, load_stage2


def fixture_graph():
    issue = {
        "issue_id": "I1", "issue": "Delay", "category": "DELIVERY",
        "description": "Late delivery", "supporting_complaint_ids": ["C1"],
        "customer_expectation": "Update", "potential_business_impact": "Churn",
    }
    recommendation = {
        "recommendation_id": "R1", "issue_id": "I1",
        "recommendation": "Check tracking", "rationale": "Find delays",
    }
    action = {
        "action_id": "A1", "recommendation_id": "R1", "action": "Check logs",
        "proposed_owner": "Support", "timeframe": "Daily",
        "expected_outcome": "Earlier detection",
    }
    return {
        "issues": [issue], "recommendations": [recommendation],
        "action_plan": [action],
    }


class Stage2Tests(unittest.TestCase):
    def setUp(self):
        self.graph = fixture_graph()
        self.categories = {"C1": "DELIVERY"}

    def validate(self):
        return validate_stage2(self.graph, self.categories)

    def test_singleton_and_multiple_children(self):
        recommendations = self.graph["recommendations"]
        second = dict(recommendations[0], recommendation_id="R2")
        recommendations.append(second)
        actions = self.graph["action_plan"]
        actions.append(dict(actions[0], action_id="A2"))
        third = dict(actions[0], action_id="A3", recommendation_id="R2")
        actions.append(third)
        result = self.validate()
        self.assertEqual(result.warnings, [])
        self.assertEqual(set(result.actions), {"A1", "A2", "A3"})
        self.assertEqual(set(result.recommendations), {"R1", "R2"})
        for action in result.actions.values():
            parent = result.recommendations[action["recommendation_id"]]
            issue = result.issues[parent["issue_id"]]
            self.assertEqual(issue["supporting_complaint_ids"], ["C1"])

    def test_exact_arrays_and_required_fields(self):
        invalid = [None, [], dict(self.graph, extra=[])]
        for name, rows in self.graph.items():
            missing = dict(self.graph)
            del missing[name]
            invalid.append(missing)
            for value in ({}, [False], rows * 2):
                invalid.append(dict(self.graph, **{name: value}))
            for field in rows[0]:
                row = dict(rows[0])
                del row[field]
                invalid.append(dict(self.graph, **{name: [row]}))
                for value in (1, " ", None):
                    row = dict(rows[0], **{field: value})
                    invalid.append(dict(self.graph, **{name: [row]}))
        for response in invalid:
            with self.subTest(data=response), self.assertRaises(ValueError):
                validate_stage2(response, self.categories)
        self.graph["issues"][0]["category"] = "UNKNOWN"
        with self.assertRaisesRegex(ValueError, "invalid category"):
            self.validate()

    def test_cross_array_collisions_and_wrong_parents(self):
        for name, field, value, error in (
            ("recommendations", "recommendation_id", "I1", "duplicate"),
            ("action_plan", "action_id", "R1", "duplicate"),
            ("action_plan", "action_id", "I1", "duplicate"),
            ("recommendations", "issue_id", "R1", "unknown issue"),
            ("action_plan", "recommendation_id", "I1", "unknown rec"),
        ):
            with self.subTest(field=field, value=value):
                graph = fixture_graph()
                graph[name][0][field] = value
                with self.assertRaisesRegex(ValueError, error):
                    validate_stage2(graph, self.categories)

    def test_invalid_membership_and_incomplete_coverage(self):
        issue = self.graph["issues"][0]
        invalid = ([], "C1", [""], [" "], [True], [[]], ["C1", "unknown"])
        for support in invalid:
            with self.subTest(support=support), self.assertRaises(ValueError):
                issue["supporting_complaint_ids"] = support
                self.validate()
        self.categories["C2"] = "DELIVERY"
        issue["supporting_complaint_ids"] = ["C1", "C1"]
        with self.assertRaisesRegex(ValueError, "missing complaint IDs: C2"):
            self.validate()
        self.graph["issues"].append(dict(
            issue, issue_id="I2", supporting_complaint_ids=["C2", "C1"],
        ))
        with self.assertRaisesRegex(ValueError, "C1.*both I1 and I2"):
            self.validate()

    def test_distinct_coverage_and_mixed_categories(self):
        self.categories.update(C2="PAYMENT", C3="DELIVERY")
        issue = self.graph["issues"][0]
        issue["supporting_complaint_ids"] = ["C2", "C1", "C2"]
        self.graph["issues"].append(dict(
            issue, issue_id="I2", supporting_complaint_ids=["C3"],
        ))
        original = deepcopy(self.graph)
        result = self.validate()
        self.assertEqual(self.graph, original)
        self.assertEqual(result.complaint_issues, {
            "C1": "I1", "C2": "I1", "C3": "I2",
        })
        groups = [
            row["supporting_complaint_ids"] for row in result.issues.values()
        ]
        self.assertEqual(groups, [["C2", "C1"], ["C3"]])
        self.assertEqual(sum(map(len, groups)), len(self.categories))
        self.assertEqual(result.warnings, [
            "I1: repeated complaint C2", "I1: mixed Python categories",
        ])

    def test_empty_proposals_do_not_bypass_parent_checks(self):
        actions = self.graph["action_plan"]
        self.graph["action_plan"] = []
        self.assertEqual(self.validate().warnings, [
            "Stage 2: empty action_plan array",
        ])
        self.graph["action_plan"] = actions
        self.graph["recommendations"] = []
        with self.assertRaisesRegex(ValueError, "unknown recommendation R1"):
            self.validate()
        self.graph["action_plan"] = []
        self.assertEqual(self.validate().warnings, [
            "Stage 2: empty recommendations array",
            "Stage 2: empty action_plan array",
        ])


class Stage2EvidenceTests(unittest.TestCase):
    def setUp(self):
        temporary = TemporaryDirectory()
        self.addCleanup(temporary.cleanup)
        self.project = Path(temporary.name)
        customer = Customer("U1", "Fixture", "fixture@example.com", "0001")
        complaint = Complaint(
            "C1", "U1", "Late delivery", "OTHER", "LOW", 2, "CHAT",
            date(2026, 1, 1), False, None, None, None,
        )
        self.records = [(customer, complaint)]
        self.context = {
            "statistics": {
                "total_complaints": 1, "resolved_count": 0,
                "unresolved_count": 1,
                "category_counts": {
                    **dict.fromkeys(CATEGORIES, 0), "DELIVERY": 1,
                },
                "priority_counts": {
                    **dict.fromkeys(PRIORITIES, 0), "MODERATE": 1,
                },
            },
            "complaints": [{
                "complaint_id": "C1", "complaint_text": "Late delivery",
                "python_category": "DELIVERY", "python_priority": "MODERATE",
                "is_resolved": False,
            }],
        }
        directory = self.project / "ai/stage_2/v1_retry_1"
        directory.mkdir(parents=True)
        (directory / "prompt.md").write_bytes(b"Fixture\r\n")
        self.snapshot = directory / "input.json"
        self.snapshot.write_text(json.dumps(self.context), encoding="utf-8")
        self.response = directory / "response.txt"
        graph = fixture_graph()
        graph["issues"][0]["supporting_complaint_ids"].append("C1")
        self.response.write_text(json.dumps(graph), encoding="utf-8")

    def load(self, **kwargs):
        return load_stage2(self.project, "v1_retry_1", self.records, **kwargs)

    def test_saved_and_callable_providers(self):
        raw = self.response.read_bytes()
        result = self.load()
        self.assertEqual(result.warnings, ["I1: repeated complaint C1"])
        members = result.issues["I1"]["supporting_complaint_ids"]
        self.assertEqual(members, ["C1"])
        self.assertEqual(self.response.read_bytes(), raw)

        def fixture(request):
            self.assertEqual(request.stage, "stage_2")
            self.assertEqual(request.evidence_id, "v1_retry_1")
            self.assertEqual(request.prompt, "Fixture\r\n")
            self.assertEqual(request.input_data, self.context)
            return fixture_graph()

        self.assertEqual(self.load(provider=fixture).warnings, [])
        with self.assertRaisesRegex(ValueError, "prompt mismatch"):
            self.load(expected_prompt="Fixture\n")
        self.response.write_bytes(b"```json\n{}\n```")
        with self.assertRaisesRegex(ValueError, "response.txt.*invalid JSON"):
            self.load()

    def test_resolution_change_only_invalidates_stage2(self):
        directory = self.project / "ai/stage_1/v1"
        directory.mkdir(parents=True)
        (directory / "prompt.md").write_bytes(b"Stage 1 fixture")
        (directory / "input.json").write_text(
            stage1_content(self.records), encoding="utf-8",
        )
        row = {
            "complaint_id": "C1", "category": "DELIVERY",
            "priority": "MODERATE",
            "issue_summary": "Delay", "category_evidence": "delivery",
            "priority_evidence": "Late", "customer_expectation": "Update",
            "suggested_response": "Fixture",
        }
        (directory / "response.txt").write_text(
            json.dumps({"complaints": [row]}), encoding="utf-8",
        )
        before = self.snapshot.read_bytes()
        customer, complaint = self.records[0]
        self.records = [(customer, replace(
            complaint, is_resolved=True, resolution_description="Delivered",
        ))]
        with self.assertRaisesRegex(ValueError, "stale input"):
            self.load(provider=lambda request: self.fail("Provider called"))
        self.assertEqual(self.snapshot.read_bytes(), before)
        results, warnings = load_stage1(self.project, "v1", self.records)
        self.assertEqual(results, {"C1": row})
        self.assertEqual(warnings, {"C1": []})

    def test_equal_values_with_wrong_json_types(self):
        stats = self.context["statistics"]
        for target, field, value in (
            (self.context["complaints"][0], "is_resolved", 0),
            (stats, "total_complaints", True),
            (stats["category_counts"], "DELIVERY", 1.0),
            (stats["priority_counts"], "HIGH", False),
        ):
            with self.subTest(field=field):
                original = target[field]
                target[field] = value
                self.snapshot.write_text(
                    json.dumps(self.context), encoding="utf-8",
                )
                with self.assertRaisesRegex(ValueError, "input.json"):
                    self.load()
                target[field] = original
