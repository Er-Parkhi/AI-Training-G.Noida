import pandas as pd
from config.logging_config import logger
def clean_spaces(df):
    df = df.copy()
   
    # remove leading and trailing spaces
    for column in df.columns:
        if pd.api.types.is_string_dtype(df[column]):
            df[column] = df[column].str.strip()
       
    # convert empty strings into missing values
    df = df.replace("", pd.NA)
    return df
 
# clean employee dataset
def clean_employee(df):
    logger.info("Cleaning employee dataset")
    df = clean_spaces(df)
    # convert employee id into uppercase
    df["employee_id"] = (df["employee_id"].str.upper())
    # convert employee name into title case
    df["employee_name"] = (df["employee_name"].str.title())
    # convert department id into uppercase
    df["department_id"] = (df["department_id"].str.upper())
    #standardise gender
    df["gender"]=(df["gender"].str.lower().replace({
        "m":"Male",
        "male":"Male",
        "f":"Female",
        "female":"Female"
    })
    )
 
    #conevert joining date
    df["joining_date"]=pd.to_datetime(
        df["joining_date"],
        format="mixed",
        dayfirst=True,
        errors="coerce"
    )
 
    #convert experience into numeric values
    df["experience"]=pd.to_numeric(
    df["experience"],
    errors="coerce"
    )
 
    return df
 
#clean department dataset
def clean_departments(df):
   
    logger.info("Cleaning department dataset")
    df = clean_spaces(df)
    df["department_id"] = (df["department_id"].str.upper())
    df["department_name"] = (df["department_name"].str.title())
    df["location"] = (df["location"].str.title())

# department budget into numeric
    df["department_budget"] = pd.to_numeric(df["department_budget"], errors="coerce")
    return df

# clean salary dataset
def clean_salaries(df):
    logger.info("Cleaning salary dataset")
    df = clean_spaces(df)
    df["salary_id"] = (df["salary_id"].str.upper())
    df["employee_id"] = (df["employee_id"].str.upper())

    #replace genuinely missing values with zero
    df["bonus"] = df["bonus"].fillna("0")
    df["deduction"] = (df["deduction"].fillna("0"))

    # convert salary columns into numeric values
    numeric_columns =["basic_salary","bonus","deduction"]

    for column in numeric_columns:
            df[column] = pd.to_numeric(df[column], errors="coerce")

    # convert salary date
    df["salary_date"] = pd.to_datetime(df["salary_date"],format="mixed",dayfirst=True, errors="coerce")

    return df

