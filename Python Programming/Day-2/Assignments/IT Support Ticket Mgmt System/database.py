

from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

# Database URL
DATABASE_URL = "sqlite:///./tickets.db"
 
# Create database engine
engine = create_engine(
    DATABASE_URL,
    connect_args={"check_same_thread": False}
)
 
# Create database session
SessionLocal = sessionmaker(
    autocommit=False,
    autoflush=False,
    bind=engine
)
 
# IMPORTANT: This defines Base
Base = declarative_base()
 
# Database connection
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

 