from pydantic import BaseModel 

class VisitorRequest(BaseModel):
    question : str


class VisitorResponse(BaseModel):
    question : str 
    answer : str