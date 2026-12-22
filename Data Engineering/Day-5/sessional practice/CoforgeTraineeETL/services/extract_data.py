import pandas as pd
from config.logger import logger
# Extract data from CSV
# Function to extract raw data
def extract_data(file_path):
    
    # Read CSV file into the DataFrame
    df = pd.read_csv(file_path)
    
    # Log total extracted records
    logger.info(f"Extracted {len(df)} records")
    
    # Return the DataFrame
    return df

