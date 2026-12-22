from sqlalchemy import Column, Integer, String
from config.database import Base

class Trainer(Base):
    __tablename__ = "Trainer"

    Trainer_id = Column(
        Integer,
        primary_key=True,
        autoincrement=True
    )

    Trainer_name = Column(
        String(100),
        nullable=False
    )

    Trainer_email = Column(
        String(100),
        nullable=False,
        unique=True
    )

    Trainer_technology = Column(
        String(100),
        nullable=False
    )

    Trainer_experience = Column(
        Integer,
        nullable=False
    )

    Trainer_city = Column(
        String(10),
        nullable=False
    )

    Trainer_hourlyrate = Column(
        Integer,
        nullable=False
    )

