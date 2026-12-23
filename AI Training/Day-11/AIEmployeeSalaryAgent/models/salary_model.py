from pydantic import BaseModel, Field
from typing import List

class SalaryRequest(BaseModel):
    emp_id: int = Field(..., gt=1)
    emp_name: str = Field(..., min_length=1, max_length=100)
    basic_salary: float = Field(..., ge=0)
    hra_percentage: float = Field(default=0, ge=0, le=100)
    da_percentage: float = Field(default=0, ge=0, le=100)
    tax: float = Field(default=1000, ge=0)
    pf: float = Field(default=2000, ge=0)
    question: str = Field(..., min_length=1, max_length=100)

class SalaryResponse(BaseModel):
    emp_id: int
    emp_name:str
    answer: str
    tool_used: List[str]