from services.llm_service import analyze_response_student
from fastapi import FastAPI
from models.ai_student_model import (StudentResponse,StudentRequest)

app=FastAPI(
    description="AI student evaluation API Langchain",
    version="1.0.0"
)

@app.get(
    '/'
)
def home():
    return{
        "message":"AI Student API LAngchain"
    }

@app.post(
    '/api/v1/generate',
    response_model=StudentResponse,
    tags=["feedback"]
)

def generate_response(request:StudentRequest):

    generate=analyze_response_student(request)
    return generate