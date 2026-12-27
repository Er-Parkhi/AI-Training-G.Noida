from sqlalchemy import Column, Date, ForeignKey, Integer, String

from config.database import Base


class Inventory(Base):

    __tablename__ = "inventory"

    inventory_id = Column(
        String(10),
        primary_key=True
    )

    product_id = Column(
        String(10),
        ForeignKey("products.product_id"),
        nullable=False
    )

    warehouse_name = Column(
        String(100),
        nullable=False
    )

    warehouse_city = Column(
        String(100),
        nullable=False
    )

    opening_stock = Column(
        Integer,
        nullable=False
    )

    received_stock = Column(
        Integer,
        nullable=False
    )

    dispatched_stock = Column(
        Integer,
        nullable=False
    )

    damaged_stock = Column(
        Integer,
        nullable=False
    )

    reorder_level = Column(
        Integer,
        nullable=False
    )

    last_updated = Column(
        Date,
        nullable=False
    )
