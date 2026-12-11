from sqlalchemy import Column, Integer, String, Float

from database import Base
 
class ConstructionProject(Base):

    __tablename__ = "projects"
 
    project_id = Column(Integer, primary_key=True, index=True)

    project_name = Column(String, nullable=False)

    location = Column(String, nullable=False)

    project_manager = Column(String, nullable=False)

    budget = Column(Float, nullable=False)

    completion_percentage = Column(Integer, nullable=False)
 