import sqlite3

from config.settings import settings
from database.sql_database import SQLDatabase


def create_demo_database(
    database: SQLDatabase | None = None,
) -> SQLDatabase:
    if database is None:
        database = SQLDatabase(settings.SQLITE_DATABASE_PATH)

    connection = database.connect()
    try:
        connection.executescript(
            """
            CREATE TABLE IF NOT EXISTS customers (
                customer_id INTEGER PRIMARY KEY,
                name TEXT NOT NULL,
                email TEXT NOT NULL UNIQUE,
                city TEXT NOT NULL,
                country TEXT NOT NULL
            );

            CREATE TABLE IF NOT EXISTS orders (
                order_id INTEGER PRIMARY KEY,
                customer_id INTEGER NOT NULL,
                order_date TEXT NOT NULL,
                total_amount REAL NOT NULL,
                status TEXT NOT NULL,
                FOREIGN KEY (customer_id) REFERENCES customers (customer_id)
            );
            """
        )
        connection.executemany(
            """
            INSERT OR IGNORE INTO customers
                (customer_id, name, email, city, country)
            VALUES (?, ?, ?, ?, ?)
            """,
            [
                (1, "Aarav Mehta", "aarav@example.com", "Noida", "India"),
                (2, "Maya Sharma", "maya@example.com", "Delhi", "India"),
                (3, "Rohan Kapoor", "rohan@example.com", "Bengaluru", "India"),
            ],
        )
        connection.executemany(
            """
            INSERT OR IGNORE INTO orders
                (order_id, customer_id, order_date, total_amount, status)
            VALUES (?, ?, ?, ?, ?)
            """,
            [
                (1001, 1, "2025-01-15", 12500.00, "delivered"),
                (1002, 1, "2025-02-08", 8200.00, "shipped"),
                (1003, 2, "2025-02-12", 15300.00, "processing"),
                (1004, 3, "2025-03-02", 6400.00, "delivered"),
            ],
        )
        connection.commit()
    except sqlite3.Error:
        connection.rollback()
        raise
    finally:
        connection.close()

    return database


if __name__ == "__main__":
    created_database = create_demo_database()
    print(f"Demo database created at: {created_database.database_path}")