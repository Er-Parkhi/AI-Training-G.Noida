from sqlalchemy import Column, Integer, String, Numeric, ForeignKey, Date
from sqlalchemy.orm import relationship
from config.database import Base

class Parent(Base):
    __tablename__ = "categories"
    category_id = Column(Integer, primary_key=True, index=True)
    category_name = Column(String(150), nullable=False, unique=True)
    description = Column(String(255), nullable=True)
    status = Column(String(20), nullable=False, default="Active")
    products = relationship('Child', back_populates='parent')

class Child(Base):
    __tablename__ = 'products'
    product_id = Column(Integer, primary_key=True, index=True)
    product_name = Column(String(150), nullable=False)
    price = Column(Numeric(12,2), nullable=False)
    quantity = Column(Integer, nullable=False)
    brand = Column(String(100), nullable=False)
    status = Column(String(20), nullable=False, default="Active")
    category_id = Column(Integer, ForeignKey('categories.category_id'), nullable=False)
    parent = relationship('Parent', back_populates='products')
