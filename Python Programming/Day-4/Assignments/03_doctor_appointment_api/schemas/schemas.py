from datetime import date
from typing import Optional
from pydantic import BaseModel, ConfigDict, field_validator

class ParentIn(BaseModel):
    doctor_name: str
    description: Optional[str] = None
    status: str

    @field_validator("doctor_name")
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
    patient_name: str
    consultation_fee: float
    appointment_date: date
    doctor_id: int
    status: str

    @field_validator("patient_name")
    @classmethod
    def valid_child_name(cls, v):
        if len(v.strip()) < 2: raise ValueError("Must contain at least 2 characters")
        return v.strip()

    @field_validator("status")
    @classmethod
    def valid_status(cls, v):
        if v not in ("Active", "Inactive"): raise ValueError("Status must be Active or Inactive")
        return v

class ORMOut(BaseModel):
    model_config = ConfigDict(from_attributes=True)
