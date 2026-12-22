from sqlalchemy import Column, String, Float
from config.database import Base
 
class Department(Base):
    __tablename__ = "departments"
    department_id = Column(
        String(10),
        primary_key=True
    )
 
 
    department_name = Column(
        String(100),
        nullable= False
    )
 
    location = Column(
        String(100),
        nullable=False
    )
 
    department_budget= Column(
        Float,
        nullable=False
    )
 
