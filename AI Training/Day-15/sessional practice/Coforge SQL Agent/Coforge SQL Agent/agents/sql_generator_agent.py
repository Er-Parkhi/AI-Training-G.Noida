from crewai import Agent
from tools.sql_tools import execute_employee_sql
from config.settings import llm
 
sql_generator = Agent(
    role = "SQL Generator",
    goal = "Convert natural language into MYSQL SELECT queries",
    backstory=(
        "You are a SQL developer who creates"
        "simple employee analytics queries."
    ),
    #tools=[execute_employee_sql],
    llm=llm,
    verbose=True,
    allow_delegation=False
)