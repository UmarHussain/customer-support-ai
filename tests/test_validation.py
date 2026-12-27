import csv
import unittest
from datetime import date
from decimal import Decimal
from pathlib import Path
from tempfile import TemporaryDirectory

from customer_support.data_io import load_records
from customer_support.validation import assess_sample

CUSTOMER = {
    "customer_id": "U01", "customer_name": "Sam",
    "customer_email": "sam@example.com", "customer_phone": "000-000-0001",
}
COMPLAINT = {
    "complaint_id": "C01", "customer_id": " U01 ",
    "complaint_text": "  Late!  ", "original_category": " delivery ",
    "original_priority": " High ", "customer_rating": "1",
    "channel": " social_media ", "complaint_date": "2024-02-29",
    "is_resolved": " FaLsE ", "order_id": " O01 ", "order_amount": "0.00",
    "resolution_description": " ",
}


class ValidationTests(unittest.TestCase):
    def setUp(self):
        temp = TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.data = Path(temp.name)
        self.write("customers.csv", [CUSTOMER])
        self.write("complaints.csv", [COMPLAINT])

    def write(self, name, rows):
        path = self.data / name
        with path.open("w", encoding="utf-8", newline="") as file:
            writer = csv.DictWriter(file, fieldnames=rows[0].keys())
            writer.writeheader()
            writer.writerows(rows)

    def test_valid_boundaries(self):
        for rating in (1, 5):
            with self.subTest(rating=rating):
                row = dict(COMPLAINT, customer_rating=str(rating))
                self.write("complaints.csv", [row])
                customer, item = load_records(self.data)[0]
                self.assertEqual(customer.customer_id, "U01")
                self.assertEqual(item.customer_rating, rating)
                self.assertIsInstance(item.order_amount, Decimal)
                self.assertEqual(item.order_amount, Decimal("0"))
                self.assertEqual(item.complaint_date, date(2024, 2, 29))
                self.assertIs(item.is_resolved, False)
                self.assertIsNone(item.resolution_description)
                self.assertEqual(item.channel, "SOCIAL_MEDIA")
                self.assertEqual(item.original_priority, "HIGH")
                self.assertEqual(item.original_category, "DELIVERY")
                self.assertEqual(item.complaint_text, "  Late!  ")

    def test_required_fields(self):
        optional = ("order_id", "order_amount", "resolution_description")
        for name, row in (("customers.csv", CUSTOMER),
                          ("complaints.csv", COMPLAINT)):
            for field in row:
                if field in optional:
                    continue
                with self.subTest(name=name, field=field):
                    self.write(name, [{**row, field: "  "}])
                    reason = f"{field}: required"
                    with self.assertRaisesRegex(ValueError, reason):
                        load_records(self.data)
            self.write(name, [row])

    def test_bad_conversions_and_pairs(self):
        cases = {
            "customer_rating": ["0", "6", "1.5", "bad"],
            "complaint_date": ["2023-02-29", "20240101", "2024-W01-1"],
            "is_resolved": ["1", "0", "yes", "no"],
            "order_amount": [
                "NaN", "sNaN", "Infinity", "-Inf", "-0.01", "x", "",
            ],
            "order_id": [""],
            "resolution_description": ["Done"],
        }
        for field, examples in cases.items():
            for value in examples:
                with self.subTest(field=field, value=value):
                    self.write("complaints.csv", [{**COMPLAINT, field: value}])
                    with self.assertRaisesRegex(ValueError, field):
                        load_records(self.data)

        self.write("complaints.csv", [dict(COMPLAINT, is_resolved="true")])
        with self.assertRaisesRegex(ValueError, "resolution_description"):
            load_records(self.data)

    def test_collect_independent_errors(self):
        bad = dict(
            CUSTOMER, customer_name=" ", customer_email="user@real.test",
            customer_phone="1234567890",
        )
        self.write("customers.csv", [bad, dict(CUSTOMER, customer_id=" U01 ")])
        first = dict(COMPLAINT, original_category="invalid", channel="post",
                     original_priority="urgent", is_resolved="maybe",
                     resolution_description="Done", order_amount="bad")
        second = dict(COMPLAINT, customer_id="U02")
        self.write("complaints.csv", [first, second])
        with self.assertRaises(ValueError) as caught:
            load_records(self.data)
        message = str(caught.exception)
        for field in ("customer_name", "customer_email", "customer_phone"):
            self.assertIn(f"customers.csv row 2: {field}", message)
        self.assertIn("customers.csv row 3: customer_id: duplicate", message)
        for field in ("original_category", "original_priority", "channel",
                      "is_resolved", "order_amount"):
            self.assertIn(f"complaints.csv row 2: {field}", message)
        self.assertIn("complaints.csv row 3: complaint_id: duplicate", message)
        self.assertIn("row 3: customer_id: no matching", message)
        self.assertNotIn("complaints.csv row 2: customer_id", message)
        self.assertNotIn("resolution_description", message)
        self.assertNotIn("order_id", message)

    def test_file_failures(self):
        for name in ("customers.csv", "complaints.csv"):
            path = self.data / name
            original = path.read_bytes()
            header = original.splitlines()[0] + b"\n"
            path.unlink()
            with self.assertRaisesRegex(ValueError, f"{name}: cannot read"):
                load_records(self.data)
            for data, reason in (
                (b"", "missing header"),
                (header, "no records"),
                (b"customer_id\n", "missing columns"),
                (header + b'"unfinished', "malformed CSV"),
                (header + b"\xff", "expected UTF-8"),
                (header + b"short,row", "wrong column count"),
                (header + b"," * 15, "wrong column count"),
                (header.rstrip() + b",customer_id\n", "duplicate"),
            ):
                with self.subTest(name=name, reason=reason):
                    path.write_bytes(data)
                    pattern = f"{name}.*{reason}"
                    with self.assertRaisesRegex(ValueError, pattern):
                        load_records(self.data)
            path.write_bytes(original)

    def test_submission_reasons_are_independent(self):
        customers = []
        complaints = []
        for index in range(20):
            key = f"U{index:02}"
            customers.append(dict(CUSTOMER, customer_id=key))
            complaints.append(dict(
                COMPLAINT, complaint_id=f"C{index:02}", customer_id=key,
                original_priority="HIGH",
            ))
        self.write("customers.csv", customers)
        self.write("complaints.csv", complaints)
        reasons, review = assess_sample(load_records(self.data))
        self.assertEqual(len(reasons), 2)
        self.assertIn("MODERATE, LOW", reasons[0])
        self.assertIn("categories", reasons[1])
        complaints[0]["original_category"] = "ACCOUNT"
        complaints[0]["original_priority"] = "LOW"
        complaints[1]["original_priority"] = "MODERATE"
        self.write("complaints.csv", complaints)
        reasons, review = assess_sample(load_records(self.data))
        self.assertEqual(reasons, [])
        self.assertIn("imbalance", review)
        self.assertIn("HIGH 18, MODERATE 1, LOW 1", review)

        complaints[-1]["customer_id"] = "U00"
        self.write("complaints.csv", complaints)
        reasons, review = assess_sample(load_records(self.data))
        self.assertEqual(len(reasons), 1)
        self.assertIn("19 customers", reasons[0])
