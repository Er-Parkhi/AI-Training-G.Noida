import pandas as pd
from config.logging_config import logger
def clean_spaces(df):
    df = df.copy()
    df.columns = [
        str(column).strip().lower().replace(" ", "_")
        for column in df.columns
    ]
    if df.columns.duplicated().any():
        raise ValueError("Dataset contains duplicate columns after standardization")

    source_columns = list(df.columns)
    for column in source_columns:
        df[f"source_{column}"] = df[column]

    # remove leading and trailing spaces
    for column in source_columns:
        df[column] = df[column].str.strip()

    # convert empty strings into missing values
    df[source_columns] = df[source_columns].replace("", pd.NA)
    return df

# clean product dataset
def clean_products(df):
    logger.info("Cleaning product dataset")
    df = clean_spaces(df)
    df["product_id"] = df["product_id"].str.upper()
    df["product_name"] = df["product_name"].str.strip().str.title()
    df["category"] = df["category"].str.strip().str.title()
    df["manufacturing_location"] = df["manufacturing_location"].str.strip().str.title()
    df["status"] = df["status"].str.strip().str.title()

    df["weight_grams"] = pd.to_numeric(df["weight_grams"], errors="coerce")
    df["cost_price"] = pd.to_numeric(df["cost_price"], errors="coerce")
    df["selling_price"] = pd.to_numeric(df["selling_price"], errors="coerce")

    df["weight_grams"] = df["weight_grams"].mask(df["weight_grams"] < 0, pd.NA)
    df["cost_price"] = df["cost_price"].mask(df["cost_price"] < 0, pd.NA)
    df["selling_price"] = df["selling_price"].mask(df["selling_price"] < 0, pd.NA)
    return df

def clean_retailers(df):
    logger.info("Cleaning retailer dataset")
    df = clean_spaces(df)
    df["retailer_id"] = df["retailer_id"].str.upper()
    df["retailer_name"] = df["retailer_name"].str.strip().str.title()
    df["retailer_type"] = df["retailer_type"].str.strip().str.title()
    df["city"] = df["city"].str.strip().str.title()
    df["state"] = df["state"].str.strip().str.title()
    df["region"] = df["region"].str.strip().str.title()
    df["status"] = df["status"].str.strip().str.title()
    df["contact_number"] = df["contact_number"].str.strip()
    df["registration_date"] = pd.to_datetime(
        df["registration_date"],
        format="mixed",
        dayfirst=True,
        errors="coerce"
    )
    return df

def clean_sales(df):
    logger.info("Cleaning sales dataset")
    df = clean_spaces(df)
    df["sales_id"] = df["sales_id"].str.upper()
    df["product_id"] = df["product_id"].str.upper()
    df["retailer_id"] = df["retailer_id"].str.upper()
    df["payment_mode"] = (
        df["payment_mode"].str.strip().str.lower().replace({
            "upi": "UPI",
            "cash": "Cash",
            "card": "Card",
            "credit": "Credit"
        })
    )
    df["payment_status"] = df["payment_status"].str.strip().str.title()
    df["sales_date"] = pd.to_datetime(
        df["sales_date"],
        format="mixed",
        dayfirst=True,
        errors="coerce"
    )
    for column in ["quantity", "unit_price", "discount_percentage"]:
        df[column] = pd.to_numeric(df[column], errors="coerce")
    df["quantity"] = df["quantity"].mask(df["quantity"] < 0, pd.NA)
    df["unit_price"] = df["unit_price"].mask(df["unit_price"] < 0, pd.NA)
    df["discount_percentage"] = df["discount_percentage"].mask(
        (df["discount_percentage"] < 0) |
        (df["discount_percentage"] > 100),
        pd.NA
    )
    return df

def clean_inventory(df):
    logger.info("Cleaning inventory dataset")
    df = clean_spaces(df)
    df["inventory_id"] = df["inventory_id"].str.upper()
    df["product_id"] = df["product_id"].str.upper()
    df["warehouse_name"] = df["warehouse_name"].str.strip().str.title()
    df["warehouse_city"] = df["warehouse_city"].str.strip().str.title()
    df["last_updated"] = pd.to_datetime(
        df["last_updated"],
        format="mixed",
        dayfirst=True,
        errors="coerce"
    )
    for column in [
        "opening_stock",
        "received_stock",
        "dispatched_stock",
        "damaged_stock",
        "reorder_level"
    ]:
        df[column] = pd.to_numeric(df[column], errors="coerce")
        df[column] = df[column].mask(df[column] < 0, pd.NA)
    return df
