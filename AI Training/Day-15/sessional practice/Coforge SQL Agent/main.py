import argparse
import sqlite3
import sys

from crewai import Crew, Process

from agents.sql_agents import create_sql_agents
from config.settings import settings
from database.sql_database import SQLDatabase
from demo_database import create_demo_database
from tasks.sql_tasks import create_sql_tasks


def run_request(user_request: str, database: SQLDatabase) -> str:
    generator, validator = create_sql_agents(database)
    tasks = create_sql_tasks(user_request, generator, validator)
    crew = Crew(
        agents=[generator, validator],
        tasks=list(tasks),
        process=Process.sequential,
        verbose=False,
    )
    result = crew.kickoff()
    return str(result.raw)


def parse_arguments() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Ask questions about the local Coforge demo database."
    )
    parser.add_argument(
        "--query",
        help="Ask one question and exit. Without this option, start interactive mode.",
    )
    parser.add_argument(
        "--init-demo",
        action="store_true",
        help="Create the sample SQLite database, then exit.",
    )
    return parser.parse_args()


def main() -> None:
    arguments = parse_arguments()
    database = SQLDatabase(settings.SQLITE_DATABASE_PATH)

    if arguments.init_demo:
        create_demo_database(database)
        print(f"Demo database created at: {database.database_path}")
        return

    if not database.database_path.is_file():
        print(
            "Database file not found. Create the sample database with "
            "`python demo_database.py` or `python main.py --init-demo`.",
            file=sys.stderr,
        )
        raise SystemExit(1)

    if arguments.query:
        print(run_request(arguments.query, database))
        return

    print("Coforge SQL Agent is ready. Enter 'exit' to quit.")
    while True:
        try:
            user_request = input("\nAsk a database question: ").strip()
        except EOFError:
            print()
            return

        if user_request.lower() in {"exit", "quit"}:
            return
        if not user_request:
            continue

        print(run_request(user_request, database))


if __name__ == "__main__":
    main()