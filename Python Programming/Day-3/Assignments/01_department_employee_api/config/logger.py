import logging
from pathlib import Path

log_folder = Path(__file__).resolve().parent.parent / "logs"
log_folder.mkdir(parents=True, exist_ok=True)

logger = logging.getLogger("application")
logger.setLevel(logging.INFO)
logger.propagate = False

if not logger.handlers:
    log_file = log_folder / "app.log"
    file_handler = logging.FileHandler(log_file, encoding="utf-8")
    file_handler.setFormatter(
        logging.Formatter("%(asctime)s %(levelname)s %(message)s")
    )
    logger.addHandler(file_handler)
