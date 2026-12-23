from functools import lru_cache
from typing import Any, cast
import ssl

if ssl.SSLContext.__module__ == "pip._vendor.truststore._api":
    from pip._vendor import truststore

    truststore.extract_from_ssl()

from pydantic import SecretStr
from langchain.agents import create_agent
from langchain.agents.structured_output import ToolStrategy
from langchain_openai import ChatOpenAI
from langchain_core.prompts import ChatPromptTemplate

from config.settings import (
    AZURE_OPENAI_ENDPOINT,
    AZURE_OPENAI_DEPLOYMENT,
    AZURE_OPENAI_API_KEY,
)
from models.salary_model import SalaryRequest, SalaryResponse
from prompts.salary_prompt import SYSTEM_PROMPT, HUMAN_PROMPT
from tools.salary_tool import (
    basic_salary_tool,
    calculate_hra,
    calculate_da,
    calculate_gross_salary,
    net_salary,
)

TOOLS = [
    basic_salary_tool,
    calculate_hra,
    calculate_da,
    calculate_gross_salary,
    net_salary,
]

human_prompt_template = ChatPromptTemplate.from_messages(
    [
        ("human", HUMAN_PROMPT),
    ]
)


class EmployeeSalaryConfigurationError(RuntimeError):
    """Raised when Azure OpenAI settings needed for evaluation are missing."""


class EmployeeSalaryCalculationError(RuntimeError):
    """Raised when the model cannot produce a valid calculation."""


@lru_cache(maxsize=1)
def _get_employee_salary_agent():
    """Build and reuse the Azure OpenAI v1 agent with salary tools and structured output."""
    endpoint = (AZURE_OPENAI_ENDPOINT or "").strip()
    deployment = (AZURE_OPENAI_DEPLOYMENT or "").strip()
    api_key = (AZURE_OPENAI_API_KEY or "").strip()

    missing_settings = [
        name
        for name, value in (
            ("AZURE_OPENAI_ENDPOINT", endpoint),
            ("AZURE_OPENAI_DEPLOYMENT", deployment),
            ("AZURE_OPENAI_API_KEY", api_key),
        )
        if not value
    ]
    if missing_settings:
        names = ", ".join(missing_settings)
        raise EmployeeSalaryConfigurationError(
            f"Missing required Azure OpenAI setting(s): {names}"
        )

    endpoint = endpoint.rstrip("/")
    if endpoint.endswith("/responses"):
        endpoint = endpoint[: -len("/responses")]
    if not endpoint.endswith("/openai/v1"):
        endpoint = f"{endpoint}/openai/v1"

    llm = ChatOpenAI(
        model=deployment,
        base_url=endpoint,
        api_key=SecretStr(api_key),
        temperature=0,
        use_responses_api=True,
    )

    return create_agent(
        model=llm,
        tools=TOOLS,
        system_prompt=SYSTEM_PROMPT,
        response_format=ToolStrategy(SalaryResponse),
    )


def evaluate_employee_salary(request: SalaryRequest) -> SalaryResponse:
    """Invoke the salary agent with validated request fields and return SalaryResponse."""
    agent = _get_employee_salary_agent()

    try:
        formatted_messages = human_prompt_template.format_messages(
            **request.model_dump()
        )
        result = agent.invoke(cast(Any, {"messages": formatted_messages}))
        structured = result.get("structured_response")
        if structured is None:
            raise EmployeeSalaryCalculationError(
                "Agent finished without returning a structured SalaryResponse."
            )
        return cast(SalaryResponse, structured)
    except EmployeeSalaryCalculationError:
        raise
    except Exception as exc:
        raise EmployeeSalaryCalculationError(
            f"Failed to calculate employee salary: {exc}"
        ) from exc
