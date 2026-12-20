import sqlite3

# connection = sqlite3.connect("serves_link.db")
# print("Successfully connected to ServeS Link database")
# Below, I transformed this into a reusable function


def connect_database(db_name: str = "serves_link.db") -> sqlite3.Connection:
    """Establish a connection to SQLite database"""

    connection = sqlite3.connect(db_name)
    return connection





# cursor = connection.cursor()
# cursor.execute("SELECT 175 * 12")
# result = cursor.fetchone()
# print(f' Annual Revenue: ${result[0]:.2f}')

# cursor.execute("""
#     CREATE TABLE IF NOT EXISTS customers(
#     customer_id INTEGER PRIMARY KEY,
#     customer_name TEXT NOT NULL,
#     monthly_fee REAL NOT NULL,
#     status TEXT DEFAULT 'Active'
#     )""")
# connection.commit()
# print("Customers table created successfully.")

def create_customers_table(connection: sqlite3.Connection) -> None:
    """ Creates the customer table using the connection parameter"""
    cursor = connection.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS customers(
        customer_id INTEGER PRIMARY KEY,
        customer_name TEXT NOT NULL,
        monthly_fee REAL NOT NULL,
        status TEXT DEFAULT 'Active'
    )""")
    connection.commit()
    cursor.close()
    print("Customers table created successfully.")





# cursor.execute("""
#     INSERT INTO customers (customer_name, monthly_fee, status)
#     VALUES(?, ?, ?)
#     """, (customer_name, monthly_fee, status))
# connection.commit()
# print(f'Customer {customer_name} added successfully')

# cursor.execute("""
#     SELECT customer_id, customer_name, monthly_fee, status
#     FROM customers
#     """)
# customers = cursor.fetchall()

def add_customer(
    connection: sqlite3.Connection,
    customer_name: str,
    monthly_fee: float,
    status: str = "Active"
) -> bool:
    """ Insert a customer if it does not already exist"""

    cursor = connection.cursor()

    cursor.execute("""
        SELECT customer_id, customer_name, monthly_fee, status
        FROM customers
        WHERE customer_name = ?
        """, (customer_name,))

    existing_customer = cursor.fetchone()

    if existing_customer is not None:
        cursor.close()
        return False

    cursor.execute("""
        INSERT INTO customers(customer_name, monthly_fee, status)
        VALUES (?, ?, ?)
        """, (customer_name, monthly_fee, status))

    connection.commit()
    cursor.close()
    return True



## cursor.execute("""
##     DELETE FROM customers
##     WHERE customer_id BETWEEN ? and ?
##     """, (3,6))
## connection.commit()

def get_customers(connection: sqlite3.Connection) -> list[tuple]:
    """ Retrieve all customers fromt he database"""

    cursor = connection.cursor()

    cursor.execute("""
        SELECT customer_id, customer_name, monthly_fee, status
        FROM customers
        """)

    customers = cursor.fetchall()
    cursor.close()

    return customers



def count_total_customers(connection: sqlite3.Connection) -> int:
    """Return the toal number of customers"""

    cursor = connection.cursor()

    cursor.execute("""
        SELECT COUNT(*)
        FROM customers
        """)
    result = cursor.fetchone()

    cursor.close()

    return result[0]

# total_customers = count_total_customers(connection)

# print(f"Total Customers: {total_customers}")

def count_active_customers(connection: sqlite3.Connection) -> int:
    """Return the toal number of customers"""

    cursor = connection.cursor()

    cursor.execute("""
        SELECT COUNT(*)
        FROM customers
        WHERE status = 'Active'
        """)
    result = cursor.fetchone()

    cursor.close()

    return result[0]

# total_active_customers = count_active_customers(connection)
# print(f"Total Active Customers: {total_active_customers}")

