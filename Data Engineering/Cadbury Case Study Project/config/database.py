import re

from sqlalchemy import create_engine #databse connecton function
from sqlalchemy.orm import DeclarativeBase, sessionmaker
from sqlalchemy.engine import URL

from config.settings import (
    DB_HOST,
    DB_PORT,
    DB_PASSWORD,
    DB_NAME,
    DB_USER
)

#create database connection url

DATABASE_URL = URL.create(
    drivername="mysql+pymysql",
    username=DB_USER,
    port=DB_PORT,
    password=DB_PASSWORD,
    host=DB_HOST,
    database=DB_NAME
)

#create sqlalchemy engine

engine = create_engine(
    DATABASE_URL
)

def create_database_if_not_exists():
    if not re.fullmatch(r"[A-Za-z0-9_]+", DB_NAME or ""):
        raise ValueError("DB_NAME must contain only letters, numbers, and underscores.")

    server_url = URL.create(
        drivername="mysql+pymysql",
        username=DB_USER,
        port=DB_PORT,
        password=DB_PASSWORD,
        host=DB_HOST
    )
    server_engine = create_engine(server_url)
    try:
        with server_engine.begin() as connection:
            connection.exec_driver_sql(
                f"CREATE DATABASE IF NOT EXISTS `{DB_NAME}`"
            )
    finally:
        server_engine.dispose()


SessionLocal=sessionmaker(
    autocommit = False,
    autoflush = False,
    bind=engine
)

# base class for database models

class Base(DeclarativeBase):
#provide database session to fastapi
    def get_db():
        db = SessionLocal()
        try:
            yield db
        finally:
            db.close()