import sqlite3

def connect_db(database: str = "serves_link.db") -> sqlite3.Connection:
    """ Establish a SQLite3 connection to database"""

    connection = sqlite3.connect(database)
    cursor = connection.cursor()
    cursor.execute("PRAGMA foreign_keys = ON;")
    cursor.close()
    return connection

def create_customers_table(connection: sqlite3.Connection) -> None:
    """ Create a customers table in SQLite3"""

    cursor = connection.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS customers(
            customer_id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            email TEXT NOT NULL UNIQUE,
            status TEXT NOT NULL DEFAULT 'active'
        )"""
    )

    connection.commit()
    cursor.close()

def create_invoices_table(connection: sqlite3.Connection) -> None:
    """ Createe Invoices Table us SQLite3.COnnection """

    cursor = connection.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS invoices(
        invoice_id INTEGER PRIMARY KEY AUTOINCREMENT,
        customer_id INTEGER NOT NULL,
        amount REAL NOT NULL,
        invoice_date TEXT NOT NULL,
        payment_status TEXT NOT NULL DEFAULT 'unpaid',
        FOREIGN KEY (customer_id) REFERENCES customers(customer_id)
        )"""
    )

    connection.commit()
    cursor.close()

def add_customer(
    connection: sqlite3.Connection,
    name: str,
    email: str
) -> bool:
    """ ADD customers to customers table"""

    cursor = connection.cursor()

    cursor.execute("""
        SELECT name, email
        FROM customers
        WHERE email = ?""", (email,))

    existing_customer = cursor.fetchone()

    if existing_customer is not None:
        cursor.close()
        return False

    cursor.execute("""
        INSERT into customers(name, email)
        VALUES(?, ?)""", (name,email))

    connection.commit()
    cursor.close()
    return True

def add_invoice(
    connection: sqlite3.Connection,
    customer_id: int,
    amount: float,
    invoice_date: str
) -> bool:
    """ Add invoices into invoice table"""

    cursor = connection.cursor()

    cursor.execute("""
        SELECT customer_id, amount, invoice_date
        FROM invoices
        WHERE customer_id = ? and amount = ? and invoice_date = ?
        """, (customer_id, amount, invoice_date))

    existing_invoice = cursor.fetchone()

    if existing_invoice is not None:
        cursor.close()
        return False

    cursor.execute("""
        INSERT into invoices(customer_id, amount, invoice_date)
        VALUES (?, ?, ?)""", (customer_id, amount, invoice_date)
    )

    connection.commit()
    cursor.close()
    return True

def get_customers(connection: sqlite3.Connection) -> list[tuple]:
    """ Get customers table"""

    cursor = connection.cursor()

    cursor.execute("""
        SELECT *
        FROM customers""")

    customer = cursor.fetchall()
    cursor.close()
    return customer

def get_invoices(
    connection: sqlite3.Connection
) -> list[tuple]:
    """Get invoices"""

    cursor = connection.cursor()

    cursor.execute("""
        SELECT *
        FROM invoices""")

    invoices = cursor.fetchall()
    cursor.close()
    return invoices

def get_customer_invoices(
    connection: sqlite3.Connection
) -> list[tuple]:
    """ Get Customer Invoices"""

    cursor = connection.cursor()

    cursor.execute("""
    SELECT c.name, i.invoice_id, i.amount
    FROM customers c
    INNER JOIN invoices i
        ON c.customer_id = i.customer_id """)

    customers_invoices = cursor.fetchall()
    cursor.close()
    return customers_invoices

def get_customer_revenue(
    connection: sqlite3.Connection
) -> list[tuple]:
    """ Get customer revenue"""

    cursor = connection.cursor()

    cursor.execute("""
        SELECT c.customer_id, c.name, COUNT(i.customer_id) as invoice_count, COALESCE(SUM(i.amount), 0.0) as total_revenue
        FROM customers c
        LEFT JOIN invoices i
            ON c.customer_id = i.customer_id
        GROUP BY c. customer_id, name 
        ORDER BY total_revenue desc""")

    customer_revenue = cursor.fetchall()
    cursor.close()
    return customer_revenue