def calculate_monthly_revenue(connection: sqlite3.Connection) -> float:
    """ Calculates monthly revenue of total active customers"""


    cursor = connection.cursor()

    cursor.execute("""
        SELECT COALESCE(SUM(monthly_fee), 0.0)
        FROM customers
        WHERE status = 'Active'
        """)

    result = cursor.fetchone()
    
    cursor.close()

    return result[0]

# monthly_recurring = calculate_monthly_revenue(connection)
# print(f'Monthly Recurring Revenue: ${monthly_recurring:.2f}')



def get_financial_summary(connection: sqlite3.Connection) -> tuple[int, float, float, float, float]:
    """ Return financial summary which includes number of active customers,
    monthly recurring revenue, average monthly fee, lowest and highest monthly fee"""

    cursor = connection.cursor()

    cursor.execute("""
        SELECT
            COUNT(*),
            COALESCE(SUM(monthly_fee), 0.0),
            COALESCE(AVG(monthly_fee), 0.0),
            COALESCE(MIN(monthly_fee), 0.0),
            COALESCE(MAX(monthly_fee), 0.0)
        FROM customers
        WHERE status = 'Active'
        """)
    
    result = cursor.fetchone()
    
    cursor.close()

    return result



def main() -> None:

    connection = connect_database()
    print("Successfully connected to ServeS Link database")

    cursor = connection.cursor()

    create_customers_table(connection)
    cursor.execute("""
        SELECT name
        FROM sqlite_master
        WHERE type = 'table';""")
    result = cursor.fetchall()
    print(result)


#     customer_name = "Michael Johnson"
#     monthly_fee = 185.50
#     status = "Active"

    michael_johnson_check = add_customer(connection, "Michael Johnson", 185.50, "Active")
    sarah_williams_check = add_customer(connection, "Sarah Williams", 225.00, "Active")
    print(f"Michael Johnson: {michael_johnson_check}")
    print(f'Sarah Willams: {sarah_williams_check}')


    customers = get_customers(connection)
    for customer in customers:
    #    print(customer)
        print(f"Customer ID: {customer[0]}")
        print(f"Customer Name: {customer[1]}")
        print(f"Customer Monthly Fee ${customer[2]:.2f}")
        print(f"Customer Status: {customer[3]}")
        print("....." *15)

    active_customer_count, monthly_recurring_revenue, avg_monthly_fee, min_monthly_fee, max_monthly_fee = get_financial_summary(connection)
    print("..." * 5)
    print("SERVES LINK FINANCIAL SUMMARYY")
    print("..." * 5)
    print(f'Active Customer Count: {active_customer_count}')
    print(f'Monthly Revenue: ${monthly_recurring_revenue:.2f}')
    print(f'Projected Annual Revenue: ${12 * monthly_recurring_revenue:,.2f}')
    print(f'Avereage Monthly Fee: ${avg_monthly_fee:.2f}')
    print(f'Lowest Monthly Fee: ${min_monthly_fee:.2f}')
    print(f'Highest Monthly Fee: ${max_monthly_fee:.2f}')
    print("..." * 5)


    cursor.close()
    connection.close()
if __name__ == "__main__":
    main()

# ============================================================
# LAB 003B - PYTHON AND SQL INTEGRATION
# ServeS Link Customer Revenue System
# Study Notes and Development Log
# Date: December 16, 2026
# ============================================================

# LESSON 1 - DATABASE CONNECTIONS
#
# sqlite3 is a built-in Python module that allows Python
# to communicate with SQLite databases.
#
# sqlite3.connect() opens an existing database or creates
# a new database file if one does not exist.
#
# A connection variable contains a Connection object.
# Closing the connection does not delete the database.


# LESSON 2 - DATABASE CURSORS
#
# A cursor is an object used to execute SQL statements
# and retrieve query results.
#
# connection.cursor() creates a cursor.
# cursor.execute() executes a SQL statement.
# cursor.fetchone() retrieves the next row as a tuple
# by default, or None if no rows remain.
#
# Tuple indexing allows access to individual values.
# Example: result[0] retrieves the first value.
#
# SQL can perform calculations before returning results
# to Python.


