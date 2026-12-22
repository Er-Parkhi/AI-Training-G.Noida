import pandas as pd
import numpy as np
from config.logging_config import logger

#common function to add rejection reasons

def add_rejection_reason(df, condition,reason):

    condition=condition.fillna(False)

    df.loc[condition,"rejection_reason"] +=(
        reason + ";"
    )

    #common function to seperate records
def separate_records(df):

    valid_records=df[
        df["rejection_reason"] == ""
    ].copy()

    rejected_records=df[
        df["rejection_reason"] != ""
    ].copy()
    
    #valid records do not require rejection raesons
    valid_records=valid_records.drop(
        columns=["rejection_reason"]
    )

    return valid_records,rejected_records


#reject duplicate keys among otherwise valid rows
def reject_duplicates(df, columns, reason):

    valid_rows=df[
        df["rejection_reason"]==""
    ]

    duplicate_indexes=valid_rows[
        valid_rows.duplicated(
            subset=columns,
            keep="first"
        )
    ].index

    df.loc[
        duplicate_indexes,
        "rejection_reason"
    ] += reason +";"


#validate department dataset
def validate_department(df):

    logger.info("Validating departments")

    df=df.copy()

    df["rejection_reason"] = ""

    #validate department id

    valid_id=df["department_id"].str.fullmatch(
        r"D\d{2}",
        na=False
    )

    add_rejection_reason(
        df,
        ~valid_id,
        "invalid department id"
    )

    #valiadte department value
    add_rejection_reason(
        df,
        df["department_name"].isna(),
        "Missing department name"
    )

    #validate location
    add_rejection_reason(
        df,
        df["location"].isna(),
        "Missing location"
    )

    #validate department budget
    valid_budget=(
        df["department_budget"].notna() &
        np.isfinite(df["department_budget"])&
        df["department_budget"].gt(0)
    )

    add_rejection_reason(
        df,
        ~valid_budget,
        "Invalid department budget"
    )

    #validate duplicate departmentid
    reject_duplicates(
        df,
        ["department_id"],
        "Duplicate department ID"
    )

    return separate_records(df)

#validate employee dataset
def validate_employees(df,departments):

    logger.info("validating employees")
    df=df.copy()
    df["rejection_reason"] = ""

    #validate employee id
    valid_id=df["employee_id"].str.fullmatch(
        r"E\d{3}",
        na=False
    )

    add_rejection_reason(
        df,
        ~valid_id,
        "Invalid employee Id"
    )

    #validate employee name
    valid_name=(
        df["employee_name"].notna()&
        df["employee_name"].ne("") #not equal to = ne

    )
    add_rejection_reason(
        df,
        ~valid_name,
        "Missing employee name"
    )

    #validate gender
    valid_gender=df["gender"].isin(
        ["Male","Female"]
    )

    add_rejection_reason(
        df,
        ~valid_gender,
        "Invalid gender"
    )

    #validate joining date
    add_rejection_reason(
        df,
        df["joining_date"].isna(),
        "invalid joining date"
    )

    #validate experience
    valid_experience=(
        df["experience"].notna()&
        np.isfinite(df["experience"])&
        df["experience"].ge(0)
    )

    add_rejection_reason(
        df,
        ~valid_experience,
        "invalid experience"
    )

    #validate department id format
    validate_department_format = (
        df["department_id"].str.fullmatch(
            r"D\d{2}",
            na=False
        )
    )

    add_rejection_reason(
        df,
        ~validate_department_format,
        "invalid department id format"
    )

    #validate department against clean departments
    valid_department=df["department_id"].isin(
        departments["department_id"]
    )

    add_rejection_reason(
        df,
        ~valid_department,
        "department does not exist or is invalid"
    )

    #validate duplicate employee id
    reject_duplicates(
        df,
        ["employee_id"],
        "Duplicate employee ID"
    )

    return separate_records(df)

#validate salary dataset

def validate_salaries(df, employees):

    logger.info("Validating salaries")

    df=df.copy()

    df["rejection_reason"]=""

    #validate salary id
    valid_id=df["salary_id"].str.fullmatch(
        r"S\d{3}",
        na=False #na= not avaialble
    )

    add_rejection_reason(
        df,
        ~valid_id,
        "Invalid salary ID"
        )

    #vaidate employee id format
    valid_employee=df["employee_id"].isin(
        employees["employee_id"]
    )
    add_rejection_reason(
        df,
        ~valid_employee,
        "employee does not exist or is invalid"
    )

    #validate basic salary
    valid_salary=(
        df["basic_salary"].notna()&
        np.isfinite(df["basic_salary"])&
        df["basic_salary"].gt(0)
    )

    add_rejection_reason(
        df,
        ~valid_salary,
        "invalid basic salary"
    )

    #validate bonus
    valid_bonus=(
        df["bonus"].notna()&
        np.isfinite(df["bonus"])&
        df["bonus"].ge(0)
    )

    add_rejection_reason(
        df,
        ~valid_bonus,
        "invalid bonus"
    )

    #validate deduction
    valid_deduction=(
        df["deduction"].notna()&
        np.isfinite(df["deduction"])&
        df["deduction"].ge(0)
        )
    add_rejection_reason(
        df,
        ~valid_deduction,
        "invalid deduction"

    )

    #deduction should not exceed gross salary
    invalid_deduction=df["deduction"].gt(
        df["basic_salary"]+df["bonus"]
    )

    add_rejection_reason(
        df,
        invalid_deduction,
        "deduction exceeds gross salary"
    )

    #validate salary date
    add_rejection_reason(
        df,
        df["salary_date"].isna(),
        "invalid salary date"
    )

    #identify duplicate salary id's
    reject_duplicates(
        df,
        ["salary_id"],
        "duplicate salary id"
    )

    #identify duplicate salary periods
    df["salary_month"] = df["salary_date"].dt.to_period("M")

    reject_duplicates(
        df,
        ["employee_id","salary_month"],
        "duplicate monthly salary"
    )
    df=df.drop(columns=["salary_month"])

    return separate_records(df)