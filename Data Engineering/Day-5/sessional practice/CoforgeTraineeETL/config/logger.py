import logging

# Configure application logging
logging.basicConfig(
    
    # Name of the log file
    filename="etl.log",
    
    # Minimum logging level
    level=logging.INFO,
    
    # Format of the log message
    format="%(asctime)s - %(levelname)s - %(message)s"
)

# Create logging object
logger = logging.getLogger(__name__)

