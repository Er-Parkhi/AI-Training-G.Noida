from sqlalchemy import Column, Date, ForeignKey, Integer, Numeric, String

from config.database import Base


class Sale(Base):

    __tablename__ = "sales"

    sales_id = Column(
        String(10),
        primary_key=True
    )

    product_id = Column(
        String(10),
        ForeignKey("products.product_id"),
        nullable=False
    )

    retailer_id = Column(
        String(10),
        ForeignKey("retailers.retailer_id"),
        nullable=False
    )

    sales_date = Column(
        Date,
        nullable=False
    )

    quantity = Column(
        Integer,
        nullable=False
    )

    unit_price = Column(
        Numeric(10, 2),
        nullable=False
    )

    discount_percentage = Column(
        Numeric(5, 2),
        nullable=False
    )

    payment_mode = Column(
        String(20),
        nullable=False
    )

    payment_status = Column(
        String(20),
        nullable=False
    )