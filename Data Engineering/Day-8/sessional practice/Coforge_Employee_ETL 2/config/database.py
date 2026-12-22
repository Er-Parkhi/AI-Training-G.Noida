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