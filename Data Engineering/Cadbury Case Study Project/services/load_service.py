import json
import sys
from pathlib import Path

import pandas as pd

if __package__ in (None, ""):
    sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from config.database import Base, engine
from config.database import create_database_if_not_exists
from config.logging_config import logger
from config.settings import (
    CLEANED_DIR,
    CONSOLIDATED_DIR,
    PANDAS_ANALYTICS_DIR,
    REJECTED_DIR,
    REPORTS_DIR,
)
from models.audit import EtlExecutionSummary
from models.consolidated import ConsolidatedInventory, ConsolidatedSale
from models.inventory import Inventory
from models.products import Product
from models.retailers import Retailer
from models.sales import Sale


def save_cleaned_data(
    products,
    retailers,
    sales,
    inventory,
    consolidated_sales,
    consolidated_inventory
):
    products.to_csv(CLEANED_DIR / "products_cleaned.csv", index=False)
    retailers.to_csv(CLEANED_DIR / "retailers_cleaned.csv", index=False)
    sales.to_csv(CLEANED_DIR / "sales_cleaned.csv", index=False)
    inventory.to_csv(CLEANED_DIR / "inventory_cleaned.csv", index=False)
    consolidated_sales.to_csv(
        CONSOLIDATED_DIR / "consolidated_sales.csv",
        index=False
    )
    consolidated_inventory.to_csv(
        CONSOLIDATED_DIR / "consolidated_inventory.csv",
        index=False
    )


def save_rejected_data(products, retailers, sales, inventory):
    products.to_csv(REJECTED_DIR / "products_rejected.csv", index=False)
    retailers.to_csv(REJECTED_DIR / "retailers_rejected.csv", index=False)
    sales.to_csv(REJECTED_DIR / "sales_rejected.csv", index=False)
    inventory.to_csv(REJECTED_DIR / "inventory_rejected.csv", index=False)
    rejected_records = pd.concat(
        [products, retailers, sales, inventory],
        ignore_index=True,
        sort=False
    )
    rejected_records.to_csv(
        REJECTED_DIR / "consolidated_rejected_records.csv",
        index=False
    )
    return rejected_records


def save_reports(reports):
    for report_name, dataframe in reports.items():
        dataframe.to_csv(
            REPORTS_DIR / f"{report_name}.csv",
            index=False
        )
    logger.info("Analytical reports generated")


def save_exploration_report(report):
    report.to_csv(REPORTS_DIR / "data_exploration_report.csv", index=False)
    logger.info("Data exploration report generated")


def save_pandas_analytics(assignments):
    for report_name, dataframe in assignments.items():
        dataframe.to_csv(
            PANDAS_ANALYTICS_DIR / f"{report_name}.csv",
            index=False
        )
    logger.info("Pandas analytics results generated")


def save_summary(summary):
    with open(REPORTS_DIR / "etl_summary.json", "w", encoding="utf-8") as file:
        json.dump(summary, file, indent=4, default=str)


