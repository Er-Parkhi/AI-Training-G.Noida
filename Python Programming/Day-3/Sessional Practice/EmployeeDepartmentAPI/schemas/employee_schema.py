from decimal import Decimal
from pydantic import (
    BaseModel,
    Field,
    EmailStr,
    ConfigDict
)
 
from schemas.department_schema import DepartmentResponse
 
 
# Common Employee properties
 
class EmployeeBase(BaseModel):
    employee_name: str = Field(
        min_length=2,
        max_length=100
    )
 
    email: EmailStr = Field(max_length=150)
 
    salary: Decimal = Field(
        gt=0,
        max_digits=12,
        decimal_places=2
    )
 
    city: str = Field(
        min_length=2,
        max_length=100
    )
 
# Employee Request Model
class EmployeeCreate(EmployeeBase):
    
    pass


class EmployeeUpdate(BaseModel):
    employee_name: str | None = Field(default=None, min_length=2, max_length=100)
    email: EmailStr | None = Field(default=None, max_length=150)
    salary: Decimal | None = Field(
        default=None,
        gt=0,
        max_digits=12,
        decimal_places=2,
    )
    city: str | None = Field(default=None, min_length=2, max_length=100)

# Employee response model
class EmployeeResponse(EmployeeBase):
    
    employee_id: int
    
    departments: list[DepartmentResponse] = Field(
        default_factory=list
    )
    
    model_config = ConfigDict(
        from_attributes=True
    )
    
    