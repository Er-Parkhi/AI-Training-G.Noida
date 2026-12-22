import pandas as pd
from config.logger import logger
# Funtion to save transformed data
def save_data(df):
    # Save dataframe into CSV file
    df.to_csv("data/cleaned_trainees.csv", index=False)
    # Log successful file creation
    logger.info("Cleaned CSV file created")














