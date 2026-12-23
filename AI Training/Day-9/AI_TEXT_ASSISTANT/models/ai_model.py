from pydantic import BaseModel

class RequestFromAI(BaseModel):
    instruction:str

class ResponseFromAI(BaseModel):
    response:str

    