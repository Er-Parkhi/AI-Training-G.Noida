from crewai import Crew, Process
from agents.agents import create_agents
from tasks.tasks import create_tasks


def main():
    topic = input("Enter Python topic: ").strip()
    if not topic:
        print("A Python topic is required.")
        return

    agents = create_agents()
    tasks = create_tasks(topic, *agents)
    crew = Crew(
        agents=list(agents),
        tasks=list(tasks),
        process=Process.sequential,
    )
    crew.kickoff()

    labels = ["Part A: Explanation", "Part B: Three-Day Study Plan", "Part C: Practice Questions"]
    for label, task in zip(labels, tasks):
        print(f"\n{label}")
        print(task.output)


if __name__ == "__main__":
    main()
