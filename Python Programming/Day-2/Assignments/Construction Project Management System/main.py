from fastapi import FastAPI, Depends, HTTPException

from sqlalchemy.orm import Session
 
from database import Base, engine, get_db

from models import ConstructionProject

from schemas import ProjectCreate, ProjectUpdate
 
Base.metadata.create_all(bind=engine)
 
app = FastAPI()
 
 
# Create project

@app.post("/projects")

def create_project(data: ProjectCreate, db: Session = Depends(get_db)):

    project = ConstructionProject(**data.model_dump())
 
    db.add(project)

    db.commit()

    db.refresh(project)
 
    return project
 
 
# Get all projects

@app.get("/projects")

def get_projects(db: Session = Depends(get_db)):

    return db.query(ConstructionProject).all()
 
 
# Get projects below 50% completion

@app.get("/projects/below-50")

def get_incomplete_projects(db: Session = Depends(get_db)):

    return db.query(ConstructionProject).filter(

        ConstructionProject.completion_percentage < 50

    ).all()
 
 
# Get project by ID

@app.get("/projects/{project_id}")

def get_project(project_id: int, db: Session = Depends(get_db)):

    project = db.query(ConstructionProject).filter(

        ConstructionProject.project_id == project_id

    ).first()
 
    if not project:

        raise HTTPException(status_code=404, detail="Project not found")
 
    return project
 
 
# Update project

@app.put("/projects/{project_id}")

def update_project(

    project_id: int,

    data: ProjectUpdate,

    db: Session = Depends(get_db)

):

    project = db.query(ConstructionProject).filter(

        ConstructionProject.project_id == project_id

    ).first()
 
    if not project:

        raise HTTPException(status_code=404, detail="Project not found")
 
    for key, value in data.model_dump().items():

        setattr(project, key, value)
 
    db.commit()

    db.refresh(project)
 
    return project
 
 
# Delete project

@app.delete("/projects/{project_id}")

def delete_project(project_id: int, db: Session = Depends(get_db)):

    project = db.query(ConstructionProject).filter(

        ConstructionProject.project_id == project_id

    ).first()
 
    if not project:

        raise HTTPException(status_code=404, detail="Project not found")
 
    db.delete(project)

    db.commit()
 
    return {"message": "Project deleted successfully"}
 