# def aggregated_info(
#     connection: sqlite3.Connection
# ) -> list[tuple]:

#     cursor = connection.cursor()

#     cursor.execute("""
 #        SELECT 
#             COUNT(i.invoice_id) as invoice_count,
#             COALESCE(SUM(i.amount) as total_revenue)
#             )



def main() -> None:

    connection = connect_db()

    create_customers_table(connection)
    create_invoices_table(connection)

    customers = [{"name":"John Smith", "email":"john@example.com"}, {"name":"Maria Garcia", "email":"maria@example.com"},
        {"name":"David Johnson", "email":"david@example.com"}]

    for customer in customers:
        print(customer)
        add_customer(connection, customer['name'], customer['email'])

    retrieved_customers = get_customers(connection)
    print(retrieved_customers)

    invoices = [{"customer_id":1, "amount":150.00, "invoice_date":"2026-12-01"},
        {"customer_id":1, "amount":200.00, "invoice_date":"2026-12-10"}, 
        {"customer_id":1, "amount":175.00, "invoice_date":"2026-12-20"},
        {"customer_id":2, "amount":300.00, "invoice_date":"2026-12-15"}]

    for invoice in invoices:
        print(invoice)
        add_invoice(connection, invoice['customer_id'], invoice['amount'], invoice['invoice_date'])
   

    retrieved_invoices = get_invoices(connection)
    print(retrieved_invoices)

    customer_invoices = get_customer_invoices(connection)
    print(customer_invoices)

    customer_revenue = get_customer_revenue(connection)
    print(customer_revenue)

    
    source_invoice_count = len(retrieved_invoices)

    aggregated_invoice_count = sum(
        row[2] for row in customer_revenue
    )

    source_invoice_total = sum(
        row[2] for row in retrieved_invoices
    )

    aggregated_invoice_total = sum(
        row[3] for row in customer_revenue
    )

    reconciliation_passed = (
        source_invoice_count == aggregated_invoice_count
        and source_invoice_total == aggregated_invoice_total
    )

    print("Source invoice count:", source_invoice_count)
    print("Aggregated invoice count:", aggregated_invoice_count)
    print("Source invoice total:", source_invoice_total)
    print("Aggregated invoice total:", aggregated_invoice_total)
    print("Reconciliation passed:", reconciliation_passed)
    
    

    connection.close()   
if __name__ == "__main__":
    main()



# ============================================================
# LESSON 009 - LESSON NOTES
# Python/SQL Relational Databases and Financial Reporting
# ServeS Link Development
# December 26, 2026
# ============================================================

## 1. DATABASE CONNECTIVITY
#
# import sqlite3
#
# sqlite3.connect(database) establishes a database connection.
# If the database does not exist, SQLite creates it.
#
# sqlite3.Connection is the connection object's type.
# sqlite3.connect() is the function that creates the connection.
#
# Connection methods:
#   connection.cursor()   - Creates a cursor object.
#   connection.commit()   - Commits a transaction.
#   connection.rollback() - Reverses uncommitted changes.
#   connection.close()    - Closes the database connection.
#
# Cursor methods:
#   cursor.execute()     - Executes a SQL statement.
#   cursor.executemany() - Executes SQL for multiple parameter sets.
#   cursor.fetchone()    - Retrieves the next record or None.
#   cursor.fetchmany(n)  - Retrieves up to n remaining records.
#   cursor.fetchall()    - Retrieves all remaining records.
#   cursor.close()       - Closes the cursor.
#
# Important:
#   cursor.open() does not exist.
#   cursor.commit() does not exist.
#   Closing a cursor does not close the connection.
#   SELECT statements do not require a commit.
#
# Database retrieval sequence:
# Connect -> Cursor -> Execute -> Fetch -> Process -> Close


