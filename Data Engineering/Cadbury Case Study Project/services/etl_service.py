from datetime import datetime, timezone
from time import perf_counter
from uuid import uuid4

import pandas as pd

from config.logging_config import logger
from schemas.etl_schema import DatasetSummary, ETLResponse
from services.analytics_service import (
    generate_analytics,
    generate_pandas_assignments,
)
from services.cleaning_service import (
    clean_inventory,
    clean_products,
    clean_retailers,
    clean_sales,
)
from services.exploration_service import build_exploration_report
from services.extract_service import extract_data
from services.load_service import (
    load_into_database,
    save_cleaned_data,
    save_execution_summary,
    save_exploration_report,
    save_pandas_analytics,
    save_rejected_data,
    save_reports,
    save_summary,
)
from services.transformation_service import (
    merge_datasets,
    transform_inventory,
    transform_products,
    transform_retailers,
    transform_sales,
)
from services.validation_service import (
    validate_inventory,
    validate_products,
    validate_retailers,
    validate_sales,
)
from services.visualization_service import generate_charts


def run_etl() -> ETLResponse:
    started_clock = perf_counter()
    started_at = datetime.now(timezone.utc)
    batch_id = uuid4().hex
    logger.info("Cadbury ETL pipeline started; batch_id=%s", batch_id)

    try:
        products, retailers, sales, inventory = extract_data()
        datasets = {
            "products": products,
            "retailers": retailers,
            "sales": sales,
            "inventory": inventory,
        }

        exploration_report = build_exploration_report(datasets)
        save_exploration_report(exploration_report)
        logger.info("Data exploration completed")

        logger.info("Data cleaning started")
        cleaned_products = clean_products(products)
        cleaned_retailers = clean_retailers(retailers)
        cleaned_sales = clean_sales(sales)
        cleaned_inventory = clean_inventory(inventory)
        logger.info("Data cleaning completed")

        logger.info("Data validation started")
        validated_products, rejected_products = validate_products(
            cleaned_products,
            batch_id
        )
        validated_retailers, rejected_retailers = validate_retailers(
            cleaned_retailers,
            batch_id
        )
        validated_sales, rejected_sales = validate_sales(
            cleaned_sales,
            validated_products,
            validated_retailers,
            batch_id
        )
        validated_inventory, rejected_inventory = validate_inventory(
            cleaned_inventory,
            validated_products,
            batch_id
        )

        validated_datasets = {
            "products": validated_products,
            "retailers": validated_retailers,
            "sales": validated_sales,
            "inventory": validated_inventory,
        }
        rejected_datasets = {
            "products": rejected_products,
            "retailers": rejected_retailers,
            "sales": rejected_sales,
            "inventory": rejected_inventory,
        }
        extracted_counts = {
            name: len(dataframe) for name, dataframe in datasets.items()
        }
        rejected_counts = {
            name: len(dataframe) for name, dataframe in rejected_datasets.items()
        }
        for name, dataframe in validated_datasets.items():
            if len(dataframe) + rejected_counts[name] != extracted_counts[name]:
                raise ValueError(
                    f"{name} records do not reconcile to the extracted count"
                )
            logger.info(
                "%s validated: %s valid, %s rejected",
                name.title(),
                len(dataframe),
                rejected_counts[name]
            )
        logger.info("Data validation completed")

        logger.info("Data transformation started")
        transformed_products = transform_products(validated_products)
        transformed_retailers = transform_retailers(validated_retailers)
        transformed_sales = transform_sales(validated_sales)
        transformed_inventory = transform_inventory(
            validated_inventory,
            transformed_products
        )
        consolidated_sales, consolidated_inventory = merge_datasets(
            transformed_products,
            transformed_retailers,
            transformed_sales,
            transformed_inventory
        )
        logger.info("Data transformation completed")

        duration_seconds = perf_counter() - started_clock
        reports = generate_analytics(
            transformed_products,
            transformed_retailers,
            consolidated_sales,
            consolidated_inventory,
            extracted_counts,
            rejected_counts,
            batch_id,
            duration_seconds
        )
        pandas_assignments = generate_pandas_assignments(
            transformed_products,
            transformed_retailers,
            consolidated_sales,
            consolidated_inventory,
            rejected_datasets
        )
        generate_charts(reports, consolidated_sales, consolidated_inventory)

        save_cleaned_data(
            transformed_products,
            transformed_retailers,
            transformed_sales,
            transformed_inventory,
            consolidated_sales,
            consolidated_inventory,
        )
        save_rejected_data(
            rejected_products,
            rejected_retailers,
            rejected_sales,
            rejected_inventory,
        )
        total_valid = sum(len(dataframe) for dataframe in validated_datasets.values())
        total_rejected = sum(rejected_counts.values())
        total_extracted = sum(extracted_counts.values())
        if total_valid + total_rejected != total_extracted:
            raise ValueError("Overall extracted, valid, and rejected counts do not reconcile")

        summary = {
            "batch_id": batch_id,
            "started_at": started_at.replace(tzinfo=None),
            "completed_at": datetime.now(timezone.utc).replace(tzinfo=None),
            "total_extracted_records": total_extracted,
            "total_valid_records": total_valid,
            "total_rejected_records": total_rejected,
            "consolidated_sales_records": len(consolidated_sales),
            "consolidated_inventory_records": len(consolidated_inventory),
            "execution_time_seconds": round(duration_seconds, 3),
        }
        reports["etl_summary_report"] = pd.DataFrame([summary])
        save_reports(reports)
        save_pandas_analytics(pandas_assignments)
        save_summary(summary)

        loaded = load_into_database(
            transformed_products,
            transformed_retailers,
            transformed_sales,
            transformed_inventory,
            consolidated_sales,
            consolidated_inventory,
            rejected_datasets,
        )

        duration_seconds = perf_counter() - started_clock
        summary["completed_at"] = datetime.now(timezone.utc).replace(tzinfo=None)
        summary["execution_time_seconds"] = round(duration_seconds, 3)
        reports["etl_summary_report"] = pd.DataFrame([summary])
        save_reports(reports)
        save_summary(summary)
        save_execution_summary(summary)

        logger.info(
            "MySQL data loading completed; inserted valid records: %s",
            sum(loaded[name] for name in ("products", "retailers", "sales", "inventory"))
        )
        logger.info("Cadbury ETL pipeline completed successfully in %.2f seconds", duration_seconds)

        return ETLResponse(
            status="success",
            message="Cadbury ETL completed successfully.",
            products=DatasetSummary(
                extracted=extracted_counts["products"],
                cleaned=len(cleaned_products),
                rejected=rejected_counts["products"],
                loaded=loaded["products"],
            ),
            retailers=DatasetSummary(
                extracted=extracted_counts["retailers"],
                cleaned=len(cleaned_retailers),
                rejected=rejected_counts["retailers"],
                loaded=loaded["retailers"],
            ),
            sales=DatasetSummary(
                extracted=extracted_counts["sales"],
                cleaned=len(cleaned_sales),
                rejected=rejected_counts["sales"],
                loaded=loaded["sales"],
            ),
            inventory=DatasetSummary(
                extracted=extracted_counts["inventory"],
                cleaned=len(cleaned_inventory),
                rejected=rejected_counts["inventory"],
                loaded=loaded["inventory"],
            ),
            consolidated_records=len(consolidated_sales),
            analytics_report=len(reports),
        )
    except Exception:
        logger.exception("Cadbury ETL pipeline failed")
        raise
