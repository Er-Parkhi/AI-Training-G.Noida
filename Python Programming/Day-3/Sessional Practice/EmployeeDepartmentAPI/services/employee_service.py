from fastapi import HTTPException
from sqlalchemy.exc import IntegrityError, SQLAlchemyError
from sqlalchemy.orm import Session, selectinload
from models.employee_model import Employee
from schemas.employee_schema import EmployeeCreate, EmployeeUpdate


def create_employee(request: EmployeeCreate, db: Session) -> Employee:
    employee = Employee(
        employee_name=request.employee_name,
        email=str(request.email),
        salary=request.salary,
        city=request.city,
    )
    db.add(employee)

    try:
        db.commit()
        db.refresh(employee)
        db.refresh(employee, attribute_names=["departments"])
    except IntegrityError as exc:
        db.rollback()
        raise HTTPException(
            status_code=409,
            detail="An employee with this email already exists",
        ) from exc
    except SQLAlchemyError as exc:
        db.rollback()
        raise HTTPException(
            status_code=500,
            detail="Unable to create employee",
        ) from exc

    return employee


def get_employee_by_id(employee_id: int, db: Session) -> Employee:
    employee = (
        db.query(Employee)
        .options(selectinload(Employee.departments))
        .filter(Employee.employee_id == employee_id)
        .first()
    )
    if employee is None:
        raise HTTPException(status_code=404, detail="Employee not found")
    return employee


def get_all_employees(db: Session) -> list[Employee]:
    return db.query(Employee).options(selectinload(Employee.departments)).all()


def update_employee(
    employee_id: int,
    request: EmployeeUpdate,
    db: Session,
) -> Employee:
    employee = get_employee_by_id(employee_id, db)
    for field, value in request.model_dump(exclude_unset=True).items():
        if field == "email":
            value = str(value)
        setattr(employee, field, value)

    try:
        db.commit()
        db.refresh(employee)
        db.refresh(employee, attribute_names=["departments"])
    except IntegrityError as exc:
        db.rollback()
        raise HTTPException(
            status_code=409,
            detail="An employee with this email already exists",
        ) from exc
    except SQLAlchemyError as exc:
        db.rollback()
        raise HTTPException(
            status_code=500,
            detail="Unable to update employee",
        ) from exc

    return employee


def delete_employee(employee_id: int, db: Session) -> None:
    employee = get_employee_by_id(employee_id, db)
    if employee.departments:
        raise HTTPException(
            status_code=409,
            detail="Employee cannot be deleted while departments are assigned",
        )

    try:
        db.delete(employee)
        db.commit()
    except SQLAlchemyError as exc:
        db.rollback()
        raise HTTPException(
            status_code=500,
            detail="Unable to delete employee",
        ) from exc
 