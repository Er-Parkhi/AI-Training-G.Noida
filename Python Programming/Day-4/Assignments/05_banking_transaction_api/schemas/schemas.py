from datetime import date
from typing import Optional
from pydantic import BaseModel, ConfigDict, field_validator

class ParentIn(BaseModel):
    account_number: str
    description: Optional[str] = None
    status: str

    @field_validator("account_number")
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
    transaction_reference: str
    amount: float
    transaction_type: str
    account_id: int
    status: str

    @field_validator("transaction_reference")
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
