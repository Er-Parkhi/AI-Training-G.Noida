from sqlalchemy import Column, Integer, String, Numeric, ForeignKey, Date
from sqlalchemy.orm import relationship
from config.database import Base

class Parent(Base):
    __tablename__ = "doctors"
    doctor_id = Column(Integer, primary_key=True, index=True)
    doctor_name = Column(String(150), nullable=False, unique=True)
    description = Column(String(255), nullable=True)
    status = Column(String(20), nullable=False, default="Active")
    appointments = relationship('Child', back_populates='parent')

class Child(Base):
    __tablename__ = 'appointments'
    appointment_id = Column(Integer, primary_key=True, index=True)
    patient_name = Column(String(150), nullable=False)
    consultation_fee = Column(Numeric(12,2), nullable=False)
    appointment_date = Column(Date, nullable=False)
    status = Column(String(20), nullable=False, default="Active")
    doctor_id = Column(Integer, ForeignKey('doctors.doctor_id'), nullable=False)
    parent = relationship('Parent', back_populates='appointments')
