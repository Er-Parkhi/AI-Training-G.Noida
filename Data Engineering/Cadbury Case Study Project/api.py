from fastapi import FastAPI, HTTPException, Query

from schemas.etl_schema import ETLResponse
from services.etl_service import run_etl

app = FastAPI(
    title="Cadbury Sales and Distribution ETL",
    description=(
        "Run the Cadbury ETL pipeline and load its results into the configured "
        "database. Running the pipeline replaces the contents of the products, "
        "retailers, sales, and inventory tables."
    ),
)


@app.post(
    "/etl/run",
    response_model=ETLResponse,
    summary="Run the Cadbury ETL pipeline",
)
def execute_etl(
    confirm_database_replace: bool = Query(
        ...,
        description=(
            "Set to true to confirm replacing all rows in the configured "
            "products, retailers, sales, and inventory tables."
        ),
    ),
) -> ETLResponse:
    if not confirm_database_replace:
        raise HTTPException(
            status_code=400,
            detail="Set confirm_database_replace=true to run the ETL load.",
        )

    return run_etl()
