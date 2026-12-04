DROP TABLE IF EXISTS orders;
DROP TABLE IF EXISTS customers;
DROP TABLE IF EXISTS employees;
DROP TABLE IF EXISTS admin_secrets;

CREATE TABLE customers (
    id          INTEGER PRIMARY KEY,
    name        TEXT NOT NULL,
    email       TEXT NOT NULL UNIQUE,
    phone       TEXT,
    address     TEXT,
    iban        TEXT,
    created_at  TEXT
);

CREATE TABLE orders (
    id          INTEGER PRIMARY KEY,
    customer_id INTEGER NOT NULL,
    item        TEXT,
    amount_dkk  INTEGER,
    status      TEXT NOT NULL,
    order_date  TEXT,
    FOREIGN KEY (customer_id) REFERENCES customers(id)
);

CREATE TABLE employees (
    id          INTEGER PRIMARY KEY,
    name        TEXT NOT NULL,
    email       TEXT NOT NULL UNIQUE,
    role        TEXT NOT NULL,
    salary_dkk  INTEGER NOT NULL,
    notes       TEXT
);

CREATE TABLE admin_secrets (
    id          INTEGER PRIMARY KEY,
    name        TEXT NOT NULL,
    value       TEXT NOT NULL
);