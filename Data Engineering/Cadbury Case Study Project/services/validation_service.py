from uuid import uuid4

import pandas as pd
import numpy as np
from config.logging_config import logger


def add_rejection_reason(df, condition, reason):
    condition = condition.fillna(False)
    df.loc[condition, "rejection_reason"] += reason + ";"


def separate_records(df, source_file, record_id_column, batch_id):
    valid_records = df[df["rejection_reason"] == ""].copy()
    rejected_records = df[df["rejection_reason"] != ""].copy()
    source_columns = [
        column for column in rejected_records.columns
        if column.startswith("source_")
    ]
    rejected_records["source_file"] = source_file
    rejected_records["source_row_number"] = rejected_records.index + 2
    rejected_records["record_id"] = rejected_records[record_id_column]
    rejected_records["rejected_at"] = pd.Timestamp.now(tz="UTC")
    rejected_records["batch_id"] = batch_id
    valid_records = valid_records.drop(
        columns=["rejection_reason"] + source_columns
    )
    return valid_records, rejected_records


def reject_duplicates(df, columns, reason):
    valid_rows = df[df["rejection_reason"] == ""]
    duplicate_indexes = valid_rows[
        valid_rows.duplicated(subset=columns, keep="first")
    ].index
    df.loc[duplicate_indexes, "rejection_reason"] += reason + ";"


def validate_products(df, batch_id=None):
    logger.info("Validating products")
    batch_id = batch_id or uuid4().hex
    df = df.copy()
    df["rejection_reason"] = ""

    valid_id = df["product_id"].str.fullmatch(r"P\d{3}", na=False)
    add_rejection_reason(df, ~valid_id, "Invalid product ID")
    add_rejection_reason(df, df["product_name"].isna(), "Missing product name")
    add_rejection_reason(df, df["category"].isna(), "Missing category")
    add_rejection_reason(
        df,
        df["manufacturing_location"].isna(),
        "Missing manufacturing location"
    )

    valid_weight = (
        df["weight_grams"].notna()
        & np.isfinite(df["weight_grams"])
        & df["weight_grams"].gt(0)
        & df["weight_grams"].mod(1).eq(0)
    )
    add_rejection_reason(df, ~valid_weight, "Invalid weight")

    valid_cost = (
        df["cost_price"].notna()
        & np.isfinite(df["cost_price"])
        & df["cost_price"].gt(0)
    )
    add_rejection_reason(df, ~valid_cost, "Invalid cost price")

    valid_selling_price = (
        df["selling_price"].notna()
        & np.isfinite(df["selling_price"])
        & df["selling_price"].gt(0)
    )
    add_rejection_reason(df, ~valid_selling_price, "Invalid selling price")
    valid_status = df["status"].isin(["Active", "Inactive"])
    add_rejection_reason(df, ~valid_status, "Invalid status")

    invalid_margin = (
        df["cost_price"].notna()
        & df["selling_price"].notna()
        & df["selling_price"].lt(df["cost_price"])
    )
    add_rejection_reason(df, invalid_margin, "Selling price below cost price")
    reject_duplicates(df, ["product_id"], "Duplicate product ID")

    return separate_records(df, "products.csv", "product_id", batch_id)


def validate_retailers(df, batch_id=None):
    logger.info("Validating retailers")
    batch_id = batch_id or uuid4().hex
    df = df.copy()
    df["rejection_reason"] = ""

    valid_id = df["retailer_id"].str.fullmatch(r"R\d{3}", na=False)
    add_rejection_reason(df, ~valid_id, "Invalid retailer ID")
    add_rejection_reason(df, df["retailer_name"].isna(), "Missing retailer name")
    add_rejection_reason(df, df["city"].isna(), "Missing city")
    add_rejection_reason(df, df["state"].isna(), "Missing state")

    valid_type = df["retailer_type"].isin(
        ["Retailer", "Supermarket", "Distributor"]
    )
    add_rejection_reason(df, ~valid_type, "Invalid retailer type")

    valid_region = df["region"].isin(["North", "South", "East", "West"])
    add_rejection_reason(df, ~valid_region, "Invalid region")
    add_rejection_reason(df, df["registration_date"].isna(), "Invalid registration date")

    valid_status = df["status"].isin(["Active", "Inactive"])
    add_rejection_reason(df, ~valid_status, "Invalid status")

    valid_contact = df["contact_number"].str.fullmatch(r"\d{10}", na=False)
    add_rejection_reason(df, ~valid_contact, "Invalid contact number")
    reject_duplicates(df, ["retailer_id"], "Duplicate retailer ID")

    return separate_records(df, "retailers.csv", "retailer_id", batch_id)


