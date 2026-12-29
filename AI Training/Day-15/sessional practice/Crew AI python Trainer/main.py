import argparse

from crewai import Crew, Process

from agents.tutor_agent import python_tutor
from tasks.tutor_task import create_tutor_task


def run(topic: str):
    tutor_task = create_tutor_task(topic)
    crew = Crew(
        agents=[python_tutor],
        tasks=[tutor_task],
        process=Process.sequential,
        verbose=True,
    )
    return crew.kickoff()


def main():
    parser = argparse.ArgumentParser(description="Generate a beginner Python lesson.")
    parser.add_argument("topic", nargs="?", default="Python Variables", help="Python topic")
    args = parser.parse_args()
    result = run(args.topic)
    print(result)


if __name__ == "__main__":
    main()