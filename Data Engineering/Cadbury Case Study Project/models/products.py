from sqlalchemy import Column, Integer, Numeric, String

from config.database import Base


class Product(Base):

    __tablename__ = "products"

    product_id = Column(
        String(10),
        primary_key=True
    )

    product_name = Column(
        String(100),
        nullable=False
    )

    category = Column(
        String(50),
        nullable=False
    )

    weight_grams = Column(
        Integer,
        nullable=False
    )

    cost_price = Column(
        Numeric(10, 2),
        nullable=False
    )

    selling_price = Column(
        Numeric(10, 2),
        nullable=False
    )

    manufacturing_location = Column(
        String(100),
        nullable=False
    )

    status = Column(
        String(20),
        nullable=False
    )