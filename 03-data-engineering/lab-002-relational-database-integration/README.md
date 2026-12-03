# Lab 002 — Relational Database Integration

## Project Overview

This lab extends Lab 001's customer data cleaning ETL pipeline by integrating validated customer records into a relational SQLite database using Python and SQL.

The project demonstrates relational database design, data ingestion, integrity constraints, SQL analytics, financial reconciliation, and automated database testing.

## Objectives

- Design a relational database with related tables.
- Import validated CSV records using Python.
- Implement primary keys, foreign keys, and integrity constraints.
- Prevent duplicate records during repeated data loads.
- Perform business intelligence calculations using SQL.
- Reconcile financial results with the previous Python ETL pipeline.
- Validate database behavior through automated testing.

## Technologies

- Python 3
- SQLite
- SQL
- Python sqlite3 module
- Python csv module
- Python Decimal module
- Python unittest framework
- Git and GitHub
- GitHub Codespaces

## Architecture

Lab 001 Clean CSV → Python Database Loader → SQLite Relational Database → SQL Analytics → Automated Verification

## Database Design

### cities

- city_id: Primary key
- city_name: Unique, non-null city name

### customers

- customer_id: Primary key
- first_name
- last_name
- email
- city_id: Foreign key referencing cities
- monthly_revenue_cents
- status

Relationship: One city can contain multiple customers.

Financial values are stored as integer cents to avoid floating-point precision errors during monetary summation.

## Project Files

| File | Purpose |
|---|---|
| load_customers.py | Python database ingestion |
| schema.sql | Relational database definitions |
| analytics.sql | Eleven SQL analytics queries |
| test_database.py | Automated accuracy and integrity tests |
| README.md | Project documentation |
| DECISION_LOG.md | Technical decisions and limitations |
| customers.db | Locally generated SQLite database |

## Execution Instructions

Run the following commands from the Lab 002 directory.

The cleaned CSV from Lab 001 must exist in its original sibling directory.

Create and populate the database:

```bash
python3 load_customers.py
```

Execute SQL analytics:

```bash
python3 -m sqlite3 customers.db < analytics.sql
```

Execute automated tests:

```bash
python3 -m unittest test_database -v
```

## Verified Results

| Metric | Result |
|---|---:|
| Valid customers | 6 |
| Cities | 2 |
| Active customers | 5 |
| Inactive customers | 1 |
| Monthly recurring revenue | $935.00 |
| Average active customer revenue | $187.00 |
| Minimum active customer revenue | $150.00 |
| Maximum active customer revenue | $210.00 |
| Tampa recurring revenue | $540.00 |
| Lutz recurring revenue | $395.00 |
| Above-average active customers | 3 |
| SQL queries implemented | 11 |
| Automated tests passed | 12/12 |

The SQL recurring revenue calculation matches the Python calculation from Lab 001.

## SQL Concepts Demonstrated

- CREATE TABLE
- INSERT INTO
- SELECT and WHERE
- ORDER BY
- BETWEEN and LIKE
- COUNT, SUM, AVG, MIN, MAX
- GROUP BY and HAVING
- INNER JOIN
- Scalar subqueries
- IN subqueries
- Column and table aliases
- Parameterized SQL statements

## Automated Testing

Six accuracy tests and six integrity tests were implemented.

Tests validate record counts, financial calculations, relational joins, primary keys, foreign keys, uniqueness, nullability, and domain constraints.

Each test uses an isolated in-memory database copy to protect the original database.

## Limitations and Future Improvements

- Uses a small synthetic dataset.
- Existing customer records are skipped rather than updated.
- Revenue conversion assumes a maximum of two decimal places.
- SQLite type enforcement is not fully strict under the current schema.
- Tests focus on database results and selected constraints rather than comprehensive loader coverage.
- File paths currently assume execution from the lab directory.
- Future labs will introduce modular ETL functions, PostgreSQL, logging, expanded testing, and automated deployment.

## AWS Learning Alignment

This local lab introduces relational database concepts applicable to Amazon RDS, including schemas, application connectivity, constraints, transactions, and data ingestion.

No AWS resources were deployed.

## Status

Implementation and testing