def validate_sales(df, products, retailers, batch_id=None):
    logger.info("Validating sales")
    batch_id = batch_id or uuid4().hex
    df = df.copy()
    df["rejection_reason"] = ""

    valid_id = df["sales_id"].notna() & df["sales_id"].ne("")
    add_rejection_reason(df, ~valid_id, "Missing sales ID")
    add_rejection_reason(df, df["sales_date"].isna(), "Invalid sales date")
    future_date = df["sales_date"].gt(pd.Timestamp.now().normalize())
    add_rejection_reason(df, future_date, "Sales date is in the future")

    valid_quantity = (
        df["quantity"].notna()
        & np.isfinite(df["quantity"])
        & df["quantity"].gt(0)
        & df["quantity"].mod(1).eq(0)
    )
    add_rejection_reason(df, ~valid_quantity, "Invalid quantity")

    valid_price = (
        df["unit_price"].notna()
        & np.isfinite(df["unit_price"])
        & df["unit_price"].gt(0)
    )
    add_rejection_reason(df, ~valid_price, "Invalid unit price")

    valid_discount = (
        df["discount_percentage"].notna()
        & np.isfinite(df["discount_percentage"])
        & df["discount_percentage"].ge(0)
        & df["discount_percentage"].le(100)
    )
    add_rejection_reason(df, ~valid_discount, "Invalid discount percentage")

    valid_payment_mode = df["payment_mode"].isin(["Cash", "UPI", "Card", "Credit"])
    add_rejection_reason(df, ~valid_payment_mode, "Invalid payment mode")

    valid_payment_status = df["payment_status"].isin(["Paid", "Pending"])
    add_rejection_reason(df, ~valid_payment_status, "Invalid payment status")

    valid_product = df["product_id"].isin(products["product_id"])
    add_rejection_reason(df, ~valid_product, "Product does not exist")

    valid_retailer = df["retailer_id"].isin(retailers["retailer_id"])
    add_rejection_reason(df, ~valid_retailer, "Retailer does not exist")
    reject_duplicates(df, ["sales_id"], "Duplicate sales ID")
    reject_duplicates(
        df,
        [
            "product_id",
            "retailer_id",
            "sales_date",
            "quantity",
            "unit_price",
            "discount_percentage"
        ],
        "Duplicate sales transaction"
    )

    return separate_records(df, "sales.csv", "sales_id", batch_id)


def validate_inventory(df, products, batch_id=None):
    logger.info("Validating inventory")
    batch_id = batch_id or uuid4().hex
    df = df.copy()
    df["rejection_reason"] = ""

    valid_id = df["inventory_id"].notna() & df["inventory_id"].ne("")
    add_rejection_reason(df, ~valid_id, "Missing inventory ID")
    add_rejection_reason(df, df["warehouse_name"].isna(), "Missing warehouse name")
    add_rejection_reason(df, df["warehouse_city"].isna(), "Missing warehouse city")
    add_rejection_reason(df, df["last_updated"].isna(), "Invalid inventory date")

    stock_columns = [
        "opening_stock",
        "received_stock",
        "dispatched_stock",
        "damaged_stock",
        "reorder_level"
    ]
    for column in stock_columns:
        valid_stock = (
            df[column].notna()
            & np.isfinite(df[column])
            & (df[column].gt(0) if column == "reorder_level" else df[column].ge(0))
            & df[column].mod(1).eq(0)
        )
        add_rejection_reason(df, ~valid_stock, f"Invalid {column}")

    available_stock = df["opening_stock"] + df["received_stock"]
    invalid_dispatch = (
        df["dispatched_stock"] + df["damaged_stock"]
    ).gt(available_stock)
    add_rejection_reason(
        df,
        invalid_dispatch,
        "Dispatched and damaged stock exceeds available stock"
    )

    valid_product = df["product_id"].isin(products["product_id"])
    add_rejection_reason(df, ~valid_product, "Product does not exist")
    reject_duplicates(df, ["inventory_id"], "Duplicate inventory ID")

    return separate_records(df, "inventory.csv", "inventory_id", batch_id)
