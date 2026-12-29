from crewai import Crew, Process

from agents.agents import quality_review_agent, research_agent, script_writer_agent, seo_agent
from config.settings import create_llm
from tasks.tasks import create_tasks


def build_crew(request):
    llm = create_llm()
    tasks = create_tasks(request)

    return Crew(
        name="YouTube Content Creation Pipeline",
        agents=[
            research_agent,
            script_writer_agent,
            seo_agent,
            quality_review_agent,
        ],
        tasks=tasks,
        process=Process.sequential,
        manager_llm=llm,
        memory=True,
        verbose=True,
    )


def build_hierarchical_crew(request):
    llm = create_llm()
    tasks = create_tasks(request)

    return Crew(
        name="Hierarchical YouTube Content Creation Pipeline",
        agents=[
            research_agent,
            script_writer_agent,
            seo_agent,
            quality_review_agent,
        ],
        tasks=tasks,
        process=Process.hierarchical,
        manager_llm=llm,
        memory=True,
        verbose=True,
    )
