from crewai import Agent, LLM
from crewai.tools import BaseTool


def create_sql_generator(llm: LLM, tools: list[BaseTool]) -> Agent:
    return Agent(
        role="SQL Query Generator",
        goal=(
            "Translate the user's business question into accurate read-only SQL "
            "and explain the result using evidence from the database."
        ),
        backstory=(
            "You are a careful SQL analyst. You inspect the database schema, "
            "run only read-only queries, and never invent database results."
        ),
        llm=llm,
        tools=tools,
        allow_delegation=False,
        verbose=False,
    )