from crewai import Agent, Task


def create_sql_tasks(
    user_request: str,
    generator: Agent,
    validator: Agent,
) -> tuple[Task, Task]:
    generation_task = Task(
        description=(
            "Answer the following user request using the database tools. "
            "Inspect the schema before writing SQL, execute a read-only query, "
            "and base your answer only on returned rows. If the schema cannot "
            "answer the request, say so clearly.\n\n"
            f"User request: {user_request}"
        ),
        expected_output=(
            "A concise answer to the user's request with the SQL query used "
            "and a brief summary of the returned data."
        ),
        agent=generator,
    )
    validation_task = Task(
        description=(
            "Review the previous agent's answer against the user's request. "
            "Verify any material result with the database tools. Correct "
            "unsupported or inaccurate statements, and return a clear final "
            "answer with the SQL query used.\n\n"
            f"User request: {user_request}"
        ),
        expected_output=(
            "A verified, concise answer based only on read-only database "
            "results, including the SQL query used."
        ),
        agent=validator,
        context=[generation_task],
    )
    return generation_task, validation_task