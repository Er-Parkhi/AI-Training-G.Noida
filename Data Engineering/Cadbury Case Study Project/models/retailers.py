from sqlalchemy import Column, Date, String

from config.database import Base


class Retailer(Base):

    __tablename__ = "retailers"

    retailer_id = Column(
        String(10),
        primary_key=True
    )

    retailer_name = Column(
        String(100),
        nullable=False
    )

    retailer_type = Column(
        String(50),
        nullable=False
    )

    city = Column(
        String(100),
        nullable=False
    )

    state = Column(
        String(100),
        nullable=False
    )

    region = Column(
        String(20),
        nullable=False
    )

    contact_number = Column(
        String(20),
        nullable=False
    )

    registration_date = Column(
        Date,
        nullable=False
    )

    status = Column(
        String(20),
        nullable=False
    )