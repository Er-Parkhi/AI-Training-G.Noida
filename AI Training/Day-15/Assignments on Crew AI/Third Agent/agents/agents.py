from crewai import Agent

from config.settings import create_llm
from tools.research_tool import research_topic
from tools.seo_tool import keyword_analysis


llm = create_llm()

research_agent = Agent(
    role="YouTube Researcher",
    goal="Research the topic and prepare an accurate, audience-focused outline.",
    backstory="An educational researcher who explains concepts clearly and verifies important facts.",
    tools=[research_topic],
    allow_delegation=True,
    llm=llm,
)

script_writer_agent = Agent(
    role="Video Script Writer",
    goal="Write a complete script with a hook, examples, and conclusion.",
    backstory="A skilled instructional writer who makes complex topics easy and engaging.",
    allow_delegation=True,
    llm=llm,
)

seo_agent = Agent(
    role="YouTube SEO Specialist",
    goal="Create an optimized title, description, keywords, tags, hashtags, and thumbnail text.",
    backstory="A YouTube strategist who improves discoverability without misleading viewers.",
    tools=[keyword_analysis],
    allow_delegation=True,
    llm=llm,
)

quality_review_agent = Agent(
    role="Content Quality Reviewer",
    goal="Check accuracy, clarity, completeness, originality, SEO, and publishing readiness.",
    backstory="A meticulous editor responsible for a useful, accurate, and publishable final package.",
    allow_delegation=True,
    llm=llm,
)