import sys
from crewai import Crew, Process

from agents.agents import (
    activity_planner,
    idea_generator,
    invitation_writer,
    quality_checker,
)
from tasks.tasks import activity_task, idea_task, invitation_task, quality_task


def main() -> None:
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8", errors="replace")

    event_details = {
        "event_name": input("Event name: ").strip(),
        "event_date": input("Date: ").strip(),
        "audience": input("Target audience: ").strip(),
    }

    if not all(event_details.values()):
        raise ValueError("Event name, date, and target audience are required.")

    crew = Crew(
        agents=[
            idea_generator,
            activity_planner,
            invitation_writer,
            quality_checker,
        ],
        tasks=[idea_task, activity_task, invitation_task, quality_task],
        process=Process.sequential,
        verbose=True,
    )

    result = crew.kickoff(inputs=event_details)

    task_outputs = getattr(result, "tasks_output", [])
    labels = (
        "Part A: One event theme",
        "Part B: Four simple activities",
        "Part C: Invitation",
        "Part D: Final checklist",
    )

    print("\n=== AI EVENT PLANNER RESULT ===")
    for index, label in enumerate(labels):
        if index < len(task_outputs):
            print(f"\n{label}")
            print(task_outputs[index])


if __name__ == "__main__":
    main()
