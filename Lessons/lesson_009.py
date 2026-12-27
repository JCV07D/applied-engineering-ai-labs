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