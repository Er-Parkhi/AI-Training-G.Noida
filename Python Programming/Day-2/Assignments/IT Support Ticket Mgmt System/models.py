'''Database Table'''

from sqlalchemy import Column, Integer, String
from database import Base
 
class SupportTicket(Base):
    __tablename__ = "tickets"
    ticket_id = Column(Integer, primary_key=True, index=True)
    employee_name = Column(String, nullable=False)
    issue_category = Column(String, nullable=False)
    description = Column(String, nullable=False)
    priority = Column(String, nullable=False)
    status = Column(String, nullable=False)


 