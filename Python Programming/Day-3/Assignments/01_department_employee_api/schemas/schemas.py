from typing import Optional
from pydantic import BaseModel, ConfigDict, field_validator

class ParentIn(BaseModel):
    model_config = ConfigDict(
        json_schema_extra={
            "examples": [
                {
                    "department_name": "Sales",
                    "description": "Sales department",
                    "status": "Active"
                }
            ]
        }
    )

    department_name: str
    description: Optional[str] = None
    status: str

    @field_validator("department_name")
    @classmethod
    def valid_name(cls, v):
        if len(v.strip()) < 2: raise ValueError("Must contain at least 2 characters")
        return v.strip()

    @field_validator("status")
    @classmethod
    def valid_status(cls, v):
        if v not in ("Active", "Inactive"): raise ValueError("Status must be Active or Inactive")
        return v

class ChildIn(BaseModel):
    employee_name: str
    salary: float
    city: str
    department_id: int
    status: str

    @field_validator("employee_name")
    @classmethod
    def valid_child_name(cls, v):
        if len(v.strip()) < 2: raise ValueError("Must contain at least 2 characters")
        return v.strip()

    @field_validator("status")
    @classmethod
    def valid_status(cls, v):
        if v not in ("Active", "Inactive"): raise ValueError("Status must be Active or Inactive")
        return v