# LESSON 3 - CREATING DATABASE TABLES
#
# CREATE TABLE IF NOT EXISTS prevents an error when
# attempting to create a table that already exists.
#
# A database can contain multiple tables.
#
# INTEGER PRIMARY KEY uniquely identifies records
# and allows SQLite to generate integer IDs.
#
# NOT NULL prevents a column from containing NULL.
# It does not prevent empty strings.
#
# DEFAULT supplies a value when a column is omitted
# during an insertion.
#
# Changing a CREATE TABLE statement does not automatically
# modify or remove an existing table.
#
# sqlite_master is a system catalog that can be queried
# to identify existing database tables.
#
# SQLite database files are binary files and should not
# be manually edited using a text editor.


# LESSON 4 - PARAMETERIZED QUERIES
#
# Parameterized queries separate SQL instructions from
# the data supplied by Python.
#
# Question marks (?) act as parameter placeholders.
# Values are supplied separately as a tuple.
#
# The number of placeholders must match the number
# of supplied values.
#
# Incorrect parameter counts raise ProgrammingError,
# regardless of column defaults or constraints.
#
# Parameterized queries help prevent SQL injection.
# Avoid using f-strings to insert untrusted values
# directly into SQL statements.
#
# connection.commit() saves pending transaction changes.
# Uncommitted insertions can be rolled back when the
# database connection is closed.


# LESSON 5 - RETRIEVING DATABASE RECORDS
#
# SELECT retrieves information from database tables.
#
# fetchone() retrieves the next row.
# fetchmany(n) retrieves up to n remaining rows.
# fetchall() retrieves all remaining rows.
#
# By default, fetchall() returns a list of tuples.
# If no records exist, it returns an empty list [].
#
# A for loop can iterate through database records.
# Tuple indexing accesses individual column values.
#
# Statements that process each record must be indented
# inside the loop.
#
# F-strings can format financial values for display.
# The format specifier .2f displays two decimal places.


# DATA QUALITY AND DEBUGGING
#
# Problem 1:
# Initially used the database name as the table name.
#
# Resolution:
# Corrected the table name to customers.
#
# Problem 2:
# Encountered a column-name mismatch during insertion.
#
# Resolution:
# Corrected the column reference and successfully
# executed the insertion.
#
# Problem 3:
# Repeated program execution inserted duplicate records.
#
# Lesson learned:
# INSERT statements are not automatically idempotent.
# Repeated execution can create duplicate records.
#
# Problem 4:
# Formatted output was placed outside the for loop.
#
# Required correction:
# Move formatted output inside the loop.
#
# Duplicate removal:
# Use a targeted DELETE statement with a WHERE clause.
# Verify affected records before deleting them.
# Commit changes and verify the remaining records.


# FUTURE IMPROVEMENTS
#
# 1. Implement duplicate prevention.
# 2. Create reusable database functions.
# 3. Add function docstrings and type hints.
# 4. Implement exception handling and rollback.
# 5. Calculate monthly and annual recurring revenue.
# 6. Implement automated testing.
# 7. Improve database schema and data validation.
# 8. Create README and technical decision log.
#
# ============================================================
# END OF STUDY NOTES
# ============================================================

# ============================================================
# LAB 003B - PYTHON AND SQL INTEGRATION
# ServeS Link Customer Revenue System
# Study Notes and Development Log - Session 2
# Date: December 17, 2026
# Coding Time: Approximately 1 hour and 30 minutes
# ============================================================


# LESSON 6 - REUSABLE DATABASE FUNCTIONS
#
# Refactoring is the process of restructuring existing code
# to improve readability, reusability, and maintainability
# without changing its intended behavior.
#
# Instead of writing all instructions directly in the main
# program, we can divide responsibilities into functions.
#
# Separation of concerns is a software engineering principle
# where different components have distinct responsibilities.
#
# Benefits:
# - Reduces repetitive code.
# - Improves readability.
# - Simplifies debugging.
# - Makes automated testing easier.
# - Allows functions to be reused in other applications.


