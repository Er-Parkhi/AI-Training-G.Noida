from config.logging_config import logger
from config.settings import CLEANED_DIR, REJECTED_DIR
from services.extract_service import extract_data
from services.cleaning_service import (
    clean_departments,
    clean_employee,
    clean_salaries,
)
from services.validation_service import (
    validate_department,
    validate_employees,
    validate_salaries,
)
from services.transformation_service import (
    merge_datasets,
    transform_employee,
    transform_salaries,
)


def save_outputs(valid_employees, rejected_employees,
                 valid_departments, rejected_departments,
                 valid_salaries, rejected_salaries,
                 consolidated):
    valid_employees.to_csv(CLEANED_DIR / "employees_cleaned.csv", index=False)
    rejected_employees.to_csv(REJECTED_DIR / "employees_rejected.csv", index=False)
    valid_departments.to_csv(CLEANED_DIR / "departments_cleaned.csv", index=False)
    rejected_departments.to_csv(REJECTED_DIR / "departments_rejected.csv", index=False)
    valid_salaries.to_csv(CLEANED_DIR / "salaries_cleaned.csv", index=False)
    rejected_salaries.to_csv(REJECTED_DIR / "salaries_rejected.csv", index=False)
    consolidated.to_csv(CLEANED_DIR / "consolidated.csv", index=False)


def print_results(valid_employees, rejected_employees,
                  valid_departments, rejected_departments,
                  valid_salaries, rejected_salaries,
                  consolidated):
    print("\n=== ETL Results ===")
    print(
        f"Valid: {len(valid_employees)} employees, "
        f"{len(valid_departments)} departments, "
        f"{len(valid_salaries)} salaries"
    )
    print(
        f"Rejected: {len(rejected_employees)} employees, "
        f"{len(rejected_departments)} departments, "
        f"{len(rejected_salaries)} salaries"
    )

    print("\n=== Consolidated Data ===")
    print(consolidated.to_string(index=False))


def run_etl():
    employees, departments, salaries = extract_data()

    employees = clean_employee(employees)
    departments = clean_departments(departments)
    salaries = clean_salaries(salaries)

    valid_departments, rejected_departments = validate_department(departments)
    valid_employees, rejected_employees = validate_employees(
        employees, valid_departments
    )
    valid_salaries, rejected_salaries = validate_salaries(
        salaries, valid_employees
    )

    valid_employees = transform_employee(valid_employees)
    valid_salaries = transform_salaries(valid_salaries)
    consolidated = merge_datasets(
        valid_employees, valid_departments, valid_salaries
    )

    save_outputs(
        valid_employees,
        rejected_employees,
        valid_departments,
        rejected_departments,
        valid_salaries,
        rejected_salaries,
        consolidated,
    )
    print_results(
        valid_employees,
        rejected_employees,
        valid_departments,
        rejected_departments,
        valid_salaries,
        rejected_salaries,
        consolidated,
    )

    logger.info(
        "ETL completed: %d employees, %d departments, %d salaries, %d consolidated",
        len(valid_employees),
        len(valid_departments),
        len(valid_salaries),
        len(consolidated),
    )
    return consolidated


if __name__ == "__main__":
    run_etl()



































