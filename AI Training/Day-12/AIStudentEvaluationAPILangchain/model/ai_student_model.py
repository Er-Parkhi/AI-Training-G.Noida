from pydantic import BaseModel, Field


class StudentRequest(BaseModel):
    """Request body accepted by POST /analyze-student."""

    student_id: int = Field(..., gt=0, description="Unique positive ID of the student")
    student_name: str = Field(..., min_length=1, max_length=100, description="Full name of the student")
    python_marks: int = Field(..., ge=0, le=100, description="Python score between 0 and 100")
    sql_marks: int = Field(..., ge=0, le=100, description="SQL score between 0 and 100")
    genai_marks: int = Field(..., ge=0, le=100, description="GenAI score between 0 and 100")

    # Optional context gives the evaluator enough detail to personalize advice.
    background: str = Field(default="Not provided", description="Student's academic or work background")
    career_interest: str = Field(default="Not provided", description="Target career path or role")
    notes: str = Field(default="None", description="Any additional notes or context")


class StudentAnalysis(BaseModel):
    """Structured report returned by the LangChain model."""

    performance_summary: str = Field(..., description="Overall summary of the student's performance")
    strengths: str = Field(..., description="Key technical strengths based on marks")
    areas_for_improvement: str = Field(..., description="Areas where the student needs to improve")

    python_recommendation: str = Field(..., description="Actionable tips to improve Python skills")
    sql_recommendation: str = Field(..., description="Actionable tips to improve SQL skills")
    genai_recommendation: str = Field(..., description="Actionable tips to improve GenAI skills")
    learning_topics: list[str] = Field(
        ..., min_length=5, max_length=8, description="Five to eight topics to study next"
    )
    practical_assignments: list[str] = Field(
        ..., min_length=5, max_length=5, description="Five hands-on practice assignments"
    )

    project_title: str = Field(..., description="Suggested capstone project title")
    project_description: str = Field(..., description="Brief overview of the suggested project")
    project_technologies: list[str] = Field(..., description="List of tools/technologies for the project")
    project_requirements: str = Field(..., description="Prerequisites or functional requirements")

    learning_roadmap: list[str] = Field(
        ..., min_length=7, max_length=7, description="Seven-day learning plan"
    )
    career_recommendation: list[str] = Field(
        ..., min_length=3, max_length=3, description="Three suitable career paths or job roles"
    )
    motivational_message: str = Field(..., description="Encouraging closing message for the student")


class StudentResponse(StudentAnalysis):
    """API response: original student details plus the generated report."""

    student_id: int
    student_name: str
    python_marks: int
    sql_marks: int
    genai_marks: int