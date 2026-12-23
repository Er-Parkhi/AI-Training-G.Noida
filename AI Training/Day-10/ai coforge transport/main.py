from fastapi import FastAPI
from models.transport_model import (TransportResponse, EmployeeRequest)
from services.llm_services import process_employees_details

app=FastAPI(
    description="AI COFORGE TRANSPORT ASSISTANT ",
    version="1.0.0"
)

@app.get(
    '/'
)
def home():
    return{
        "message":"AI COFORGE TRANSPORT ASSISTANT"
    }

@app.post(
    '/transport',
    response_model=TransportResponse,
    tags=["feedback"]
)

def generate_response(request:EmployeeRequest):

    transport=process_employees_details(request)
    return transport