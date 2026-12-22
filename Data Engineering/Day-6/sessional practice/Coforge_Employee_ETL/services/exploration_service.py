import pandas as pd
from config.logging_config import logger
# data exploration and profiling
# Function to understand raw data
def explore_data(df, dataset_name):

    logger.info(f"Exploring dataset: {dataset_name}")
    print("\nDataset:", dataset_name)

    # display first five records
    print("\nFirst Five Records:")
    print(df.head())
    
    # Display last five records
    print("\nLast Five Records:")
    print(df.tail())
    
    # Display Shape
    print("Dataset Shape:")
    print(df.shape)
      
    # Display complete dataset information
    print("\nDataset Information:")
    df.info()
    
    # Display statistical information
    print("\nStatistical Summary:")
    print(df.describe())
     
    # Display datatypes
    print("\nData Types:")
    print(df.dtypes)
    
    # Count missing values
    print("\nMissing Values:")
    print(df.isna().sum())
    
    # duplicated Records
    print("/nDuplicate Records:")
    print(df[df.duplicated()])
    
    # Display unique values
    for column in df.columns:
       
        print(f"\nUnique values: {column}")
        print(df[column].unique())
        
    # Count unique values
    print("\nUnique value Count:")
    print(df.nunique())
       
    
