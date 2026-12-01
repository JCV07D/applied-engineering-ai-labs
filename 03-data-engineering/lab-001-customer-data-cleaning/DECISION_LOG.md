# Technical Decision Log

## Lab 001 — Customer Data Cleaning

**Date:** December 1, 2026

### Decision 001 — Use Python's Built-in CSV Module

**Problem:** Extract and process structured customer data.

**Decision:** Use csv.DictReader and csv.DictWriter.

**Alternative:** pandas.

**Rationale:** The built-in CSV module provides direct experience with dictionaries, loops, file handling, and data transformation without requiring external dependencies.

**Tradeoff:** More manual implementation compared with pandas.

### Decision 002 — Standardize Text Values

**Decision:** Use strip(), title(), and lower() to standardize customer names, cities, emails, and account statuses.

**Rationale:** Consistent formatting improves data quality and analytical accuracy.

**Limitation:** Automatic capitalization may not preserve every person's preferred name formatting.

### Decision 003 — Use Sets for Duplicate Detection

**Decision:** Track previously encountered customer IDs using a Python set.

**Alternative:** Use a list or database uniqueness constraint.

**Rationale:** Sets provide efficient membership checking and store unique values.

**Limitation:** The first-record-wins strategy does not resolve conflicting customer records based on timestamps or source quality.

### Decision 004 — Use Decimal for Financial Calculations

**Decision:** Use Python's Decimal module instead of float.

**Rationale:** Decimal arithmetic avoids common binary floating-point representation errors when working with monetary values.

**Result:** Validated monthly recurring revenue of $935.00.

### Decision 005 — Preserve Rejected Records

**Decision:** Export rejected records to a separate CSV file with a rejection_reason column.

**Rationale:** Preserving rejected records supports auditing, troubleshooting, and potential recovery.

**Limitation:** Only the first detected rejection reason is recorded.

### Decision 006 — Separate Data Validity from Business Logic

**Decision:** Retain valid inactive customer records but exclude them from monthly recurring revenue calculations.

**Rationale:** A valid record does not necessarily qualify for every business metric.

### Decision 007 — Automated Testing

**Decision:** Use Python's unittest framework to validate generated output files.

**Rationale:** Successful program execution alone does not establish output correctness.

**Result:** Eight automated tests passed.

## Debugging History

### Issue 001 — Directory Creation Failure

**Problem:** The mkdir command failed because the parent directory did not exist.

**Resolution:** Used mkdir -p to create the required parent directories.

**Lesson:** Understand command-line options and directory dependencies.

### Issue 002 — Python Version Command

**Problem:** An extra space in the command-line option caused Python to interpret the argument incorrectly.

**Resolution:** Used python3 --version.

**Lesson:** Command-line syntax and spacing matter.

### Issue 003 — CSV Schema Mismatch

**Error:** ValueError: dict contains fields not in fieldnames: 'rejected_reason'

**Root Cause:** Inconsistent dictionary key names between rejected records and the CSV writer's field definitions.

**Resolution:** Standardized the dictionary key to rejection_reason.

**Verification:** Successfully generated both output CSV files and passed all eight automated tests.

**Future Prevention:** Define shared schema field names as constants and introduce explicit schema validation.

## Final Verification

- Raw records: 11
- Valid records: 6
- Rejected records: 5
- Active customers: 5
- Monthly recurring revenue: $935.00
- Automated tests: 8 passed

## Lessons Learned

Data engineering requires more than moving data between systems. It requires validation, consistency, financial accuracy, error handling, reproducibility, testing, and documentation.