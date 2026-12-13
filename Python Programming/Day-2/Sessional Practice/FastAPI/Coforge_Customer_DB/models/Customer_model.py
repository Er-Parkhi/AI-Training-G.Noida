from sqlalchemy import(Column,Integer,String,Numeric)
from config.database import Base

class Customer(Base):
    _tablename_="Customers"
    
    CustomerID=Column(
        Integer,
        primary_key=True,
        Index=True,
        autoincrement=True
    )
    
    CustomerName=Column(
        String(100),
        nullable=False
    )
    
    CustomerEmail=Column(
            String(100),
            nullable=False,
            unique=True
    )
    
    CustomerAge=Column(
            Integer,
            nullable=False
    )
    
    CustomerGender=Column(
            String(10),
            nullable=False
    )