import re
from data.employee_data import employees

def extract_employee_id(question: str) -> int | None:
    match = re.search(r"\b(101|102|103)\b", question)
    return int(match.group(1)) if match else None

async def employee_agent(state: dict) -> dict:
    question = state["question"]
    employee_id = extract_employee_id(question)
    if employee_id is None:
        return {"response":"Please provide an employee ID (101, 102, or 103)."}
    employee = employees.get(employee_id)
    if employee is None:
        return {"response": f"Employee {employee_id} was not found."}
    return {
        "response": (
            f"{employee['name']} (Employee ID {employee_id}) is a "
            f"{employee['designation']} in the {employee['department']} department."
        )
    }