from typing import Literal, NotRequired, TypedDict
from langgraph.graph import END, START, StateGraph
from models.ai_model import SurgeryResponse
from services.llm_service import get_surgery_chain


class CardiologyState(TypedDict):
    patient_id: str
    patient_name: str
    doctor_id: str
    doctor_name: str
    surgery_type: str
    surgery_status: Literal["Successful", "Unsuccessful"]
    patient_condition: Literal["Stable", "Critical"]
    surgery_comments: str
    status: NotRequired[str]
    referral_status: NotRequired[str]
    escalation_required: NotRequired[bool]
    response: NotRequired[SurgeryResponse]


def continue_with_doctor(_state: CardiologyState):
    return {
        "status": "Successful surgery with stable condition; continue with the existing doctor.",
        "referral_status": "Not indicated",
        "escalation_required": False,
    }


def review_and_refer(_state: CardiologyState):
    return {
        "status": (
            "Unsatisfactory surgery outcome; recommend doctor performance review "
            "and referral, subject to clinical approval."
        ),
        "referral_status": "Recommended, subject to clinical approval",
        "escalation_required": False,
    }


def escalate_critical(_state: CardiologyState):
    return {
        "status": (
            "Critical condition; immediately escalate to the clinical team, "
            "regardless of surgery outcome."
        ),
        "referral_status": "Defer to the clinical team",
        "escalation_required": True,
    }


def generate_ai_response(state: CardiologyState):
    chain = get_surgery_chain()
    ai_result = chain.invoke(state)
    return {"response": ai_result}


def route_by_case(state: CardiologyState):
    if state["patient_condition"] == "Critical":
        return "escalate"
    if state["surgery_status"] == "Unsuccessful":
        return "review_and_refer"
    return "continue"


builder = StateGraph(CardiologyState)

builder.add_node("continue_with_doctor", continue_with_doctor)
builder.add_node("review_and_refer", review_and_refer)
builder.add_node("escalate_critical", escalate_critical)
builder.add_node("generate_ai_response", generate_ai_response)

builder.add_conditional_edges(
    START,
    route_by_case,
    {
        "continue": "continue_with_doctor",
        "review_and_refer": "review_and_refer",
        "escalate": "escalate_critical",
    },
)
builder.add_edge("continue_with_doctor", "generate_ai_response")
builder.add_edge("review_and_refer", "generate_ai_response")
builder.add_edge("escalate_critical", "generate_ai_response")
builder.add_edge("generate_ai_response", END)

workflow = builder.compile()