## 2. FOREIGN KEYS AND REFERENTIAL INTEGRITY
#
# Primary Key (PK):
# Uniquely identifies each record in a table.
#
# Foreign Key (FK):
# References a valid key in another table.
# Foreign key values can appear multiple times.
#
# One-to-many relationship:
# One customer can have multiple invoices.
# Each invoice belongs to one customer.
#
# customers.customer_id (PK)
#          |
#          | 1-to-many
#          |
# invoices.customer_id (FK)
#
# SQLite foreign key enforcement:
#
# cursor.execute("PRAGMA foreign_keys = ON;")
#
# Enable foreign keys for each new database connection.
#
# Attempting to insert an invoice for a nonexistent customer
# raises sqlite3.IntegrityError when enforcement is enabled.
#
# An orphan record is a child record without a valid parent.
#
# Important:
# connection.execute() returns a cursor, not a connection.
# Do not overwrite the connection variable with that result.


## 3. CREATING RELATIONAL TABLES
#
# General SQL syntax:
#
# CREATE TABLE IF NOT EXISTS table_name (
#     column_name DATA_TYPE CONSTRAINTS
# );
#
# Common constraints:
#   PRIMARY KEY   - Uniquely identifies a record.
#   AUTOINCREMENT - Automatically generates increasing IDs.
#   NOT NULL      - Prevents NULL values.
#   UNIQUE        - Prevents duplicate values.
#   DEFAULT       - Supplies a value when one is omitted.
#   FOREIGN KEY   - Establishes a relationship between tables.
#
# Customers table:
#
# CREATE TABLE IF NOT EXISTS customers (
#     customer_id INTEGER PRIMARY KEY AUTOINCREMENT,
#     name TEXT NOT NULL,
#     email TEXT NOT NULL UNIQUE,
#     status TEXT NOT NULL DEFAULT 'active'
# );
#
# Invoices table:
#
# CREATE TABLE IF NOT EXISTS invoices (
#     invoice_id INTEGER PRIMARY KEY AUTOINCREMENT,
#     customer_id INTEGER NOT NULL,
#     amount REAL NOT NULL,
#     invoice_date TEXT NOT NULL,
#     payment_status TEXT NOT NULL DEFAULT 'unpaid',
#     FOREIGN KEY (customer_id)
#         REFERENCES customers(customer_id)
# );
#
# Create the parent table before populating the child table.
#
# Common mistakes:
#   IF NOT EXIST  -> Incorrect
#   IF NOT EXISTS -> Correct
#
# Do not use AS when explicitly defining table columns.
# Enclose the foreign key column in parentheses.
# Separate column definitions and constraints with commas.
#
# REAL is acceptable for this introductory financial lab.
# Production financial systems should use exact monetary
# representations, such as integer cents.


## 4. PARAMETERIZED SQL QUERIES
#
# Parameterized queries separate SQL instructions from data.
# They help prevent SQL injection and quoting errors.
#
# Example:
#
# cursor.execute(
#     "INSERT INTO customers (name, email) VALUES (?, ?)",
#     (name, email)
# )
#
# The question marks are parameter placeholders.
# Python supplies their values through a tuple.
#
# Single-element tuple:
#   (email,) -> Tuple
#   (email)  -> Not a tuple
#
# The number of placeholders must match the number of values.
#
# INSERT, UPDATE and DELETE normally require a commit
# to persist changes when using transactions.


## 5. DUPLICATE DETECTION AND BOOLEAN RETURNS
#
# Check whether a customer already exists:
#
# cursor.execute(
#     "SELECT * FROM customers WHERE email = ?",
#     (email,)
# )
#
# existing_customer = cursor.fetchone()
#
# if existing_customer is not None:
#     cursor.close()
#     return False
#
# If insertion succeeds:
#     connection.commit()
#     cursor.close()
#     return True
#
# A function returning True or False should use -> bool.
#
# Python capitalization:
#   bool  - Boolean type.
#   True  - Boolean value.
#   False - Boolean value.
#
# Bool is not the built-in Boolean type.
#
# Duplicate customer detection should use a unique identifier
# such as email, rather than name.
#
# Two different customers may have identical names.
#
# The database UNIQUE constraint provides the final protection
# against duplicate emails, including concurrent insertions.
#
# Production implementations should also handle IntegrityError
# and roll back failed transactions appropriately.


