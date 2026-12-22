import pandas as pd
from config.settings import DATA_DIR
from config.logging_config import logger

def extract_data():

    logger.info("Data extraction started")
    # Read all columns as strings initially
    employees = pd.read_csv(DATA_DIR / "employees.csv",dtype="string")
    departments = pd.read_csv(DATA_DIR / "departments.csv",dtype="string")
    salaries = pd.read_csv(DATA_DIR / "salaries.csv",dtype="string")
    logger.info(f"Employees extracted: {len(employees)}")
    logger.info(f"Departments extracted: {len(departments)}")
    logger.info(f"Salaries extracted: {len(salaries)}")

    return employees, departments, salaries

