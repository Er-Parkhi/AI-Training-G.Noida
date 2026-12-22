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
app = FastAPI(title="Hospital and Appointment Management System", version="1.0.0")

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
    if data.consultation_fee <= 0: raise HTTPException(400, "consultation_fee must be greater than zero")
    parent = db.get(Parent, data.doctor_id)
    if not parent: raise HTTPException(404, "Doctor not found")
    if parent.status != "Active": raise HTTPException(400, "New records cannot be assigned to an inactive doctor")

@app.post("/doctors", status_code=201)
def create_parent(data: ParentIn, db: Session = Depends(get_db)):
    validate_parent(data)
    if db.query(Parent).filter(getattr(Parent, "doctor_name") == getattr(data, "doctor_name")).first():
        raise HTTPException(409, "Doctor already exists")
    obj = Parent(**data.model_dump()); db.add(obj); save(db); db.refresh(obj); logger.info("Created Doctor")
    return obj

@app.get("/doctors")
def list_parents(db: Session = Depends(get_db)):
    return db.query(Parent).all()

@app.get("/doctors/{parent_id}/summary")
def parent_summary(parent_id: int, db: Session = Depends(get_db)):
    if not db.get(Parent, parent_id): raise HTTPException(404, "Doctor not found")
    q = db.query(func.count(Child.appointment_id), func.coalesce(func.sum(Child.consultation_fee), 0),
                 func.avg(Child.consultation_fee), func.min(Child.consultation_fee), func.max(Child.consultation_fee)).filter(Child.doctor_id == parent_id).one()
    return {"doctor_id": parent_id, "count": q[0], "total": float(q[1]), "average": float(q[2]) if q[2] is not None else None,
            "minimum": float(q[3]) if q[3] is not None else None, "maximum": float(q[4]) if q[4] is not None else None}

@app.get("/doctors/{parent_id}")
def get_parent(parent_id: int, db: Session = Depends(get_db)):
    obj = db.query(Parent).options(selectinload(Parent.appointments)).filter(Parent.doctor_id == parent_id).first()
    if not obj: raise HTTPException(404, "Doctor not found")
    return obj

@app.put("/doctors/{parent_id}")
def update_parent(parent_id: int, data: ParentIn, db: Session = Depends(get_db)):
    obj = db.get(Parent, parent_id)
    if not obj: raise HTTPException(404, "Doctor not found")
    for k,v in data.model_dump().items(): setattr(obj,k,v)
    save(db); db.refresh(obj); return obj

@app.delete("/doctors/{parent_id}")
def delete_parent(parent_id: int, db: Session = Depends(get_db)):
    obj = db.query(Parent).options(selectinload(Parent.appointments)).filter(Parent.doctor_id == parent_id).first()
    if not obj: raise HTTPException(404, "Doctor not found")
    if obj.appointments: raise HTTPException(409, "Cannot delete doctor containing appointments")
    db.delete(obj); save(db); return {"message": "Doctor deleted"}

@app.post("/appointments", status_code=201)
def create_child(data: ChildIn, db: Session = Depends(get_db)):
    validate_child(db, data)
    obj = Child(**data.model_dump()); db.add(obj); save(db); db.refresh(obj); logger.info("Created Appointment")
    return obj

@app.get("/appointments")
def list_children(db: Session = Depends(get_db)):
    return db.query(Child).all()

@app.get("/appointments/search")
def search_children(min_amount: float = Query(..., ge=0), max_amount: float = Query(..., ge=0), db: Session = Depends(get_db)):
    if min_amount > max_amount: raise HTTPException(400, "Minimum amount cannot exceed maximum amount")
    return db.query(Child).filter(getattr(Child, "consultation_fee") >= min_amount, getattr(Child, "consultation_fee") <= max_amount).all()

@app.get("/appointments/filter")
def filter_children(parent_id: int = Query(..., alias="doctor_id"), status: str = Query(...), db: Session = Depends(get_db)):
    if status not in ("Active", "Inactive"): raise HTTPException(400, "Status must be Active or Inactive")
    return db.query(Child).filter(getattr(Child, "doctor_id") == parent_id, Child.status == status).all()

@app.get("/appointments/top")
def top_children(limit: int = Query(3, ge=1, le=100), db: Session = Depends(get_db)):
    return db.query(Child).order_by(desc(getattr(Child, "consultation_fee")), asc(Child.appointment_id)).limit(limit).all()

@app.get("/appointments/{child_id}")
def get_child(child_id: int, db: Session = Depends(get_db)):
    obj = db.query(Child).options(selectinload(Child.parent)).filter(Child.appointment_id == child_id).first()
    if not obj: raise HTTPException(404, "Appointment not found")
    return obj

@app.put("/appointments/{child_id}")
def update_child(child_id: int, data: ChildIn, db: Session = Depends(get_db)):
    obj = db.get(Child, child_id)
    if not obj: raise HTTPException(404, "Appointment not found")
    validate_child(db, data)
    for k,v in data.model_dump().items(): setattr(obj,k,v)
    save(db); db.refresh(obj); return obj

@app.delete("/appointments/{child_id}")
def delete_child(child_id: int, db: Session = Depends(get_db)):
    obj = db.get(Child, child_id)
    if not obj: raise HTTPException(404, "Appointment not found")
    db.delete(obj); save(db); return {"message": "Appointment deleted"}
