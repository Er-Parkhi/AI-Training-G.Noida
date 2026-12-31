from mcp.server.fastmcp import FastMCP

from data.employee_data import employees

mcp = FastMCP("Employee Management MCP")


@mcp.tool()
def get_employee_details(employee_id: int) -> dict:
    employee = employees.get(employee_id)
    if employee is None:
        return {"error": f"Employee {employee_id} not found"}
    return {"employee_id": employee_id, **employee}


@mcp.tool()
def get_leave_balance(employee_id: int) -> dict:
    employee = employees.get(employee_id)
    if employee is None:
        return {"error": f"Employee {employee_id} not found"}
    return {
        "employee_id": employee_id,
        "name": employee["name"],
        "total_leaves": employee["total_leaves"],
        "used_leaves": employee["used_leaves"],
        "available_leaves": employee["total_leaves"] - employee["used_leaves"],
    }


@mcp.tool()
def get_monthly_salary(employee_id: int) -> dict:
    employee = employees.get(employee_id)
    if employee is None:
        return {"error": f"Employee {employee_id} not found"}
    return {
        "employee_id": employee_id,
        "name": employee["name"],
        "monthly_salary": employee["salary"],
    }


if __name__ == "__main__":
    mcp.run()