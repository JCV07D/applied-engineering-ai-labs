import sqlite3
import csv
from decimal import Decimal
from pathlib import Path

csv_path = Path(
    "../lab-001-customer-data-cleaning/customers_clean.csv"
)

connection = sqlite3.connect("customers.db")

connection.execute("PRAGMA foreign_keys = ON")

with open("schema.sql", "r") as file:
    schema = file.read()

with connection:
    with open(csv_path, "r", newline="") as file:
        reader = csv.DictReader(file)

        for row in reader:
            connection.execute(
                """
                INSERT INTO cities (city_name)
                VALUES (?)
                ON CONFLICT(city_name) DO NOTHING
                """,
                (row["city"],)
            )

            city_id = connection.execute(
                """
                SELECT city_id
                FROM cities
                WHERE city_name = ?
                """,
                (row["city"],)
            ).fetchone()[0]

            revenue_cents = int(
                Decimal(row["monthly_revenue"]) * 100
            )

            connection.execute(
                """
                INSERT INTO customers (
                    customer_id,
                    first_name,
                    last_name,
                    email,
                    city_id,
                    monthly_revenue_cents,
                    status
                )
                VALUES (?, ?, ?, ?, ?, ?, ?)
                ON CONFLICT(customer_id) DO NOTHING
                """,
                (
                    row["customer_id"],
                    row["first_name"],
                    row["last_name"],
                    row["email"],
                    city_id,
                    revenue_cents,
                    row["status"]
                )
            )

city_count = connection.execute(
    "SELECT COUNT(*) FROM cities"
).fetchone()[0]

customer_count = connection.execute(
    "SELECT COUNT(*) FROM customers"
).fetchone()[0]

print("\n--- DATABASE LOAD REPORT ---")
print(f"Cities: {city_count}")
print(f"Customers: {customer_count}")

connection.close()