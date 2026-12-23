from fastapi import FastAPI
from models.ai_model import (ResponseFromAI, RequestFromAI)
from services.llm_services import generate_response_from_ai
 
app =  FastAPI(
    description="IT Support Desk AI Assistent",
    version="1.0.0"
)
 
@app.get(
    '/'
)
def home():
    return{
        "message": "IT Support Desk AI Assistent Home page"
    }
 
@app.post(
    '/api/v1/genrate',
    response_model=ResponseFromAI,
)
def generate_response(request:RequestFromAI):
 
    generate = generate_response_from_ai(request)
    return generate