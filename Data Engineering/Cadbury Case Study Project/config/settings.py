import os
from pathlib import Path
from dotenv import load_dotenv

#load evironment varialbels

load_dotenv()

#database configuration
DB_HOST = os.getenv("DB_HOST","localhost")
DB_PORT = int(os.getenv("DB_PORT","3306"))
DB_USER = os.getenv("DB_USER","root")
DB_PASSWORD = os.getenv("DB_PASSWORD")
DB_NAME = os.getenv("DB_NAME", "cadbury_data_engineering_db")

#get project root directory

BASE_DIR=Path(__file__).resolve().parent.parent

#define application folders

DATA_DIR = BASE_DIR/ "data"
OUTPUT_DIR = BASE_DIR/"output"
CLEANED_DIR = OUTPUT_DIR/"cleaned"
REJECTED_DIR = OUTPUT_DIR/"rejected"
REPORTS_DIR = OUTPUT_DIR/"reports"
CHARTS_DIR=REPORTS_DIR/"charts"
PANDAS_ANALYTICS_DIR=REPORTS_DIR/"pandas_analytics"
CONSOLIDATED_DIR=OUTPUT_DIR/"consolidated"
LOG_DIR = BASE_DIR/"logs"

#create folders automatically if not available
for folder in [  #here folder is variable name
    DATA_DIR,
    CLEANED_DIR,
    REJECTED_DIR,
    REPORTS_DIR,
    CHARTS_DIR,
    PANDAS_ANALYTICS_DIR,
    CONSOLIDATED_DIR,
    LOG_DIR
]:
    folder.mkdir(parents=True, exist_ok=True)
