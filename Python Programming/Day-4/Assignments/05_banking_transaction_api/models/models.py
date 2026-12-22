from sqlalchemy import Column, Integer, String, Numeric, ForeignKey, Date
from sqlalchemy.orm import relationship
from config.database import Base

class Parent(Base):
    __tablename__ = "accounts"
    account_id = Column(Integer, primary_key=True, index=True)
    account_number = Column(String(150), nullable=False, unique=True)
    description = Column(String(255), nullable=True)
    status = Column(String(20), nullable=False, default="Active")
    transactions = relationship('Child', back_populates='parent')

class Child(Base):
    __tablename__ = 'transactions'
    transaction_id = Column(Integer, primary_key=True, index=True)
    transaction_reference = Column(String(150), nullable=False)
    amount = Column(Numeric(12,2), nullable=False)
    transaction_type = Column(String(100), nullable=False)
    status = Column(String(20), nullable=False, default="Active")
    account_id = Column(Integer, ForeignKey('accounts.account_id'), nullable=False)
    parent = relationship('Parent', back_populates='transactions')
