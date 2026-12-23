from fastapi import FastAPI, HTTPException
from models.salary_model import SalaryRequest, SalaryResponse
from services.llm_service import evaluate_employee_salary

app = FastAPI(
    title="AI Employee Salary Agent API",
    version="1.0.0",
)


@app.get("/health")
def health_check() -> dict[str, str]:
    return {"status": "ok"}

@app.get("/")
def root() -> dict[str, str]:
    return {"message": "AI Employee Salary Agent API is running. Visit /docs to test."}


@app.post("/salary", response_model=SalaryResponse)
def calculate_salary(request: SalaryRequest) -> SalaryResponse:
    try:
        return evaluate_employee_salary(request)
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc
    except Exception as exc:
        raise HTTPException(
            status_code=500,
            detail=f"Failed to process salary request: {exc}",
        ) from exc
