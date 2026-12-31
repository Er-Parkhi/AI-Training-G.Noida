from agents.employee_agent import extract_employee_id
from data.employee_data import employees


async def leave_agent(state: dict) -> dict:
    question = state["question"]
    employee_id = extract_employee_id(question)
    if employee_id is None:
        return {"response":"Please provide an employee ID (101, 102, or 103) for leave details."}
    employee = employees.get(employee_id)
    if employee is None:
        return {"response": f"Employee {employee_id} was not found."}
    available_leaves = employee["total_leaves"] - employee["used_leaves"]
    return {
        "response": (
            f"{employee['name']} has {available_leaves} leaves available "
            f"out of {employee['total_leaves']} total leaves "
            f"(used: {employee['used_leaves']})."
        )
    }