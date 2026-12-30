from pydantic import BaseModel
from typing import Literal


class SurgeryRequest(BaseModel):
    patient_id: str
    patient_name: str
    doctor_id: str
    doctor_name: str
    surgery_type: str
    surgery_status: Literal["Successful", "Unsuccessful"]
    patient_condition: Literal["Stable", "Critical"]
    surgery_comments: str


class SurgeryResponse(BaseModel):
    patient_id: str
    patient_name: str
    doctor_name: str
    surgery_status: str
    doctor_performance: str
    change_doctor_recommended: bool
    final_decision: str
    comments: str
    recommendations: list[str]