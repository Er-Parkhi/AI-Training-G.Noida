from crewai.tools import tool


@tool("research_topic")
def research_topic(topic: str) -> str:
    """Create a short research starting point for a YouTube topic."""
    return (
        f"Research '{topic}'. Cover a plain-language definition, beginner prerequisites, "
        "core concepts, examples, common misconceptions, and a source checklist."
    )
