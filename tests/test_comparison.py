import unittest
from copy import deepcopy
from dataclasses import replace
from datetime import date

from customer_support.comparison import compare_classifications, comparison_outcome
from customer_support.models import CategoryResult, Complaint, PriorityResult


class ComparisonTests(unittest.TestCase):
    def test_all_equality_patterns_in_each_dimension(self):
        for first, second, third in (
            ("PAYMENT", "DELIVERY", "ACCOUNT"), ("HIGH", "MODERATE", "LOW")
        ):
            for labels, expected in (
                ((first, first, first), "ALL_AGREE"),
                ((first, second, first), "PYTHON_DIFFERS"),
                ((first, first, second), "AI_DIFFERS"),
                ((first, second, second), "ORIGINAL_DIFFERS"),
                ((first, second, third), "ALL_DIFFER"),
            ):
                with self.subTest(labels=labels):
                    self.assertEqual(comparison_outcome(*labels), expected)

    def setUp(self):
        self.records = []
        self.ai = {}
        self.warnings = {}
        for number, original, python, ai in (
            (1, "PAYMENT", "PAYMENT", "PAYMENT"),
            (2, "PAYMENT", "DELIVERY", "ACCOUNT"),
            (3, "DELIVERY", "ACCOUNT", "PAYMENT"),
        ):
            identifier = f"CMP{number:03}"
            complaint = Complaint(
                identifier, "C001", "Late!", original, "HIGH", 2, "CHAT",
                date(2026, 1, 1), False, None, None, None,
            )
            category = CategoryResult("late", python, ["late"], ["PAYMENT: charge"])
            priority = PriorityResult("HIGH" if number == 1 else "MODERATE", [], number != 1)
            self.records.append((complaint, category, priority))
            self.ai[identifier] = {
                "category": ai, "priority": "LOW",
                "category_evidence": "Late!", "priority_evidence": "",
            }
            self.warnings[identifier] = ["PRIORITY_QUOTE_EMPTY"]
        self.ai["CMP001"]["priority"] = "HIGH"

    def test_comparison_and_complete_denominator(self):
        original = deepcopy((self.records, self.ai, self.warnings))
        result = compare_classifications(self.records, self.ai, self.warnings)
        self.assertEqual((self.records, self.ai, self.warnings), original)
        self.assertEqual(len(result.comparisons), 3)
        self.assertEqual(result.comparisons[0]["ai_validation_warnings"],
                         ["PRIORITY_QUOTE_EMPTY"])
        self.assertEqual([row["complaint_id"] for row in result.discrepancies],
                         ["CMP002", "CMP003"])
        row = result.discrepancies[0]
        self.assertEqual(row["category_comparison"], "ALL_DIFFER")
        self.assertEqual(row["priority_comparison"], "ALL_DIFFER")
        self.assertEqual(row["complaint_text"], "Late!")
        self.assertEqual(row["ai_category_evidence"], "Late!")
        self.assertEqual(row["ai_priority_evidence"], "")
        self.assertEqual(row["python_category_evidence"], ["late"])
        self.assertEqual(row["python_competing_category_evidence"], ["PAYMENT: charge"])
        self.assertEqual(row["python_priority_evidence"], [])
        self.assertTrue(row["priority_review_required"])
        self.assertEqual(row["observations"], [
            "Category labels differ.", "Priority labels differ.",
            "Competing Python category rules matched.",
            "Python priority is provisional.",
            "AI quotation warning: PRIORITY_QUOTE_EMPTY",
        ])
        self.assertEqual(
            [(row["comparison"], row["dimension"]) for row in result.agreement_summary],
            [(pair, dimension) for pair in ("PYTHON_AI", "PYTHON_ORIGINAL", "AI_ORIGINAL")
             for dimension in ("CATEGORY", "PRIORITY")],
        )
        for metric in result.agreement_summary:
            self.assertEqual(metric["matching_records"], 1)
            self.assertEqual(metric["total_records"], 3)
            self.assertAlmostEqual(metric["agreement_percentage"], 100 / 3)

    def test_shuffled_and_changed_reference_labels(self):
        baseline = compare_classifications(self.records, self.ai, self.warnings)
        shuffled = compare_classifications(
            self.records[::-1], dict(reversed(list(self.ai.items()))), self.warnings
        )
        self.assertEqual(baseline, shuffled)
        complaint, category, priority = self.records[0]
        self.records[0] = (replace(complaint, original_category="ACCOUNT"), category, priority)
        changed = compare_classifications(self.records, self.ai, self.warnings)
        self.assertEqual(changed.comparisons[0]["category_comparison"], "ORIGINAL_DIFFERS")
        self.assertEqual(len(changed.discrepancies), 3)
        self.assertEqual([row["matching_records"] for row in changed.agreement_summary],
                         [1, 1, 0, 1, 0, 1])
        self.assertEqual(changed.agreement_summary[2]["agreement_percentage"], 0)

    def test_empty_denominator_and_coverage(self):
        result = compare_classifications([], {}, {})
        self.assertEqual(result.comparisons, [])
        self.assertEqual(result.discrepancies, [])
        self.assertEqual(len(result.agreement_summary), 6)
        for metric in result.agreement_summary:
            self.assertEqual(metric["matching_records"], 0)
            self.assertEqual(metric["total_records"], 0)
            self.assertIsNone(metric["agreement_percentage"])
        with self.assertRaisesRegex(ValueError, "complaint IDs"):
            compare_classifications(self.records, {}, self.warnings)
        with self.assertRaisesRegex(ValueError, "complaint IDs"):
            compare_classifications(self.records, self.ai, {})
        with self.assertRaisesRegex(ValueError, "complaint IDs"):
            compare_classifications(self.records + self.records, self.ai, self.warnings)
