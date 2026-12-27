from datetime import date
from decimal import Decimal

from pydantic import BaseModel, ConfigDict


class SaleResponse(BaseModel):
    sales_id: str
    product_id: str
    retailer_id: str
    sales_date: date
    quantity: int
    unit_price: Decimal
    discount_percentage: Decimal
    payment_mode: str
    payment_status: str

    model_config = ConfigDict(from_attributes=True)
