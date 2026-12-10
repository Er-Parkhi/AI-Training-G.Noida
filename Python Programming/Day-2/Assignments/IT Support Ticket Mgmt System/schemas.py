'''Input Validation'''

from pydantic import BaseModel, Field
from typing import Literal
 
class TicketCreate(BaseModel):
    employee_name: str = Field(min_length=1)
    issue_category: str = Field(min_length=1)
    description: str = Field(min_length=1)
    priority: Literal["Low", "Medium", "High"]
    status: Literal["Open", "In Progress", "Resolved"]
 
class TicketUpdate(BaseModel):
    status: Literal["Open", "In Progress", "Resolved"]

  