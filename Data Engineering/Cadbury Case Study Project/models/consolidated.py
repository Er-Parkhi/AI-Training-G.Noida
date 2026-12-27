from sqlalchemy import Column, Date, ForeignKey, Integer, Numeric, String

from config.database import Base


class ConsolidatedSale(Base):

    __tablename__ = "consolidated_sales"

    sales_id = Column(
        String(10),
        ForeignKey("sales.sales_id"),
        primary_key=True
    )

    product_id = Column(
        String(10),
        ForeignKey("products.product_id"),
        nullable=False
    )

    product_name = Column(String(100), nullable=False)
    category = Column(String(50), nullable=False)
    retailer_id = Column(
        String(10),
        ForeignKey("retailers.retailer_id"),
        nullable=False
    )
    retailer_name = Column(String(100), nullable=False)
    city = Column(String(100), nullable=False)
    state = Column(String(100), nullable=False)
    region = Column(String(20), nullable=False)
    sales_date = Column(Date, nullable=False)
    quantity = Column(Integer, nullable=False)
    unit_price = Column(Numeric(10, 2), nullable=False)
    cost_price = Column(Numeric(10, 2), nullable=False)
    gross_amount = Column(Numeric(14, 2), nullable=False)
    discount_amount = Column(Numeric(14, 2), nullable=False)
    net_amount = Column(Numeric(14, 2), nullable=False)
    total_cost = Column(Numeric(14, 2), nullable=False)
    profit = Column(Numeric(14, 2), nullable=False)
    profit_margin = Column(Numeric(8, 2), nullable=False)
    payment_status = Column(String(20), nullable=False)


class ConsolidatedInventory(Base):

    __tablename__ = "consolidated_inventory"

    inventory_id = Column(
        String(10),
        ForeignKey("inventory.inventory_id"),
        primary_key=True
    )

    product_id = Column(
        String(10),
        ForeignKey("products.product_id"),
        nullable=False
    )

    product_name = Column(String(100), nullable=False)
    category = Column(String(50), nullable=False)
    warehouse_name = Column(String(100), nullable=False)
    warehouse_city = Column(String(100), nullable=False)
    opening_stock = Column(Integer, nullable=False)
    received_stock = Column(Integer, nullable=False)
    dispatched_stock = Column(Integer, nullable=False)
    damaged_stock = Column(Integer, nullable=False)
    closing_stock = Column(Integer, nullable=False)
    reorder_level = Column(Integer, nullable=False)
    inventory_value = Column(Numeric(14, 2), nullable=False)
    stock_status = Column(String(20), nullable=False)
