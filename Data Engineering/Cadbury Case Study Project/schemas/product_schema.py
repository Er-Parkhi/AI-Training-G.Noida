from datetime import date
from decimal import Decimal

from pydantic import BaseModel, ConfigDict


class ProductResponse(BaseModel):
    product_id: str
    product_name: str
    category: str
    weight_grams: int
    cost_price: Decimal
    selling_price: Decimal
    manufacturing_location: str
    status: str

    model_config = ConfigDict(from_attributes=True)