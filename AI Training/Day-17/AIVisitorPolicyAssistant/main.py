from fastapi import FastAPI, HTTPException
from services.llm_service import ask_visitor_policy
from models.rag_model import VisitorRequest, VisitorResponse

app = FastAPI(title="Visitor_Policy_RAG", version="1.0.0")

@app.get("/")
def home():
    return {
        "message": "Visitor policy RAG Assistant is running..kindly check on /docs"
    }

@app.post("/ask", response_model=VisitorResponse)
def ask_question(request: VisitorRequest):
    try:
        return ask_visitor_policy(request.question)
    except Exception as e:
        raise HTTPException(
            status_code=500,
            detail=f"RAG processing failed: {str(e)}"
        )

@app.get("/health")
def health():
    return {
        "status": "Healthy",
        "application": "Visitor Policy RAG"
    }
