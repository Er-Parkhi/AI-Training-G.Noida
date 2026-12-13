import os
from dotenv import load_dotenv

# load environment variables
load_dotenv()

# Database configuration
DB_HOST = os.getenv("DB_HOST","localhost")
DB_PORT = int(os.getenv("DB_PORT","3306"))
DB_USER = os.getenv("DB_USER","root")
DB_PASSWORD = os.getenv("DB_PASSWORD")
DB_NAME = os.getenv("DB_NAME")

# Application configuration
APP_NAME = os.getenv("APP_NAME","Employee Department Management API")

LOG_LEVEL = os.getenv("LOG_LEVEL","INFO")