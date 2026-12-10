'''Database Tables'''

from sqlalchemy import Column, Integer, String
from database import Base
  
class EmployeeFeedback(Base):
    __tablename__ = "feedback"
    feedback_id = Column(Integer, primary_key=True, index=True)
    employee_name = Column(String)
    department = Column(String)
    feedback_category = Column(String)
    rating = Column(Integer)
    comments = Column(String)

 