from pydantic import BaseModel


class DatasetSummary(BaseModel):
    extracted: int
    cleaned: int
    rejected: int
    loaded: int


class ETLResponse(BaseModel):
    status: str
    message: str
    products: DatasetSummary
    retailers: DatasetSummary
    sales: DatasetSummary
    inventory: DatasetSummary
    consolidated_records: int
    analytics_report: int