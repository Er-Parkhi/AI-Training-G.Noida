import os
from dataclasses import dataclass

from dotenv import load_dotenv

load_dotenv(override=True)


@dataclass(frozen=True)
class Settings:
    AZURE_OPENAI_ENDPOINT: str | None
    AZURE_OPENAI_DEPLOYMENT: str | None
    AZURE_OPENAI_API_VERSION: str
    AZURE_OPENAI_API_KEY: str | None
    OPENAI_API_KEY: str | None
    OPENAI_MODEL: str


settings = Settings(
    AZURE_OPENAI_ENDPOINT=os.getenv("AZURE_OPENAI_ENDPOINT"),
    AZURE_OPENAI_DEPLOYMENT=os.getenv("AZURE_OPENAI_DEPLOYMENT"),
    AZURE_OPENAI_API_VERSION=os.getenv("AZURE_OPENAI_API_VERSION", "2024-02-01"),
    AZURE_OPENAI_API_KEY=os.getenv("AZURE_OPENAI_API_KEY"),
    OPENAI_API_KEY=os.getenv("OPENAI_API_KEY"),
    OPENAI_MODEL=os.getenv("OPENAI_MODEL", "gpt-4o-mini"),
)
