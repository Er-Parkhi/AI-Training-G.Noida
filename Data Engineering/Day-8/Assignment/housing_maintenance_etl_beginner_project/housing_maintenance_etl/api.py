from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

from main import run_pipeline


class ETLSummary(BaseModel):
    total_raw_records: int
    exact_duplicate_records: int
    records_after_duplicate_removal: int
    valid_records: int
    rejected_records: int
    database_records_inserted: int
    etl_execution_seconds: float
    data_quality_percentage: float


class ETLRunResponse(BaseModel):
    status: str
    summary: ETLSummary


app = FastAPI(
    title="Housing Maintenance ETL API",
    description="Run the housing maintenance ETL pipeline and inspect its summary.",
    version="1.0.0",
)


@app.get("/health", tags=["status"])
def health_check():
    return {"status": "ok"}


@app.post("/etl/run", response_model=ETLRunResponse, tags=["ETL"])
def run_etl():
    try:
        summary = run_pipeline()
    except Exception as error:
        raise HTTPException(
            status_code=500,
            detail="ETL run failed. Check logs/etl.log for details.",
        ) from error
    return {"status": "completed", "summary": summary}
