import json
from pathlib import Path

from models import YouTubeContentRequest
from crew import build_crew, build_hierarchical_crew


OUTPUT_DIR = Path("output")
FINAL_OUTPUT = OUTPUT_DIR / "final_content.json"


def collect_request() -> YouTubeContentRequest:
    print("Create a YouTube content package")
    topic = input("Topic [Introduction to Agentic AI]: ").strip() or "Introduction to Agentic AI"
    audience = input("Target audience [Python Freshers]: ").strip() or "Python Freshers"
    duration_text = input("Video duration in minutes [10]: ").strip() or "10"
    language = input("Language [English]: ").strip() or "English"
    style = input("Content style [Educational]: ").strip() or "Educational"

    return YouTubeContentRequest(
        topic=topic,
        target_audience=audience,
        video_duration=int(duration_text),
        language=language,
        content_style=style,
    )


def apply_human_approval(request: YouTubeContentRequest, crew_result) -> dict:
    result_text = str(crew_result)
    try:
        package = json.loads(result_text)
    except json.JSONDecodeError:
        package = {
            "video_topic": request.topic,
            "video_script": result_text,
            "seo_keywords": [],
            "tags": [],
            "hashtags": [],
            "thumbnail_text": [],
            "quality_score": 0,
        }

    try:
        score = int(package.get("quality_score", 0))
        package["quality_score"] = max(1, min(10, round(score / 10))) if score > 10 else max(1, min(10, score))
    except (TypeError, ValueError):
        package["quality_score"] = 0

    print("\nHuman approval required")
    while True:
        choice = input("Choose: Approve / Request Changes / Reject: ").strip().lower()
        if choice in {"approve", "approved"}:
            package["human_approval"] = "Approved"
            package["publishing_status"] = "Ready"
            break
        if choice in {"request changes", "request", "changes"}:
            package["human_approval"] = "Request Changes"
            package["publishing_status"] = "Changes Required"
            break
        if choice in {"reject", "rejected"}:
            package["human_approval"] = "Rejected"
            package["publishing_status"] = "Not Publishing"
            break
        print("Invalid choice.")

    return package


def save_final_package(package: dict) -> None:
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    FINAL_OUTPUT.write_text(json.dumps(package, indent=2, ensure_ascii=False), encoding="utf-8")


def run() -> dict:
    request = collect_request()
    inputs = request.model_dump()

    process_choice = input("Crew process [sequential/hierarchical] (sequential): ").strip().lower()
    crew = (
        build_hierarchical_crew(request)
        if process_choice == "hierarchical"
        else build_crew(request)
    )

    result = crew.kickoff(inputs=inputs)
    package = apply_human_approval(request, result)
    save_final_package(package)
    print(f"\nFinal package saved to {FINAL_OUTPUT.resolve()}")
    print(json.dumps(package, indent=2, ensure_ascii=True))
    return package


if __name__ == "__main__":
    run()
