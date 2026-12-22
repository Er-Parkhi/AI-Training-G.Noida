import pandas as pd
from config.logger import get_logger

logger = get_logger()

def extract_data(file_path):
    """Read the raw CSV and show a simple data overview."""
    data = pd.read_csv(file_path, dtype=str)
    print("\nFirst five records:\n", data.head())
    print("\nLast five records:\n", data.tail())
    print("\nRows and columns:", data.shape)
    print("\nColumn names:", data.columns.tolist())
    print("\nData types:\n", data.dtypes)
    print("\nMissing values:\n", data.isna().sum())
    print("\nExact duplicate rows:", data.duplicated().sum())
    print("\nNumeric summary:\n", data.describe(include="all"))
    logger.info("Extracted %s records", len(data))
    return data
