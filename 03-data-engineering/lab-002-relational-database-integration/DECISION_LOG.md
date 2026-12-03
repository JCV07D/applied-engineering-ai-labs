# Technical Decision Log — Lab 002

## Decision 001 — SQLite Database Engine

**Decision:** Use SQLite as the relational database engine.

**Rationale:** SQLite provides a lightweight database environment without requiring a separate database server or cloud infrastructure.

**Alternative:** PostgreSQL or MySQL.

**Tradeoff:** SQLite has different concurrency, scalability, and type-enforcement characteristics compared with enterprise database engines.

## Decision 002 — Relational Database Normalization

**Decision:** Separate customer records and city information into two related tables.

**Rationale:** Reduce repeated city values and demonstrate relational database relationships.

**Implementation:** Primary key in cities and foreign key in customers.

**Tradeoff:** Retrieving city names alongside customer information requires a join.

## Decision 003 — Integer-Based Financial Storage

**Decision:** Store monthly revenue as integer cents.

**Rationale:** Avoid floating-point precision errors during monetary summation.

**Implementation:** Convert CSV monetary values using Python Decimal before storing integer cents.

**Verification:** SQL recurring revenue equals 93,500 cents, matching Lab 001's $935.00 result.

**Limitation:** The conversion assumes incoming monetary values contain no more than two decimal places.

## Decision 004 — Parameterized SQL Queries

**Decision:** Use SQLite parameter placeholders rather than direct string interpolation.

**Rationale:** Separate SQL instructions from input values and reduce SQL injection risk.

**Implementation:** Python sqlite3 execute() with parameter tuples.

## Decision 005 — Repeated-Load Behavior

**Decision:** Use ON CONFLICT DO NOTHING for existing customer IDs and city names.

**Rationale:** Prevent duplicate records during repeated execution.

**Verification:** Two consecutive executions produced six customers and two cities.

**Limitation:** Changes to existing customer records are not synchronized.

**Future improvement:** Implement controlled upsert operations.

## Decision 006 — Transaction Management

**Decision:** Execute data ingestion inside a connection context manager.

**Rationale:** Commit successful data ingestion and roll back pending ingestion changes when an exception occurs.

**Limitation:** Schema creation occurs separately from the ingestion transaction.

## Decision 007 — Database-Side Analytics

**Decision:** Perform business intelligence calculations using SQL.

**Rationale:** Process data close to its storage location and avoid unnecessary application-side data processing.

**Implementation:** Eleven SQL queries covering filtering, sorting, aggregation, joins, and subqueries.

## Decision 008 — Isolated Automated Testing

**Decision:** Copy the existing database into an in-memory SQLite database for each test.

**Rationale:** Prevent test operations from modifying the original database.

**Verification:** Twelve automated tests passed, including six accuracy tests and six integrity tests.

**Limitation:** Tests validate the generated database rather than comprehensively exercising the ingestion process.

## Decision 009 — Generated Database Artifact

**Decision:** Exclude the generated SQLite database from Git version control.

**Rationale:** The database can be recreated from the source CSV, schema, and loader. Publishing reproducible source files avoids unnecessary binary artifacts.

## Final Verification

- Customer records: 6
- Cities: 2
- Active customers: 5
- Inactive customers: 1
- Monthly recurring revenue: $935.00
- Average active customer revenue: $187.00
- Tampa recurring revenue: $540.00
- Lutz recurring revenue: $395.00
- SQL queries implemented: 11
- Automated tests passed: 12/12
- Repeated-load record count check: Passed

## Lessons Learned

Relational databases provide more than persistent storage. They enable structured relationships, integrity enforcement, transactional data ingestion, and analytical processing.

Reliable data engineering requires reproducible pipelines, financial accuracy, validation, automated testing, and documented technical decisions.

## Future Improvements

- Modularize Python ingestion logic.
- Improve path handling and input validation.
- Introduce strict type enforcement where appropriate.
- Implement controlled upserts.
- Expand automated test coverage.
- Integrate PostgreSQL.
- Introduce logging and CI/CD.
- Benchmark database query performance.