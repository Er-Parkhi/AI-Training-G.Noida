from pydantic import BaseModel, Field
from typing import Literal
 
class LeaveCreate(BaseModel):
    employee_name: str
    department: str
    leave_type: str
    number_of_days: int = Field(ge=1, le=30)
    approval_status: Literal["Pending", "Approved", "Rejected"] = "Pending"
 
class LeaveUpdate(BaseModel):
    approval_status: Literal["Pending", "Approved", "Rejected"]
 