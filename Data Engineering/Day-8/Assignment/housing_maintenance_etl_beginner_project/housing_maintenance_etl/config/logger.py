import logging
from pathlib import Path

LOG_FILE = Path(__file__).resolve().parents[1] / "logs" / "etl.log"
LOG_FILE.parent.mkdir(parents=True, exist_ok=True)

logging.basicConfig(
    filename=str(LOG_FILE),
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)


def get_logger(name=__name__):
    return logging.getLogger(name)


logger = get_logger()

