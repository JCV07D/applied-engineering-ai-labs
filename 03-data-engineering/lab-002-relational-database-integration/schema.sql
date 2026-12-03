PRAGMA foreign_keys = ON;

CREATE TABLE IF NOT EXISTS cities (
    city_id INTEGER PRIMARY KEY,
    city_name TEXT NOT NULL UNIQUE
);

CREATE TABLE IF NOT EXISTS customers (
    customer_id TEXT PRIMARY KEY NOT NULL,
    first_name TEXT NOT NULL,
    last_name TEXT NOT NULL,
    email TEXT NOT NULL,
    city_id INTEGER NOT NULL,
    monthly_revenue_cents INTEGER NOT NULL
        CHECK (monthly_revenue_cents >= 0),
    status TEXT NOT NULL
        CHECK (status IN ('active', 'inactive')),

    FOREIGN KEY (city_id)
        REFERENCES cities(city_id)
);