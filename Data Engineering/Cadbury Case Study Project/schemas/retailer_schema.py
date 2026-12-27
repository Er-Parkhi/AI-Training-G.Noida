from datetime import date

from pydantic import BaseModel, ConfigDict


class RetailerResponse(BaseModel):
    retailer_id: str
    retailer_name: str
    retailer_type: str
    city: str
    state: str
    region: str
    contact_number: str
    registration_date: date
    status: str

    model_config = ConfigDict(from_attributes=True)