# ============================================================
# LESSON 6.1 - REUSABLE DATABASE CONNECTIONS
# ============================================================
#
# A database connection can be established inside a function
# and returned to the calling program.
#
# Example function signature:
#
# def connect_database(
#     db_name: str = "serves_link.db"
# ) -> sqlite3.Connection:
#
# The parameter db_name allows the caller to choose which
# database to connect to.
#
# A default parameter supplies a value when the caller
# does not provide an argument.
#
# connect_database()
# Connects to the default serves_link.db database.
#
# connect_database("test.db")
# Connects to a different database.
#
# sqlite3.Connection is an object type annotation.
#
# Type hints are not limited to basic data types such as
# int, float, str, and bool.
#
# They can also describe objects such as:
#
# sqlite3.Connection
# sqlite3.Cursor
#
# Type hints communicate expected types but do not
# automatically enforce them at runtime.
#
# Returning the connection object allows other functions
# to reuse the same database connection.
#
# Initial mistake:
# Defined db_name without a default value.
#
# Correction:
# Added the default value and called the function without
# supplying an argument.
#
# Practical application:
# Different databases can be used for development,
# testing, and production without rewriting the function.


# ============================================================
# LESSON 6.2 - REUSABLE TABLE CREATION FUNCTIONS
# ============================================================
#
# Dependency injection involves supplying a required
# dependency to a function instead of having the function
# create that dependency itself.
#
# In this lab, the dependency is a database connection.
#
# Example function signature:
#
# def create_customers_table(
#     connection: sqlite3.Connection
# ) -> None:
#
# The function receives an existing connection object.
#
# This avoids unnecessarily creating another connection
# every time a database operation is performed.
#
# Multiple cursors can use the same database connection.
#
# A local cursor is created inside the function to execute
# the SQL statements required by that function.
#
# The return type None indicates that the function is not
# expected to return a meaningful value.
#
# The function performs an operation instead.
#
# Resource management:
#
# - Create a local cursor.
# - Execute the required SQL statements.
# - Commit pending changes when appropriate.
# - Close the local cursor.
# - Preserve the database connection for other functions.
#
# Closing the cursor does not close the database connection.
#
# The calling program is responsible for closing the shared
# connection when all database operations are finished.
#
# CREATE TABLE IF NOT EXISTS allows the table creation
# function to be executed repeatedly without attempting
# to recreate an existing table.
#
# However, it does not automatically update the schema
# of an existing table.


# ============================================================
# LESSON 6.3 - CUSTOMER INSERTION AND DUPLICATE PREVENTION
# ============================================================
#
# Repeated execution of an INSERT statement can create
# duplicate database records.
#
# Duplicate records are a data quality problem because
# they can distort business reports and financial metrics.
#
# Example:
#
# Actual customer monthly revenue: $185.50
# Five duplicate copies: $927.50
#
# Duplicate records can cause:
#
# - Overstated revenue.
# - Incorrect customer counts.
# - Inaccurate business intelligence reports.
# - Poor business decisions.
#
# Instead of repeatedly deleting duplicate records,
# we can implement preventive logic.
#
# Our add_customer() function follows this process:
#
# 1. Receive the connection and customer information.
# 2. Create a local cursor.
# 3. Search for an existing customer.
# 4. Retrieve the first matching record.
# 5. If the customer exists, return False.
# 6. Otherwise, insert the customer.
# 7. Commit the transaction.
# 8. Close the cursor.
# 9. Return True.
#
# Example function signature:
#
# def add_customer(
#     connection: sqlite3.Connection,
#     customer_name: str,
#     monthly_fee: float,
#     status: str = "Active"
# ) -> bool:
#
# The Boolean return value communicates whether a new
# customer was successfully inserted.
#
# True:
# A new customer was inserted.
#
# False:
# The insertion was skipped because a matching customer
# already existed.
#
# The calling program can use this returned value to
# determine what action to take next.


