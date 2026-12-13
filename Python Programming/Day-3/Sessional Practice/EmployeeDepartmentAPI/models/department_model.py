from config.database import Base
from sqlalchemy import Column, ForeignKey, Integer, String
from sqlalchemy.orm import relationship


class Department(Base):
    __tablename__ = "departments"

    department_id = Column(Integer, primary_key=True, index=True)
    department_name = Column(String(255), unique=True, index=True, nullable=False)
    location = Column(String(255), nullable=False)
    employee_id = Column(Integer, ForeignKey("employees.employee_id"), nullable=False)

    employee = relationship("Employee", back_populates="departments")
