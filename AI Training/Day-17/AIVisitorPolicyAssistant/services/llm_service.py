from pydantic import SecretStr
from langchain_openai import AzureChatOpenAI
from langchain_core.messages import SystemMessage, HumanMessage
from prompts.rag_prompt import SYSTEM_PROMPT, HUMAN_PROMPT
from services.rag_service import retrieve_policy
from config.settings import (
    AZURE_OPENAI_ENDPOINT,
    AZURE_OPENAI_API_KEY,
    AZURE_OPENAI_DEPLOYMENT,
    AZURE_OPENAI_API_VERSION
)

llm = AzureChatOpenAI(
    azure_endpoint=AZURE_OPENAI_ENDPOINT,
    api_key=SecretStr(AZURE_OPENAI_API_KEY),
    api_version=AZURE_OPENAI_API_VERSION,
    azure_deployment=AZURE_OPENAI_DEPLOYMENT,
    temperature=0.2
)

def ask_visitor_policy(question: str):
    context = retrieve_policy(question)

    if not context:
        return {
            "question": question,
            "answer": "Information is not available in the Office Visitor Policy."
        }

    user_prompt = HUMAN_PROMPT.format(
        context=context,
        question=question
    )

    response = llm.invoke([
        SystemMessage(content=SYSTEM_PROMPT),
        HumanMessage(content=user_prompt)
    ])

    return {
        "question": question,
        "answer": response.content
    }
