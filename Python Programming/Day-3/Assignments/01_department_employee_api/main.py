from fastapi import FastAPI, Depends, HTTPException, Query
from sqlalchemy.exc import IntegrityError, SQLAlchemyError
from sqlalchemy.orm import Session

from config.database import Base, engine, get_db
from config.logger import logger
from models.models import Parent, Child
from schemas.schemas import ParentIn, ChildIn


Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="Employee and Department Management System",
    version="1.0.0"
)


def save(db: Session):
    try:
        db.commit()
    except IntegrityError:
        db.rollback()
        raise HTTPException(status_code=409, detail="Duplicate or conflicting record")
    except SQLAlchemyError:
        db.rollback()
        logger.exception("Database operation failed")
        raise HTTPException(status_code=500, detail="Database operation failed")


def check_department_status(status: str):
    if status not in ("Active", "Inactive"):
        raise HTTPException(status_code=400, detail="Status must be Active or Inactive")


def check_employee(db: Session, data: ChildIn):
    if data.salary <= 0:
        raise HTTPException(status_code=400, detail="Salary must be greater than zero")

    if not data.city.strip():
        raise HTTPException(status_code=400, detail="City must not be blank")

    department = db.get(Parent, data.department_id)
    if department is None:
        raise HTTPException(status_code=404, detail="Department not found")

    if department.status != "Active":
        raise HTTPException(
            status_code=400,
            detail="New records cannot be assigned to an inactive department"
        )


@app.post("/departments", status_code=201)
def create_department(data: ParentIn, db: Session = Depends(get_db)):
    check_department_status(data.status)

    existing = db.query(Parent).filter(
        Parent.department_name == data.department_name
    ).first()
    if existing:
        raise HTTPException(status_code=409, detail="Department already exists")

    department = Parent(**data.model_dump())
    db.add(department)
    save(db)
    db.refresh(department)
    logger.info("Created Department")
    return department


@app.get("/departments")
def get_departments(db: Session = Depends(get_db)):
    return db.query(Parent).all()


@app.get("/departments/{department_id}")
def get_department(department_id: int, db: Session = Depends(get_db)):
    department = db.get(Parent, department_id)
    if department is None:
        raise HTTPException(status_code=404, detail="Department not found")
    return department


@app.put("/departments/{department_id}")
def update_department(
    department_id: int,
    data: ParentIn,
    db: Session = Depends(get_db)
):
    department = db.get(Parent, department_id)
    if department is None:
        raise HTTPException(status_code=404, detail="Department not found")

    check_department_status(data.status)

    existing = db.query(Parent).filter(
        Parent.department_name == data.department_name,
        Parent.department_id != department_id
    ).first()
    if existing:
        raise HTTPException(status_code=409, detail="Department already exists")

    department.department_name = data.department_name
    department.description = data.description
    department.status = data.status

    save(db)
    db.refresh(department)
    return department


@app.delete("/departments/{department_id}")
def delete_department(department_id: int, db: Session = Depends(get_db)):
    department = db.get(Parent, department_id)
    if department is None:
        raise HTTPException(status_code=404, detail="Department not found")

    employee = db.query(Child).filter(
        Child.department_id == department_id
    ).first()
    if employee:
        raise HTTPException(
            status_code=409,
            detail="Cannot delete department containing employees"
        )

    db.delete(department)
    save(db)
    return {"message": "Department deleted"}


@app.get("/departments/{department_id}/summary")
def department_summary(department_id: int, db: Session = Depends(get_db)):
    department = db.get(Parent, department_id)
    if department is None:
        raise HTTPException(status_code=404, detail="Department not found")

    employees = db.query(Child).filter(
        Child.department_id == department_id
    ).all()

    salaries = [float(employee.salary) for employee in employees]

    if salaries:
        total = sum(salaries)
        average = total / len(salaries)
        minimum = min(salaries)
        maximum = max(salaries)
    else:
        total = 0
        average = None
        minimum = None
        maximum = None

    return {
        "department_id": department_id,
        "count": len(salaries),
        "total": total,
        "average": average,
        "minimum": minimum,
        "maximum": maximum
    }


@app.post("/employees", status_code=201)
def create_employee(data: ChildIn, db: Session = Depends(get_db)):
    check_employee(db, data)

    employee = Child(**data.model_dump())
    db.add(employee)
    save(db)
    db.refresh(employee)
    logger.info("Created Employee")
    return employee


@app.get("/employees")
def get_employees(db: Session = Depends(get_db)):
    return db.query(Child).all()


@app.get("/employees/search")
def search_employees(
    min_amount: float = Query(..., ge=0),
    max_amount: float = Query(..., ge=0),
    db: Session = Depends(get_db)
):
    if min_amount > max_amount:
        raise HTTPException(
            status_code=400,
            detail="Minimum amount cannot exceed maximum amount"
        )

    return db.query(Child).filter(
        Child.salary >= min_amount,
        Child.salary <= max_amount
    ).all()


@app.get("/employees/filter")
def filter_employees(
    department_id: int = Query(...),
    status: str = Query(...),
    db: Session = Depends(get_db)
):
    check_department_status(status)

    return db.query(Child).filter(
        Child.department_id == department_id,
        Child.status == status
    ).all()


@app.get("/employees/top")
def get_top_employees(
    limit: int = Query(3, ge=1, le=100),
    db: Session = Depends(get_db)
):
    return db.query(Child).order_by(
        Child.salary.desc(),
        Child.employee_id.asc()
    ).limit(limit).all()


@app.get("/employees/{employee_id}")
def get_employee(employee_id: int, db: Session = Depends(get_db)):
    employee = db.get(Child, employee_id)
    if employee is None:
        raise HTTPException(status_code=404, detail="Employee not found")
    return employee


@app.put("/employees/{employee_id}")
def update_employee(
    employee_id: int,
    data: ChildIn,
    db: Session = Depends(get_db)
):
    employee = db.get(Child, employee_id)
    if employee is None:
        raise HTTPException(status_code=404, detail="Employee not found")

    check_employee(db, data)

    employee.employee_name = data.employee_name
    employee.salary = data.salary
    employee.city = data.city
    employee.department_id = data.department_id
    employee.status = data.status

    save(db)
    db.refresh(employee)
    return employee


@app.delete("/employees/{employee_id}")
def delete_employee(employee_id: int, db: Session = Depends(get_db)):
    employee = db.get(Child, employee_id)
    if employee is None:
        raise HTTPException(status_code=404, detail="Employee not found")

    db.delete(employee)
    save(db)
    return {"message": "Employee deleted"}
