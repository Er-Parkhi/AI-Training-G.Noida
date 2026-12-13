'''core of files'''

from sqlalchemy.orm import Session
from models.Customer_model import Customer

#1. Get all Customers
def GetAllCustomers(db:Session):
    return db.query(Customer).all()
    
#2. Get Customer by ID
def GetAllCustomers(db:Session, customerId: int):
    return db.query(Customer).filter(
        Customer.CustomerID == customerId
    ).first()
    
#3. Add Customer  
def AddCustomer(db:Session, customer):
    new_customer = Customer(**customer.model_dump()) 
    
    db.add(new_customer)
    db.commit()
    db.refresh(new_customer)
    
    return new_customer

#4. Delete Customer
def DeleteCustomer(db:Session, customerId):
    customer = GetCustomerById(db, customerId)
    
    if customer is None:
        return None
    
    db.delete(customer)
    db.commit()
        
    return customer

#5. Update Customer
def UpdateCustomer(db: Session, customerId: int, customer):
    existing_customer = GetCustomerId(db, customerId)
    
    if existing_customer is None:
        return None
    
    existing_customer.CustomerName = customer.CustomerName
    existing_customer.CustomerEmail = customer.CustomerEmail
    existing_customer.CustomerAge = customer.CustomerAge
    existing_customer.CustomerGender = customer.CustomerGender
    
    db.commit()
    db.refresh(existing_customer)
    
    return existing_customer

