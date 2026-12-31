from pydantic import BaseModel, Field
from typing import Literal

class EmployeeRequest(BaseModel):
    question: str = Field(min_length=1)

class EmployeeResponse(BaseModel):
    question: str
    selected_agent: str
    response: str

class IntentResponse(BaseModel):
    intent: Literal[
        "employee",
        "leave",
        "salary",
        "Unknown",
    ]
