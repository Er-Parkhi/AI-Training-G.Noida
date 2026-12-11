from fastapi import FastAPI, Depends, HTTPException

from sqlalchemy.orm import Session
 
from database import Base, engine, get_db

from models import AstronautMission

from schemas import MissionCreate, MissionUpdate
 
Base.metadata.create_all(bind=engine)
 
app = FastAPI()
 
 
# Create mission

@app.post("/missions")

def create_mission(data: MissionCreate, db: Session = Depends(get_db)):

    mission = AstronautMission(**data.model_dump())
 
    db.add(mission)

    db.commit()

    db.refresh(mission)
 
    return mission
 
 
# Get all missions

@app.get("/missions")

def get_missions(db: Session = Depends(get_db)):

    return db.query(AstronautMission).all()
 
 
# Get active missions

@app.get("/missions/active")

def get_active_missions(db: Session = Depends(get_db)):

    return db.query(AstronautMission).filter(

        AstronautMission.mission_status == "Active"

    ).all()
 
 
# Get mission by ID

@app.get("/missions/{mission_id}")

def get_mission(mission_id: int, db: Session = Depends(get_db)):

    mission = db.query(AstronautMission).filter(

        AstronautMission.mission_id == mission_id

    ).first()
 
    if not mission:

        raise HTTPException(status_code=404, detail="Mission not found")
 
    return mission
 
 
# Update mission

@app.put("/missions/{mission_id}")

def update_mission(

    mission_id: int,

    data: MissionUpdate,

    db: Session = Depends(get_db)

):

    mission = db.query(AstronautMission).filter(

        AstronautMission.mission_id == mission_id

    ).first()
 
    if not mission:

        raise HTTPException(status_code=404, detail="Mission not found")
 
    for key, value in data.model_dump().items():

        setattr(mission, key, value)
 
    db.commit()

    db.refresh(mission)
 
    return mission
 
 
# Delete mission

@app.delete("/missions/{mission_id}")

def delete_mission(mission_id: int, db: Session = Depends(get_db)):

    mission = db.query(AstronautMission).filter(

        AstronautMission.mission_id == mission_id

    ).first()
 
    if not mission:

        raise HTTPException(status_code=404, detail="Mission not found")
 
    db.delete(mission)

    db.commit()
 
    return {"message": "Mission deleted successfully"}
 