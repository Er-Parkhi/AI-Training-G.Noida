from crewai import Agent

from config.settings import create_llm


llm = create_llm()

idea_generator = Agent(
    role="Idea Generator",
    goal="Suggest one simple event theme.",
    backstory="You create clear themes for small student events.",
    llm=llm,
    verbose=True,
)

activity_planner = Agent(
    role="Activity Planner",
    goal="Create exactly four activities for the event.",
    backstory="You plan simple activities for students.",
    llm=llm,
    verbose=True,
)

invitation_writer = Agent(
    role="Invitation Writer",
    goal="Write a short, friendly invitation.",
    backstory="You write clear invitations for student events.",
    llm=llm,
    verbose=True,
)

quality_checker = Agent(
    role="Quality Checker",
    goal="Check the theme, activities, date, invitation, and venue.",
    backstory="You check event plans and do not invent missing details.",
    llm=llm,
    verbose=True,
)
