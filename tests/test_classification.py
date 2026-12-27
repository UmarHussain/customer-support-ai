import unittest

from customer_support.classification import classify_category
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
