import pandas as pd
from config.logger import logger
from config.database import engine
 
def load_data(df):
 
    df.to_sql(
        name = "trainee_performance",
        con=engine,
        # Replace existing table during practice
        if_exists="replace",
        index=False,
        # Insert records in batches
        chunksize=100
    )
 
    # Log successfully loaded records
    logger.info("Successfully Loaded")
 