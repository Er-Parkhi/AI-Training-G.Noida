import pandas as pd
from config.settings import DATA_DIR
from config.logging_config import logger

def extract_data():
    logger.info("Cadbury ETL data extraction started")

    datasets = ["products.csv", "retailers.csv", "sales.csv", "inventory.csv"]
    missing_files = [name for name in datasets if not (DATA_DIR / name).is_file()]
    if missing_files:
        missing_paths = ", ".join(str(DATA_DIR / name) for name in missing_files)
        message = f"Required source files are missing: {missing_paths}"
        logger.error("Data extraction failed: %s", message)
        raise FileNotFoundError(message)

    try:
        #read all columns as strings initially
        products = pd.read_csv(DATA_DIR / "products.csv", dtype="string")
        retailers = pd.read_csv(DATA_DIR / "retailers.csv", dtype="string")
        sales = pd.read_csv(DATA_DIR / "sales.csv", dtype="string")
        inventory = pd.read_csv(DATA_DIR / "inventory.csv", dtype="string")
    except Exception:
        logger.exception("Data extraction failed")
        raise

    logger.info("Products extracted: %s", len(products))
    logger.info("Retailers extracted: %s", len(retailers))
    logger.info("Sales extracted: %s", len(sales))
    logger.info("Inventory extracted: %s", len(inventory))
    logger.info("Data extraction completed")

    return products, retailers, sales, inventory