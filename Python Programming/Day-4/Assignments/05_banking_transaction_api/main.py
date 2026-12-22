from datetime import date
from decimal import Decimal
from typing import Optional
from fastapi import FastAPI, Depends, HTTPException, Query
from sqlalchemy.orm import Session, selectinload
from sqlalchemy import func, asc, desc
from sqlalchemy.exc import IntegrityError, SQLAlchemyError
from config.database import Base, engine, get_db
from config.logger import logger
from models.models import Parent, Child
from schemas.schemas import ParentIn, ChildIn

Base.metadata.create_all(bind=engine)
app = FastAPI(title="Banking and Transaction Management System", version="1.0.0")

def save(db):
    try:
        db.commit()
    except IntegrityError:
        db.rollback()
        raise HTTPException(409, "Duplicate or conflicting record")
    except SQLAlchemyError:
        db.rollback()
        logger.exception("Database error")
        raise HTTPException(500, "Database operation failed")

def validate_parent(data):
    if data.status not in ("Active", "Inactive"): raise HTTPException(400, "Status must be Active or Inactive")

def validate_child(db, data):
    if data.amount <= 0: raise HTTPException(400, "amount must be greater than zero")
    if data.transaction_type not in ("Credit", "Debit"): raise HTTPException(400, "Transaction type must be Credit or Debit")
    parent = db.get(Parent, data.account_id)
    if not parent: raise HTTPException(404, "Account not found")
    if parent.status != "Active": raise HTTPException(400, "New records cannot be assigned to an inactive account")

@app.post("/accounts", status_code=201)
def create_parent(data: ParentIn, db: Session = Depends(get_db)):
    validate_parent(data)
    if db.query(Parent).filter(getattr(Parent, "account_number") == getattr(data, "account_number")).first():
        raise HTTPException(409, "Account already exists")
    obj = Parent(**data.model_dump()); db.add(obj); save(db); db.refresh(obj); logger.info("Created Account")
    return obj

@app.get("/accounts")
def list_parents(db: Session = Depends(get_db)):
    return db.query(Parent).all()

@app.get("/accounts/{parent_id}/summary")
def parent_summary(parent_id: int, db: Session = Depends(get_db)):
    if not db.get(Parent, parent_id): raise HTTPException(404, "Account not found")
    q = db.query(func.count(Child.transaction_id), func.coalesce(func.sum(Child.amount), 0),
                 func.avg(Child.amount), func.min(Child.amount), func.max(Child.amount)).filter(Child.account_id == parent_id).one()
    return {"account_id": parent_id, "count": q[0], "total": float(q[1]), "average": float(q[2]) if q[2] is not None else None,
            "minimum": float(q[3]) if q[3] is not None else None, "maximum": float(q[4]) if q[4] is not None else None}

@app.get("/accounts/{parent_id}")
def get_parent(parent_id: int, db: Session = Depends(get_db)):
    obj = db.query(Parent).options(selectinload(Parent.transactions)).filter(Parent.account_id == parent_id).first()
    if not obj: raise HTTPException(404, "Account not found")
    return obj

@app.put("/accounts/{parent_id}")
def update_parent(parent_id: int, data: ParentIn, db: Session = Depends(get_db)):
    obj = db.get(Parent, parent_id)
    if not obj: raise HTTPException(404, "Account not found")
    for k,v in data.model_dump().items(): setattr(obj,k,v)
    save(db); db.refresh(obj); return obj

@app.delete("/accounts/{parent_id}")
def delete_parent(parent_id: int, db: Session = Depends(get_db)):
    obj = db.query(Parent).options(selectinload(Parent.transactions)).filter(Parent.account_id == parent_id).first()
    if not obj: raise HTTPException(404, "Account not found")
    if obj.transactions: raise HTTPException(409, "Cannot delete account containing transactions")
    db.delete(obj); save(db); return {"message": "Account deleted"}

@app.post("/transactions", status_code=201)
def create_child(data: ChildIn, db: Session = Depends(get_db)):
    validate_child(db, data)
    obj = Child(**data.model_dump()); db.add(obj); save(db); db.refresh(obj); logger.info("Created Transaction")
    return obj

@app.get("/transactions")
def list_children(db: Session = Depends(get_db)):
    return db.query(Child).all()

@app.get("/transactions/search")
def search_children(min_amount: float = Query(..., ge=0), max_amount: float = Query(..., ge=0), db: Session = Depends(get_db)):
    if min_amount > max_amount: raise HTTPException(400, "Minimum amount cannot exceed maximum amount")
    return db.query(Child).filter(getattr(Child, "amount") >= min_amount, getattr(Child, "amount") <= max_amount).all()

@app.get("/transactions/filter")
def filter_children(parent_id: int = Query(..., alias="account_id"), status: str = Query(...), db: Session = Depends(get_db)):
    if status not in ("Active", "Inactive"): raise HTTPException(400, "Status must be Active or Inactive")
    return db.query(Child).filter(getattr(Child, "account_id") == parent_id, Child.status == status).all()

@app.get("/transactions/top")
def top_children(limit: int = Query(3, ge=1, le=100), db: Session = Depends(get_db)):
    return db.query(Child).order_by(desc(getattr(Child, "amount")), asc(Child.transaction_id)).limit(limit).all()

@app.get("/transactions/{child_id}")
def get_child(child_id: int, db: Session = Depends(get_db)):
    obj = db.query(Child).options(selectinload(Child.parent)).filter(Child.transaction_id == child_id).first()
    if not obj: raise HTTPException(404, "Transaction not found")
    return obj

@app.put("/transactions/{child_id}")
def update_child(child_id: int, data: ChildIn, db: Session = Depends(get_db)):
    obj = db.get(Child, child_id)
    if not obj: raise HTTPException(404, "Transaction not found")
    validate_child(db, data)
    for k,v in data.model_dump().items(): setattr(obj,k,v)
    save(db); db.refresh(obj); return obj

@app.delete("/transactions/{child_id}")
def delete_child(child_id: int, db: Session = Depends(get_db)):
    obj = db.get(Child, child_id)
    if not obj: raise HTTPException(404, "Transaction not found")
    db.delete(obj); save(db); return {"message": "Transaction deleted"}
