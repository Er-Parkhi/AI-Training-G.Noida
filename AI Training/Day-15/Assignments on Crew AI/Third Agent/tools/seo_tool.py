from crewai.tools import tool


@tool("keyword_analysis")
def keyword_analysis(topic: str) -> str:
    """Create SEO seed terms and search intent for a YouTube topic."""
    topic = topic.strip()
    return (
        f"Analyze search intent for '{topic}'. Use keywords such as '{topic.lower()} tutorial', "
        f"'learn {topic.lower()}', '{topic.lower()} explained', and "
        f"'{topic.lower()} for beginners'. Avoid keyword stuffing."
    )
