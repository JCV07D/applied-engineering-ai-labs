# Lab 001 — Customer Data Cleaning and ETL Pipeline

## Project Overview

A Python-based ETL pipeline that extracts, cleans, validates, deduplicates, and exports synthetic customer data while calculating monthly recurring revenue.

This lab simulates common data quality challenges encountered in service-based businesses and customer relationship management systems.

## Objectives

- Extract structured data from CSV files.
- Standardize inconsistent text values.
- Detect and remove duplicate customer records.
- Identify missing and invalid data.
- Perform accurate financial calculations.
- Export validated and rejected records.
- Verify pipeline results through automated testing.

## Technologies Used

- Python 3.14.2
- Python CSV module
- Python Decimal module
- Python unittest framework
- Git and GitHub
- GitHub Codespaces

## Pipeline Architecture

Raw CSV → Extraction → Standardization → Deduplication → Validation → Revenue Calculation → CSV Export → Automated Testing

## Project Files

| File | Description |
|---|---|
| customers_raw.csv | Original synthetic dataset |
| clean_customers.py | ETL pipeline implementation |
| customers_clean.csv | Validated customer records |
| customers_rejected.csv | Rejected records and rejection reasons |
| test_clean_customers.py | Automated output validation tests |
| DECISION_LOG.md | Technical decisions and debugging history |
| README.md | Project documentation |

## Data Quality Results

| Metric | Result |
|---|---:|
| Raw records | 11 |
| Valid records | 6 |
| Duplicate records | 1 |
| Invalid or incomplete records | 4 |
| Total rejected records | 5 |
| Valid active customers | 5 |
| Valid inactive customers | 1 |
| Data acceptance rate | 54.55% |
| Monthly recurring revenue | $935.00 |
| Annualized recurring revenue | $11,220.00 |
| Average active customer revenue | $187.00 |
| Automated tests passed | 8/8 |

## How to Run

From the lab directory, execute:

```bash
python3 clean_customers.py
```

To execute the automated tests after generating the output files:

```bash
python3 -m unittest test_clean_customers -v
```

## Testing

Eight automated tests verify record counts, customer ID uniqueness, required email values, revenue validity, monthly recurring revenue, record reconciliation, and rejection reasons.

All eight tests passed.

## Business Applications

This pipeline demonstrates foundational techniques applicable to CRM systems, financial reporting, customer analytics, data warehouses, and business intelligence platforms.

## Current Limitations

- Uses a small synthetic dataset.
- Applies a first-record-wins deduplication strategy.
- Records only the first rejection reason per rejected record.
- Checks email presence rather than full email validity.
- Assumes the input CSV has the expected structure.
- Uses dataset-specific output tests rather than comprehensive function-level unit tests.
- Stores data in CSV files rather than a relational database.

## Future Improvements

- Refactor the pipeline into reusable functions.
- Introduce comprehensive schema validation.
- Implement structured logging.
- Support multiple rejection reasons.
- Introduce database storage using SQL.
- Implement automated pipeline execution.
- Expand test coverage and performance benchmarking.

## Data Privacy

All customer records and financial values used in this lab are synthetic. No confidential customer or business information is included.

## Status

Implementation and automated testing completed — December 1, 2026.