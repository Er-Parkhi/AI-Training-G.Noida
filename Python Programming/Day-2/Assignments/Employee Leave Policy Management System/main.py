from fastapi import FastAPI, Depends, HTTPException
from sqlalchemy.orm import Session
from database import Base, engine, get_db
from models import EmployeeLeave
from schemas import LeaveCreate, LeaveUpdate
 
Base.metadata.create_all(bind=engine)
app = FastAPI()
 
# Create leave
@app.post("/leaves")
def create_leave(data: LeaveCreate, db: Session = Depends(get_db)):
    leave = EmployeeLeave(**data.model_dump())
    db.add(leave)
    db.commit()
    db.refresh(leave)

    return leave
 
# Get all leaves
@app.get("/leaves")
def get_leaves(db: Session = Depends(get_db)):
    return db.query(EmployeeLeave).all()
 
 
# Get pending leaves
@app.get("/leaves/pending")
def get_pending_leaves(db: Session = Depends(get_db)):
    return db.query(EmployeeLeave).filter(
        EmployeeLeave.approval_status == "Pending"
    ).all()
 
# Get leave by ID
@app.get("/leaves/{leave_id}")
def get_leave(leave_id: int, db: Session = Depends(get_db)):
    leave = db.query(EmployeeLeave).filter(
        EmployeeLeave.leave_id == leave_id
    ).first()

    if not leave:
        raise HTTPException(status_code=404, detail="Leave not found")
    return leave
 
# Update leave status
@app.put("/leaves/{leave_id}")
def update_leave(leave_id: int, data: LeaveUpdate, db: Session = Depends(get_db)):
    leave = db.query(EmployeeLeave).filter(
        EmployeeLeave.leave_id == leave_id
    ).first()

    if not leave:
        raise HTTPException(status_code=404, detail="Leave not found")
    leave.approval_status = data.approval_status
 
    db.commit()
    db.refresh(leave)
 
    return leave
 
# Delete leave
@app.delete("/leaves/{leave_id}")
def delete_leave(leave_id: int, db: Session = Depends(get_db)):
    leave = db.query(EmployeeLeave).filter(
        EmployeeLeave.leave_id == leave_id
    ).first()
 
    if not leave:
        raise HTTPException(status_code=404, detail="Leave not found")
 
    db.delete(leave)
    db.commit()
 
    return {"message": "Leave deleted successfully"}
 