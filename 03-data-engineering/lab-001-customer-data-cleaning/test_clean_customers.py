import csv
import unittest
from decimal import Decimal

class TestCustomerCleaning(unittest.TestCase):

    def setUp(self):
        with open("customers_clean.csv", "r") as file:
            self.clean = list(csv.DictReader(file))

        with open("customers_rejected.csv", "r") as file:
            self.rejected = list(csv.DictReader(file))

    def test_clean_record_count(self):
        self.assertEqual(len(self.clean), 6)

    def test_rejected_record_count(self):
        self.assertEqual(len(self.rejected), 5)

    def test_no_duplicate_ids(self):
        ids = [row["customer_id"] for row in self.clean]
        self.assertEqual(len(ids), len(set(ids)))

    def test_no_missing_emails(self):
        for row in self.clean:
            self.assertTrue(row["email"].strip())

    def test_valid_revenue(self):
        for row in self.clean:
            revenue = Decimal(row["monthly_revenue"])
            self.assertTrue(revenue.is_finite())
            self.assertGreaterEqual(revenue, Decimal("0"))

    def test_monthly_recurring_revenue(self):
        total = sum(
            Decimal(row["monthly_revenue"])
            for row in self.clean
            if row["status"] == "active"
        )
        self.assertEqual(total, Decimal("935.00"))

    def test_record_reconciliation(self):
        with open("customers_raw.csv", "r") as file:
            raw = list(csv.DictReader(file))

        self.assertEqual(
            len(raw),
            len(self.clean) + len(self.rejected)
        )

    def test_rejection_reasons(self):
        for row in self.rejected:
            self.assertTrue(row["rejection_reason"].strip())


if __name__ == "__main__":
    unittest.main()