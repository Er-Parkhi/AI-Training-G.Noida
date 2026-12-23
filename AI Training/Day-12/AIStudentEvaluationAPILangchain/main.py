import logging

from fastapi import FastAPI, HTTPException
from model.ai_student_model import StudentRequest, StudentResponse
from services.llm_service import (
    EvaluationConfigurationError,
    StudentEvaluationError,
    analyze_student,
)

logger = logging.getLogger(__name__)

# FastAPI also provides /docs and /openapi.json from this app definition.
app = FastAPI(
    title="AI Student Evaluation API",
    description="Evaluates student marks in Python, SQL, and GenAI using LangChain and Azure OpenAI.",
    version="1.0.0",
)


@app.get("/")
def health_check() -> dict[str, str]:
    """Simple health check endpoint to verify the server is running."""
    return {"status": "ok", "message": "AI Student Evaluation API is running"}


@app.post("/analyze-student", response_model=StudentResponse)
def evaluate_student(request: StudentRequest) -> StudentResponse:
    """
    Accepts student ID, name, marks, and optional context fields,
    runs them through the LangChain Azure OpenAI pipeline,
    and returns a detailed evaluation and roadmap.
    """
    try:
        return analyze_student(request)
    except EvaluationConfigurationError as error:
        raise HTTPException(status_code=503, detail=str(error)) from error
    except StudentEvaluationError as error:
        logger.exception("Student evaluation failed")
        raise HTTPException(
            status_code=502,
            detail="The student evaluation service could not complete the request.",
        ) from error