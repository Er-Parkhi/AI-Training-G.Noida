from langchain_azure_ai.chat_models import AzureAIOpenAIApiChatModel
from langchain_core.output_parsers import PydanticOutputParser
from langchain_core.prompts import ChatPromptTemplate
from config.settings import (
    AZURE_OPENAI_API_KEY,
    AZURE_OPENAI_DEPLOYMENT,
    AZURE_OPENAI_ENDPOINT,
    AzureModelConfigurationError,
)
from models.ai_model import SurgeryResponse
from prompts.ai_prompt import SYSTEM_PROMPT, HUMAN_PROMPT


def _foundry_model_endpoint(endpoint: str) -> str:
    base_url = endpoint.rstrip("/")
    if base_url.endswith("/openai/v1"):
        return base_url
    return f"{base_url}/openai/v1"


def get_surgery_chain():
    settings = {
        "AZURE_OPENAI_API_KEY": AZURE_OPENAI_API_KEY,
        "AZURE_OPENAI_ENDPOINT": AZURE_OPENAI_ENDPOINT,
        "AZURE_OPENAI_DEPLOYMENT": AZURE_OPENAI_DEPLOYMENT,
    }
    missing = [
        name for name, value in settings.items()
        if not isinstance(value, str) or not value.strip()
    ]
    if missing:
        raise AzureModelConfigurationError(
            "Missing Microsoft Foundry settings: " + ", ".join(missing)
        )

    llm = AzureAIOpenAIApiChatModel(
        endpoint=_foundry_model_endpoint(AZURE_OPENAI_ENDPOINT),
        credential=AZURE_OPENAI_API_KEY,
        model=AZURE_OPENAI_DEPLOYMENT,
        use_responses_api=False,
    )
    parser = PydanticOutputParser(pydantic_object=SurgeryResponse)
    prompt = ChatPromptTemplate.from_messages([
        ("system", SYSTEM_PROMPT),
        ("human", HUMAN_PROMPT),
    ]).partial(format_instructions=parser.get_format_instructions())
    return prompt | llm | parser
