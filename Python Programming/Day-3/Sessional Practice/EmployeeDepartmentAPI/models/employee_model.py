from config.database import Base
from sqlalchemy import Column, Integer, Numeric, String
from sqlalchemy.orm import relationship


class Employee(Base):
    __tablename__ = "employees"

    employee_id = Column(Integer, primary_key=True, index=True)
    employee_name = Column(String(255), index=True, nullable=False)
    email = Column(String(255), unique=True, index=True, nullable=False)
    salary = Column(Numeric(12, 2), nullable=False)
    city = Column(String(255), nullable=False)

    departments = relationship("Department", back_populates="employee")
