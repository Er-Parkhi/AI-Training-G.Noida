from pydantic import BaseModel
from typing import Literal

class RequestFromAI(BaseModel):
    ticket_id:str
    employee_name:str
    department_name:str
    issue_description:str

class ResponseFromAI(BaseModel):
    priority:Literal['low','medium','high','critical']
    category:str
    business_impact:str
    issue_summary:str
    request_resolution:str
    recommended_team:str
    escalation_required:str
    justification:str
