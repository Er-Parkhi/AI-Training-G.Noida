from langchain_core.messages import HumanMessage

from config.settings import AZURE_OPENAI_API_KEY
from models.employee_models import IntentResponse
from services.llm_service import llm


def classify_by_keywords(question: str) -> str:
    text = question.lower()
    if any(word in text for word in ("leave", "leaves", "holiday", "vacation")):
        return "leave"
    if any(word in text for word in ("salary", "salary", "pay", "income", "ctc")):
        return "salary"
    if any(word in text for word in (
        "employee",
        "department",
        "designation",
        "details",
        "name",
        "profile",
    )):
        return "employee"
    return "Unknown"


async def supervisor_agent(state: dict) -> dict:
    question = state["question"]
    if AZURE_OPENAI_API_KEY:
        prompt = f"""You are the Coforge Supervisor Agent.
Identify the intent of the user question.
Select only one of the following intents:
employee
leave
salary
unknown

Questions related to employee details, department, designation, or employee management.
Questions related to total leaves, used leaves, or available leave balance.
Questions related to monthly salary or annual salary.
unknown: unclassified requests or questions requiring more than one category.

User Question:
{question}
"""
        try:
            structured_llm = llm.with_structured_output(IntentResponse)
            result = await structured_llm.ainvoke([HumanMessage(content=prompt)])
            intent = result.intent
            return {"intent": "Unknown" if intent.lower() == "unknown" else intent.lower()}
        except Exception:
            pass
    return {"intent": classify_by_keywords(question)}