# SINGLE-ELEMENT TUPLES
#
# A tuple containing one element requires a trailing comma.
#
# (customer_name)
# This is a string if customer_name is a string.
#
# (customer_name,)
# This is a tuple containing one element.
#
# (customer_name, monthly_fee)
# This is a tuple containing two elements.
#
# SQLite parameterized queries require the supplied
# parameters to match the number of placeholders.
#
# A single placeholder can receive a single-element tuple.


# CHECKING WHETHER A RECORD EXISTS
#
# cursor.fetchone() retrieves the next matching row.
#
# If a matching record exists, it returns a tuple
# by default.
#
# If no matching record exists, it returns None.
#
# The following condition checks whether a record exists:
#
# if existing_customer is not None:
#
# The keyword is checks object identity.
#
# Checking for None using is or is not is the preferred
# Python convention.


# EARLY RETURN
#
# An early return exits a function before the remaining
# instructions inside that function are executed.
#
# Example:
#
# if existing_customer is not None:
#     cursor.close()
#     return False
#
# The insertion instructions below this condition will
# not execute if the customer already exists.
#
# Important distinction:
#
# return False exits the current function.
# It does not terminate the entire Python program.
#
# The calling program continues executing after receiving
# the returned value.


# IDEMPOTENCY
#
# Idempotency means that repeating an operation produces
# the same intended effect on the system's state.
#
# Our duplicate prevention logic makes repeated insertion
# attempts leave the customer records unchanged when a
# matching name already exists.
#
# The return value can differ between executions even
# when the final database state remains unchanged.
#
# Test results:
#
# First execution:
# Michael Johnson: False
# Sarah Williams: True
#
# Second execution:
# Michael Johnson: False
# Sarah Williams: False
#
# Final database state:
# Two customer records without additional duplicates.
#
# Production limitation:
#
# Customer names are not reliable unique identifiers.
# Different customers can have identical names.
#
# Our current SELECT-before-INSERT approach also does not
# guarantee duplicate prevention during concurrent writes.
#
# A production system should use reliable identifiers
# and database-level UNIQUE constraints.
#
# Future improvements may include:
#
# - Unique external customer identifiers.
# - Database-level uniqueness constraints.
# - INSERT ON CONFLICT handling.
# - Transaction management.
# - Exception handling and rollback.


# ============================================================
# LESSON 6.4 - REUSABLE CUSTOMER RETRIEVAL FUNCTIONS
# ============================================================
#
# Data retrieval and data presentation should be separated.
#
# A retrieval function should obtain the required data
# and return it to the calling program.
#
# The calling program determines how the data is used.
#
# Example function signature:
#
# def get_customers(
#     connection: sqlite3.Connection
# ) -> list[tuple]:
#
# The function performs the following operations:
#
# 1. Receives the existing database connection.
# 2. Creates a local cursor.
# 3. Executes a SELECT statement.
# 4. Retrieves all matching records using fetchall().
# 5. Closes the local cursor.
# 6. Returns the customer records.
#
# Printing is performed outside the retrieval function.
#
# This allows the same returned data to be used for:
#
# - Terminal reports.
# - Financial calculations.
# - Tableau dashboards.
# - Data pipelines.
# - APIs.
# - Web applications.
# - AI agents.
#
# Returning data is more flexible than printing data
# directly inside a retrieval function.


# NESTED TYPE HINTS
#
# Type annotations can describe nested data structures.
#
# -> list
#
# Indicates that a function returns a list.
#
# -> list[tuple]
#
# Indicates that a function returns a list containing
# tuples.
#
# -> list[tuple[int, str, float, str]]
#
# Indicates that each tuple is expected to contain:
#
# Index 0: Integer customer ID.
# Index 1: String customer name.
# Index 2: Floating-point monthly fee.
# Index 3: String customer status.
#
# This more specific annotation assumes that all returned
# fields contain the expected non-null values.
#
# Our current schema allows status to be NULL if explicitly
# supplied, so production annotations or constraints would
# need to account for that possibility.
#
# Modern Python supports list[tuple] directly.
#
# List[tuple] with a capital L can also be used when List
# is imported from the typing module.
#
# Built-in generic annotations such as list[tuple] are
# generally preferred in Python 3.9 and newer.


