import pandas as pd
from config.logger import logger
 
def clean_data(df):
 
    df = df.copy()
 
    df = df.dropna(how = "all")
 
    df["request_id"] = df["request_id"].str.strip().str.upper()
 
    df["resident_name"] = df["resident_name"].str.strip().str.title()
    
    df["tower"] = df["tower"].str.strip().str.upper()
 
    df["email"]= df["email"].str.strip().str.lower()
 
    df["maintenance_category"]=df["maintenance_category"].fillna("Unknown").str.strip().str.title()
    
    df["priority"] = df["priority"].str.strip().str.upper()
    
    df["status"]= df["status"].str.strip().str.lower()
 
    df["batch"]=df["batch"].str.strip().str.upper()
 
    df["request_datetime"] = pd.to_datetime(
        df["request_datetime"],
        format="mixed",
        dayfirst=True,
        errors="coerce"
    )
    
    df["completion_datetime"] = pd.to_datetime(
        df["completion_datetime"],
        format="mixed",
        dayfirst=True,
        errors="coerce"
    )
 
    numeric_columns = [
        "flat_number",
        "mobile",
        "maintenance_cost",
        "paid_amount",
        "resident_rating"
    ]
 
    for column in numeric_columns:
 
        df[column] = pd.to_datetime(
            df[column],
            errors="coerce"
        )
 
    duplicate_count = df.duplicated().sum()
 
    df = df.drop_duplicates()
 
    df = df.reset_index(drop=True)
 
    logger.info(f"Removed {duplicate_count} duplicates")
 
    logger.info("Data Cleaning Completed")
 
    return df
