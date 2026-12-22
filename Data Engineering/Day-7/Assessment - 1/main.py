from fastapi import FastAPI, HTTPException
from sqlalchemy.exc import IntegrityError
from config.database import SessionLocal
from config.database import Base, engine
from models.trainer_model import Trainer
from schemas.trainer_schema import TrainerCreate, TrainerResponse
from services import trainer_services
 
app=FastAPI(
    title="Trainer API",
    version="1.0.0"
)
 
 
#create database tables
 
Base.metadata.create_all(bind=engine)
 
#Home route
 
@app.get("/")
def home():
    return{"message":"welcome to Trainer API"}
 
#Get all trainers
 
@app.get("/Trainers", response_model=list[TrainerResponse])
def get_all_trainers():
    db = SessionLocal()
 
    try:
        return trainer_services.get_all_trainers(db)
 
    finally:
        db.close()
 
#get trainer by id
 
@app.get("/Trainer/{trainer_id}",response_model=TrainerResponse)
def get_trainer_by_id(trainer_id: int):
   
    db= SessionLocal()
 
    try:
        Trainer= trainer_services.get_trainer_by_id(db,trainer_id)
 
        if Trainer is None:
            raise HTTPException(
                status_code=404,
                detail="trainer not found"
            )
       
        return Trainer
   
    finally:
        db.close()
 
#3.Add customer
 
@app.post(
    "/Trainer",
    response_model=TrainerResponse,
    status_code=201
)
 
def Insert_Trainer(trainer_data: TrainerCreate):
 
    db=SessionLocal()
 
    try:
        new_trainer=trainer_services.create_trainer(db, Trainer(**trainer_data.model_dump()))
        return new_trainer
 
    except IntegrityError:
        db.rollback()
        raise HTTPException(
            status_code=404,
            detail="trainer already exists"
            )
    finally:
        db.close()
 
 
 
 
 
 
 