from fastapi import HTTPException
from sqlalchemy.exc import IntegrityError, SQLAlchemyError
from config.logger import logger

def commit(db):
    try:
        db.commit()
    except IntegrityError:
        db.rollback()
        raise HTTPException(409, "Duplicate or conflicting record")
    except SQLAlchemyError:
        db.rollback()
        logger.exception("Database operation failed")
        raise HTTPException(500, "Database operation failed")
