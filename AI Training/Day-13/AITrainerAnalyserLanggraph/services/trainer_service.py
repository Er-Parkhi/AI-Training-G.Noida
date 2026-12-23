from langchain_core.prompts import ChatPromptTemplate
from langchain_openai import AzureChatOpenAI, ChatOpenAI
from pydantic import SecretStr

from config.settings import settings
from models.trainer_model import TrainerRequest, TrainerResponse
from prompts.trainer_prompt import SYSTEM_PROMPT, HUMAN_PROMPT


class LLMConfigurationError(ValueError):
    pass


def get_llm():
    azure_endpoint = settings.AZURE_OPENAI_ENDPOINT
    azure_key = settings.AZURE_OPENAI_API_KEY
    azure_deployment = settings.AZURE_OPENAI_DEPLOYMENT

    if azure_endpoint and azure_key:
        if azure_deployment is None:
            raise LLMConfigurationError("AZURE_OPENAI_DEPLOYMENT is required")

        azure_endpoint = azure_endpoint.rstrip("/")
        if "/openai/v1" in azure_endpoint:
            base_url = azure_endpoint.split("/openai/v1", 1)[0].rstrip("/") + "/openai/v1"
            return ChatOpenAI(
                base_url=base_url,
                api_key=SecretStr(azure_key),
                model=azure_deployment,
                temperature=0,
            )

        return AzureChatOpenAI(
            azure_endpoint=azure_endpoint,
            api_key=SecretStr(azure_key),
            azure_deployment=azure_deployment,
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


def evaluate_trainer(request: TrainerRequest) -> TrainerResponse:
    llm = get_llm()
    structured_llm = llm.with_structured_output(TrainerResponse)

    prompt = ChatPromptTemplate.from_messages([
        ("system", SYSTEM_PROMPT),
        ("human", HUMAN_PROMPT),
    ])

    chain = prompt | structured_llm

    formatted_topics = ", ".join(request.trainer_topic)
    formatted_feedback = "\n".join(f"- {comment}" for comment in request.trainer_feedback)

    def format_list_hint(values: list[str] | None) -> str:
        return "\n".join(f"- {value}" for value in values) if values else "Not provided"

    result = chain.invoke({
        "trainer_id": request.trainer_id,
        "trainer_name": request.trainer_name,
        "trainer_topic": formatted_topics,
        "trainer_rating": request.trainer_rating,
        "trainer_feedback": formatted_feedback,
        "sentiment_hint": request.sentiment or "Not provided",
        "performance_level_hint": request.performance_level or "Not provided",
        "strengths_hint": format_list_hint(request.strengths),
        "improvement_areas_hint": format_list_hint(request.improvement_areas),
        "recommendations_hint": format_list_hint(request.recommendations),
        "overall_summary_hint": request.overall_summary or "Not provided",
        "action_taken_hint": format_list_hint(request.action_taken),
    })
    return TrainerResponse.model_validate(result)
