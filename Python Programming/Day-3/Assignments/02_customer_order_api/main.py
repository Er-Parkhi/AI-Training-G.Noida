from fastapi import Depends, FastAPI, HTTPException
from sqlalchemy.exc import IntegrityError, SQLAlchemyError
from sqlalchemy.orm import Session, selectinload
from config.database import Base, engine, get_db
from config.logger import logger
from models.models import Child, Parent
from schemas.schemas import ChildIn, ParentIn

Base.metadata.create_all(bind=engine)
app = FastAPI(title="Customer and Order Management System", version="1.0.0")
logger.info("Application started")


def save(db):
    try:
        db.commit()
    except IntegrityError:
        db.rollback()
        raise HTTPException(409, "Duplicate or conflicting record")
    except SQLAlchemyError:
        db.rollback()
        logger.exception("Database error")
        raise HTTPException(500, "Database operation failed")


def validate_child(db, data):
    if data.order_amount <= 0:
        raise HTTPException(400, "order_amount must be greater than zero")
    if data.payment_method not in ("Card", "UPI"):
        raise HTTPException(400, "Payment method must be Card or UPI")
    customer = db.get(Parent, data.customer_id)
    if not customer:
        raise HTTPException(404, "Customer not found")
    if customer.status != "Active":
        raise HTTPException(400, "New records cannot be assigned to an inactive customer")


@app.post("/customers", status_code=201)
def create_customer(data: ParentIn, db: Session = Depends(get_db)):
    customer = db.query(Parent).filter(Parent.customer_name == data.customer_name).first()
    if customer:
        raise HTTPException(409, "Customer already exists")
    customer = Parent(**data.model_dump())
    db.add(customer)
    save(db)
    db.refresh(customer)
    logger.info("Created Customer")
    return customer


@app.get("/customers")
def list_customers(db: Session = Depends(get_db)):
    return db.query(Parent).all()


@app.get("/customers/{parent_id}")
def get_customer(parent_id: int, db: Session = Depends(get_db)):
    customer = db.query(Parent).options(selectinload(Parent.orders)).filter(
        Parent.customer_id == parent_id
    ).first()
    if not customer:
        raise HTTPException(404, "Customer not found")
    return customer


@app.put("/customers/{parent_id}")
def update_customer(parent_id: int, data: ParentIn, db: Session = Depends(get_db)):
    customer = db.get(Parent, parent_id)
    if not customer:
        raise HTTPException(404, "Customer not found")
    for field, value in data.model_dump().items():
        setattr(customer, field, value)
    save(db)
    db.refresh(customer)
    return customer


@app.delete("/customers/{parent_id}")
def delete_customer(parent_id: int, db: Session = Depends(get_db)):
    customer = db.query(Parent).options(selectinload(Parent.orders)).filter(
        Parent.customer_id == parent_id
    ).first()
    if not customer:
        raise HTTPException(404, "Customer not found")
    if customer.orders:
        raise HTTPException(409, "Cannot delete customer containing orders")
    db.delete(customer)
    save(db)
    return {"message": "Customer deleted"}


@app.post("/orders", status_code=201)
def create_order(data: ChildIn, db: Session = Depends(get_db)):
    validate_child(db, data)
    order = Child(**data.model_dump())
    db.add(order)
    save(db)
    db.refresh(order)
    logger.info("Created Order")
    return order


@app.get("/orders")
def list_orders(db: Session = Depends(get_db)):
    return db.query(Child).all()


@app.get("/orders/{child_id}")
def get_order(child_id: int, db: Session = Depends(get_db)):
    order = db.query(Child).options(selectinload(Child.parent)).filter(
        Child.order_id == child_id
    ).first()
    if not order:
        raise HTTPException(404, "Order not found")
    return order


@app.put("/orders/{child_id}")
def update_order(child_id: int, data: ChildIn, db: Session = Depends(get_db)):
    order = db.get(Child, child_id)
    if not order:
        raise HTTPException(404, "Order not found")
    validate_child(db, data)
    for field, value in data.model_dump().items():
        setattr(order, field, value)
    save(db)
    db.refresh(order)
    return order


@app.delete("/orders/{child_id}")
def delete_order(child_id: int, db: Session = Depends(get_db)):
    order = db.get(Child, child_id)
    if not order:
        raise HTTPException(404, "Order not found")
    db.delete(order)
    save(db)
    return {"message": "Order deleted"}
