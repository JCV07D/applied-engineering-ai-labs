import sqlite3
import unittest
from pathlib import Path


class TestCustomerDatabase(unittest.TestCase):

    def setUp(self):
        db_path = Path(__file__).with_name("customers.db")

        if not db_path.exists():
            self.fail("Run load_customers.py first.")

        self.connection = sqlite3.connect(":memory:")
        self.addCleanup(self.connection.close)

        source = sqlite3.connect(db_path)

        try:
            source.backup(self.connection)
        finally:
            source.close()

        self.connection.execute("PRAGMA foreign_keys = ON")

    def test_customer_count(self):
        result = self.connection.execute(
            "SELECT COUNT(*) FROM customers"
        ).fetchone()[0]

        self.assertEqual(result, 6)

    def test_city_count(self):
        result = self.connection.execute(
            "SELECT COUNT(*) FROM cities"
        ).fetchone()[0]

        self.assertEqual(result, 2)

    def test_active_customer_count(self):
        result = self.connection.execute(
            """
            SELECT COUNT(*)
            FROM customers
            WHERE status = 'active'
            """
        ).fetchone()[0]

        self.assertEqual(result, 5)

    def test_monthly_recurring_revenue(self):
        result = self.connection.execute(
            """
            SELECT SUM(monthly_revenue_cents)
            FROM customers
            WHERE status = 'active'
            """
        ).fetchone()[0]

        self.assertEqual(result, 93500)

    def test_join_count(self):
        result = self.connection.execute(
            """
            SELECT COUNT(*)
            FROM customers AS c
            INNER JOIN cities AS ci
                ON c.city_id = ci.city_id
            """
        ).fetchone()[0]

        self.assertEqual(result, 6)

    def test_city_revenue(self):
        result = self.connection.execute(
            """
            SELECT ci.city_name,
                   SUM(c.monthly_revenue_cents)
            FROM customers AS c
            INNER JOIN cities AS ci
                ON c.city_id = ci.city_id
            WHERE c.status = 'active'
            GROUP BY ci.city_name
            """
        ).fetchall()

        self.assertEqual(
            dict(result),
            {"Tampa": 54000, "Lutz": 39500}
        )



    def test_primary_key_constraint(self):
        with self.assertRaises(sqlite3.IntegrityError):
            self.connection.execute(
                """
                INSERT INTO customers
                SELECT * FROM customers
                WHERE customer_id = '1001'
                """
            )

    def test_foreign_key_constraint(self):
        with self.assertRaises(sqlite3.IntegrityError):
            self.connection.execute(
                """
                UPDATE customers
                SET city_id = -999
                WHERE customer_id = '1001'
                """
            )

    def test_negative_revenue_constraint(self):
        with self.assertRaises(sqlite3.IntegrityError):
            self.connection.execute(
                """
                UPDATE customers
                SET monthly_revenue_cents = -500
                WHERE customer_id = '1001'
                """
            )

    def test_status_constraint(self):
        with self.assertRaises(sqlite3.IntegrityError):
            self.connection.execute(
                """
                UPDATE customers
                SET status = 'unknown'
                WHERE customer_id = '1001'
                """
            )

    def test_not_null_constraint(self):
        with self.assertRaises(sqlite3.IntegrityError):
            self.connection.execute(
                """
                UPDATE customers
                SET email = NULL
                WHERE customer_id = '1001'
                """
            )

    def test_unique_city_constraint(self):
        with self.assertRaises(sqlite3.IntegrityError):
            self.connection.execute(
                """
                INSERT INTO cities (city_name)
                VALUES ('Tampa')
                """
            )


if __name__ == "__main__":
    unittest.main()