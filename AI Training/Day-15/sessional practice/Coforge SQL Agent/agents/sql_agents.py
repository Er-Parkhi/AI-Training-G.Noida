from crewai import Agent

from config.settings import create_llm
from database.sql_database import SQLDatabase
from tools.sql_tools import DatabaseSchemaTool, ReadOnlySQLQueryTool

from agents.sql_generator import create_sql_generator
from agents.sql_validator import create_sql_validator


def create_sql_agents(database: SQLDatabase) -> tuple[Agent, Agent]:
    llm = create_llm()
    tools = [
        DatabaseSchemaTool(database=database),
        ReadOnlySQLQueryTool(database=database),
    ]
    return (
        create_sql_generator(llm, tools),
        create_sql_validator(llm, tools),
    )