from typing import Literal

from pydantic import BaseModel, ConfigDict, Field


class LeaveRequest(BaseModel):
    model_config = ConfigDict(str_strip_whitespace=True)

    leave_id: int = Field(..., ge=1, description="Unique leave request ID")
    employee_name: str = Field(..., min_length=1, max_length=100)
    leave_category: str | None = None
    leave_days: float = Field(..., gt=0, le=365)
    leave_reason: str = Field(..., min_length=1)


class LeaveResponse(BaseModel):
    leave_category: Literal["SICK", "CASUAL", "EARNED", "EMERGENCY", "UNPAID", "OTHER"] = Field(
        ..., description="Leave category"
    )
    priority: Literal["HIGH", "MEDIUM", "LOW"] = Field(..., description="Request priority")
    summary: str = Field(..., description="Concise summary of the leave request")
    recommendation: str = Field(..., description="Action recommendation")
    manager_review_required: bool = Field(
        ..., description="Whether a manager must review the leave request"
    )


class LeaveAnalysisResponse(BaseModel):
    analysis: LeaveResponse