# SQL RESULT STRUCTURES - RETENTION REVIEW
#
# fetchone():
# Returns the next row as a tuple by default.
# Returns None if no rows remain.
#
# fetchall():
# Returns a list containing the remaining rows.
# Returns an empty list [] if no rows remain.
#
# Example:
#
# [
#     (1, "Michael Johnson", 185.50, "Active"),
#     (2, "Sarah Williams", 225.00, "Active")
# ]
#
# A for loop can iterate through each tuple.
#
# Tuple indexing allows access to individual fields.
#
# Formatted output must be indented inside the loop
# to display every customer individually.
#
# Parameterized query retention:
#
# The number of placeholders must match the number
# of supplied values.
#
# Incorrect parameter counts raise ProgrammingError.
#
# Column defaults do not compensate for missing
# parameter bindings.


# ============================================================
# CURRENT APPLICATION ARCHITECTURE
# ============================================================
#
# connect_database()
# Responsibility: Establish and return a database connection.
#
# create_customers_table()
# Responsibility: Create the customer table if necessary.
#
# add_customer()
# Responsibility: Insert a customer if no matching
# customer name exists.
#
# get_customers()
# Responsibility: Retrieve and return customer records.
#
# Main program:
# Responsibility: Coordinate function calls, display
# results, and close the database connection.
#
# Future organizational improvement:
#
# Group imports at the top of the file.
# Group function definitions below the imports.
# Group application execution below the functions.
#
# Later, introduce a main() function and the
# if __name__ == "__main__" entry-point convention.


# ============================================================
# LESSON 7.1 - INTRODUCED BUT NOT YET IMPLEMENTED
# ============================================================
#
# SQL aggregation functions perform calculations across
# multiple database records.
#
# SUM() calculates the total of numerical values.
# COUNT() counts rows or non-null values.
# AVG() calculates the arithmetic mean.
# MIN() returns the smallest value.
# MAX() returns the largest value.
#
# COALESCE() returns the first non-NULL argument.
#
# Example:
#
# COALESCE(SUM(monthly_fee), 0)
#
# SUM() can return NULL when no qualifying values exist.
#
# COALESCE() allows us to substitute zero instead.
#
# This is an example of defensive programming.
#
# Monthly Recurring Revenue (MRR) represents recurring
# monthly revenue from active customers in our simplified
# business model.
#
# Next assignment:
# Create calculate_monthly_revenue() using:
#
# - A reusable function.
# - A database connection parameter.
# - SQL SUM().
# - COALESCE().
# - A parameterized WHERE clause.
# - fetchone().
# - A floating-point return value.
#
# This exercise has not yet been completed.


# ============================================================
# EXPECTED FINANCIAL METRICS
# ============================================================
#
# Michael Johnson: $185.50 per month
# Sarah Williams: $225.00 per month
#
# Expected monthly recurring revenue: $410.50
# Expected annual recurring revenue: $4,926.00
# Expected active customer count: 2
# Expected average monthly customer revenue: $205.25
#
# These are expected results for future verification.
# The reusable SQL financial functions have not yet
# been implemented.
#
# Annual recurring revenue assumes that current monthly
# recurring revenue remains constant for 12 months.


