import pandas as pd

from config.logging_config import logger


def generate_analytics(
    products,
    retailers,
    consolidated_sales,
    consolidated_inventory,
    extracted_counts,
    rejected_counts,
    batch_id,
    duration_seconds
):
    logger.info("Generating business reports")
    reports = {}

    product_sales = (
        consolidated_sales.groupby(
            ["product_id", "product_name", "category"],
            as_index=False
        )
        .agg(
            transaction_count=("sales_id", "nunique"),
            quantity_sold=("quantity", "sum"),
            gross_revenue=("gross_amount", "sum"),
            discount_amount=("discount_amount", "sum"),
            net_revenue=("net_amount", "sum"),
            profit=("profit", "sum")
        )
    )
    reports["product_sales_report"] = product_sales.sort_values(
        "net_revenue", ascending=False
    ).reset_index(drop=True)

    reports["category_sales_report"] = (
        consolidated_sales.groupby("category", as_index=False)
        .agg(
            transaction_count=("sales_id", "nunique"),
            quantity_sold=("quantity", "sum"),
            gross_revenue=("gross_amount", "sum"),
            net_revenue=("net_amount", "sum"),
            profit=("profit", "sum")
        )
        .sort_values("net_revenue", ascending=False)
        .reset_index(drop=True)
    )

    reports["city_sales_report"] = (
        consolidated_sales.groupby("city", as_index=False)
        .agg(
            transaction_count=("sales_id", "nunique"),
            quantity_sold=("quantity", "sum"),
            net_revenue=("net_amount", "sum"),
            profit=("profit", "sum")
        )
        .sort_values("net_revenue", ascending=False)
        .reset_index(drop=True)
    )

    reports["region_sales_report"] = (
        consolidated_sales.groupby("region", as_index=False)
        .agg(
            quantity_sold=("quantity", "sum"),
            gross_revenue=("gross_amount", "sum"),
            net_revenue=("net_amount", "sum"),
            profit=("profit", "sum")
        )
        .sort_values("net_revenue", ascending=False)
        .reset_index(drop=True)
    )

    retailer_performance = (
        consolidated_sales.groupby(
            ["retailer_id", "retailer_name", "city"],
            as_index=False
        )
        .agg(
            transaction_count=("sales_id", "nunique"),
            quantity_sold=("quantity", "sum"),
            net_revenue=("net_amount", "sum"),
            profit=("profit", "sum")
        )
        .sort_values("net_revenue", ascending=False)
        .reset_index(drop=True)
    )
    reports["retailer_performance_report"] = retailer_performance.merge(
        retailers[["retailer_id", "retailer_type"]].drop_duplicates(),
        on="retailer_id",
        how="left",
        validate="one_to_one"
    )

    reports["monthly_sales_report"] = (
        consolidated_sales.groupby(
            ["sales_year", "sales_month", "sales_quarter"],
            as_index=False
        )
        .agg(
            transaction_count=("sales_id", "nunique"),
            quantity_sold=("quantity", "sum"),
            gross_revenue=("gross_amount", "sum"),
            discount_amount=("discount_amount", "sum"),
            net_revenue=("net_amount", "sum"),
            profit=("profit", "sum")
        )
        .sort_values(["sales_year", "sales_month"])
        .reset_index(drop=True)
    )

    profitability = product_sales[
        ["product_id", "product_name", "category", "net_revenue", "profit"]
    ].copy()
    profitability["profit_margin"] = (
        profitability["profit"] / profitability["net_revenue"]
    ).where(profitability["net_revenue"].ne(0), 0) * 100
    reports["profitability_report"] = profitability.sort_values(
        "profit", ascending=False
    ).reset_index(drop=True)

    reports["pending_payments_report"] = consolidated_sales[
        consolidated_sales["payment_status"].eq("Pending")
    ][
        [
            "sales_id", "retailer_id", "retailer_name", "sales_date",
            "net_amount", "payment_status"
        ]
    ].sort_values("net_amount", ascending=False).reset_index(drop=True)

    reports["inventory_status_report"] = consolidated_inventory.copy()

    reports["low_stock_report"] = consolidated_inventory[
        consolidated_inventory["stock_status"].isin(["Low Stock", "Out of Stock"])
    ].sort_values(["stock_status", "closing_stock"]).reset_index(drop=True)

    quality_rows = []
    for dataset_name, extracted in extracted_counts.items():
        rejected = rejected_counts[dataset_name]
        valid = extracted - rejected
        quality_rows.append({
            "dataset_name": dataset_name,
            "extracted_records": extracted,
            "valid_records": valid,
            "rejected_records": rejected,
            "rejection_percentage": rejected / extracted * 100 if extracted else 0
        })
    reports["data_quality_report"] = pd.DataFrame(quality_rows)

    reports["etl_summary_report"] = pd.DataFrame([{
        "batch_id": batch_id,
        "total_extracted_records": sum(extracted_counts.values()),
        "total_valid_records": sum(
            extracted_counts[name] - rejected_counts[name]
            for name in extracted_counts
        ),
        "total_rejected_records": sum(rejected_counts.values()),
        "consolidated_sales_records": len(consolidated_sales),
        "consolidated_inventory_records": len(consolidated_inventory),
        "execution_time_seconds": round(duration_seconds, 3)
    }])

    logger.info("Generated %s business reports", len(reports))
    return reports


