from typing import NotRequired, TypedDict

from langgraph.graph import END, START, StateGraph

from models.ai_model import LeaveRequest, LeaveResponse
from services.llm_service import analyze_leave


class LeaveGraphState(TypedDict):
    request: LeaveRequest
    response: NotRequired[LeaveResponse]


def analyze_node(state: LeaveGraphState) -> dict[str, LeaveResponse]:
    return {"response": analyze_leave(state["request"])}


def build_leave_workflow():
    graph = StateGraph(LeaveGraphState)
    graph.add_node("analyze_leave", analyze_node)
    graph.add_edge(START, "analyze_leave")
    graph.add_edge("analyze_leave", END)
    return graph.compile()


leave_app = build_leave_workflow()
