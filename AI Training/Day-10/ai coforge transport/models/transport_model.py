from pydantic import BaseModel,Field
from typing import Literal

class EmployeeRequest(BaseModel):
    emp_id:str=Field(min_length=2)
    emp_name:str=Field(min_length=2, max_length=20)
    place:str=Field(min_length=2)
    transport_type:Literal['BUS','CAB']

class TransportResponse(BaseModel):
    emp_id:str
    emp_name:str
    place:str 
    campus:str
    transport_type:str
    monthly_charges:int
    message:str


