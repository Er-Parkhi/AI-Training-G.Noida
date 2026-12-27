import matplotlib.pyplot as plt

from config.logging_config import logger
from config.settings import CHARTS_DIR


def _save_chart(filename):
    plt.tight_layout()
    plt.savefig(CHARTS_DIR / filename, dpi=150)
    plt.close()


def generate_charts(reports, consolidated_sales, consolidated_inventory):
    logger.info("Generating business charts")

    top_products = reports["product_sales_report"].nlargest(5, "net_revenue")
    plt.figure(figsize=(9, 5))
    plt.bar(top_products["product_name"], top_products["net_revenue"])
    plt.title("Top 5 Products by Revenue")
    plt.xlabel("Product")
    plt.ylabel("Net Revenue")
    plt.xticks(rotation=30, ha="right")
    _save_chart("top_5_products.png")

    monthly = reports["monthly_sales_report"]
    plt.figure(figsize=(9, 5))
    plt.plot(
        range(len(monthly)),
        monthly["net_revenue"],
        marker="o"
    )
    plt.title("Monthly Sales Trend")
    plt.xlabel("Month")
    plt.ylabel("Net Revenue")
    month_labels = (
        monthly["sales_year"].astype(str)
        + "-"
        + monthly["sales_month"].astype(str).str.zfill(2)
    )
    plt.xticks(range(len(monthly)), month_labels, rotation=45, ha="right")
    _save_chart("monthly_sales_trend.png")

    region = reports["region_sales_report"]
    plt.figure(figsize=(8, 5))
    plt.pie(
        region["net_revenue"],
        labels=region["region"],
        autopct="%1.1f%%"
    )
    plt.title("Region-wise Revenue Distribution")
    _save_chart("region_sales_distribution.png")

    profitability = reports["profitability_report"].nlargest(10, "profit")
    plt.figure(figsize=(9, 5))
    plt.bar(profitability["product_name"], profitability["profit"])
    plt.title("Product-wise Profit")
    plt.xlabel("Product")
    plt.ylabel("Profit")
    plt.xticks(rotation=30, ha="right")
    _save_chart("product_profit.png")

    stock_status = (
        consolidated_inventory["stock_status"]
        .value_counts()
        .reindex(["Available", "Low Stock", "Out of Stock"], fill_value=0)
    )
    plt.figure(figsize=(8, 5))
    plt.bar(stock_status.index, stock_status.values)
    plt.title("Inventory Stock Status")
    plt.xlabel("Status")
    plt.ylabel("Inventory Records")
    _save_chart("inventory_stock_status.png")

    quality = reports["data_quality_report"]
    plt.figure(figsize=(9, 5))
    plt.bar(
        quality["dataset_name"],
        quality["valid_records"],
        label="Valid"
    )
    plt.bar(
        quality["dataset_name"],
        quality["rejected_records"],
        bottom=quality["valid_records"],
        label="Rejected"
    )
    plt.title("Valid vs Rejected Records")
    plt.xlabel("Dataset")
    plt.ylabel("Records")
    plt.legend()
    _save_chart("data_quality_analysis.png")

    category = reports["category_sales_report"]
    plt.figure(figsize=(9, 5))
    plt.bar(category["category"], category["net_revenue"])
    plt.title("Category-wise Revenue")
    plt.xlabel("Category")
    plt.ylabel("Net Revenue")
    plt.xticks(rotation=30, ha="right")
    _save_chart("category_revenue.png")

    top_retailers = reports["retailer_performance_report"].nlargest(
        5, "net_revenue"
    ).sort_values("net_revenue")
    plt.figure(figsize=(9, 5))
    plt.barh(top_retailers["retailer_name"], top_retailers["net_revenue"])
    plt.title("Top 5 Retailers")
    plt.xlabel("Net Revenue")
    _save_chart("top_5_retailers.png")

    payment_modes = consolidated_sales.groupby("payment_mode")[
        "sales_id"
    ].nunique()
    plt.figure(figsize=(7, 5))
    plt.pie(
        payment_modes.values,
        labels=payment_modes.index,
        autopct="%1.1f%%"
    )
    plt.title("Payment Mode Distribution")
    _save_chart("payment_mode_distribution.png")

    warehouse_value = (
        consolidated_inventory.groupby("warehouse_name", as_index=False)
        ["inventory_value"].sum()
        .sort_values("inventory_value", ascending=False)
    )
    plt.figure(figsize=(10, 5))
    plt.bar(warehouse_value["warehouse_name"], warehouse_value["inventory_value"])
    plt.title("Warehouse-wise Inventory Value")
    plt.xlabel("Warehouse")
    plt.ylabel("Inventory Value")
    plt.xticks(rotation=30, ha="right")
    _save_chart("warehouse_inventory_value.png")

    logger.info("Generated 10 charts successfully")