## 6. INVOICE INSERTION AND BUSINESS LOGIC
#
# Invoice insertion requires:
#   customer_id
#   amount
#   invoice_date
#
# invoice_id is automatically generated.
# payment_status defaults to 'unpaid'.
#
# Temporary duplicate detection used in this lesson:
#
# WHERE customer_id = ?
# AND amount = ?
# AND invoice_date = ?
#
# This works for our simplified sample dataset but is not
# a reliable production duplicate detection rule.
#
# Two legitimate invoices may have the same customer,
# amount and date while representing different services.
#
# Future solutions:
#   Unique invoice numbers.
#   Idempotency keys.
#   Database uniqueness constraints.
#   Transaction and exception handling.
#
# Important engineering principle:
# Technically correct code can still contain incorrect
# business logic.


## 7. LISTS, DICTIONARIES AND LOOPS
#
# A list can contain multiple dictionaries.
# Each dictionary represents a structured customer record.
#
# customers = [
#     {"name": "John Smith", "email": "john@example.com"},
#     {"name": "Maria Garcia", "email": "maria@example.com"},
#     {"name": "David Johnson", "email": "david@example.com"}
# ]
#
# for customer in customers:
#     add_customer(
#         connection,
#         customer["name"],
#         customer["email"]
#     )
#
# Dictionary keys must match exactly.
#
# customer["email"] retrieves the value for the email key.
# customer[email] treats email as a variable.
#
# Invoice dictionary example:
#
# invoice = {
#     "customer_id": 1,
#     "amount": 150.00,
#     "invoice_date": "2026-12-01"
# }
#
# Numeric values should not be enclosed in quotation marks
# when the intended Python types are int or float.
#
# Python type hints do not automatically convert or enforce
# the types of supplied arguments.
#
# SQLite may convert numeric strings based on column affinity,
# but maintaining correct Python types is better practice.


## 8. DEBUGGING AND COMMON PYTHON ERRORS
#
# KeyError:
# Occurs when a requested dictionary key does not exist.
#
# Example from today's lesson:
#   "eamil" instead of "email"
#
# Debugging technique:
#
# for customer in customers:
#     print(customer)
#     add_customer(
#         connection,
#         customer["name"],
#         customer["email"]
#     )
#
# Printing the current record helped identify the incorrect key.
#
# NameError:
# Occurs when a referenced variable or name is undefined.
#
# Example:
# Calling cursor.close() inside main() when no cursor
# was created within main().
#
# Variables created inside functions normally have local scope.
#
# AttributeError:
# Occurs when an object does not have the requested attribute
# or method, such as cursor.commit().
#
# OperationalError:
# Can occur when SQL syntax is incorrect.
#
# IntegrityError:
# Can occur when database constraints are violated.
#
# Method reference versus method execution:
#   cursor.close   -> References the method.
#   cursor.close() -> Executes the method.


## 9. RETRIEVING AND VALIDATING DATA
#
# General retrieval pattern:
#
# cursor = connection.cursor()
# cursor.execute("SELECT * FROM customers")
# customers = cursor.fetchall()
# cursor.close()
# return customers
#
# fetchall() normally returns a list of tuples.
#
# Example:
# [
#     (1, "John Smith", "john@example.com", "active"),
#     (2, "Maria Garcia", "maria@example.com", "active"),
#     (3, "David Johnson", "david@example.com", "active")
# ]
#
# Retrieval functions should return data rather than print it.
# The calling function decides how to display or process it.
#
# Source-to-target validation:
# Compare the intended input data against the records
# actually stored in the destination database.
#
# A program running without errors does not automatically
# prove that the expected data was inserted correctly.


