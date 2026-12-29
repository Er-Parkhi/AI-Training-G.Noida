import os
from dataclasses import dataclass

from dotenv import load_dotenv
from crewai import LLM

load_dotenv(override=True)


@dataclass(frozen=True)
class Settings:
    AZURE_OPENAI_ENDPOINT: str | None
    AZURE_OPENAI_DEPLOYMENT: str | None
    AZURE_OPENAI_API_VERSION: str
    AZURE_OPENAI_API_KEY: str | None
    OPENAI_API_KEY: str | None
    OPENAI_MODEL: str
    SQLITE_DATABASE_PATH: str


settings = Settings(
    AZURE_OPENAI_ENDPOINT=os.getenv("AZURE_OPENAI_ENDPOINT"),
    AZURE_OPENAI_DEPLOYMENT=os.getenv("AZURE_OPENAI_DEPLOYMENT"),
    AZURE_OPENAI_API_VERSION=os.getenv("AZURE_OPENAI_API_VERSION", "2024-02-01"),
    AZURE_OPENAI_API_KEY=os.getenv("AZURE_OPENAI_API_KEY"),
    OPENAI_API_KEY=os.getenv("OPENAI_API_KEY"),
    OPENAI_MODEL=os.getenv("OPENAI_MODEL", "gpt-4o-mini"),
    SQLITE_DATABASE_PATH=os.getenv(
        "SQLITE_DATABASE_PATH",
        os.path.join(os.path.dirname(os.path.dirname(__file__)), "data", "coforge.db"),
    ),
)


def create_llm() -> LLM:
    if (
        settings.AZURE_OPENAI_ENDPOINT
        and settings.AZURE_OPENAI_DEPLOYMENT
        and settings.AZURE_OPENAI_API_KEY
    ):
        return LLM(
            model=settings.AZURE_OPENAI_DEPLOYMENT,
            api_key=settings.AZURE_OPENAI_API_KEY,
            base_url=f"{settings.AZURE_OPENAI_ENDPOINT.rstrip('/')}/openai/v1",
            custom_openai=True,
            temperature=0.2,
        )

    if settings.OPENAI_API_KEY:
        return LLM(
            model=settings.OPENAI_MODEL,
            api_key=settings.OPENAI_API_KEY,
            temperature=0.2,
        )

    raise RuntimeError(
        "No LLM credentials found. Set Azure OpenAI variables or OPENAI_API_KEY."
    )
