from sqlalchemy import Column, Integer, String, Numeric, ForeignKey, Date
from sqlalchemy.orm import relationship
from config.database import Base

class Parent(Base):
    __tablename__ = "customers"
    customer_id = Column(Integer, primary_key=True, index=True)
    customer_name = Column(String(150), nullable=False, unique=True)
    description = Column(String(255), nullable=True)
    status = Column(String(20), nullable=False, default="Active")
    orders = relationship('Child', back_populates='parent')

class Child(Base):
    __tablename__ = 'orders'
    order_id = Column(Integer, primary_key=True, index=True)
    order_reference = Column(String(150), nullable=False)
    order_amount = Column(Numeric(12,2), nullable=False)
    payment_method = Column(String(100), nullable=False)
    status = Column(String(20), nullable=False, default="Active")
    customer_id = Column(Integer, ForeignKey('customers.customer_id'), nullable=False)
    parent = relationship('Parent', back_populates='orders')