## 10. INNER JOIN
#
# INNER JOIN returns records with matching values in both tables.
#
# SELECT c.name, i.invoice_id, i.amount
# FROM customers c
# INNER JOIN invoices i
#     ON c.customer_id = i.customer_id;
#
# Table aliases:
#   c = customers
#   i = invoices
#
# Verified result:
#
# John Smith   | 1 | 150.00
# John Smith   | 2 | 200.00
# John Smith   | 3 | 175.00
# Maria Garcia | 4 | 300.00
#
# David Johnson is excluded because he has no invoices.
#
# INNER JOIN is useful when only matching records are needed.


## 11. LEFT JOIN AND FINANCIAL AGGREGATION
#
# LEFT JOIN returns every record from the left table,
# including records without a matching right-table record.
#
# SELECT
#     c.customer_id,
#     c.name,
#     COUNT(i.invoice_id) AS invoice_count,
#     COALESCE(SUM(i.amount), 0) AS total_revenue
# FROM customers c
# LEFT JOIN invoices i
#     ON c.customer_id = i.customer_id
# GROUP BY c.customer_id, c.name
# ORDER BY total_revenue DESC;
#
# COUNT() counts records or non-NULL column values.
# SUM() calculates the total of numeric values.
# COALESCE() returns the first non-NULL expression.
# GROUP BY combines records into groups for aggregation.
# ORDER BY sorts the resulting records.
# DESC sorts in descending order.
#
# COUNT(*) versus COUNT(i.invoice_id):
#
# COUNT(*) counts the unmatched customer row in a LEFT JOIN.
# COUNT(i.invoice_id) ignores NULL invoice IDs and correctly
# returns zero for customers without invoices.
#
# SUM() returns NULL when no non-NULL values exist.
# COALESCE(SUM(i.amount), 0) replaces that NULL with zero.
#
# Group by customer ID and name, not name alone.
# Grouping only by name may combine different customers
# who happen to have identical names.
#
# Verified financial report:
#
# Customer ID | Name          | Invoices | Total
# 1           | John Smith    | 3        | 525.00
# 2           | Maria Garcia  | 1        | 300.00
# 3           | David Johnson | 0        |   0.00
#
# Total invoices: 4
# Total invoiced amount: $825.00
#
# Invoiced amounts are not necessarily collected revenue.
# All four sample invoices currently have unpaid status.


## 12. GENERATOR EXPRESSIONS AND TUPLE INDEXING
#
# General generator expression:
#
# expression for item in collection
#
# Example:
#
# sum(row[2] for row in retrieved_invoices)
#
# Python processes each tuple and extracts the value
# located at index 2, then sum() adds those values.
#
# Generator expressions produce values as needed rather
# than constructing an entire intermediate list.
#
# Equivalent traditional loop:
#
# total = 0
# for row in retrieved_invoices:
#     total += row[2]
#
# Invoice tuple structure:
#   row[0] = invoice_id
#   row[1] = customer_id
#   row[2] = amount
#   row[3] = invoice_date
#   row[4] = payment_status
#
# Customer revenue tuple structure:
#   row[0] = customer_id
#   row[1] = name
#   row[2] = invoice_count
#   row[3] = total_revenue


## 13. POST-AGGREGATION DATA RECONCILIATION
#
# Reconciliation checks whether transformations preserve
# expected record counts and financial totals.
#
# source_invoice_count = len(retrieved_invoices)
#
# aggregated_invoice_count = sum(
#     row[2] for row in customer_revenue
# )
#
# source_invoice_total = sum(
#     row[2] for row in retrieved_invoices
# )
#
# aggregated_invoice_total = sum(
#     row[3] for row in customer_revenue
# )
#
# reconciliation_passed = (
#     source_invoice_count == aggregated_invoice_count
#     and source_invoice_total == aggregated_invoice_total
# )
#
# Verified results:
#
# Source invoice count: 4
# Aggregated invoice count: 4
# Source invoice total: 825.0
# Aggregated invoice total: 825.0
# Reconciliation passed: True
#
# The logical AND operator requires both conditions
# to evaluate to True.
#
# Reconciliation helps detect records or financial amounts
# that were accidentally duplicated or omitted.
#
# Matching totals do not guarantee complete record-level
# accuracy. Additional validation is necessary.
#
# This reconciliation implementation was instructor-guided.
# Independent implementation requires further practice.


