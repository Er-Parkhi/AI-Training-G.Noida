import pandas as pd
from config.logger import logger
# data exploration and profiling
# Function to understand raw data
def explore_data(df):
    # display first five records
    print("/nFirst Five Records:")
    print(df.head())
    
    # Display last five records
    print("/nLast Five Records:")
    print(df.tail())
    
    # Display Shape
    print("Dataset Shape:")
    print(df.shape)
    
    
    # Display datatypes
    print("/nData Types:")
    print(df.dtypes)
    
    # Display complete dataset information
    print("/nDataset Information:")
    df.info()
    
    # Display statistical information
    print("/nStatistical Summary:")
    print(df.describe())
    
    # Count missing values
    print("/nMissing Values:")
    print(df.isna().sum())
    
    # duplicated Records
    print("/nDuplicate Records:")
    print(df.duplicated().sum())
    
    # Display unique batch names
    print("/nUnique Batches:")
    print(df["batch"].sum())
    
    # Count unique trainees
    print("/nUnique Trainees:")
    print(df["batch"].sum())
        
    # Count trainees from each city
    print("/nCity-wise Count:")
    print(df["batch"].sum())
       
logger.info("Data exploration completed")
    
    
    
