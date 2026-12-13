from sqlalchemy import create_engine, inspect, text
from sqlalchemy.engine import URL
from sqlalchemy.orm import sessionmaker, declarative_base
 
from config.settings import(
    DB_HOST,
    DB_PORT,
    DB_USER,
    DB_PASSWORD,
    DB_NAME
)
 
# CREATE DATABASE CONNECTION URL
 
DATABASE_URL = URL.create(
    drivername="mysql+pymysql",
    username=DB_USER,
    password=DB_PASSWORD,
    host=DB_HOST,
    port=DB_PORT,
    database=DB_NAME
 
)
 
# create database engine
engine = create_engine(
    DATABASE_URL
)
 
# create database session
SessionLocal = sessionmaker(
    bind = engine,
    autocommit = False,
    autoflush = False
)
 
# Base class for declarative modelss
 
Base = declarative_base()
 
 
def migrate_department_schema() -> None:
    inspector = inspect(engine)
    if not inspector.has_table("departments"):
        return

    columns = {column["name"] for column in inspector.get_columns("departments")}
    missing_columns = {"location", "employee_id"} - columns
    has_employee_foreign_key = any(
        foreign_key["constrained_columns"] == ["employee_id"]
        and foreign_key["referred_table"] == "employees"
        for foreign_key in inspector.get_foreign_keys("departments")
    )
    if not missing_columns and has_employee_foreign_key:
        return

    with engine.begin() as connection:
        if missing_columns:
            row_count = connection.execute(
                text("SELECT COUNT(*) FROM departments")
            ).scalar_one()
            if row_count:
                raise RuntimeError(
                    "The departments table has existing rows and requires a "
                    "manual migration before adding location and employee_id."
                )

        if "location" in missing_columns:
            connection.execute(
                text(
                    "ALTER TABLE departments "
                    "ADD COLUMN location VARCHAR(255) NOT NULL"
                )
            )
        if "employee_id" in missing_columns:
            connection.execute(
                text(
                    "ALTER TABLE departments "
                    "ADD COLUMN employee_id INTEGER NOT NULL"
                )
            )

        if not has_employee_foreign_key:
            connection.execute(
                text(
                    "ALTER TABLE departments "
                    "ADD CONSTRAINT fk_departments_employee_id "
                    "FOREIGN KEY (employee_id) REFERENCES employees (employee_id)"
                )
            )


# Provide a database session to the application
 
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
 