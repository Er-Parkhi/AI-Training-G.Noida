from fastapi import FastAPI

from agents.employee_agent import employee_agent
from agents.leave_agent import leave_agent
from agents.salary_agent import salary_agent
from agents.supervisor_agent import supervisor_agent
from models.employee_models import EmployeeRequest, EmployeeResponse

app = FastAPI(
    title="Coforge Employee Management MCP",
    description="Employee, leave, and salary management assistant",
)


@app.get("/health")
async def health() -> dict:
    return {"status": "ok"}


@app.post("/query", response_model=EmployeeResponse)
async def query(request: EmployeeRequest) -> EmployeeResponse:
    state = {"question": request.question}
    supervisor_result = await supervisor_agent(state)
    intent = supervisor_result["intent"]

    if intent == "employee":
        result = await employee_agent(state)
        selected_agent = "employee"
    elif intent == "leave":
        result = await leave_agent(state)
        selected_agent = "leave"
    elif intent == "salary":
        result = await salary_agent(state)
        selected_agent = "salary"
    else:
        result = {
            "response": "I could not classify your request. Please ask about employee details, leave balance, or salary."
        }
        selected_agent = "unknown"

    return EmployeeResponse(
        question=request.question,
        selected_agent=selected_agent,
        response=result["response"],
    )
