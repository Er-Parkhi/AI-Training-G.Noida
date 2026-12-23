from typing import TypedDict, Optional
from langgraph.graph import StateGraph, START, END
from models.trainer_model import TrainerRequest, TrainerResponse
from services.trainer_service import evaluate_trainer


# 1. Define the Graph State
class TrainerGraphState(TypedDict):
    request: TrainerRequest
    response: Optional[TrainerResponse]
    needs_hr_review: bool


# 2. Define Nodes
def analyze_node(state: TrainerGraphState) -> dict:
    result = evaluate_trainer(state["request"])
    return {"response": result}


def check_escalation_node(state: TrainerGraphState) -> dict:
    response = state["response"]
    flag = response.performance_level == "NEEDS_IMPROVEMENT" if response else False
    return {"needs_hr_review": flag}


# 3. Build and Compile the Graph    
def build_trainer_workflow():
    graph = StateGraph(TrainerGraphState)

    graph.add_node("analyze_trainer", analyze_node)
    graph.add_node("check_escalation", check_escalation_node)

    graph.add_edge(START, "analyze_trainer")
    graph.add_edge("analyze_trainer", "check_escalation")
    graph.add_edge("check_escalation", END)

    return graph.compile()


trainer_app = build_trainer_workflow()


