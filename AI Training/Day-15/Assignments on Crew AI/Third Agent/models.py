from pydantic import BaseModel, Field


class YouTubeContentRequest(BaseModel):
    topic: str = Field(min_length=3)
    target_audience: str = Field(min_length=2)
    video_duration: int = Field(gt=0, le=180)
    language: str = Field(min_length=2)
    content_style: str = Field(min_length=2)
