import pandas as pd
from config.logging_config import logger

def generate_analytics(df,employees,departments):
    logger.info("generating analytical reports")
    reports={}

    #merge employee and department information
    staff=pd.merge(
        employees,
        departments,
        on="department_id",
        how="inner"
    )

    #select latest available salary month
    latest_month=(df["salary_date"].dt.to_period("M").max())
    print(latest_month)

    current=df[df["salary_date"].dt.to_period("M")==latest_month].copy()
    print(current)

    current = current.merge(
    staff[["employee_id", "department_name"]],
    on="employee_id",
    how="left"
)

    #1. total number of employees
    reports["01_total_employees"]=pd.DataFrame({
        "total_employees":[staff["employee_id"].nunique()]
    })

    #2. department-wise employee count
    reports["02_department_employee_count"]=(
        staff.groupby("department_name")[
            "employee_id"
        ]
        .nunique()
        .reset_index(name="employee_count"))
    

    #3.department-wise total salary

    reports["03_department_total_salary"]=(
        current.groupby("department_name")[
            "net_salary"
        ]
        .sum()
        .reset_index(name="total_salary")
    )

    #4.department wise average salary
    reports["04_department_aveerage_salary"]=(
        current.groupby("department_name")[
            "net_salary"
        ]
        .mean()
        .reset_index(name="average_salary")
    )

    #5.department wise maximum salary
    reports["05_department_max_salary"]=(
        current.groupby("department_name")[
            "net_salary"
            ].max()
            .reset_index(name="maximum_salary"))

    #6. department wise minimum salary
    reports["06_department_min_salary"]=(
        current.groupby("department_name")[
            "net_salary"
            ].min()
            .reset_index(name="minimun_salary")
            )

    #7. departmentwise total bonus
    reports["07_department_total_bonus"]=(
        current.groupby("department_name")[
            "bonus"
        ].sum()
        .reset_index(name="total_bonus")
    )

    #8. department wise total deductions

    reports["08_department_total_deduction"]=(
        current.groupby("department_name")[
            "deduction"
            ].sum()
            .reset_index(name="total_deduction")
    )


    #9.departmentwise average experience

    reports["09_department_avg_experience"]=(
        staff.groupby("department_name")[
            "experience"
        ].mean()
        .reset_index(name="average_experience")
    )

    #10. departments having more than 3 employees

    employee_count = reports["02_department_employee_count"]
    reports["10_departments_more_than_3_employees"] = (
        employee_count[employee_count["employee_count"] > 3]
        .reset_index(drop=True)
    )



    return(reports)




