from langchain_core.prompts import ChatPromptTemplate
from langchain_openai import AzureChatOpenAI, ChatOpenAI
from pydantic import SecretStr

from config.settings import settings
from models.ai_model import LeaveRequest, LeaveResponse
from prompts.ai_prompt import HUMAN_PROMPT, SYSTEM_PROMPT


class LLMConfigurationError(ValueError):
    pass


def get_llm():
    if settings.AZURE_OPENAI_ENDPOINT and settings.AZURE_OPENAI_API_KEY:
        if not settings.AZURE_OPENAI_DEPLOYMENT:
            raise LLMConfigurationError("AZURE_OPENAI_DEPLOYMENT is required")
        endpoint = settings.AZURE_OPENAI_ENDPOINT.rstrip("/")
        if endpoint.endswith("/openai/v1") or ".services.ai.azure.com" in endpoint:
            return ChatOpenAI(
                base_url=endpoint if endpoint.endswith("/openai/v1") else endpoint + "/openai/v1",
                api_key=SecretStr(settings.AZURE_OPENAI_API_KEY),
                model=settings.AZURE_OPENAI_DEPLOYMENT,
                temperature=0,
            )
        return AzureChatOpenAI(
            azure_endpoint=endpoint,
            api_key=SecretStr(settings.AZURE_OPENAI_API_KEY),
            azure_deployment=settings.AZURE_OPENAI_DEPLOYMENT,
            api_version=settings.AZURE_OPENAI_API_VERSION,
            temperature=0,
        )
    if settings.OPENAI_API_KEY:
        return ChatOpenAI(
            api_key=SecretStr(settings.OPENAI_API_KEY),
            model=settings.OPENAI_MODEL,
            temperature=0,
        )

    raise LLMConfigurationError(
        "LLM is not configured. Set AZURE_OPENAI_* or OPENAI_API_KEY environment variables."
    )


def analyze_leave(request: LeaveRequest) -> LeaveResponse:
    llm = get_llm()
    structured_llm = llm.with_structured_output(LeaveResponse)
    prompt = ChatPromptTemplate.from_messages([
        ("system", SYSTEM_PROMPT),
        ("human", HUMAN_PROMPT),
    ])

    result = (prompt | structured_llm).invoke({
        "leave_id": request.leave_id,
        "employee_name": request.employee_name,
        "leave_category_hint": request.leave_category or "Not provided",
        "leave_days": request.leave_days,
        "leave_reason": request.leave_reason,
    })
    response = LeaveResponse.model_validate(result)
    if request.leave_days != 3:
        response.manager_review_required = request.leave_days > 3
    return response