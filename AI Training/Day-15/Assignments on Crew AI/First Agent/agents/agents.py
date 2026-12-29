from crewai import Agent
from config.settings import create_llm


def create_agents():
    llm = create_llm()

    explainer = Agent(
        role="Python Tutor",
        goal="Explain the topic simply with one small example.",
        backstory="You teach Python to complete beginners.",
        llm=llm,
    )
    planner = Agent(
        role="Study Planner",
        goal="Create a three-day beginner study plan.",
        backstory="You make simple, practical study schedules.",
        llm=llm,
    )
    quizmaker = Agent(
        role="Quiz Creator",
        goal="Create five easy questions without answers.",
        backstory="You create short beginner practice quizzes.",
        llm=llm,
    )

    return explainer, planner, quizmaker
