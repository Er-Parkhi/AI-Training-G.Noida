import time
from pathlib import Path
import pandas as pd
from dotenv import load_dotenv

from services.extract_service import extract_data
from services.transform_service import transform_data
from services.load_service import load_data
from services.analytics_service import run_analytics
from config.logger import get_logger

BASE_DIR = Path(__file__).resolve().parent

def run_pipeline():
    start = time.time()
    output_dir = BASE_DIR / "output"
    output_dir.mkdir(parents=True, exist_ok=True)
    load_dotenv(BASE_DIR / ".env")
    logger = get_logger(__name__)
    logger.info("ETL pipeline started")

    try:
        raw_data = extract_data(BASE_DIR / "data" / "housing_maintenance_raw.csv")
        cleaned_data, rejected_data, summary = transform_data(raw_data)

        cleaned_data.to_csv(output_dir / "cleaned_maintenance.csv", index=False)
        rejected_data.to_csv(output_dir / "rejected_records.csv", index=False)

        inserted_count = load_data(cleaned_data)
        summary["database_records_inserted"] = inserted_count
        summary["etl_execution_seconds"] = round(time.time() - start, 2)
        summary["data_quality_percentage"] = round(
            (summary["valid_records"] / summary["records_after_duplicate_removal"] * 100)
            if summary["records_after_duplicate_removal"] else 0, 2
        )
        pd.DataFrame([summary]).to_csv(output_dir / "etl_summary.csv", index=False)

        if not cleaned_data.empty:
            run_analytics(cleaned_data)

        logger.info("ETL pipeline completed in %s seconds", summary["etl_execution_seconds"])
        return summary
    except Exception as error:
        logger.exception("ETL pipeline failed: %s", error)
        raise


def main():
    summary = run_pipeline()
    print("\nETL completed successfully.")
    print("Valid records:", summary["valid_records"])
    print("Rejected records:", summary["rejected_records"])
    print("Database records inserted:", summary["database_records_inserted"])
    print("Check the output and logs folders.")

if __name__ == "__main__":
    main()
