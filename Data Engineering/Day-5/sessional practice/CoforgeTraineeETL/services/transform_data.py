import pandas as pd
import numpy as np
from config.logger import logger
 
def transform_data(df):
    df=df.copy()
 
    subjects=[
        "python_marks",
        "sql_marks",
        "fastapi_marks"]
 
    df["total_marks"] = df[subjects].sum()
    df["average_marks"] = df[subjects].mean()
    df["average_marks"] = df["average_marks"].round(2)
    df["highest_marks"] = df[subjects].max()
    df["lowest_marks"] = df[subjects].min()
    df["result"] = np.where(
        df["lowest_marks"] >= 40,
        "Pass",
        "Fail"
    )
   
# Calculate overall performance score  
    df["overall_score"] = (
        df["average_marks"] * 0.60 + df["attendance"] * 0.20 + df["assignment_marks"] * 0.20
    )
# Round overall score  
    df["overall_score"] = df["overall_score"].round(2)
# define grading conditions
 
    conditions = [
        df["overall_score"] >=90,
 
        df["overall_score"] >=80,
 
        df["overall_score"] >=70,
 
        df["overall_score"] >=60,
 
        df["overall_score"] >=40
    ]
 
    # define grades
    grades = ["A+", "A", "B", "C", "D"]
 
    # generate grades based on
    df["grade"] = np.select(
        conditions,
        grades,
        default="F"
 
    )
 
    # define performance condition
 
    performance_conditions = [
        df["overall_score"] >= 90,
        df["overall_score"] >= 75,
        df["overall_score"] >= 60
    ]
 
    # define performance categories
 
    performance_valujes =[
        "Excellent",
 
        "Good",
       
        "Average"
    ]
    # generate performace categories
 
    df["performance"] = np.select(
        performance_conditions,
        performance_values,
        default="Needs Improvement"
    )
 
    # category trainee ranking
    df["rank"] = df["overall_score"].rank(
        ascending=False,
        method="dense"
    ).astype(int)
 
    # extract joining date
    df["joining_month"] = df["joining_date"].dt.month_name()
 
    df["email_domain"] = df["email"].str.split("@").str[1]
 
    df["deployment_status"] = np.where(
        (df["overall_score"] >= 80) &
        (df["attendance"] >=85) &
        (df["result"]  == "Pass"),
       
        "Ready for deployment",
 
        "Not Ready"
    )
 
    # sort trainee by overall score
    df = df.sort_values(
        by="overall_score",
    )
   
    from config.logger import logger
import numpy as np
 
# data transformation
def transform_data(df):
    df = df.copy()
 
    subjects = [
        "python_marks",
        "sql_marks",
        "fastapi_marks",
    ]
 
    df["total_marks"] = df[subjects].sum(axis=1)
 
    df["average_marks"] = df[subjects].mean(axis=1)
 
    df["average_marks"] = df["average_marks"].round(2)
 
    df["highest_marks"] = df[subjects].max(axis=1)
 
    df["lowest_marks"] = df[subjects].min(axis=1)
 
    df["result"] = np.where(
        df["lowest_marks"] >= 40,
        "Pass",
        "Fail"
    )
 
    # calculate overal performance
    df["overall_score"] = (
        df["average_marks"] * 0.60 + df["attendance"] * 0.20 + df["assignment_marks"] * 0.20
 
    )
 
 
    df["overall_score"] = df["overall_score"].round(2)
 
 
    # define grading conditions
 
    conditions = [
        df["overall_score"] >=90,
 
        df["overall_score"] >=80,
 
        df["overall_score"] >=70,
 
        df["overall_score"] >=60,
 
        df["overall_score"] >=40
    ]
 
    # define grades
    grades = ["A+", "A", "B", "C", "D"]
 
    # generate grades based on
    df["grade"] = np.select(
        conditions,
        grades,
        default="F"
 
    )
 
    # define performance condition
 
    performance_conditions = [
        df["overall_score"] >= 90,
        df["overall_score"] >= 75,
        df["overall_score"] >= 60
    ]
 
    # define performance categories
 
    performance_values =[
        "Excellent",
 
        "Good",
 
        "Average"
    ]
 
    # generate performace categories
 
    df["performance"] = np.select(
        performance_conditions,
        performance_values,
        default="Needs Improvement"
    )
 
    # category trainee ranking
    df["rank"] = df["overall_score"].rank(
        ascending=False,
        method="dense"
    ).astype(int)
 
    # extract joining date
    df["joining_month"] = df["joining_date"].dt.month_name()
 
    df["email_domain"] = df["email"].str.split("@").str[1]
 
    df["deployment_status"] = np.where(
        (df["overall_score"] >= 80) &
        (df["attendance"] >=85) &
        (df["result"]  == "Pass"),
       
        "Ready for deployment",
 
        "Not Ready"
    )
 
    # sort trainee by overall score
    df = df.sort_values(
        by="overall_score",
        ascending=False
    )
 
    # reset df index
    df = df.reset_index(drop=True)
 
    # log transformation completion
 
    logger.info("Data Transformation completed")
 
    # return transformed df
 
    return df
 
 
 