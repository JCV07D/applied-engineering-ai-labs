import csv
from decimal import Decimal, InvalidOperation
seen_ids = set()
clean_records = []
rejected_records = []
total_revenue = Decimal("0.00")
active_customers = 0

with open("customers_raw.csv", "r") as file:
    reader = csv.DictReader(file)

    for row in reader:
        row["first_name"] = row["first_name"].strip().title()
        row["last_name"] = row["last_name"].strip().title()
        row["email"] = row["email"].strip().lower()
        row["city"] = row["city"].strip().title()
        row["status"] = row["status"].strip().lower()

        customer_id = row["customer_id"]

        if customer_id in seen_ids:
            print(f"Duplicate detected: {customer_id}")
            rejected_records.append({
                **row, 
                "rejection_reason": "Duplicate customer ID"})
            continue
        seen_ids.add(customer_id)

        if not row["email"]:
            print(f"Missing email: {customer_id}")
            rejected_records.append({
                **row,
                "rejection_reason": "Missing email"})
            continue

        if not row["monthly_revenue"].strip():
            print(f"Missing revenue: {customer_id}")
            rejected_records.append({**row,
                "rejection_reason": "Missing revenue"})
            continue

        try:
            revenue = Decimal(row["monthly_revenue"])
        except InvalidOperation:
            print(f"Invalid revenue: {customer_id}")
            rejected_records.append({**row,
                "rejection_reason": "Invalid numeric revenue"})
            continue

        if not revenue.is_finite() or revenue < 0:
            print(f"Invalid revenue amount: {customer_id}")
            rejected_records.append({**row, 
                "rejection_reason": "Invalid revenue amount"})
            continue

        row["monthly_revenue"] = revenue

        clean_records.append(row)
        if row["status"] == "active":
            total_revenue += revenue
            active_customers += 1

print("\n--- DATA QUALITY REPORT ---")
print(f"Valid records: {len(clean_records)}")
print(f"Active customers: {active_customers}")
print(f"Monthly recurring revenue: ${total_revenue:,.2f}")

fieldnames = [
    "customer_id",
    "first_name",
    "last_name",
    "email",
    "city",
    "monthly_revenue",
    "status"
]

with open("customers_clean.csv", "w", newline="") as file:
    writer = csv.DictWriter(file, fieldnames=fieldnames)
    writer.writeheader()
    writer.writerows(clean_records)

with open("customers_rejected.csv", "w", newline="") as file:
    writer = csv.DictWriter(
        file,
        fieldnames=fieldnames + ["rejection_reason"]
    )
    writer.writeheader()
    writer.writerows(rejected_records)

print(f"Rejected records: {len(rejected_records)}")
print("CSV files exported successfully.")