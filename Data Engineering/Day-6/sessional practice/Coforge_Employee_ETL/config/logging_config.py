import logging
from config.settings import LOG_DIR
 
#configure application loggings
 
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s",
    handlers=[
        logging.FileHandler(
            LOG_DIR/"etl.log",
            encoding="utf-8"
        ),
        logging.StreamHandler()
    ]
)
 
#create logger object
logger=logging.getLogger("EmployeeETL")
 