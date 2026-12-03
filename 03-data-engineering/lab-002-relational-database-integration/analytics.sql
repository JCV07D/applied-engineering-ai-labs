-- Query 1: Retrieve all customers
SELECT *
FROM customers;

-- Query 2: Retrieve active customers
SELECT customer_id, first_name, last_name,
       monthly_revenue_cents / 100.0 AS monthly_revenue
FROM customers
WHERE status = 'active'
ORDER BY monthly_revenue_cents DESC;

-- Query 3: Filter customers by revenue range
SELECT first_name, last_name,
       monthly_revenue_cents / 100.0 AS monthly_revenue
FROM customers
WHERE monthly_revenue_cents BETWEEN 15000 AND 20000
ORDER BY monthly_revenue_cents DESC;

-- Query 4: Search customer names
SELECT first_name, last_name
FROM customers
WHERE first_name LIKE 'J%';

-- Query 5: Financial performance summary
SELECT
    COUNT(*) AS active_customers,
    SUM(monthly_revenue_cents) / 100.0 AS total_revenue,
    AVG(monthly_revenue_cents) / 100.0 AS average_revenue,
    MIN(monthly_revenue_cents) / 100.0 AS minimum_revenue,
    MAX(monthly_revenue_cents) / 100.0 AS maximum_revenue
FROM customers
WHERE status = 'active';

-- Query 6: Group customers by status
SELECT status, COUNT(*) AS customer_count
FROM customers
GROUP BY status;

-- Query 7: Join customers with cities
SELECT
    c.customer_id,
    c.first_name,
    c.last_name,
    ci.city_name,
    c.monthly_revenue_cents / 100.0 AS monthly_revenue,
    c.status
FROM customers AS c
INNER JOIN cities AS ci
    ON c.city_id = ci.city_id
ORDER BY c.customer_id;

-- Query 8: Active recurring revenue by city
SELECT
    ci.city_name,
    COUNT(*) AS active_customers,
    SUM(c.monthly_revenue_cents) / 100.0 AS total_revenue
FROM customers AS c
INNER JOIN cities AS ci
    ON c.city_id = ci.city_id
WHERE c.status = 'active'
GROUP BY ci.city_name
ORDER BY total_revenue DESC;

-- Query 9: Cities generating more than $400
SELECT
    ci.city_name,
    SUM(c.monthly_revenue_cents) / 100.0 AS total_revenue
FROM customers AS c
INNER JOIN cities AS ci
    ON c.city_id = ci.city_id
WHERE c.status = 'active'
GROUP BY ci.city_name
HAVING SUM(c.monthly_revenue_cents) > 40000;

-- Query 10: Active customers above average revenue
SELECT
    first_name,
    last_name,
    monthly_revenue_cents / 100.0 AS monthly_revenue
FROM customers
WHERE status = 'active'
AND monthly_revenue_cents > (
    SELECT AVG(monthly_revenue_cents)
    FROM customers
    WHERE status = 'active'
)
ORDER BY monthly_revenue_cents DESC;

-- Query 11: Customers located in Tampa
SELECT customer_id, first_name, last_name
FROM customers
WHERE city_id IN (
    SELECT city_id
    FROM cities
    WHERE city_name = 'Tampa'
);