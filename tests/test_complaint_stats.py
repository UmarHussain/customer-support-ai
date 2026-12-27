import unittest
from contextlib import redirect_stdout
from datetime import date
from io import StringIO

from customer_support.complaint_stats import calculate_summary
from customer_support.models import CategoryResult, Complaint, PriorityResult
from main import display_summary


def record(identifier, customer, category, priority, rating, channel,
           resolved=False, provisional=False):
    complaint = Complaint(
        identifier, customer, "Synthetic", "ACCOUNT", "LOW", rating,
        channel, date(2026, 1, 1), resolved, None, None,
        "Resolved" if resolved else None,
    )
    return (
        complaint, CategoryResult("synthetic", category, [], []),
        PriorityResult(priority, [], provisional),
    )


def render(summary):
    output = StringIO()
    with redirect_stdout(output):
        display_summary(summary)
    return output.getvalue()


class ComplaintStatsTests(unittest.TestCase):
    def test_mixed_complaints_and_order(self):
        records = [
            record("1", "A", "PAYMENT", "HIGH", 1, "CHAT"),
            record("2", "A", "DELIVERY", "HIGH", 2, "EMAIL", True),
            record("3", "B", "OTHER", "MODERATE", 4, "PHONE",
                   provisional=True),
        ]
        summary = calculate_summary(records)
        self.assertEqual(summary, calculate_summary(list(reversed(records))))
        self.assertEqual((summary.customers, summary.complaints), (2, 3))
        self.assertEqual((summary.resolved, summary.unresolved), (1, 2))
        self.assertEqual(summary.unresolved_high, 1)
        self.assertEqual(summary.provisional, 1)
        self.assertEqual(summary.mean_rating, 7 / 3)
        self.assertAlmostEqual(summary.resolution_rate, 100 / 3)
        self.assertEqual(list(summary.categories), [
            "DELIVERY", "OTHER", "PAYMENT", "ACCOUNT", "CUSTOMER_SERVICE",
            "PRODUCT_DEFECT", "RETURN_REFUND",
        ])
        self.assertEqual(list(summary.priorities.items()), [
            ("HIGH", 2), ("MODERATE", 1), ("LOW", 0),
        ])
        self.assertEqual(list(summary.channels.items()), [
            ("EMAIL", 1), ("PHONE", 1), ("CHAT", 1), ("SOCIAL_MEDIA", 0),
        ])
        for counts, percentages in (
            (summary.categories, summary.category_percentages),
            (summary.priorities, summary.priority_percentages),
            (summary.channels, summary.channel_percentages),
        ):
            self.assertEqual(sum(counts.values()), 3)
            self.assertAlmostEqual(sum(percentages.values()), 100)
            for label, count in counts.items():
                self.assertAlmostEqual(percentages[label], count * 100 / 3)
        self.assertIn("Mean rating: 2.33", render(summary))
        self.assertIn("HIGH: 2 (66.67%)", render(summary))
        self.assertIn("SOCIAL_MEDIA: 0 (0.00%)", render(summary))

    def test_empty_and_zero(self):
        empty = calculate_summary([])
        self.assertEqual((empty.customers, empty.complaints), (0, 0))
        self.assertEqual((empty.resolved, empty.unresolved,
                          empty.unresolved_high, empty.provisional), (0, 0, 0, 0))
        self.assertIsNone(empty.mean_rating)
        self.assertIsNone(empty.resolution_rate)
        for counts, percentages in (
            (empty.categories, empty.category_percentages),
            (empty.priorities, empty.priority_percentages),
            (empty.channels, empty.channel_percentages),
        ):
            self.assertTrue(all(count == 0 for count in counts.values()))
            self.assertTrue(all(value is None for value in percentages.values()))
        self.assertIn("Mean rating: N/A", render(empty))
        self.assertIn("Resolution rate: N/A", render(empty))
        self.assertIn("OTHER: 0 (N/A)", render(empty))
        unresolved = calculate_summary([
            record("1", "A", "OTHER", "LOW", 3, "CHAT"),
        ])
        self.assertEqual(unresolved.resolution_rate, 0)
        self.assertIn("Resolution rate: 0.00%", render(unresolved))
