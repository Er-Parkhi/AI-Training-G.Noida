from fastapi import FastAPI, HTTPException
from langchain_core.exceptions import OutputParserException
from openai import APIError
from config.settings import AzureModelConfigurationError
from models.ai_model import SurgeryRequest, SurgeryResponse

app = FastAPI(title="AI Surgery Assistant API")


def _foundry_error_detail(
    status_code: int | None,
    error_code: str | None = None,
    parameter: str | None = None,
) -> str:
    if status_code == 404:
        detail = (
            "Microsoft Foundry returned 404: the endpoint or deployed model "
            "was not found. Confirm both belong to the same Foundry resource."
        )
    elif status_code in (401, 403):
        detail = (
            "Microsoft Foundry authentication or authorization failed. Check "
            "the API key and resource access."
        )
    elif status_code == 400:
        detail = (
            "Microsoft Foundry rejected the request. The deployed model may "
            "not support the requested API mode or response schema."
        )
    elif status_code is None:
        detail = (
            "Could not connect to Microsoft Foundry. Check the endpoint and "
            "network access."
        )
    else:
        detail = (
            f"Microsoft Foundry returned HTTP {status_code}. "
            "Check the resource configuration."
        )

    diagnostics = []
    if error_code:
        diagnostics.append(f"code={error_code}")
    if parameter:
        diagnostics.append(f"parameter={parameter}")
    if diagnostics:
        detail += " (" + ", ".join(diagnostics) + ")"
    return detail


@app.get("/surgery")
def surgery_check():
    return {"status": "ok"}


@app.post(
    "/api/cardiology/analyze",
    response_model=SurgeryResponse,
    responses={
        502: {"description": "Microsoft Foundry request failed"},
        503: {"description": "Microsoft Foundry configuration is incomplete"},
    },
)
@app.post("/analyze", response_model=SurgeryResponse, include_in_schema=False)
def analyze_surgery(request: SurgeryRequest):
    try:
        from workflows.ai_workflow import workflow

        result = workflow.invoke(request.model_dump())
    except AzureModelConfigurationError as e:
        raise HTTPException(status_code=503, detail=str(e)) from e
    except APIError as e:
        body = getattr(e, "body", None)
        error_body = body.get("error", {}) if isinstance(body, dict) else {}
        error_code = error_body.get("code") if isinstance(error_body, dict) else None
        parameter = error_body.get("param") if isinstance(error_body, dict) else None
        raise HTTPException(
            status_code=502,
            detail=_foundry_error_detail(
                getattr(e, "status_code", None),
                error_code if isinstance(error_code, str) else None,
                parameter if isinstance(parameter, str) else None,
            ),
        ) from e
    except OutputParserException as e:
        raise HTTPException(
            status_code=502,
            detail=(
                "Microsoft Foundry returned output that did not match the "
                "required SurgeryResponse schema."
            ),
        ) from e

    response = result.get("response") if isinstance(result, dict) else None
    if response is None:
        raise HTTPException(
            status_code=502,
            detail="The workflow did not produce a surgery analysis.",
        )
    return response

    