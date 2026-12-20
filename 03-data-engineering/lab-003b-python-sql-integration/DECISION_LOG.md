
# Lab 003B - Technical Decision Log

## Project: ServeS Link Customer Revenue System

Author: Juan Villegas
Development: December 16-18, 2026
Repository finalization: December 20, 2026

## Decision 001 - SQLite

Selected SQLite because it provides a lightweight
relational database without requiring a separate
database server.

This allows us to focus on Python and SQL integration
before transitioning to PostgreSQL.

## Decision 002 - Parameterized Queries

Used question mark placeholders to separate SQL
instructions from supplied data.

Benefits:
- Reduces SQL injection risk.
- Improves query reusability.
- Separates application data from SQL instructions.

## Decision 003 - Reusable Database Functions

Separated database operations into individual functions.

Benefits:
- Improved maintainability.
- Reduced code duplication.
- Separation of concerns.
- Easier debugging and future testing.

## Decision 004 - Shared Database Connection

Passed an existing database connection into individual
functions instead of creating unnecessary connections.

Each function manages its own cursor while the main
application manages the shared connection.

## Decision 005 - Duplicate Prevention

Implemented a SELECT-before-INSERT approach to prevent
duplicate sample customer records.

The function returns False when a matching customer
already exists and True when a new customer is inserted.

Limitations:
- Customer names are not reliable unique identifiers.
- Concurrent operations could create duplicates.

Future improvement:
Use reliable customer identifiers and database-level
UNIQUE constraints.

## Decision 006 - SQL Financial Aggregation

Performed financial calculations directly in SQLite
using COUNT, SUM, AVG, MIN, and MAX.

Combined multiple financial metrics into one query
to reduce unnecessary database operations.

## Decision 007 - NULL Handling

Implemented COALESCE to replace NULL aggregate results
with numerical fallback values.

This prevents missing financial results when no active
customers exist.

## Decision 008 - Tuple Unpacking

Used tuple unpacking to assign financial query results
to descriptive Python variables.

This improves readability and reduces reliance on
repeated tuple indexing.

## Decision 009 - Type Hints and Docstrings

Added type annotations and function docstrings to
communicate expected inputs, outputs, and responsibilities.

Type hints improve readability and development tooling
but do not automatically enforce types at runtime.

## Decision 010 - Application Refactoring

Introduced a main() function and an entry-point guard:

    if __name__ == "__main__":
        main()

This improves application organization and prevents
main() from automatically executing during imports.

## Decision 011 - Preserve Both Implementations

Retained main.py as the original implementation and
main_copy.py as the refactored implementation.

Both files are intentionally preserved to demonstrate
the development and refactoring process.

The refactored implementation is the final validated
version of the application.

## Decision 012 - Separate Educational Documentation

Moved comprehensive study notes into LESSON_NOTES.txt
instead of maintaining hundreds of lines of educational
comments inside the Python source files.

Benefits:
- Cleaner source code.
- Improved repository organization.
- Preservation of learning history.
- Easier technical reference and review.

## Decision 013 - Application Validation

Performed manual validation of:

- Database connectivity.
- Table creation.
- Customer insertion.
- Customer retrieval.
- Duplicate prevention.
- Financial calculations.
- NULL handling.
- Import safety.
- Regression testing after refactoring.

Verified financial results:

- Active customers: 2
- Monthly recurring revenue: $410.50
- Annualized recurring revenue: $4,926.00
- Average monthly fee: $205.25
- Minimum monthly fee: $185.50
- Maximum monthly fee: $225.00

## Decision 014 - Git Ignore Configuration

Excluded generated database files, Python cache files,
virtual environments, and sensitive configuration files
from normal Git tracking.

Validated ignore rules using:

    git check-ignore -v serves_link.db __pycache__/ .env

All three tested paths matched existing ignore rules.

## Future Engineering Improvements

- Exception handling.
- Transaction rollback.
- Automated testing with pytest.
- Database-level uniqueness constraints.
- Input validation.
- Financial precision using integer cents or Decimal.
- Structured logging.
- PostgreSQL integration.
- Multi-table financial reporting.
- Automated data quality validation.

## Conclusion

Lab 003B establishes the foundational Python and SQL
integration capabilities required for the ServeS Link
Data Intelligence Platform.

Future labs will progressively expand this foundation
into more advanced data engineering applications.
