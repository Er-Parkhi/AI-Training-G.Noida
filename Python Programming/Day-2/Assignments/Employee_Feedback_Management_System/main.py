'''All API Operations'''

from fastapi import FastAPI, Depends, HTTPException
from sqlalchemy.orm import Session
from database import Base, engine, get_db
from models import EmployeeFeedback
from schemas import FeedbackCreate, FeedbackUpdate
 
app = FastAPI()
Base.metadata.create_all(bind=engine)
 
# 1. CREATE FEEDBACK
@app.post("/feedback")
def create_feedback(data: FeedbackCreate, db: Session = Depends(get_db)):
    new_feedback = EmployeeFeedback(**data.dict())
    db.add(new_feedback)
    db.commit()
    db.refresh(new_feedback)
 
    return new_feedback
 
# 2. GET ALL FEEDBACK
@app.get("/feedback")
def get_all_feedback(db: Session = Depends(get_db)):
    return db.query(EmployeeFeedback).all()
 
# 3. GET FEEDBACK BY DEPARTMENT
@app.get("/feedback/department/{department}")
def get_by_department(department: str, db: Session = Depends(get_db)):
    return db.query(EmployeeFeedback).filter(
        EmployeeFeedback.department == department
    ).all()
 
# 4. GET FEEDBACK BY ID
@app.get("/feedback/{id}")
def get_feedback(id: int, db: Session = Depends(get_db)):
    feedback = db.query(EmployeeFeedback).filter(
        EmployeeFeedback.feedback_id == id
    ).first()
 
    if feedback is None:
        raise HTTPException(status_code=404, detail="Feedback not found")
    return feedback
 
# 5. UPDATE FEEDBACK
@app.put("/feedback/{id}")
def update_feedback(id: int, data: FeedbackUpdate, db: Session = Depends(get_db)):
    feedback = db.query(EmployeeFeedback).filter(
        EmployeeFeedback.feedback_id == id
    ).first()
 
    if feedback is None:
        raise HTTPException(status_code=404, detail="Feedback not found")
    feedback.rating = data.rating
    feedback.comments = data.comments
 
    db.commit()
    db.refresh(feedback)
 
    return feedback
 
# 6. DELETE FEEDBACK
@app.delete("/feedback/{id}")
def delete_feedback(id: int, db: Session = Depends(get_db)):
    feedback = db.query(EmployeeFeedback).filter(
        EmployeeFeedback.feedback_id == id
    ).first()
 
    if feedback is None:
        raise HTTPException(status_code=404, detail="Feedback not found")

    db.delete(feedback)
    db.commit()
 
    return {"message": "Feedback deleted successfully"}

 