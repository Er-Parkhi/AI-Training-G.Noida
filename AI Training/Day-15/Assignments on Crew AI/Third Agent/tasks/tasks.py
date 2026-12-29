from crewai import Task

from agents.agents import quality_review_agent, research_agent, script_writer_agent, seo_agent
from tools.seo_tool import keyword_analysis


def create_tasks(request):
    research_task = Task(
        description=(
            "Research this topic: {topic}. Target audience: {target_audience}. "
            "Duration: {video_duration} minutes. Language: {language}. Style: {content_style}. "
            "Use the research topic tool and return key concepts, examples, misconceptions, and an outline."
        ),
        expected_output="A Markdown research brief with a timed content outline.",
        agent=research_agent,
        output_file="output/research.md",
    )

    script_task = Task(
        description=(
            "Use the research brief to write a {video_duration}-minute script in {language} "
            "for {target_audience} in a {content_style} style. Include a hook, introduction, "
            "explanations, examples, recap, and conclusion."
        ),
        expected_output="A complete timed Markdown video script.",
        agent=script_writer_agent,
        context=[research_task],
        output_file="output/video_script.md",
    )

    seo_task = Task(
        description=(
            "Create YouTube metadata for '{topic}' using the keyword analysis tool. "
            "Include a title, description, timestamps, keywords, tags, hashtags, and thumbnail text."
        ),
        expected_output="A JSON object containing title, description, seo_keywords, tags, hashtags, and thumbnail_text.",
        agent=seo_agent,
        context=[research_task, script_task],
        tools=[keyword_analysis],
        output_file="output/seo_content.json",
    )

    quality_task = Task(
        description=(
            "Review the research, script, and SEO metadata for the topic '{topic}'. "
            "Check accuracy, clarity, completeness, originality, pacing, and SEO. "
            "Return the final publishing package."
        ),
        expected_output=(
            "A JSON object with: video_topic, video_title, "
            "video_description, video_script, seo_keywords, hashtags, thumbnail_text, "
            "quality_score, human_approval, publishing_status, and tags."
        ),
        agent=quality_review_agent,
        context=[research_task, script_task, seo_task],
        output_json=None,
        output_file="output/final_content.json",
    )

    return [research_task, script_task, seo_task, quality_task]