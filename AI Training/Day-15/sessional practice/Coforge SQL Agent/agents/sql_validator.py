from crewai import Agent, LLM
from crewai.tools import BaseTool


def create_sql_validator(llm: LLM, tools: list[BaseTool]) -> Agent:
    return Agent(
        role="SQL Result Validator",
        goal=(
            "Check that the generated answer is supported by database results, "
            "answers the user's question, and contains no unsupported claims."
        ),
        backstory=(
            "You are a meticulous reviewer of SQL analysis. You verify query "
            "results with the provided read-only tools and report uncertainty "
            "instead of guessing."
        ),
        llm=llm,
        tools=tools,
        allow_delegation=False,
        verbose=False,
    )