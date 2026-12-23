from langchain.tools import tool


@tool
def basic_salary_tool(basic_salary: float, emp_id: int, emp_name: str, question: str) -> dict:
    """
    Provides basic salary information for an employee.

    Args:
        basic_salary: The base salary of the employee (must be >= 0).
        emp_id: The unique identifier for the employee (must be > 1).
        emp_name: The name of the employee (1 to 100 characters).
        question: The specific salary-related question being asked (1 to 100 characters).
    """
    if basic_salary < 0:
        raise ValueError("Basic salary cannot be negative.")
    if emp_id <= 1:
        raise ValueError("Employee ID must be greater than 1.")
    if not (1 <= len(emp_name.strip()) <= 100):
        raise ValueError("Employee name must be between 1 and 100 characters.")

    answer = f"The basic salary for {emp_name} (ID: {emp_id}) is {basic_salary:,.2f}."

    return {
        "emp_id": emp_id,
        "emp_name": emp_name,
        "basic_salary": basic_salary,
        "question": question,
        "answer": answer,
        "tool_used": ["basic_salary_tool"],
    }


@tool
def calculate_hra(basic_salary: float, hra_percentage: float) -> dict:
    """
    Calculates House Rent Allowance (HRA) from the basic salary and HRA percentage.

    Args:
        basic_salary: The employee's basic salary (must be >= 0).
        hra_percentage: The HRA percentage (must be between 0 and 100).
    """
    if basic_salary < 0:
        raise ValueError("Basic salary cannot be negative.")
    if not (0 <= hra_percentage <= 100):
        raise ValueError("HRA percentage must be between 0 and 100.")

    hra_amount = round(basic_salary * hra_percentage / 100, 2)
    return {
        "hra_amount": hra_amount,
        "tool_used": ["calculate_hra"],
    }


@tool
def calculate_da(basic_salary: float, da_percentage: float) -> dict:
    """
    Calculates Dearness Allowance (DA) from the basic salary and DA percentage.

    Args:
        basic_salary: The employee's basic salary (must be >= 0).
        da_percentage: The DA percentage (must be between 0 and 100).
    """
    if basic_salary < 0:
        raise ValueError("Basic salary cannot be negative.")
    if not (0 <= da_percentage <= 100):
        raise ValueError("DA percentage must be between 0 and 100.")

    da_amount = round(basic_salary * da_percentage / 100, 2)
    return {
        "da_amount": da_amount,
        "tool_used": ["calculate_da"],
    }


@tool
def calculate_gross_salary(basic_salary: float, hra_percentage: float, da_percentage: float) -> dict:
    """
    Calculates total gross salary (Basic + HRA + DA) from basic salary and allowance percentages.

    Args:
        basic_salary: The employee's basic salary (must be >= 0).
        hra_percentage: The HRA percentage (must be between 0 and 100).
        da_percentage: The DA percentage (must be between 0 and 100).
    """
    if basic_salary < 0:
        raise ValueError("Basic salary cannot be negative.")
    if not (0 <= hra_percentage <= 100):
        raise ValueError("HRA percentage must be between 0 and 100.")
    if not (0 <= da_percentage <= 100):
        raise ValueError("DA percentage must be between 0 and 100.")

    hra_amount = round(basic_salary * hra_percentage / 100, 2)
    da_amount = round(basic_salary * da_percentage / 100, 2)
    gross_salary = round(basic_salary + hra_amount + da_amount, 2)

    return {
        "basic_salary": basic_salary,
        "hra_amount": hra_amount,
        "da_amount": da_amount,
        "gross_salary": gross_salary,
        "tool_used": ["calculate_gross_salary"],
    }


@tool
def net_salary(
    basic_salary: float,
    hra_percentage: float,
    da_percentage: float,
    tax: float = 1000.0,
    pf: float = 2000.0,
) -> dict:
    """
    Calculates net take-home salary after subtracting PF and tax deductions from gross salary.

    Args:
        basic_salary: The employee's basic salary (must be >= 0).
        hra_percentage: The HRA percentage (must be between 0 and 100).
        da_percentage: The DA percentage (must be between 0 and 100).
        tax: Fixed tax deduction amount (defaults to 1000.0, must be >= 0).
        pf: Fixed Provident Fund (PF) deduction amount (defaults to 2000.0, must be >= 0).
    """
    if basic_salary < 0:
        raise ValueError("Basic salary cannot be negative.")
    if not (0 <= hra_percentage <= 100):
        raise ValueError("HRA percentage must be between 0 and 100.")
    if not (0 <= da_percentage <= 100):
        raise ValueError("DA percentage must be between 0 and 100.")
    if tax < 0 or pf < 0:
        raise ValueError("Tax and PF deductions cannot be negative.")

    hra_amount = round(basic_salary * hra_percentage / 100, 2)
    da_amount = round(basic_salary * da_percentage / 100, 2)
    gross_salary = round(basic_salary + hra_amount + da_amount, 2)
    net_salary_amount = round(gross_salary - (pf + tax), 2)

    return {
        "basic_salary": basic_salary,
        "hra_amount": hra_amount,
        "da_amount": da_amount,
        "gross_salary": gross_salary,
        "pf": pf,
        "tax": tax,
        "net_salary": net_salary_amount,
        "tool_used": ["net_salary"],
    }
