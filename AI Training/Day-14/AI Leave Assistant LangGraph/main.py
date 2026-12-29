from fastapi import FastAPI
from models.ai_model import LeaveAnalysisResponse, LeaveRequest
from workflow.leave_workflow import leave_app

app = FastAPI(title="AI Leave Assistant")


@app.get("/health")
def health():
    return {"status": "ok"}

@app.post("/analyze-leave", response_model=LeaveAnalysisResponse)
def analyze_leave(payload: LeaveRequest):
    result = leave_app.invoke({"request": payload})
    return {"analysis": result["response"]}