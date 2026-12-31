from agents.employee_agent import extract_employee_id
from data.employee_data import employees


async def salary_agent(state: dict) -> dict:
    question = state["question"]
    employee_id = extract_employee_id(question)
    if employee_id is None:
        return {"response":"Please provide an employee ID (101, 102, or 103) for salary details."}
    employee = employees.get(employee_id)
    if employee is None:
        return {"response": f"Employee {employee_id} was not found."}
    return {
        "response": (
            f"{employee['name']} has a monthly salary of "
            f"Rs. {employee['salary']:,.2f}."
        )
    }