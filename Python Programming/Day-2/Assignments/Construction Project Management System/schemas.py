from pydantic import BaseModel, Field
 
class ProjectCreate(BaseModel):

    project_name: str

    location: str

    project_manager: str

    budget: float = Field(gt=0)

    completion_percentage: int = Field(ge=0, le=100)
 
class ProjectUpdate(BaseModel):

    project_name: str

    location: str

    project_manager: str

    budget: float = Field(gt=0)

    completion_percentage: int = Field(ge=0, le=100)
 