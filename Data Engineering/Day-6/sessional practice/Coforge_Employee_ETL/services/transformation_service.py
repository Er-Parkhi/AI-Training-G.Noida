import pandas as pd
import numpy as np
 
from config.logging_config import logger
 
# Transform salary dataset
def transform_salaries(df):
    logger.info("Transforming salary dataset")
    df = df.copy()
 
    # Calculate gross salary
    df["gross_salary"] = (df["basic_salary"] + df["bonus"])
 
    # Calculate net salary
    df["net_salary"] = (df["gross_salary"] - df["deduction"])
 
    # Calculate annualised salary
    df["annual_salary"] = (df["net_salary"] * 12)
 
    #define salary condition
    conditions=[
        df["net_salary"]>=80000,
        df["net_salary"]>=50000
    ]
 
    categories=[
        "High",
        "Medium"
    ]
 
    #create salary category
    df["salary_category"]=np.select(
        conditions,
        categories,
        default="Low"
    )
 
    return df
 
#function to identify experience category
 
def get_experience_category(experience):
 
    if experience < 2:
 
        return "Junior"
 
    elif experience <=5:
 
        return "Intermediate"
 
    else:
 
        return "Senior"
 
#transform employee dataset
 
def transform_employee(df):
 
    df=df.copy()
 
    #extract joining year
    df["joining_year"]=df["joining_date"].dt.year
 
 
    #extract joining month
    df["joining_month"]=df["joining_date"].dt.month
 
    #create experience category
    df["experience_category"]=(
        df["experience"].apply(
            get_experience_category
        )
    )
 
    return df
 
#merge employee, department and salary datasets
 
def merge_datasets(
    employees,
    departments,
    salaries
):
   
    logger.info("Mergeing all datasets")

    # INNER JOIN EMPLOYEES AND DEPARTMENTS
    employee_department = pd.merge(employees, departments, on="department_id", how="inner")

    # INNER JOIN EMPLOYEE AND SALARY INFORMATION
    consolidated = pd.merge(employee_department, salaries, on="employee_id", how="inner")

    consolidated["salary_year"] = consolidated["salary_date"].dt.year
    consolidated["salary_month"] = consolidated["salary_date"].dt.month
    consolidated = consolidated.rename(columns={"location": "office_location"})

    first_columns = [
        "employee_id",
        "employee_name",
        "department_id",
        "department_name",
        "office_location",
    ]
    remaining_columns = [
        column for column in consolidated.columns if column not in first_columns
    ]

    return consolidated[first_columns + remaining_columns]
            
    # Sort employees by net salary        
    consolidated = consolidated.sort_values(by="net_salary", ascending=False)
    return consolidated.reset_index(drop=True)    
        
    # Demonstrate different merge operations 
    def perform_join_operations(employee, departments, salaries):
        
        # INNER JOIN
        inner_join = pd.merge(employee, departments, on="department_id", how="inner")
        # LEFT JOIN 
        left_join = pd.merge(employees, salaries, on="employee_id", how="left", indicator=True)
        # RIGHT JOIN
        right_join = pd.merge(employee, departments, on="department_id", how="right", indicator=True)
        # OUTER JOIN
        outer_join = pd.merge(employees, departments, on="departments_id", how="outer", indicator=True)
        
        # Employees with salary records
        employees_without_salary = left_join[left_join["_merge"] == "left_only"]
        
        # Departments without employees
        departments_without_employees = right_join[right_join["_merge"] == "right_only"]
        
        return {"inner_join": inner_join, "left_join": left_join, "right_join": right_join, "outer_join": outer_join, "employees_without_salary": employees_without_salary, "departments_without_employees": departments_without_employees}
        
        
        
        
        
