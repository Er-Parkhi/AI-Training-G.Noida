'''Input Validation'''

from pydantic import BaseModel, Field
 
class FeedbackCreate(BaseModel):
    employee_name: str
    department: str
    feedback_category: str
    rating: int = Field(ge=1, le=5)
    comments: str
 
class FeedbackUpdate(BaseModel):
    rating: int = Field(ge=1, le=5)
    comments: str

 