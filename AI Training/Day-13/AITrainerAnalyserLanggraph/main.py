from fastapi import FastAPI, HTTPException

from models.trainer_model import TrainerAnalysisResponse, TrainerRequest
from services.trainer_service import LLMConfigurationError
from workflows.trainer_workflow import trainer_app

from workflows.workflow_state_save import print_workflow_diagram

from workflows.trainer_workflow import trainer_app


app = FastAPI(title="AI Trainer Analyzer (LangGraph)")

print(trainer_app)


@app.get("/health")
def health_endpoint():
    return {"status": "ok...working"}


@app.post("/analyze-trainer", response_model=TrainerAnalysisResponse)
def analyze_trainer_endpoint(payload: TrainerRequest):
    try:
        final_state = trainer_app.invoke({
            "request": payload,
            "response": None,
            "needs_hr_review": False,
        })
        return {
            "evaluation": final_state["response"],
            "needs_hr_review": final_state["needs_hr_review"],
        }
    except LLMConfigurationError as error:
        raise HTTPException(
            status_code=503,
            detail=f"AI service is not configured correctly: {error}",
        ) from error
    except (ConnectionError, TimeoutError) as error:
        raise HTTPException(
            status_code=502,
            detail="Could not connect to the AI service.",
        ) from error
    except Exception as e:
        raise HTTPException(
            status_code=502,
            detail="The AI evaluation could not be completed. Please try again.",
        ) from e