## 14. MAIN FUNCTION AND PROGRAM ORCHESTRATION
#
# The main() function coordinates the application workflow.
#
# Today's workflow:
#
# 1. Establish database connection.
# 2. Enable foreign key enforcement.
# 3. Create customers table.
# 4. Create invoices table.
# 5. Insert sample customers.
# 6. Retrieve and verify customers.
# 7. Insert sample invoices.
# 8. Retrieve and verify invoices.
# 9. Execute INNER JOIN.
# 10. Execute LEFT JOIN and financial aggregation.
# 11. Reconcile invoice counts and financial totals.
# 12. Close the database connection.
#
# Entry-point guard:
#
# if __name__ == "__main__":
#     main()
#
# This runs main() when the file is executed directly,
# but prevents automatic execution when imported as a module.
#
# Execute from the terminal:
#
# python lesson_009.py


## 15. GIT TERMINAL WORKFLOW
#
# git status
# Displays the repository's current status.
#
# git diff
# Displays unstaged changes to tracked files.
#
# git add 'lesson_009.py'
# Stages only the specified file.
#
# git diff --cached
# Displays staged changes before committing.
#
# git commit -m "feat: add customer invoices and revenue reporting"
# Records staged changes in the local Git repository.
#
# The -m option specifies the commit message.
#
# git push
# Transfers local commits to the remote GitHub repository.
#
# git status
# Verifies the repository and branch synchronization.
#
# Git workflow:
#
# Working directory -> Staging area -> Local repository
#                   -> Remote GitHub repository
#
# Conventional commit prefixes:
#   feat:     New functionality.
#   fix:      Bug correction.
#   docs:     Documentation.
#   refactor: Code restructuring.
#   test:     Automated testing.
#   chore:    Maintenance.
#   perf:     Performance improvement.
#   ci:       Continuous integration configuration.
#
# Avoid git add . when unrelated files are present.
# Stage only the files intended for the current commit.
#
# Today's result:
# Lesson 009 was successfully committed and pushed.
# Local main branch was synchronized with origin/main.
# Other unrelated changes remained unstaged.


## 16. LESSON RESULTS AND FUTURE REINFORCEMENT
#
# Completion date: December 26, 2026
# Projected study duration: 2 hours 13 minutes
# Estimated actual duration: 3 hours 35 minutes
# Dinner break excluded.
#
# Final knowledge assessment: 5/5 (100%)
#
# Database validation:
#   Customers: 3
#   Invoices: 4
#   Total invoiced amount: $825.00
#   Invoice count discrepancy: 0
#   Financial discrepancy: $0.00
#   Reconciliation: PASSED
#   GitHub push: SUCCESSFUL
#
# Demonstrated strengths:
#   Parameterized SQL queries.
#   Lists, dictionaries and loops.
#   Reusable Python functions.
#   Duplicate detection and early returns.
#   INNER JOIN implementation.
#   LEFT JOIN and financial aggregation.
#   Runtime debugging.
#   Selective Git staging and pushing.
#
# Areas requiring further independent practice:
#   Connection versus cursor methods.
#   Transaction management.
#   Foreign key constraint syntax.
#   Generator expressions.
#   Independent data reconciliation.
#   Git commit syntax.
#
# Future engineering improvements:
#   Exception handling and rollback.
#   Exact financial data types.
#   Automated unit tests using pytest.
#   Reliable invoice idempotency.
#   Database indexes and performance optimization.
#   PostgreSQL migration.
#   GitHub Actions and CI/CD.
#
# ============================================================
# END OF LESSON 009
# ============================================================
