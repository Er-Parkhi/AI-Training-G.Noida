from fastapi import HTTPException
from sqlalchemy.orm import Session
from models.trainer_model import Trainer
from schemas.trainer_schema import TrainerCreate


def create_trainer(db: Session, request: TrainerCreate):
    existing_trainer = db.query(Trainer).filter(
        Trainer.Trainer_email == request.Trainer_email
    ).first()

    if existing_trainer is not None:
        raise HTTPException(status_code=400, detail="Trainer already exists")

    trainer = Trainer(
        Trainer_name=request.Trainer_name,
        Trainer_email=request.Trainer_email,
        Trainer_technology=request.Trainer_technology,
        Trainer_experience=request.Trainer_experience,
        Trainer_city=request.Trainer_city,
        Trainer_hourlyrate=request.Trainer_hourlyrate
    )

    db.add(trainer)
    db.commit()
    db.refresh(trainer)
    return trainer


def get_all_trainers(db: Session):
    return db.query(Trainer).all()


def get_trainer_by_id(db: Session, trainer_id: int):
    trainer = db.query(Trainer).filter(
        Trainer.Trainer_id == trainer_id
    ).first()

    if trainer is None:
        raise HTTPException(status_code=404, detail="Trainer not found")

    return trainer


def update_trainer(db: Session, trainer_id: int, request: TrainerCreate):
    trainer = get_trainer_by_id(db, trainer_id)

    trainer.Trainer_name = request.Trainer_name
    trainer.Trainer_email = request.Trainer_email
    trainer.Trainer_technology = request.Trainer_technology
    trainer.Trainer_experience = request.Trainer_experience
    trainer.Trainer_city = request.Trainer_city
    trainer.Trainer_hourlyrate = request.Trainer_hourlyrate

    db.commit()
    db.refresh(trainer)
    return trainer


def delete_trainer(db: Session, trainer_id: int):
    trainer = get_trainer_by_id(db, trainer_id)

    db.delete(trainer)
    db.commit()
    return {"message": "Trainer deleted successfully"}



































































