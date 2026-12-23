from typing import Literal
from pydantic import BaseModel, ConfigDict, Field, field_validator


class TrainerRequest(BaseModel):
    model_config = ConfigDict(str_strip_whitespace=True)

    trainer_id: int = Field(..., ge=1, description="Unique ID of the trainer")
    trainer_name: str = Field(..., min_length=1, max_length=50, description="Name of the trainer")
    trainer_topic: list[str] = Field(..., min_length=1, max_length=10, description="Topics covered")
    trainer_rating: float = Field(..., ge=1.0, le=10.0, description="Average rating out of 10")
    trainer_feedback: list[str] = Field(..., min_length=1, max_length=10, description="Trainee comments")
    sentiment: Literal["POSITIVE", "NEUTRAL", "NEGATIVE"] | None = Field(
        default=None, description="Optional sentiment hint for the evaluation"
    )
    performance_level: Literal["EXCELLENT", "GOOD", "AVERAGE", "NEEDS_IMPROVEMENT"] | None = Field(
        default=None, description="Optional performance-level hint for the evaluation"
    )
    strengths: list[str] | None = Field(
        default=None, description="Optional strengths to consider during evaluation"
    )
    improvement_areas: list[str] | None = Field(
        default=None, description="Optional improvement areas to consider"
    )
    recommendations: list[str] | None = Field(
        default=None, description="Optional recommendations to consider"
    )
    overall_summary: str | None = Field(
        default=None, description="Optional summary hint to verify against the session data"
    )
    action_taken: list[str] | None = Field(
        default=None, description="Optional recommended actions to consider"
    )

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
    strengths: list[str] = Field(..., description="Key strengths identified")
    improvement_areas: list[str] = Field(
        ..., description="Areas needing improvement"
    )
    recommendations: list[str] = Field(
        ..., description="Actionable next steps for the trainer"
    )
    overall_summary: str = Field(..., description="Evidence-based summary of the evaluation")
    action_taken: list[str] = Field(
        ..., description="Recommended immediate actions for the trainer to take"
    )


class TrainerAnalysisResponse(BaseModel):
    evaluation: TrainerResponse = Field(..., description="Structured trainer evaluation")
    needs_hr_review: bool = Field(..., description="Whether HR should review this evaluation")
