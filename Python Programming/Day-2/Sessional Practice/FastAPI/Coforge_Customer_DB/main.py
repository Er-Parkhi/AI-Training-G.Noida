from fastapi import FastAPI, HTTPException
from sqlalchemy.exc import IntegrityError

from config.database import Base, engine, SessionLocal
from models.Customer_model import Customer

from schemas.Customer_schema import(
    CustomerCreate,
    CustomerUpdate,
    CustomerResponse
)

from services import customer_service as service
app=FastAPI(
    title="Coforge Customer Management API",
    version="1.0.0",
)
 
#create database tables
 
Base.metadata.create_all(bind=engine)
 
#Home route
 
@app.get("/")
def home():
    return {"message": "Welcome to Coforge Customer Management API"} 
 
# GET ALL CUSTOMERS
@app.get("/customers", response_model=list[CustomerResponse])
def GetAllCustomers():
     
    db = SessionLocal()
     
    try:
        customers = service.GetAllCustomers(db)
        return customers
    
    finally:
        db.close()
        
#2. GET CUSTOMER BY ID
@app.get("/customers/{customerId}, ")
    db = SessionLocal()
     
    try:
        customers = service.GetAllCustomers(db)
        return customers
    
    finally:
        db.close()