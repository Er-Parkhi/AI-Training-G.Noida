import sqlite3

import pytest

from database.sql_database import SQLDatabase
from demo_database import create_demo_database


@pytest.fixture
def demo_database(tmp_path):
    database = SQLDatabase(tmp_path / "demo.db")
    create_demo_database(database)
    return database


def test_demo_database_has_customers_and_orders(demo_database):
    schema = demo_database.get_schema()

    assert [table["table"] for table in schema] == ["customers", "orders"]
    assert schema[0]["columns"][0]["nullable"] is False


def test_read_query_returns_rows_and_limits_output(demo_database):
    result = demo_database.execute_read_query(
        "SELECT customer_id, name FROM customers ORDER BY customer_id",
        max_rows=2,
    )

    assert result["columns"] == ["customer_id", "name"]
    assert result["row_count"] == 2
    assert result["truncated"] is True
    assert result["rows"][0]["name"] == "Aarav Mehta"


@pytest.mark.parametrize(
    "query",
    [
        "DELETE FROM customers",
        "UPDATE customers SET city = 'Paris'",
        "DROP TABLE customers",
        "SELECT 1; SELECT 2",
    ],
)
def test_write_and_multiple_statements_are_rejected(demo_database, query):
    with pytest.raises((ValueError, sqlite3.DatabaseError)):
        demo_database.execute_read_query(query)

    result = demo_database.execute_read_query(
        "SELECT COUNT(*) AS customer_count FROM customers"
    )
    assert result["rows"][0]["customer_count"] == 3


def test_cte_read_query_is_allowed(demo_database):
    result = demo_database.execute_read_query(
        "WITH customer_orders AS ("
        "SELECT customer_id, COUNT(*) AS order_count FROM orders "
        "GROUP BY customer_id"
        ") SELECT customer_id, order_count FROM customer_orders "
        "ORDER BY customer_id"
    )

    assert result["row_count"] == 3