from schemas.etl_schema import DatasetSummary, ETLResponse
from services.analytics_service import generate_analytics
from services.cleaning_service import clean_departments, clean_employee, clean_salaries
from services.extract_service import extract_data
from services.load_service import load_into_database
from services.transformation_service import (
    merge_datasets,
    transform_employee,
    transform_salaries,
)
from services.validation_service import (
    validate_department,
    validate_employees,
    validate_salaries,
)


def run_etl() -> ETLResponse:
    employees, departments, salaries = extract_data()

    cleaned_employees = clean_employee(employees)
    cleaned_departments = clean_departments(departments)
    cleaned_salaries = clean_salaries(salaries)

    validated_departments, rejected_departments = validate_department(
        cleaned_departments
    )
    validated_employees, rejected_employees = validate_employees(
        cleaned_employees,
        validated_departments,
    )
    validated_salaries, rejected_salaries = validate_salaries(
        cleaned_salaries,
        validated_employees,
    )

    transformed_employees = transform_employee(validated_employees)
    transformed_salaries = transform_salaries(validated_salaries)
    consolidated = merge_datasets(
        transformed_employees,
        validated_departments,
        transformed_salaries,
    )
    loaded = load_into_database(
        transformed_employees,
        validated_departments,
        transformed_salaries,
    )
    reports = generate_analytics(
        transformed_salaries,
        transformed_employees,
        validated_departments,
    )

    return ETLResponse(
        status="success",
        message="ETL completed successfully.",
        employees=DatasetSummary(
            extracted=len(employees),
            cleaned=len(cleaned_employees),
            rejected=len(rejected_employees),
            loaded=loaded["employees"],
        ),
        departments=DatasetSummary(
            extracted=len(departments),
            cleaned=len(cleaned_departments),
            rejected=len(rejected_departments),
            loaded=loaded["departments"],
        ),
        salaries=DatasetSummary(
            extracted=len(salaries),
            cleaned=len(cleaned_salaries),
            rejected=len(rejected_salaries),
            loaded=loaded["salaries"],
        ),
        consolidated_records=len(consolidated),
        analytics_report=len(reports),
    )
