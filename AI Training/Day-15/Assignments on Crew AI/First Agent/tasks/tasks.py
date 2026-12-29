from crewai import Task


def create_tasks(topic, explainer, planner, quizmaker):
    explain = Task(
        description=f"Explain '{topic}' in simple words. Include one small example.",
        expected_output="A beginner-friendly explanation and one code example.",
        agent=explainer,
    )
    plan = Task(
        description="Use the explanation to make a three-day beginner study plan.",
        expected_output="Day 1, Day 2, and Day 3 study activities.",
        agent=planner,
        context=[explain],
    )
    quiz = Task(
        description="Use the study plan to make exactly five easy questions. Give no answers.",
        expected_output="Five numbered beginner questions.",
        agent=quizmaker,
        context=[plan],
    )
    return explain, plan, quiz
