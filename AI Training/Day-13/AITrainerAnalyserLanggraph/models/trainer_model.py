from typing import Literal
from pydantic import BaseModel, ConfigDict, Field, field_validator


class TrainerRequest(BaseModel):
    model_config = ConfigDict(str_strip_whitespace=True)

    trainer_id: int = Field(..., ge=1, description="Unique ID of the trainer")
    trainer_name: str = Field(..., min_length=1, max_length=50, description="Name of the trainer")
    trainer_topic: list[str] = Field(..., min_length=1, max_length=10, description="Topics covered")
    trainer_rating: float = Field(..., ge=1.0, le=10.0, description="Average rating out of 10")
    trainer_feedback: list[str] = Field(..., min_length=1, max_length=10, description="Trainee comments")

    @field_validator("trainer_topic", "trainer_feedback")
    @classmethod
    def remove_empty_values(cls, values: list[str]) -> list[str]:
        cleaned = [value.strip() for value in values if value and value.strip()]
        if not cleaned:
            raise ValueError("At least one non-empty value is required")
        return cleaned


class TrainerResponse(BaseModel):
    trainer_name: str = Field(..., description="Name of the trainer")
    sentiment: Literal["POSITIVE", "NEUTRAL", "NEGATIVE"] = Field(
        ..., description="Overall feedback sentiment"
    )
    performance_level: Literal["EXCELLENT", "GOOD", "AVERAGE", "NEEDS_IMPROVEMENT"] = Field(
        ..., description="Evaluated performance tier"
    )
    strengths: list[str] = Field(default_factory=list, description="Key strengths identified")
    improvement_areas: list[str] = Field(
        default_factory=list, description="Areas needing improvement"
    )
    recommendations: list[str] = Field(
        default_factory=list, description="Actionable next steps for the trainer"
    )
