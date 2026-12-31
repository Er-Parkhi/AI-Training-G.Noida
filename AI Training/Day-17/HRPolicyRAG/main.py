from fastapi import FastAPI, HTTPException
from services.rag_service import ask_hr_policy
from services.ingestion_service import create_vector_store
from models.rag_model import RAGRequest, RAGResponse

app = FastAPI(title="HR_Policy_RAG", version="1.0.0")

@app.get("/")
def home():
    return {
        "message": "HR policy RAG Assistant is running..kindly check on /docs"
    }

@app.post("/ingest")
def ingest_documents():
    try:
        return create_vector_store()
    except Exception as e:
        raise HTTPException(
            status_code=500, detail=f"Document Ingestion failed: {str(e)}"
        )

@app.post("/ask", response_model=RAGResponse)
def ask_question(request: RAGRequest):
    try:
        return ask_hr_policy(request.question)
    except FileNotFoundError:
        raise HTTPException(
            status_code=400,
            detail="Vector store not found. Run /ingest first."
        )

@app.get("/health")
def health():
    return {
        "status": "Healthy",
        "application": "HR Policy RAG"
    }
