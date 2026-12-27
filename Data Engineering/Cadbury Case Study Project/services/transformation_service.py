import pandas as pd
import numpy as np

from config.logging_config import logger


def transform_products(df):
    logger.info("Transforming product dataset")
    df = df.copy()
    df["profit_per_unit"] = df["selling_price"] - df["cost_price"]
    df["profit_margin_percentage"] = (
        df["profit_per_unit"] / df["selling_price"] * 100
    )
    return df

def transform_retailers(df):
    logger.info("Transforming retailer dataset")
    df = df.copy()
    df["registration_year"] = df["registration_date"].dt.year
    df["registration_month"] = df["registration_date"].dt.month
    return df

def transform_sales(df):
    logger.info("Transforming sales dataset")
    df = df.copy()
    df["sales_year"] = df["sales_date"].dt.year
    df["sales_month"] = df["sales_date"].dt.month
    df["sales_quarter"] = df["sales_date"].dt.quarter
    df["gross_amount"] = df["quantity"] * df["unit_price"]
    df["discount_amount"] = df["gross_amount"] * df["discount_percentage"] / 100
    df["net_amount"] = df["gross_amount"] - df["discount_amount"]
    return df


def transform_inventory(df, products):
    logger.info("Transforming inventory dataset")
    df = df.copy()
    product_costs = products[["product_id", "product_name", "category", "cost_price"]]
    df = df.merge(product_costs, on="product_id", how="left", validate="many_to_one")
    df["available_stock"] = df["opening_stock"] + df["received_stock"]
    df["closing_stock"] = (
        df["available_stock"] - df["dispatched_stock"] - df["damaged_stock"]
    )
    df["inventory_value"] = df["closing_stock"] * df["cost_price"]
    df["stock_status"] = np.where(
        df["closing_stock"] <= 0,
        "Out of Stock",
        np.where(df["closing_stock"] <= df["reorder_level"], "Low Stock", "Available")
    )
    return df


def merge_datasets(products, retailers, sales, inventory):
    logger.info("Merging all datasets")

    consolidated_sales = pd.merge(
        sales,
        products[["product_id", "product_name", "category", "cost_price"]],
        on="product_id",
        how="inner"
    )
    consolidated_sales = pd.merge(
        consolidated_sales,
        retailers[
            ["retailer_id", "retailer_name", "city", "state", "region"]
        ],
        on="retailer_id",
        how="inner",
        validate="many_to_one"
    )
    consolidated_sales["total_cost"] = (
        consolidated_sales["quantity"] * consolidated_sales["cost_price"]
    )
    consolidated_sales["profit"] = (
        consolidated_sales["net_amount"] - consolidated_sales["total_cost"]
    )
    consolidated_sales["profit_margin"] = np.where(
        consolidated_sales["net_amount"].ne(0),
        consolidated_sales["profit"] / consolidated_sales["net_amount"] * 100,
        0
    )
    consolidated_sales = consolidated_sales.sort_values(
        by=["sales_date", "net_amount"],
        ascending=[False, False]
    ).reset_index(drop=True)

    consolidated_inventory = inventory[
        [
            "inventory_id", "product_id", "product_name", "category",
            "warehouse_name", "warehouse_city", "opening_stock",
            "received_stock", "dispatched_stock", "damaged_stock",
            "closing_stock", "reorder_level", "inventory_value", "stock_status"
        ]
    ].copy()

    logger.info("Consolidated sales generated: %s", len(consolidated_sales))
    logger.info("Consolidated inventory generated: %s", len(consolidated_inventory))
    return consolidated_sales, consolidated_inventory