def load_into_database(
    products,
    retailers,
    sales,
    inventory,
    consolidated_sales,
    consolidated_inventory,
    rejected_datasets
):
    logger.info("Loading data into MYSQL")
    logger.info("Checking MySQL database connection")
    create_database_if_not_exists()
    logger.info("MySQL database is available")
    Base.metadata.create_all(
        bind=engine,
        tables=[
            Product.__table__,
            Retailer.__table__,
            Sale.__table__,
            Inventory.__table__,
            ConsolidatedSale.__table__,
            ConsolidatedInventory.__table__,
            EtlExecutionSummary.__table__,
        ],
    )

    product_columns = [
        "product_id", "product_name", "category", "weight_grams",
        "cost_price", "selling_price", "manufacturing_location", "status"
    ]
    retailer_columns = [
        "retailer_id", "retailer_name", "retailer_type", "city", "state",
        "region", "contact_number", "registration_date", "status"
    ]
    sales_columns = [
        "sales_id", "product_id", "retailer_id", "sales_date", "quantity",
        "unit_price", "discount_percentage", "payment_mode", "payment_status"
    ]
    inventory_columns = [
        "inventory_id", "product_id", "warehouse_name", "warehouse_city",
        "opening_stock", "received_stock", "dispatched_stock",
        "damaged_stock", "reorder_level", "last_updated"
    ]
    consolidated_sales_columns = [
        "sales_id", "product_id", "product_name", "category", "retailer_id",
        "retailer_name", "city", "state", "region", "sales_date", "quantity",
        "unit_price", "cost_price", "gross_amount", "discount_amount",
        "net_amount", "total_cost", "profit", "profit_margin", "payment_status"
    ]
    consolidated_inventory_columns = [
        "inventory_id", "product_id", "product_name", "category",
        "warehouse_name", "warehouse_city", "opening_stock", "received_stock",
        "dispatched_stock", "damaged_stock", "closing_stock", "reorder_level",
        "inventory_value", "stock_status"
    ]

    product_data = products[product_columns].copy()
    retailer_data = retailers[retailer_columns].copy()
    sales_data = sales[sales_columns].copy()
    inventory_data = inventory[inventory_columns].copy()
    consolidated_sales_data = consolidated_sales[
        consolidated_sales_columns
    ].copy()
    consolidated_inventory_data = consolidated_inventory[
        consolidated_inventory_columns
    ].copy()

    retailer_data["registration_date"] = retailer_data["registration_date"].dt.date
    sales_data["sales_date"] = sales_data["sales_date"].dt.date
    inventory_data["last_updated"] = inventory_data["last_updated"].dt.date
    consolidated_sales_data["sales_date"] = (
        consolidated_sales_data["sales_date"].dt.date
    )

    rejected_tables = {
        "rejected_products": rejected_datasets["products"],
        "rejected_retailers": rejected_datasets["retailers"],
        "rejected_sales": rejected_datasets["sales"],
        "rejected_inventory": rejected_datasets["inventory"],
    }

    with engine.begin() as connection:
        for table_name in [
            "consolidated_sales",
            "consolidated_inventory",
            "sales",
            "inventory",
            "retailers",
            "products",
        ]:
            connection.exec_driver_sql(f"DELETE FROM {table_name}")

        product_data.to_sql(name="products", con=connection, if_exists="append", index=False)
        retailer_data.to_sql(name="retailers", con=connection, if_exists="append", index=False)
        sales_data.to_sql(name="sales", con=connection, if_exists="append", index=False)
        inventory_data.to_sql(name="inventory", con=connection, if_exists="append", index=False)
        consolidated_sales_data.to_sql(
            name="consolidated_sales",
            con=connection,
            if_exists="append",
            index=False
        )
        consolidated_inventory_data.to_sql(
            name="consolidated_inventory",
            con=connection,
            if_exists="append",
            index=False
        )

        for table_name, dataframe in rejected_tables.items():
            dataframe.to_sql(
                name=table_name,
                con=connection,
                if_exists="replace",
                index=False
            )
        rejected_records = pd.concat(
            list(rejected_tables.values()),
            ignore_index=True,
            sort=False
        )
        rejected_records.to_sql(
            name="consolidated_rejected_records",
            con=connection,
            if_exists="replace",
            index=False
        )
    logger.info("Database loading completed.")
    return {
        "products": len(product_data),
        "retailers": len(retailer_data),
        "sales": len(sales_data),
        "inventory": len(inventory_data),
        "consolidated_sales": len(consolidated_sales_data),
        "consolidated_inventory": len(consolidated_inventory_data),
    }


def save_execution_summary(summary):
    with engine.begin() as connection:
        pd.DataFrame([summary]).to_sql(
            name="etl_execution_summary",
            con=connection,
            if_exists="append",
            index=False
        )
