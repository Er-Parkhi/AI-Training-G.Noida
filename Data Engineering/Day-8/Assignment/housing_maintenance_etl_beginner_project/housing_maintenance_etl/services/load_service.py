import os
import pandas as pd
from sqlalchemy import URL, String, create_engine, text
from config.logger import logger

def _has_primary_key(connection):
    query = """
        SELECT COUNT(*)
        FROM information_schema.table_constraints
        WHERE table_schema = DATABASE()
          AND table_name = 'maintenance_requests'
          AND constraint_type = 'PRIMARY KEY'
    """
    return connection.execute(text(query)).scalar() > 0

def load_data(data):
    """Load clean rows to MySQL. If .env is not configured, skip database loading."""
    user = os.getenv("DB_USER")
    password = os.getenv("DB_PASSWORD")
    host = os.getenv("DB_HOST", "localhost")
    port = os.getenv("DB_PORT", "3306")
    database = os.getenv("DB_NAME", "housing_maintenance_db")

    if not user or not password:
        logger.warning("Database credentials not found. MySQL load skipped.")
        print("MySQL load skipped. Add DB_USER and DB_PASSWORD in .env to enable it.")
        return 0

    connection_url = URL.create(
        "mysql+pymysql",
        username=user,
        password=password,
        host=host,
        port=int(port),
        database=database,
    )
    engine = create_engine(connection_url)
    try:
        # The database should be created once in MySQL before running this project.
        # Create the table if it does not exist, then make request_id the primary key.
        data.head(0).to_sql(
            "maintenance_requests",
            engine,
            if_exists="append",
            index=False,
            dtype={"request_id": String(191)},
        )
        with engine.begin() as connection:
            connection.execute(text(
                "ALTER TABLE maintenance_requests "
                "MODIFY request_id VARCHAR(191) NOT NULL"
            ))
            if not _has_primary_key(connection):
                connection.execute(text(
                    "ALTER TABLE maintenance_requests ADD PRIMARY KEY (request_id)"
                ))
            existing_ids = pd.read_sql(
                "SELECT request_id FROM maintenance_requests", connection
            )["request_id"].astype(str).tolist()
            new_data = data[~data["request_id"].astype(str).isin(existing_ids)]
            if not new_data.empty:
                new_data.to_sql("maintenance_requests", connection, if_exists="append",
                                index=False, method="multi")
            count = connection.execute(
                text("SELECT COUNT(*) FROM maintenance_requests")
            ).scalar()
        logger.info("New records inserted: %s; total records: %s", len(new_data), count)
        return len(new_data)
    finally:
        engine.dispose()