# ============================================================
# SESSION 2 - DEVELOPMENT PROGRESS
# ============================================================
#
# Implemented:
#
# [X] Lesson 6.1 - Reusable database connection.
# [X] Lesson 6.2 - Reusable table creation.
# [X] Lesson 6.3 - Customer insertion and duplicate prevention.
# [X] Lesson 6.4 - Reusable customer retrieval.
#
# Remaining verification:
#
# [ ] Verify default status parameter in add_customer().
# [ ] Reinforce independent implementation of defaults.
#
# Upcoming:
#
# [ ] Lesson 7.1 - Monthly recurring revenue.
# [ ] Lesson 7.2 - Additional financial metrics.
# [ ] Lesson 8 - Testing and documentation.
# [ ] Organize function definitions.
# [ ] Complete README.
# [ ] Complete technical decision log.
# [ ] Commit completed project to GitHub.
#
# Major lab lessons implemented: 6 of 8.
# Overall implementation progress: 75%.
#
# Session 1 coding time: Approximately 1 hour and 10 minutes.
# Session 2 coding time: Approximately 1 hour and 30 minutes.
# Total Lab 003B coding time: Approximately 2 hours 40 minutes.
#
# Next checkpoint: Exercise 003B.7.1.
#
# ============================================================
# END OF SESSION 2 STUDY NOTES
# ============================================================

