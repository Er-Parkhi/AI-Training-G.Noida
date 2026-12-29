from crewai import Task

from agents.agents import (
    activity_planner,
    idea_generator,
    invitation_writer,
    quality_checker,
)


idea_task = Task(
    description="Suggest one theme for '{event_name}' on {event_date} for {audience}. Do not invent a venue.",
    expected_output="Part A: One event theme.",
    agent=idea_generator,
)

activity_task = Task(
    description="Using the previous theme, create exactly four activities for {audience}. Number them 1 to 4.",
    expected_output="Part B: Four numbered activities.",
    agent=activity_planner,
    context=[idea_task],
)

invitation_task = Task(
    description="Write a short invitation for '{event_name}' on {event_date} for {audience}, using the previous theme and activities.",
    expected_output="Part C: A short friendly invitation.",
    agent=invitation_writer,
    context=[idea_task, activity_task],
)

quality_task = Task(
    description="Check the theme, exactly four activities, date, and invitation. Then list the venue as 'To be confirmed'.",
    expected_output="Part D: A checklist of available and missing details.",
    agent=quality_checker,
    context=[idea_task, activity_task, invitation_task],
)