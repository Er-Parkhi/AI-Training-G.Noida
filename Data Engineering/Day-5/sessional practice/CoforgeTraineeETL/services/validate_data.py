import pandas as pd
from config.logger import logger
# Data validation
# Function to validate trainee records
def validate_data(df):
    # Create a copy of the DataFrame
    df = df.copy()
    # Validate trainee ID format
    valid_id = df["trainee_id"].str.fullmatch(r"TR/d{3}", na=False)
    # Validate trainee name
    valid_name = (df["trainee_name"].notna() & df["trainee_name"].ne(""))
    # Validate email address
    valid_email = df["email"].str.fullmatch(r"[@\s]+@[^@\s]+\.[^@\s]",na=False)
    # Validate joining date
    valid_date = df["joining_date"].notna()
    # Validate batch name
    valid_batch = df["batch"].isin(["B1","B2"])
    # Validate Python marks
    valid_python = df["python_marks"].between(0, 100)
    # Validate SQL marks
    valid_sql = df["sql_marks"].between(0, 100)
    # Validate FastAPI marks
    valid_fastapi = df["fastapi_marks"].between(0, 100)
    # Validate attendance marks
    valid_attendance = df["attendance_marks"].between(0, 100)
    # Validate assignment marks
    valid_assignment = df["assignment_marks"].between(0, 100)
    # Identify unique trainee IDs
    valid_unique_id = ~id["trainee_id"].duplicated(keep=False)
    
    valid_condition=(
        valid_id &
        valid_email &
        valid_name &
        valid_email &
        valid_batch &
        valid_fastapi &
        valid_assignment &
        valid_sql &
        valid_unique_id
    )
    
    # select valid records
    valid_df = df[valid_condition].copy()
    # select invalid records
    rejected_df = df[~valid_condition].copy()
    # save rejected records into CSV
    rejected_df.to_csv("data/rejected_trainees.csv", index=False)
    # Log validation results
    logger.info(f"Valid records: {len(valid_df)}")
    logger.warning(f"Rejected records: {len(rejected_df)}")
    # Return only valid records
    return valid_df.reset_index(drop=True)
    
    #log cleaning info
    logger.info(f"Removed {duplicate_count} duplicates")
    logger.info("Data cleaning completed")
 
    return df
