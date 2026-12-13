import logging
import os

# create logs folder
os.makedirs("logs", exist_ok=True)

# configure logging
logging.basicConfig(
    filename="logs/app.logs",
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s",
    encoding="utf-8",
)

# create logger object
logger = logging.getLogger(__name__)

