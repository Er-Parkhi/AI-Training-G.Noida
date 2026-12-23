from fastapi import FastAPI
from services.llm_service import generate_response_from_ai
from models.ai_model import (ResponseFromAI,RequestFromAI)
 
app = FastAPI(
    description="AI Assistent model",
    version="1.0.0"
)
 
@app.get(
    "/",
    tags=["home"]
)
def home():
    return{
        "message":"AI Assistent model running"
    }
 
 
@app.post(
    "/api/v1/generate",
    response_model=ResponseFromAI
    
)
def generate_response_text(request:RequestFromAI):
     generate = generate_response_from_ai(request)
     return generate