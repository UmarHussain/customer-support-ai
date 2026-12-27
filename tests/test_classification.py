import unittest

from customer_support.classification import classify_category, classify_priority
from customer_support.text_processing import normalize_text


class CategoryTests(unittest.TestCase):
    def test_normalization_is_idempotent(self):
        for source, expected in (
            ("  NOT\tcharged...\nTWICE!! ", "not charged twice"),
            ("Can’t log-in; 3,500.25.", "can't log in 3,500.25"),
            ("“BROKEN”/damaged—item", "broken damaged item"),
            ("?!", ""),
        ):
            with self.subTest(source=source):
                self.assertEqual(normalize_text(source), expected)
                self.assertEqual(normalize_text(expected), expected)

    def test_category_and_word_boundaries(self):
        for source, category, match in (
            ("BILLED, twice!", "PAYMENT", "billed twice"),
            ("I can't log in.", "ACCOUNT", "can't log in"),
            ("Refund pending", "RETURN_REFUND", "refund pending"),
            ("Arrived cracked", "PRODUCT_DEFECT", "cracked"),
            ("Parcel is 3 days late", "DELIVERY", "days late"),
            ("Update my delivery address", "DELIVERY",
             "update my delivery address"),
            ("No reply!", "CUSTOMER_SERVICE", "no reply"),
        ):
            with self.subTest(source=source):
                result = classify_category(source)
                self.assertEqual(result.python_category, category)
                self.assertEqual(result.category_evidence, [match])
                self.assertEqual(result.competing_category_evidence, [])

        for source in ("unbroken undamaged rudely", "charged twiceover",
                       "payment account refund product delivery tracking page",
                       "Please return my call", "Please help", ""):
            with self.subTest(source=source):
                result = classify_category(source)
                self.assertEqual(result.python_category, "OTHER")
                self.assertEqual(result.category_evidence, [])
                self.assertEqual(result.competing_category_evidence, [])

    def test_phrase_beats_keyword_and_keeps_all_matches(self):
        result = classify_category("Overcharged, broken, no reply and rude!")
        self.assertEqual(result.python_category, "CUSTOMER_SERVICE")
        self.assertEqual(result.category_evidence, ["no reply", "rude"])
        self.assertEqual(result.competing_category_evidence,
                         ["PAYMENT: overcharged", "PRODUCT_DEFECT: broken"])

    def test_equal_strength_uses_category_order(self):
        ordered = [
            ("PAYMENT", "charged twice"), ("ACCOUNT", "locked out"),
            ("RETURN_REFUND", "return label"), ("PRODUCT_DEFECT", "no sound"),
            ("DELIVERY", "late delivery"), ("CUSTOMER_SERVICE", "no reply"),
        ]
        for first, second in zip(ordered, ordered[1:]):
            with self.subTest(first=first):
                result = classify_category(f"{second[1]} and {first[1]}")
                self.assertEqual(result.python_category, first[0])
                self.assertEqual(result.category_evidence, [first[1]])
                self.assertEqual(result.competing_category_evidence,
                                 [f"{second[0]}: {second[1]}"])

    def test_suppression_is_local(self):
        for history in ("I have NOT been charged twice",
                        "I wasn't billed twice",
                        "My duplicate charge was resolved"):
            with self.subTest(history=history):
                self.assertEqual(classify_category(history).python_category,
                                 "OTHER")
                result = classify_category(
                    f"{history}, but I have not received my order."
                )
                self.assertIn(normalize_text(history),
                              result.cleaned_complaint_text)
                self.assertEqual(result.python_category, "DELIVERY")
                self.assertEqual(result.competing_category_evidence, [])

        result = classify_category("Not charged twice then, charged twice now")
        self.assertEqual(result.category_evidence, ["charged twice"])


class PriorityTests(unittest.TestCase):
    def test_severity_and_all_supported_evidence(self):
        result = classify_priority(
            "An unknown charge, damaged item, and please update my address"
        )
        self.assertEqual(result.python_priority, "HIGH")
        self.assertEqual(result.priority_evidence, [
            "HIGH: unknown charge", "MODERATE: damaged", "LOW: please update",
            "LOW: update my",
        ])
        self.assertFalse(result.priority_review_required)

    def test_minor_requests_do_not_escalate(self):
        result = classify_priority(
            "Please update my email and please change my name"
        )
        self.assertEqual(result.python_priority, "LOW")
        self.assertFalse(result.priority_review_required)
        self.assertEqual(result.priority_evidence,
                         ["LOW: please update", "LOW: please change",
                          "LOW: change my", "LOW: update my"])

    def test_negated_severe_cue_keeps_active_problem(self):
        result = classify_priority(
            "I have not been charged twice, but my order is delayed"
        )
        self.assertEqual(result.python_priority, "MODERATE")
        self.assertEqual(result.priority_evidence, ["MODERATE: delayed"])
        self.assertFalse(result.priority_review_required)
        resolved = classify_priority(
            "My duplicate charge was resolved but the item is damaged"
        )
        self.assertEqual(resolved.priority_evidence, ["MODERATE: damaged"])

    def test_fallback_and_emotional_tone(self):
        for text in ("", "I am furious about this", "Please help"):
            with self.subTest(text=text):
                result = classify_priority(text)
                self.assertEqual(result.python_priority, "MODERATE")
                self.assertEqual(result.priority_evidence, [])
                self.assertTrue(result.priority_review_required)
        supported = classify_priority("My parcel is late")
        self.assertEqual(supported.python_priority, "MODERATE")
        self.assertFalse(supported.priority_review_required)