def generate_pandas_assignments(
    products,
    retailers,
    consolidated_sales,
    consolidated_inventory,
    rejected_datasets
):
    logger.info("Running Pandas business analytics assignments")
    assignments = {}

    assignments["01_total_transactions"] = pd.DataFrame([{
        "total_transactions": consolidated_sales["sales_id"].nunique()
    }])
    assignments["02_total_quantity_sold"] = pd.DataFrame([{
        "total_quantity_sold": consolidated_sales["quantity"].sum()
    }])
    assignments["03_total_gross_revenue"] = pd.DataFrame([{
        "total_gross_revenue": consolidated_sales["gross_amount"].sum()
    }])
    assignments["04_total_net_revenue"] = pd.DataFrame([{
        "total_net_revenue": consolidated_sales["net_amount"].sum()
    }])
    assignments["05_total_discount"] = pd.DataFrame([{
        "total_discount": consolidated_sales["discount_amount"].sum()
    }])
    assignments["06_total_profit"] = pd.DataFrame([{
        "total_profit": consolidated_sales["profit"].sum()
    }])
    assignments["07_average_transaction_value"] = pd.DataFrame([{
        "average_transaction_value": consolidated_sales["net_amount"].mean()
    }])

    product_revenue = (
        consolidated_sales.groupby(
            ["product_id", "product_name"], as_index=False
        )["net_amount"].sum()
    )
    assignments["08_top_5_products_by_revenue"] = (
        product_revenue.nlargest(5, "net_amount").reset_index(drop=True)
    )
    assignments["09_bottom_5_products_by_revenue"] = (
        product_revenue.nsmallest(5, "net_amount").reset_index(drop=True)
    )
    assignments["10_category_wise_sales"] = (
        consolidated_sales.groupby("category", as_index=False)
        .agg(
            quantity_sold=("quantity", "sum"),
            net_revenue=("net_amount", "sum")
        )
    )
    assignments["11_product_wise_profit"] = (
        consolidated_sales.groupby(
            ["product_id", "product_name"], as_index=False
        )["profit"].sum()
        .sort_values("profit", ascending=False)
    )
    assignments["12_city_wise_revenue"] = (
        consolidated_sales.groupby("city", as_index=False)
        ["net_amount"].sum()
        .sort_values("net_amount", ascending=False)
    )
    assignments["13_state_wise_revenue"] = (
        consolidated_sales.groupby("state", as_index=False)
        ["net_amount"].sum()
        .sort_values("net_amount", ascending=False)
    )
    assignments["14_region_wise_revenue_and_profit"] = (
        consolidated_sales.groupby("region", as_index=False)
        .agg(
            net_revenue=("net_amount", "sum"),
            profit=("profit", "sum")
        )
        .sort_values("net_revenue", ascending=False)
    )
    assignments["15_top_5_retailers"] = (
        consolidated_sales.groupby(
            ["retailer_id", "retailer_name"], as_index=False
        )["net_amount"].sum()
        .nlargest(5, "net_amount")
        .reset_index(drop=True)
    )
    assignments["16_monthly_sales_revenue"] = (
        consolidated_sales.groupby(
            ["sales_year", "sales_month"], as_index=False
        )["net_amount"].sum()
        .sort_values(["sales_year", "sales_month"])
    )
    assignments["17_quarterly_sales_revenue"] = (
        consolidated_sales.groupby(
            ["sales_year", "sales_quarter"], as_index=False
        )["net_amount"].sum()
        .sort_values(["sales_year", "sales_quarter"])
    )
    assignments["18_payment_mode_transaction_counts"] = (
        consolidated_sales.groupby("payment_mode", as_index=False)
        ["sales_id"].nunique()
        .rename(columns={"sales_id": "transaction_count"})
    )

    pending = consolidated_sales[
        consolidated_sales["payment_status"].eq("Pending")
    ]
    assignments["19_pending_payment_amount"] = pd.DataFrame([{
        "pending_payment_amount": pending["net_amount"].sum()
    }])

    product_sales = consolidated_sales.groupby("product_id")["sales_id"].nunique()
    products_with_sales = products.set_index("product_id").join(
        product_sales.rename("transaction_count"),
        how="left"
    )
    assignments["20_products_with_zero_sales"] = (
        products_with_sales[
            products_with_sales["transaction_count"].isna()
        ].reset_index()
    )

    retailers_with_sales = consolidated_sales.groupby("retailer_id")[
        "sales_id"
    ].nunique()
    retailer_transactions = retailers.set_index("retailer_id").join(
        retailers_with_sales.rename("transaction_count"),
        how="left"
    )
    assignments["21_retailers_without_transactions"] = (
        retailer_transactions[
            retailer_transactions["transaction_count"].isna()
        ].reset_index()
    )
    assignments["22_low_stock_products"] = consolidated_inventory[
        consolidated_inventory["stock_status"].eq("Low Stock")
    ].reset_index(drop=True)
    assignments["23_out_of_stock_products"] = consolidated_inventory[
        consolidated_inventory["stock_status"].eq("Out of Stock")
    ].reset_index(drop=True)
    assignments["24_warehouse_inventory_value"] = (
        consolidated_inventory.groupby("warehouse_name", as_index=False)
        ["inventory_value"].sum()
        .sort_values("inventory_value", ascending=False)
    )

    rejected_records = pd.concat(
        list(rejected_datasets.values()),
        ignore_index=True,
        sort=False
    )
    extracted_counts = {
        "products": len(products) + len(rejected_datasets["products"]),
        "retailers": len(retailers) + len(rejected_datasets["retailers"]),
        "sales": (
            consolidated_sales["sales_id"].nunique()
            + len(rejected_datasets["sales"])
        ),
        "inventory": (
            consolidated_inventory["inventory_id"].nunique()
            + len(rejected_datasets["inventory"])
        ),
    }
    assignments["25_dataset_rejection_percentages"] = pd.DataFrame([
        {
            "dataset_name": name,
            "rejected_records": len(rejected),
            "extracted_records": extracted_counts[name],
            "rejection_percentage": (
                len(rejected) / extracted_counts[name] * 100
                if extracted_counts[name] else 0
            )
        }
        for name, rejected in rejected_datasets.items()
    ])
    assignments["26_product_inventory_outer_join"] = products[
        ["product_id", "product_name", "category"]
    ].merge(
        consolidated_inventory[
            ["product_id", "inventory_id", "warehouse_name", "stock_status"]
        ],
        on="product_id",
        how="outer",
        indicator=True
    )
    assignments["26_category_region_revenue_pivot"] = pd.pivot_table(
        consolidated_sales,
        values="net_amount",
        index="category",
        columns="region",
        aggfunc="sum",
        fill_value=0
    ).reset_index()

    logger.info(
        "Completed %s Pandas analytics outputs (%s rejected records combined)",
        len(assignments),
        len(rejected_records)
    )
    return assignments
