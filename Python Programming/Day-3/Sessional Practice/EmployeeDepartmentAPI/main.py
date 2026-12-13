from contextlib import asynccontextmanager
from typing import AsyncGenerator

from fastapi import FastAPI
from config.database import Base, SessionLocal, engine, migrate_department_schema
from config.logger import logger
from schemas.department_schema import (
    DepartmentCreate,
    DepartmentResponse,
    DepartmentUpdate,
)
from schemas.employee_schema import (
    EmployeeCreate,
    EmployeeResponse,
    EmployeeUpdate,
)
from services import employee_service, department_service


@asynccontextmanager
async def lifespan(_: FastAPI) -> AsyncGenerator[None, None]:
    Base.metadata.create_all(bind=engine)
    migrate_department_schema()
    logger.info("Employee Department API started")
    yield


app = FastAPI(
    title="Employee Department Management API",
    description="FastAPI with MySQL, Logging and Exception Handling",
    version="1.0.0",
    lifespan=lifespan,
)


@app.get("/", tags=["Application"])
def home():
    return {"message": "Employee Department Management API"}


@app.post(
    "/employees",
    response_model=EmployeeResponse,
    status_code=201,
    tags=["Employees"]
)
def create_employee(request: EmployeeCreate):
    db = SessionLocal()
    try:
        return employee_service.create_employee(request, db)
    finally:
        db.close()


@app.get("/employees", response_model=list[EmployeeResponse], tags=["Employees"])
def get_all_employees():
    db = SessionLocal()
    try:
        return employee_service.get_all_employees(db)
    finally:
        db.close()


@app.get("/employees/{employee_id}", response_model=EmployeeResponse, tags=["Employees"])
def get_employee(employee_id: int):
    db = SessionLocal()
    try:
        return employee_service.get_employee_by_id(employee_id, db)
    finally:
        db.close()


@app.put("/employees/{employee_id}", response_model=EmployeeResponse, tags=["Employees"])
def update_employee(employee_id: int, request: EmployeeUpdate):
    db = SessionLocal()
    try:
        return employee_service.update_employee(employee_id, request, db)
    finally:
        db.close()


@app.delete("/employees/{employee_id}", status_code=204, tags=["Employees"])
def delete_employee(employee_id: int):
    db = SessionLocal()
    try:
        employee_service.delete_employee(employee_id, db)
        return None
    finally:
        db.close()


@app.post(
    "/departments",
    response_model=DepartmentResponse,
    status_code=201,
    tags=["Departments"],
)
def create_department(request: DepartmentCreate):
    db = SessionLocal()
    try:
        return department_service.create_department(request, db)
    finally:
        db.close()


@app.get(
    "/departments",
    response_model=list[DepartmentResponse],
    tags=["Departments"],
)
def get_all_departments():
    db = SessionLocal()
    try:
        return department_service.get_all_departments(db)
    finally:
        db.close()


@app.get(
    "/departments/{department_id}",
    response_model=DepartmentResponse,
    tags=["Departments"],
)
def get_department(department_id: int):
    db = SessionLocal()
    try:
        return department_service.get_department_by_id(department_id, db)
    finally:
        db.close()


@app.get(
    "/employees/{employee_id}/departments",
    response_model=list[DepartmentResponse],
    tags=["Departments"],
)
def get_departments_by_employee(employee_id: int):
    db = SessionLocal()
    try:
        return department_service.get_departments_by_employee_id(employee_id, db)
    finally:
        db.close()


@app.put(
    "/departments/{department_id}",
    response_model=DepartmentResponse,
    tags=["Departments"],
)
def update_department(department_id: int, request: DepartmentUpdate):
    db = SessionLocal()
    try:
        return department_service.update_department(department_id, request, db)
    finally:
        db.close()


@app.delete("/departments/{department_id}", status_code=204, tags=["Departments"])
def delete_department(department_id: int):
    db = SessionLocal()
    try:
        department_service.delete_department(department_id, db)
        return None
    finally:
        db.close()


 