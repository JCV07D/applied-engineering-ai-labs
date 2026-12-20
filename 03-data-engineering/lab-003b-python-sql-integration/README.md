
# Lab 003B - Python and SQL Integration

## Project: ServeS Link Customer Revenue System

**Completion Date:** December 18, 2026

## Overview

A Python and SQLite application that manages customer
records and calculates recurring revenue metrics using
SQL aggregate functions.

## Objectives

- Integrate Python with a relational database.
- Create reusable database functions.
- Implement parameterized SQL queries.
- Prevent duplicate sample customer records.
- Calculate financial metrics using SQL.
- Handle NULL aggregate results.
- Refactor application execution into a main function.
- Validate application functionality.

## Technologies

- Python
- SQLite
- SQL
- GitHub Codespaces
- Python sqlite3 module

## Features

- Persistent customer database
- Customer table creation
- Parameterized customer insertion
- Basic duplicate prevention
- Customer retrieval and reporting
- Active customer filtering
- Monthly recurring revenue calculation
- Annualized recurring revenue calculation
- Financial summary reporting
- NULL handling using COALESCE
- Reusable functions and type hints
- Import-safe application structure


## Project Structure

| File | Purpose |
|---|---|
| main.py | Original implementation before final refactoring |
| main_copy.py | Refactored and validated application |
| LESSON_NOTES.txt | Comprehensive technical study notes |
| README.md | Project documentation |
| DECISION_LOG.md | Technical decisions and reasoning |
| serves_link.db | Generated SQLite database excluded from Git |

## Running the Application

Run the original implementation from the lab directory:

    python main.py

Run the refactored implementation:

    python main_copy.py

Verify import safety of the refactored implementation:

    python -c "import main_copy"

Both Python implementations are preserved for educational
comparison and to demonstrate the refactoring process.

The refactored implementation is the final validated
version of this lab.


## Sample Results

| Metric | Result |
|---|---:|
| Active Customers | 2 |
| Monthly Recurring Revenue | $410.50 |
| Annualized Revenue | $4,926.00 |
| Average Monthly Fee | $205.25 |
| Lowest Monthly Fee | $185.50 |
| Highest Monthly Fee | $225.00 |

## Validation

Manual validation included:

- Database connection and table creation
- Customer insertion and retrieval
- Duplicate prevention during repeated execution
- Financial calculation accuracy
- NULL handling
- Import safety
- Regression testing after refactoring

## Limitations

This application is an educational prototype.

Customer names are used for simplified duplicate
detection and are not reliable unique identifiers.

Floating-point values are used for monetary calculations.

Automated tests, database-enforced uniqueness, input
validation, and exception-safe resource management
remain future improvements.

## Roadmap Integration

This lab establishes foundational database integration
skills for the ServeS Link Data Intelligence Platform.

## Author

Juan Villegas
