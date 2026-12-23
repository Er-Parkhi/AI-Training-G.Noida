"""LangChain pipeline for generating a structured student evaluation."""

from functools import lru_cache
from pydantic import SecretStr
from langchain_openai import ChatOpenAI
from langchain_core.prompts import ChatPromptTemplate

from config.settings import (
    AZURE_OPENAI_ENDPOINT,
    AZURE_OPENAI_DEPLOYMENT,
    AZURE_OPENAI_API_KEY,
)
from model.ai_student_model import StudentRequest, StudentAnalysis, StudentResponse
from prompts.ai_student_prompt import SYSTEM_PROMPT, HUMAN_PROMPT


# The prompt turns validated request fields into the model's instructions.
prompt = ChatPromptTemplate.from_messages(
    [
        ("system", SYSTEM_PROMPT),
        ("human", HUMAN_PROMPT),
    ]
)


class EvaluationConfigurationError(RuntimeError):
    """Raised when Azure OpenAI settings needed for evaluation are missing."""


class StudentEvaluationError(RuntimeError):
    """Raised when the model cannot produce a valid evaluation."""


@lru_cache(maxsize=1)
def _get_evaluation_chain():
    """Build and reuse the LCEL prompt -> model -> structured-output pipeline."""
    endpoint = AZURE_OPENAI_ENDPOINT
    deployment = AZURE_OPENAI_DEPLOYMENT
    api_key = AZURE_OPENAI_API_KEY

    missing_settings = [
        name
        for name, value in (
            ("AZURE_OPENAI_ENDPOINT", endpoint),
            ("AZURE_OPENAI_DEPLOYMENT", deployment),
            ("AZURE_OPENAI_API_KEY", api_key),
        )
        if not value
    ]
    if not endpoint or not deployment or not api_key:
        names = ", ".join(missing_settings)
        raise EvaluationConfigurationError(
            f"Missing required Azure OpenAI setting(s): {names}"
        )

    # Azure's v1 API uses the OpenAI-compatible client and deployment name as model.
    llm = ChatOpenAI(
        model=deployment,
        base_url=endpoint,
        api_key=SecretStr(api_key),
    )

    # Structured output makes LangChain validate the model response against our schema.
    return prompt | llm.with_structured_output(
        StudentAnalysis,
        method="function_calling",
    )


def analyze_student(request: StudentRequest) -> StudentResponse:
    """
    Evaluate marks through Azure OpenAI and combine the report with student details.
    """
    try:
        result = _get_evaluation_chain().invoke(
            {
                "student_name": request.student_name,
                "python_marks": request.python_marks,
                "sql_marks": request.sql_marks,
                "genai_marks": request.genai_marks,
                "background": request.background,
                "career_interest": request.career_interest,
                "notes": request.notes,
            }
        )
        analysis = StudentAnalysis.model_validate(result)
    except EvaluationConfigurationError:
        raise
    except Exception as error:
        raise StudentEvaluationError(
            "The model could not generate a valid student evaluation."
        ) from error

    # Keep student identity and marks from the validated request, not the model output.
    return StudentResponse(
        student_id=request.student_id,
        student_name=request.student_name,
        python_marks=request.python_marks,
        sql_marks=request.sql_marks,
        genai_marks=request.genai_marks,
        **analysis.model_dump(),
    )