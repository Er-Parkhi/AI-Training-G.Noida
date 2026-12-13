from sqlalchemy.orm import Session
from sqlalchemy.exc import IntegrityError, SQLAlchemyError
from fastapi import HTTPException
from models.department_model import Department
from schemas.department_schema import DepartmentCreate, DepartmentUpdate
from services.employee_service import get_employee_by_id

def create_department(request: DepartmentCreate, db: Session) -> Department:
    employee = get_employee_by_id(request.employee_id, db)
    department = Department(
        department_name=request.department_name,
        location=request.location,
        employee=employee,
    )
    db.add(department)

    try:
        db.commit()
        db.refresh(department)
    except IntegrityError as exc:
        db.rollback()
        raise HTTPException(
            status_code=409,
            detail="A department with this name already exists",
        ) from exc
    except SQLAlchemyError as exc:
        db.rollback()
        raise HTTPException(
            status_code=500,
            detail="Unable to create department",
        ) from exc

    return department


def get_all_departments(db: Session) -> list[Department]:
    return db.query(Department).all()


def get_department_by_id(department_id: int, db: Session) -> Department:
    department = (
        db.query(Department)
        .filter(Department.department_id == department_id)
        .first()
    )
    if department is None:
        raise HTTPException(status_code=404, detail="Department not found")
    return department


def get_departments_by_employee_id(employee_id: int, db: Session) -> list[Department]:
    get_employee_by_id(employee_id, db)
    return db.query(Department).filter(Department.employee_id == employee_id).all()


def update_department(
    department_id: int,
    request: DepartmentUpdate,
    db: Session,
) -> Department:
    department = get_department_by_id(department_id, db)
    updates = request.model_dump(exclude_unset=True)

    if "employee_id" in updates:
        get_employee_by_id(updates["employee_id"], db)

    for field, value in updates.items():
        setattr(department, field, value)

    try:
        db.commit()
        db.refresh(department)
    except IntegrityError as exc:
        db.rollback()
        raise HTTPException(
            status_code=409,
            detail="A department with this name already exists",
        ) from exc
    except SQLAlchemyError as exc:
        db.rollback()
        raise HTTPException(
            status_code=500,
            detail="Unable to update department",
        ) from exc

    return department


def delete_department(department_id: int, db: Session) -> None:
    department = get_department_by_id(department_id, db)
    db.delete(department)
    try:
        db.commit()
    except SQLAlchemyError as exc:
        db.rollback()
        raise HTTPException(
            status_code=500,
            detail="Unable to delete department",
        ) from exc
        
# 5. Update Department
def upadte_department(department_id: int,request: DepartmentCreate,db:Session):
 
    try:
        department = get_department_by_id(department_id,db)
 
        get_employee_by_id(request.employee_id,db)
 
        department.department_name = request.department_name
        department.location = request.location
        department.employee_id = request.employee_id
        db.commit()
 
        db.refresh(department)
 
    except SQLAlchemyError:
            db.rollback()
            #logger.error("Error while deleting department")
            raise HTTPException(status_code=500,detail="Unable to Update department")
 
 
# 6. Delete Department
 
def delete_department(department_id: int,request: DepartmentCreate,db:Session):
 
    try:
        department = get_department_by_id(department_id,db)
        db.delete(department)
        db.commit()
        #logger.info(f'Department deleted: {department_id}')
        return{
            "message":"Department deleted successfully"
        }
 
    except SQLAlchemyError:
        db.rollback()
        #logger.error("Error while deleting department")
        raise HTTPException(status_code=500,detail="Unable to delete department")
