from pydantic import BaseModel, Field
from typing import List
class StudentRequest(BaseModel):
    student_name:str=Field(min_length=2,max_length=10)
    python_marks:int=Field(ge=0,le=100)
    genai_marks:int=Field(ge=0,le=100)
    sql_marks:int=Field(ge=0,le=100)

class StudentAnalysis(BaseModel):
    performance_summary:str
    strengths:List[str]
    areas_for_improvement:List[str]
    python_recommendation:str
    genai_recommendation:str
    sql_recommendation:str
    recommended_learning_topics:List[str]
    practical_assignments:List[str]
    project_title:str
    project_description:str
    project_technologies:List[str]
    project_requirements:List[str]
    learning_roadmap:List[str]
    career_recommendation:List[str]
    motivational_message:str

class StudentResponse(StudentAnalysis):
    student_name:str
    python_marks:int
    genai_marks:int
    sql_marks:int