# ============================================================
# LESSON 7 - SQL FINANCIAL ANALYTICS
# ============================================================
#
# AGGREGATE FUNCTIONS
#
# Aggregate functions calculate summarized information
# across multiple database rows.
#
# COUNT(*) - Counts the number of matching rows.
# SUM()    - Calculates the total of numerical values.
# AVG()    - Calculates the average of numerical values.
# MIN()    - Returns the lowest value.
# MAX()    - Returns the highest value.
#
# COUNT(column) excludes NULL values.
# COUNT(*) counts all matching rows.
#
# Example:
#
# SELECT SUM(monthly_fee)
# FROM customers
# WHERE status = 'Active';
#
# The WHERE clause filters records before aggregation.
#
# Performing calculations inside SQL can reduce:
# - Data transfer
# - Python memory consumption
# - Query overhead
# - Unnecessary application processing
#
#
# COALESCE AND NULL HANDLING
#
# COALESCE() returns the first non-NULL expression.
#
# Syntax:
# COALESCE(expression, fallback_value)
#
# Examples:
# COALESCE(NULL, 0.0) returns 0.0
# COALESCE(150.0, 0.0) returns 150.0
#
# SQL NULL is represented by None in Python.
#
# SUM(), AVG(), MIN(), and MAX() can return NULL
# when no matching records exist.
#
# COUNT(*) returns 0 when no records match.
#
# Example:
#
# SELECT COALESCE(SUM(monthly_fee), 0.0)
# FROM customers
# WHERE status = 'Active';
#
# Using 0.0 provides a floating-point fallback.
#
# COALESCE does not handle SQL execution errors.
#
# Defensive programming means anticipating potential
# problems and handling them before they cause failures.
#
#
# MULTIPLE AGGREGATE FUNCTIONS
#
# SQL can calculate multiple metrics in one query.
#
# Example:
#
# SELECT
#     COUNT(*),
#     COALESCE(SUM(monthly_fee), 0.0),
#     COALESCE(AVG(monthly_fee), 0.0),
#     COALESCE(MIN(monthly_fee), 0.0),
#     COALESCE(MAX(monthly_fee), 0.0)
# FROM customers
# WHERE status = 'Active';
#
# Expected result:
# (2, 410.50, 205.25, 185.50, 225.00)
#
# One aggregate query can reduce the need for multiple
# separate database queries.
#
#
# FETCH METHODS - RETENTION
#
# fetchone() returns one row as a tuple by default.
# If no row exists, fetchone() returns None.
#
# fetchall() returns a list of tuples by default.
# If no rows exist, fetchall() returns an empty list.
#
# Example:
# fetchone(): (2, 410.50)
# fetchall(): [(2, 410.50)]
#
#
# TUPLE UNPACKING
#
# Tuple unpacking assigns individual tuple elements
# to corresponding variables.
#
# Example:
#
# result = (2, 410.50, 205.25)
# count, revenue, average = result
#
# Ordinary tuple unpacking requires the number of
# variables to match the number of tuple elements.
#
#
# RETURN TYPE HINTS
#
# -> tuple[int, float, float]
#
# Indicates that a function is expected to return
# a tuple containing three values in the specified order.
#
# Type hints improve documentation, readability,
# editor assistance, and static analysis.
#
# Type hints do not ordinarily enforce types at runtime.
#
#
# FINANCIAL TERMINOLOGY
#
# MRR - Monthly Recurring Revenue.
# ARR - Annual Recurring Revenue.
# ARPC - Average Revenue Per Customer.
#
# Annualized recurring revenue = MRR * 12
#
# This assumes recurring revenue remains constant.
# It is not a guaranteed annual revenue forecast.
#
# Test results:
# Active customers: 2
# Monthly revenue: $410.50
# Annualized revenue: $4,926.00
# Average monthly fee: $205.25
# Lowest monthly fee: $185.50
# Highest monthly fee: $225.00
#
# ============================================================
# LESSON 8 - APPLICATION ORGANIZATION AND VALIDATION
# ============================================================
#
# SINGLE RESPONSIBILITY PRINCIPLE (SRP)
#
# A software component should have one reason to change.
#
# Functions should have clearly defined responsibilities.
#
# Examples:
# connect_database() establishes a connection.
# add_customer() handles customer insertion.
# get_customers() retrieves customer records.
# get_financial_summary() calculates financial metrics.
# main() coordinates application execution.
#
#
# REFACTORING
#
# Refactoring improves the internal structure of existing
# code without changing its intended behavior.
#
# Benefits:
# - Improved readability
# - Improved maintainability
# - Improved testability
# - Reduced code duplication
# - Better organization
#
#
# MAIN FUNCTION
#
# The main() function coordinates application execution.
#
# Syntax:
#
# def main() -> None:
#     # Application execution logic
#     pass
#
# None is case-sensitive.
# NONE is not the correct Python spelling.
#
#
# ENTRY-POINT GUARD
#
# if __name__ == "__main__":
#     main()
#
# __name__ is a special Python variable.
#
# When a Python file is executed directly,
# __name__ is assigned "__main__".
#
# When a Python file is imported, __name__ is normally
# assigned the module's name.
#
# The entry-point guard prevents the guarded main()
# function from executing automatically during imports.
#
# This allows other files to import individual functions
# without running the entire application.
#
#
# REGRESSION TESTING
#
# Regression testing verifies that changes to existing
# code have not broken previously working functionality.
#
# We refactored the application and verified that the
# financial results remained unchanged.
#
#
# IDEMPOTENCY
#
# An idempotent operation produces the same intended
# state when repeated.
#
# Our sample customer insertion function checks whether
# a customer already exists before inserting a record.
#
# Repeated sequential executions did not create duplicate
# records for the two sample customers.
#
# Production systems should use database-enforced unique
# identifiers and constraints for reliable deduplication.
#
# Customer names are not reliable unique identifiers.
#
#
# IMPORT SAFETY TEST
#
# Terminal command:
# python -c "import main"
#
# Expected result:
# No application output and no errors.
#
#
# PRODUCTION CONSIDERATIONS
#
# Future improvements:
# - Exception handling with try/except/finally
# - Transaction rollback
# - Database-enforced uniqueness
# - Input validation
# - Integer cents or decimal-safe monetary calculations
# - Automated testing with pytest
# - Structured logging
# - PostgreSQL integration
#
#
# VS CODE KEYBOARD SHORTCUTS
#
# Tab            - Indent selected lines.
# Shift + Tab    - Remove indentation.
# Ctrl + /       - Toggle line comments.
# Ctrl + S       - Save file.
# Ctrl + F       - Find text.
# Ctrl + H       - Find and replace.
#
# ============================================================
# END OF LAB 003B TECHNICAL STUDY NOTES
# ============================================================
